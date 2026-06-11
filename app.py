<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Stock Tracker</title>
<style>
*{margin:0;padding:0;box-sizing:border-box;}
body{font-family:'Segoe UI',Arial,sans-serif;background:#0f1117;color:#e0e0e0;min-height:100vh;}
.header{background:#161b2e;border-bottom:1px solid #2a2f45;padding:14px 24px;display:flex;align-items:center;justify-content:space-between;}
.header h1{font-size:18px;font-weight:600;color:#fff;}
.header-right{display:flex;align-items:center;gap:12px;}
.live-dot{width:8px;height:8px;border-radius:50%;background:#00c853;animation:pulse 2s infinite;}
@keyframes pulse{0%,100%{opacity:1;}50%{opacity:0.4;}}
.live-text{font-size:12px;color:#00c853;}
.tabs{display:flex;gap:0;background:#161b2e;border-bottom:1px solid #2a2f45;padding:0 24px;}
.tab{padding:14px 20px;font-size:14px;cursor:pointer;color:#888;border-bottom:2px solid transparent;transition:all 0.2s;}
.tab.active{color:#fff;border-bottom-color:#4f8ef7;}
.tab:hover:not(.active){color:#ccc;}
.content{padding:20px 24px;max-width:1200px;}
.section-header{display:flex;justify-content:space-between;align-items:center;margin-bottom:16px;}
.section-title{font-size:16px;font-weight:600;color:#fff;}
.btn{padding:8px 18px;border:none;border-radius:7px;font-size:13px;cursor:pointer;font-weight:500;}
.btn-primary{background:#4f8ef7;color:#fff;}
.btn-primary:hover{background:#3a7be0;}
.btn-sm{padding:5px 12px;font-size:12px;}
.btn-danger{background:#ff4444;color:#fff;}
.btn-success{background:#00c853;color:#fff;}
.btn-outline{background:transparent;color:#888;border:1px solid #2a2f45;}
.btn-outline:hover{border-color:#4f8ef7;color:#4f8ef7;}
.summary-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin-bottom:20px;}
.scard{background:#161b2e;border:1px solid #2a2f45;border-radius:10px;padding:16px;}
.scard-label{font-size:11px;color:#666;margin-bottom:6px;text-transform:uppercase;letter-spacing:0.05em;}
.scard-value{font-size:22px;font-weight:600;color:#fff;}
.scard-value.up{color:#00c853;}
.scard-value.down{color:#ff4444;}
table{width:100%;border-collapse:collapse;font-size:13px;}
thead th{background:#161b2e;color:#888;padding:10px 12px;text-align:left;font-weight:500;font-size:11px;text-transform:uppercase;letter-spacing:0.05em;border-bottom:1px solid #2a2f45;}
tbody tr{border-bottom:1px solid #1e2337;transition:background 0.15s;}
tbody tr:hover{background:#1a1f35;}
td{padding:12px 12px;vertical-align:middle;}
.ticker-name{font-weight:600;color:#fff;font-size:14px;}
.company-name{font-size:11px;color:#666;margin-top:2px;}
.up{color:#00c853;}
.down{color:#ff4444;}
.neutral{color:#888;}
.badge{display:inline-block;padding:3px 10px;border-radius:10px;font-size:11px;font-weight:600;}
.badge-buy{background:rgba(0,200,83,0.15);color:#00c853;border:1px solid rgba(0,200,83,0.3);}
.badge-sell{background:rgba(255,68,68,0.15);color:#ff4444;border:1px solid rgba(255,68,68,0.3);}
.badge-hold{background:rgba(255,193,7,0.15);color:#ffc107;border:1px solid rgba(255,193,7,0.3);}
.badge-pos{background:rgba(0,200,83,0.1);color:#00c853;}
.badge-neg{background:rgba(255,68,68,0.1);color:#ff4444;}
.badge-neu{background:rgba(136,136,136,0.1);color:#888;}
.modal-bg{display:none;position:fixed;inset:0;background:rgba(0,0,0,0.7);z-index:100;align-items:center;justify-content:center;}
.modal-bg.open{display:flex;}
.modal{background:#161b2e;border:1px solid #2a2f45;border-radius:14px;padding:28px;width:420px;max-width:95vw;}
.modal h3{color:#fff;font-size:16px;margin-bottom:20px;}
.form-group{margin-bottom:14px;}
.form-group label{display:block;font-size:12px;color:#888;margin-bottom:5px;}
.form-group input,.form-group select{width:100%;padding:9px 12px;background:#0f1117;border:1px solid #2a2f45;border-radius:7px;color:#fff;font-size:14px;outline:none;}
.form-group input:focus,.form-group select:focus{border-color:#4f8ef7;}
.modal-btns{display:flex;gap:10px;justify-content:flex-end;margin-top:18px;}
.news-panel{background:#0f1117;border:1px solid #2a2f45;border-radius:10px;padding:16px;margin-top:12px;}
.news-item{padding:8px 0;border-bottom:1px solid #1e2337;font-size:12px;}
.news-item:last-child{border-bottom:none;}
.news-title{color:#ccc;line-height:1.4;}
.news-time{color:#555;font-size:11px;margin-top:3px;}
.analysis-box{background:#161b2e;border:1px solid #2a2f45;border-radius:10px;padding:16px;margin-top:12px;}
.score-bar{height:8px;background:#1e2337;border-radius:4px;margin:8px 0;}
.score-fill{height:100%;border-radius:4px;transition:width 0.5s;}
.alert-item{background:#161b2e;border:1px solid #2a2f45;border-radius:8px;padding:12px 14px;margin-bottom:8px;}
.alert-ticker{font-weight:600;color:#fff;font-size:13px;}
.alert-time{font-size:11px;color:#555;margin-top:4px;}
.empty{text-align:center;padding:40px;color:#444;font-size:14px;}
.setup-box{background:#161b2e;border:1px solid #2a2f45;border-radius:10px;padding:20px;max-width:500px;}
.setup-box h3{color:#fff;font-size:15px;margin-bottom:6px;}
.setup-box p{color:#666;font-size:13px;margin-bottom:16px;line-height:1.5;}
.step{display:flex;gap:10px;margin-bottom:12px;align-items:flex-start;}
.step-num{width:24px;height:24px;border-radius:50%;background:#4f8ef7;color:#fff;font-size:12px;font-weight:600;display:flex;align-items:center;justify-content:center;flex-shrink:0;margin-top:1px;}
.step-text{font-size:13px;color:#ccc;line-height:1.5;}
.step-text a{color:#4f8ef7;}
.loading{display:inline-block;width:14px;height:14px;border:2px solid #333;border-top-color:#4f8ef7;border-radius:50%;animation:spin 0.8s linear infinite;vertical-align:middle;margin-right:6px;}
@keyframes spin{to{transform:rotate(360deg)}}
.refresh-btn{background:transparent;border:none;color:#666;cursor:pointer;font-size:18px;padding:4px;}
.refresh-btn:hover{color:#fff;}
</style>
</head>
<body>

<div class="header">
  <h1>Stock Tracker</h1>
  <div class="header-right">
    <div class="live-dot"></div>
    <span class="live-text">Live</span>
    <button class="btn btn-outline btn-sm" onclick="openTelegramSetup()">Telegram Setup</button>
  </div>
</div>

<div class="tabs">
  <div class="tab active" onclick="showTab('portfolio')">Portfolio</div>
  <div class="tab" onclick="showTab('watchlist')">Watchlist</div>
  <div class="tab" onclick="showTab('alerts')">Alerts</div>
</div>

<div class="content">

  <!-- PORTFOLIO TAB -->
  <div id="tab-portfolio">
    <div class="summary-cards" id="portfolioSummary"></div>
    <div class="section-header">
      <span class="section-title">My Holdings</span>
      <div style="display:flex;gap:8px;">
        <button class="refresh-btn" onclick="loadPortfolio()" title="Refresh">&#8635;</button>
        <button class="btn btn-primary btn-sm" onclick="openAddPortfolio()">+ Add Stock</button>
      </div>
    </div>
    <div style="background:#161b2e;border:1px solid #2a2f45;border-radius:10px;overflow:hidden;">
      <table>
        <thead>
          <tr>
            <th>Stock</th><th>Qty</th><th>Buy Price</th><th>Current</th>
            <th>Invested</th><th>Value</th><th>P&L</th><th>Day</th><th>Analysis</th><th></th>
          </tr>
        </thead>
        <tbody id="portfolioTable"><tr><td colspan="10"><div class="empty">Loading...</div></td></tr></tbody>
      </table>
    </div>
  </div>

  <!-- WATCHLIST TAB -->
  <div id="tab-watchlist" style="display:none;">
    <div class="section-header">
      <span class="section-title">Watchlist</span>
      <div style="display:flex;gap:8px;">
        <button class="refresh-btn" onclick="loadWatchlist()" title="Refresh">&#8635;</button>
        <button class="btn btn-primary btn-sm" onclick="openAddWatchlist()">+ Add Stock</button>
      </div>
    </div>
    <div style="background:#161b2e;border:1px solid #2a2f45;border-radius:10px;overflow:hidden;">
      <table>
        <thead>
          <tr><th>Stock</th><th>Price</th><th>Day Change</th><th>Analysis</th><th></th></tr>
        </thead>
        <tbody id="watchlistTable"><tr><td colspan="5"><div class="empty">Loading...</div></td></tr></tbody>
      </table>
    </div>
  </div>

  <!-- ALERTS TAB -->
  <div id="tab-alerts" style="display:none;">
    <div class="section-header">
      <span class="section-title">Recent Alerts</span>
      <button class="refresh-btn" onclick="loadAlerts()" title="Refresh">&#8635;</button>
    </div>
    <div id="alertsList"></div>
  </div>

</div>

<!-- ADD PORTFOLIO MODAL -->
<div class="modal-bg" id="addPortfolioModal">
  <div class="modal">
    <h3>Add to Portfolio</h3>
    <div class="form-group">
      <label>Exchange</label>
      <select id="pExchange" onchange="updatePlaceholder('p')">
        <option value="NSE">India - NSE (.NS)</option>
        <option value="BSE">India - BSE (.BO)</option>
        <option value="US">US - NYSE/NASDAQ</option>
      </select>
    </div>
    <div class="form-group">
      <label>Ticker Symbol</label>
      <input type="text" id="pTicker" placeholder="e.g. RVNL" style="text-transform:uppercase;">
    </div>
    <div class="form-group">
      <label>Buy Price</label>
      <input type="number" id="pBuyPrice" placeholder="e.g. 250.50" step="0.01">
    </div>
    <div class="form-group">
      <label>Quantity</label>
      <input type="number" id="pQty" placeholder="e.g. 100">
    </div>
    <div class="form-group">
      <label>Buy Date</label>
      <input type="date" id="pBuyDate">
    </div>
    <div class="modal-btns">
      <button class="btn btn-outline" onclick="closeModals()">Cancel</button>
      <button class="btn btn-primary" onclick="addPortfolio()">Add</button>
    </div>
  </div>
</div>

<!-- ADD WATCHLIST MODAL -->
<div class="modal-bg" id="addWatchlistModal">
  <div class="modal">
    <h3>Add to Watchlist</h3>
    <div class="form-group">
      <label>Exchange</label>
      <select id="wExchange" onchange="updatePlaceholder('w')">
        <option value="NSE">India - NSE (.NS)</option>
        <option value="BSE">India - BSE (.BO)</option>
        <option value="US">US - NYSE/NASDAQ</option>
      </select>
    </div>
    <div class="form-group">
      <label>Ticker Symbol</label>
      <input type="text" id="wTicker" placeholder="e.g. RVNL" style="text-transform:uppercase;">
    </div>
    <div class="modal-btns">
      <button class="btn btn-outline" onclick="closeModals()">Cancel</button>
      <button class="btn btn-primary" onclick="addWatchlist()">Add</button>
    </div>
  </div>
</div>

<!-- ANALYSIS MODAL -->
<div class="modal-bg" id="analysisModal">
  <div class="modal" style="width:520px;">
    <h3 id="analysisTitle">Analyzing...</h3>
    <div id="analysisContent"></div>
    <div class="modal-btns">
      <button class="btn btn-outline" onclick="closeModals()">Close</button>
    </div>
  </div>
</div>

<!-- TELEGRAM SETUP MODAL -->
<div class="modal-bg" id="telegramModal">
  <div class="modal" style="width:480px;">
    <h3>Telegram Alert Setup</h3>
    <div class="setup-box" style="background:#0f1117;border:none;padding:0;margin-bottom:16px;">
      <div class="step">
        <div class="step-num">1</div>
        <div class="step-text">Search <strong>@BotFather</strong> on Telegram, send <code>/newbot</code>, follow steps to create a bot. Copy the <strong>Bot Token</strong>.</div>
      </div>
      <div class="step">
        <div class="step-num">2</div>
        <div class="step-text">Search <strong>@userinfobot</strong> on Telegram, send any message. It will reply with your <strong>Chat ID</strong>.</div>
      </div>
      <div class="step">
        <div class="step-num">3</div>
        <div class="step-text">Start your bot by searching it on Telegram and clicking Start.</div>
      </div>
    </div>
    <div class="form-group">
      <label>Bot Token</label>
      <input type="text" id="tToken" placeholder="1234567890:ABCdef...">
    </div>
    <div class="form-group">
      <label>Your Chat ID</label>
      <input type="text" id="tChatId" placeholder="123456789">
    </div>
    <div class="modal-btns">
      <button class="btn btn-outline" onclick="closeModals()">Cancel</button>
      <button class="btn btn-success" onclick="saveTelegram()">Connect & Test</button>
    </div>
  </div>
</div>

<script>
function showTab(name){
  ['portfolio','watchlist','alerts'].forEach(t=>{
    document.getElementById('tab-'+t).style.display = t===name?'block':'none';
    document.querySelectorAll('.tab').forEach((el,i)=>{
      el.className = 'tab' + (['portfolio','watchlist','alerts'][i]===name?' active':'');
    });
  });
  if(name==='portfolio') loadPortfolio();
  if(name==='watchlist') loadWatchlist();
  if(name==='alerts') loadAlerts();
}

function updatePlaceholder(prefix){
  const ex = document.getElementById(prefix+'Exchange').value;
  const inp = document.getElementById(prefix+'Ticker');
  if(ex==='NSE') inp.placeholder='e.g. RVNL (auto adds .NS)';
  else if(ex==='BSE') inp.placeholder='e.g. RVNL (auto adds .BO)';
  else inp.placeholder='e.g. AAPL, TSLA';
}

function formatTicker(ticker, exchange){
  ticker = ticker.toUpperCase().trim();
  if(exchange==='NSE' && !ticker.includes('.')) return ticker+'.NS';
  if(exchange==='BSE' && !ticker.includes('.')) return ticker+'.BO';
  return ticker;
}

function currency(c){ return c==='INR'?'₹':'$'; }

function fmtNum(n,d=2){ return Number(n).toLocaleString('en-IN',{minimumFractionDigits:d,maximumFractionDigits:d}); }

async function loadPortfolio(){
  const tbody = document.getElementById('portfolioTable');
  tbody.innerHTML = '<tr><td colspan="10"><div class="empty"><span class="loading"></span>Loading prices...</div></td></tr>';
  const res = await fetch('/api/portfolio');
  const rows = await res.json();

  if(!rows.length){
    tbody.innerHTML = '<tr><td colspan="10"><div class="empty">No stocks yet. Add your first holding!</div></td></tr>';
    document.getElementById('portfolioSummary').innerHTML = '';
    return;
  }

  let totalInvested=0, totalValue=0;
  rows.forEach(r=>{ totalInvested+=r.invested||0; totalValue+=r.current_value||0; });
  const totalPnl = totalValue - totalInvested;
  const totalPct = totalInvested ? (totalPnl/totalInvested*100) : 0;

  document.getElementById('portfolioSummary').innerHTML = `
    <div class="scard"><div class="scard-label">Total Invested</div><div class="scard-value">&#8377;${fmtNum(totalInvested)}</div></div>
    <div class="scard"><div class="scard-label">Current Value</div><div class="scard-value">&#8377;${fmtNum(totalValue)}</div></div>
    <div class="scard"><div class="scard-label">Total P&L</div><div class="scard-value ${totalPnl>=0?'up':'down'}">${totalPnl>=0?'+':''}&#8377;${fmtNum(totalPnl)}</div></div>
    <div class="scard"><div class="scard-label">Return</div><div class="scard-value ${totalPct>=0?'up':'down'}">${totalPct>=0?'+':''}${fmtNum(totalPct)}%</div></div>
  `;

  tbody.innerHTML = rows.map(r => `
    <tr>
      <td><div class="ticker-name">${r.ticker}</div><div class="company-name">${r.display_name||r.name||''}</div></td>
      <td>${fmtNum(r.quantity,0)}</td>
      <td>${currency(r.currency||'INR')}${fmtNum(r.buy_price)}</td>
      <td>${currency(r.currency||'INR')}${fmtNum(r.current_price||0)}</td>
      <td>${currency(r.currency||'INR')}${fmtNum(r.invested||0)}</td>
      <td>${currency(r.currency||'INR')}${fmtNum(r.current_value||0)}</td>
      <td class="${(r.pnl||0)>=0?'up':'down'}">${(r.pnl||0)>=0?'+':''}${currency(r.currency||'INR')}${fmtNum(r.pnl||0)}<br><small>${(r.pnl_pct||0)>=0?'+':''}${fmtNum(r.pnl_pct||0)}%</small></td>
      <td class="${(r.day_change||0)>=0?'up':'down'}">${(r.day_change||0)>=0?'+':''}${fmtNum(r.day_change||0)}%</td>
      <td><button class="btn btn-outline btn-sm" onclick="openAnalysis('${r.ticker}','${(r.display_name||r.name||'').replace(/'/g,"\\'")}')">Analyze</button></td>
      <td><button class="btn btn-danger btn-sm" onclick="deletePortfolio(${r.id})">X</button></td>
    </tr>
  `).join('');
}

async function loadWatchlist(){
  const tbody = document.getElementById('watchlistTable');
  tbody.innerHTML = '<tr><td colspan="5"><div class="empty"><span class="loading"></span>Loading...</div></td></tr>';
  const res = await fetch('/api/watchlist');
  const rows = await res.json();
  if(!rows.length){
    tbody.innerHTML = '<tr><td colspan="5"><div class="empty">No stocks in watchlist. Add stocks to monitor!</div></td></tr>';
    return;
  }
  tbody.innerHTML = rows.map(r => `
    <tr>
      <td><div class="ticker-name">${r.ticker}</div><div class="company-name">${r.display_name||r.name||''}</div></td>
      <td>${currency(r.currency||'INR')}${fmtNum(r.current_price||0)}</td>
      <td class="${(r.day_change||0)>=0?'up':'down'}">${(r.day_change||0)>=0?'+':''}${fmtNum(r.day_change||0)}%</td>
      <td><button class="btn btn-outline btn-sm" onclick="openAnalysis('${r.ticker}','${(r.display_name||r.name||'').replace(/'/g,"\\'")}')">Analyze</button></td>
      <td><button class="btn btn-danger btn-sm" onclick="deleteWatchlist(${r.id})">X</button></td>
    </tr>
  `).join('');
}

async function loadAlerts(){
  const el = document.getElementById('alertsList');
  const res = await fetch('/api/alerts');
  const rows = await res.json();
  if(!rows.length){
    el.innerHTML = '<div class="empty">No alerts yet. Analyze stocks to trigger alerts.</div>';
    return;
  }
  el.innerHTML = rows.map(r => `
    <div class="alert-item">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <span class="alert-ticker">${r.ticker}</span>
        <span class="badge ${r.sentiment==='positive'?'badge-pos':r.sentiment==='negative'?'badge-neg':'badge-neu'}">${r.sentiment}</span>
      </div>
      <div style="font-size:13px;color:#ccc;margin-top:6px;">${r.message}</div>
      <div class="alert-time">${new Date(r.created_at).toLocaleString()}</div>
    </div>
  `).join('');
}

function openAddPortfolio(){ document.getElementById('addPortfolioModal').classList.add('open'); }
function openAddWatchlist(){ document.getElementById('addWatchlistModal').classList.add('open'); }
function openTelegramSetup(){ document.getElementById('telegramModal').classList.add('open'); }
function closeModals(){
  document.querySelectorAll('.modal-bg').forEach(m=>m.classList.remove('open'));
}

async function addPortfolio(){
  const ticker = formatTicker(document.getElementById('pTicker').value, document.getElementById('pExchange').value);
  const buyPrice = document.getElementById('pBuyPrice').value;
  const qty = document.getElementById('pQty').value;
  const buyDate = document.getElementById('pBuyDate').value;
  if(!ticker||!buyPrice||!qty){ alert('Please fill all fields!'); return; }
  await fetch('/api/portfolio',{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({ticker,buy_price:buyPrice,quantity:qty,buy_date:buyDate,exchange:document.getElementById('pExchange').value})});
  closeModals();
  loadPortfolio();
}

async function addWatchlist(){
  const ticker = formatTicker(document.getElementById('wTicker').value, document.getElementById('wExchange').value);
  if(!ticker){ alert('Please enter a ticker!'); return; }
  await fetch('/api/watchlist',{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({ticker,exchange:document.getElementById('wExchange').value})});
  closeModals();
  loadWatchlist();
}

async function deletePortfolio(id){
  if(!confirm('Remove this stock?')) return;
  await fetch('/api/portfolio/'+id,{method:'DELETE'});
  loadPortfolio();
}

async function deleteWatchlist(id){
  if(!confirm('Remove from watchlist?')) return;
  await fetch('/api/watchlist/'+id,{method:'DELETE'});
  loadWatchlist();
}

async function openAnalysis(ticker, name){
  document.getElementById('analysisTitle').textContent = 'Analyzing ' + (name||ticker) + '...';
  document.getElementById('analysisContent').innerHTML = '<div style="text-align:center;padding:24px;color:#666;"><span class="loading"></span> Fetching news and running AI analysis...</div>';
  document.getElementById('analysisModal').classList.add('open');

  const res = await fetch('/api/analyze/'+ticker);
  const data = await res.json();

  const scoreColor = data.score>=60?'#00c853':data.score<=40?'#ff4444':'#ffc107';
  const newsHtml = (data.news||[]).map(n=>`
    <div class="news-item">
      <div class="news-title">${n.title}</div>
      <div class="news-time">${n.pub?new Date(n.pub).toLocaleString():''}</div>
    </div>
  `).join('');

  document.getElementById('analysisTitle').textContent = (name||ticker) + ' — AI Analysis';
  document.getElementById('analysisContent').innerHTML = `
    <div style="display:flex;align-items:center;gap:12px;margin-bottom:16px;">
      <span class="badge ${data.verdict==='Buy'?'badge-buy':data.verdict==='Sell'?'badge-sell':'badge-hold'}" style="font-size:14px;padding:6px 16px;">${data.verdict}</span>
      <span class="badge ${data.sentiment==='positive'?'badge-pos':data.sentiment==='negative'?'badge-neg':'badge-neu'}">${data.sentiment} sentiment</span>
    </div>
    <div style="margin-bottom:14px;">
      <div style="display:flex;justify-content:space-between;font-size:12px;color:#888;margin-bottom:4px;">
        <span>Bearish</span><span style="color:${scoreColor};font-weight:600;">${data.score}/100</span><span>Bullish</span>
      </div>
      <div class="score-bar"><div class="score-fill" style="width:${data.score}%;background:${scoreColor};"></div></div>
    </div>
    <div style="font-size:13px;color:#ccc;line-height:1.6;margin-bottom:12px;">${data.summary}</div>
    ${data.key_factor?`<div style="font-size:12px;background:#1e2337;padding:8px 12px;border-radius:6px;color:#888;margin-bottom:12px;">Key factor: <span style="color:#fff;">${data.key_factor}</span></div>`:''}
    <div style="font-size:12px;color:#888;margin-bottom:8px;font-weight:500;text-transform:uppercase;letter-spacing:0.05em;">Latest News</div>
    <div class="news-panel" style="max-height:200px;overflow-y:auto;">${newsHtml||'<div style="color:#555;font-size:13px;">No recent news found.</div>'}</div>
  `;
}

async function saveTelegram(){
  const token = document.getElementById('tToken').value.trim();
  const chatId = document.getElementById('tChatId').value.trim();
  if(!token||!chatId){ alert('Please fill both fields!'); return; }
  const res = await fetch('/api/setup_telegram',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token,chat_id:chatId})});
  const data = await res.json();
  if(data.ok){ alert('Connected! Check your Telegram for a test message.'); closeModals(); }
  else { alert('Failed to connect. Please check your token and chat ID.'); }
}

loadPortfolio();
</script>
</body>
</html>
