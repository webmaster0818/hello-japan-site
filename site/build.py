# HELLO JAPAN 集客サイト（第1弾）の静的ページ生成
# 使い方: python3 build.py [--public]   （--public を付けない間は noindex・robots 全拒否のプレビュー）
# 本文の事実は 入管庁「１号特定技能外国人支援に関する運用要領 -１号特定技能外国人支援計画の基準について-」（令和7年4月1日一部改正）による
import json, os, shutil, sys, html

PUBLIC = '--public' in sys.argv
BASE = os.environ.get('HJ_BASE', 'https://hello-japan-preview.webmaster-a3a.workers.dev')  # ドメイン決定後に差し替え
DEMO = 'https://tokutei-orientation-demo.pages.dev/'
CHECKED = '2026年12月16日'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')

SRC_YORYO = ('出入国在留管理庁「１号特定技能外国人支援に関する運用要領（運用要領別冊）」令和7年4月1日一部改正',
             'https://www.moj.go.jp/isa/content/930004553.pdf')
SRC_SHIEN = ('出入国在留管理庁「１号特定技能外国人支援・登録支援機関について」',
             'https://www.moj.go.jp/isa/policies/ssw/supportssw.html')
SRC_PORTAL = ('出入国在留管理庁「外国人生活支援ポータルサイト」', 'https://www.moj.go.jp/isa/support/portal/index.html')
SRC_VIDEO = ('出入国在留管理庁「生活オリエンテーション動画」', 'https://www.moj.go.jp/isa/support/coexistence/04_00078.html')

NAV = [('/features/', '機能'), ('/orientation/', '生活オリエンテーションとは'), ('/pricing/', '料金'),
       ('/download/', '資料'), ('/faq/', 'よくある質問')]

CSS = """
:root{--blue:#1f7ae0;--navy:#14213d;--yellow:#ffd84d;--cream:#fffbe6;--orange:#ff8a3d;--line:#dbe4f0;--bg:#f5f8fc;--red:#ff5a4e}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;overflow-wrap:anywhere;font-family:"Noto Sans JP","Noto Sans",sans-serif;color:var(--navy);line-height:1.85;background:#fff;font-size:16px}
a{color:var(--blue)}img{max-width:100%}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}.narrow{max-width:780px}
header.site{position:sticky;top:0;z-index:10;background:#fff;border-bottom:1px solid var(--line)}
header.site .wrap{display:flex;align-items:center;gap:20px;height:64px}
.logo{display:flex;align-items:center;gap:2px;font-weight:900;font-size:22px;letter-spacing:.02em;text-decoration:none;color:var(--navy)}
.logo .o{display:inline-block;width:.78em;height:.78em;border:.15em solid var(--navy);border-radius:50%;position:relative;margin:0 .02em;vertical-align:-.04em}
.logo .o:after{content:"";position:absolute;inset:.13em;background:var(--red);border-radius:50%}
.logo span.j{color:var(--blue);margin-left:.3em}
nav.g{display:flex;gap:18px;margin-left:auto;font-size:14px;font-weight:500}nav.g a{color:var(--navy);text-decoration:none}nav.g a:hover{color:var(--blue)}
.btn{display:inline-block;background:var(--orange);color:#fff;font-weight:700;text-decoration:none;padding:12px 22px;border-radius:999px;box-shadow:0 4px 0 #d96a22}
.btn.sub{background:#fff;color:var(--blue);border:2px solid var(--blue);box-shadow:none}
header .btn{padding:8px 16px;font-size:14px}
@media(max-width:860px){nav.g{display:none}header .btn{margin-left:auto}}
.hero{background:linear-gradient(180deg,#e6f0fc 0%,#fff 100%);padding:56px 0 48px}
.hero .wrap{display:grid;grid-template-columns:1.2fr .8fr;gap:32px;align-items:center}
.hero h1{font-size:clamp(28px,4.4vw,46px);line-height:1.35;margin:.2em 0 .5em;font-weight:900}
.hero h1 em{font-style:normal;background:linear-gradient(transparent 62%,var(--yellow) 62%)}
.hero p.lead{font-size:17px;max-width:34em}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}.chips span{background:#fff;border:1px solid var(--line);border-radius:999px;padding:3px 12px;font-size:13px}
.phone{background:var(--navy);border-radius:32px;padding:12px;max-width:280px;margin:0 auto;box-shadow:0 20px 40px rgba(20,33,61,.18)}
.phone .scr{background:#fff;border-radius:22px;padding:18px 16px;font-size:13px}
.phone .bar{height:8px;background:#e6eef8;border-radius:8px;margin:8px 0 14px}.phone .bar i{display:block;height:100%;width:38%;background:var(--blue);border-radius:8px}
.phone li{list-style:none;border-bottom:1px solid #eef1f6;padding:7px 0}.phone ul{padding:0;margin:0}
.phone li b{color:var(--blue);margin-right:6px}
@media(max-width:860px){.hero .wrap{grid-template-columns:1fr}}
section.band{padding:56px 0}section.band.alt{background:var(--bg)}section.band.cream{background:var(--cream)}
h2.sec{font-size:clamp(22px,3vw,30px);margin:0 0 20px;font-weight:900}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(230px,100%),1fr));gap:16px}
.card{background:#fff;border:1px solid var(--line);border-radius:16px;padding:20px}
.card h3{margin:0 0 6px;font-size:18px}.card p{margin:0;font-size:15px}
.card .n{display:inline-block;background:var(--yellow);border-radius:8px;font-weight:900;padding:0 8px;margin-bottom:8px;font-size:13px}
a.card{text-decoration:none;color:inherit;display:block}a.card:hover{border-color:var(--blue)}
.crumb{font-size:13px;color:#5b6b85;padding:14px 0}.crumb a{color:#5b6b85}
article h1{font-size:clamp(26px,3.6vw,36px);line-height:1.4;margin:.2em 0 .6em;font-weight:900}
article h2{font-size:22px;margin:2.2em 0 .6em;padding-left:12px;border-left:6px solid var(--blue)}
article h3{font-size:18px;margin:1.6em 0 .4em}
.answer{background:var(--cream);border:1px solid #f1df8a;border-radius:14px;padding:16px 20px;margin:0 0 24px}
.answer b{display:block;font-size:13px;color:#6a5200}
table{border-collapse:collapse;width:100%;margin:12px 0;font-size:15px}th,td{border:1px solid var(--line);padding:10px;text-align:left;vertical-align:top}th{background:#eef4fc;width:30%}
.src{font-size:13px;color:#5b6b85;border-top:1px dashed var(--line);margin-top:28px;padding-top:12px}
.note{font-size:14px;background:var(--bg);border-radius:10px;padding:12px 16px}
.cta-box{background:var(--blue);color:#fff;border-radius:20px;padding:32px;margin:48px 0;text-align:center}
.cta-box h2{border:0;padding:0;margin:0 0 10px;color:#fff}.cta-box p{margin:0 0 18px}
.cta-box .btn.sub{background:transparent;color:#fff;border-color:#fff;margin-left:8px}
.related{margin:32px 0}.related ul{padding-left:1.2em}
footer.site{background:var(--navy);color:#cfd8e8;padding:36px 0;font-size:14px;margin-top:40px}footer.site a{color:#fff}
footer.site .cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(180px,100%),1fr));gap:16px}
footer.site ul{list-style:none;padding:0;margin:0}footer.site li{margin:4px 0}
.fhero{background:linear-gradient(180deg,#e9f4ff,#fff);padding:28px 0 36px}.fhero h1{font-size:clamp(28px,4vw,42px);font-weight:900;margin:.1em 0 .3em}.fhero .lead{font-size:17px;max-width:40em}.kicker{color:var(--blue);font-weight:800;letter-spacing:.12em;font-size:13px;margin:0}
.roles{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.role{display:block;background:#fff;border:2px solid var(--line);border-radius:20px;padding:18px;text-decoration:none;color:inherit}.role:hover{border-color:var(--blue)}.role h3{margin:.3em 0}.role p{margin:0;font-size:14px}.role .n{display:inline-block;background:var(--yellow);border-radius:8px;font-weight:900;padding:0 8px;font-size:12px;margin-top:12px}
.role-img{height:230px;overflow:hidden;border-radius:14px;background:#eef4fc;display:flex;justify-content:center;align-items:flex-start;padding-top:12px}.role-img .phone-shot{width:150px}.role-img .browser{width:100%;margin:0 8px}
.phone-shot{border:10px solid var(--navy);border-radius:34px;overflow:hidden;background:#fff;box-shadow:0 18px 36px rgba(20,33,61,.18);max-width:260px;margin:0 auto}.phone-shot img{display:block;width:100%;height:auto}
.browser{border-radius:12px;overflow:hidden;box-shadow:0 18px 36px rgba(20,33,61,.15);border:1px solid var(--line);background:#fff}.browser .bar{height:26px;background:#eef1f6;display:flex;gap:6px;align-items:center;padding-left:12px}.browser .bar i{width:10px;height:10px;border-radius:50%;background:#cfd8e8}.browser img{display:block;width:100%;height:auto}
.doc-shot{max-width:440px;margin:0 auto;box-shadow:0 18px 36px rgba(20,33,61,.15);border-radius:6px;overflow:hidden;border:1px solid var(--line)}.doc-shot img{display:block;width:100%;height:auto}
.flow{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(6,1fr);gap:14px;counter-reset:f}.flow li{background:#fff;border:2px solid var(--line);border-radius:18px;padding:16px 14px;position:relative;text-align:center}.flow li:not(:last-child):after{content:"→";position:absolute;right:-14px;top:40%;color:var(--blue);font-weight:900}.flow .ic{display:grid;place-items:center;width:52px;height:52px;margin:0 auto 8px;border-radius:16px;background:var(--cream);font-size:26px}.flow b{display:block;font-size:15px}.flow small{display:block;font-size:12.5px;color:#5b6b85;line-height:1.6;margin-top:4px}
.zig{display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center;margin:56px 0}.zig.rev .zig-img{order:2}.zig-txt h2{font-size:24px;font-weight:900;margin:0 0 12px;border:0;padding:0}
.checks{list-style:none;padding:0}.checks li{padding-left:30px;position:relative;margin:10px 0}.checks li:before{content:"✓";position:absolute;left:0;top:0;width:22px;height:22px;border-radius:50%;background:var(--blue);color:#fff;font-size:13px;display:grid;place-items:center;font-weight:900}
.shots4{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin:8px 0 24px}.fig{margin:0}.fig figcaption{text-align:center;font-size:13px;font-weight:700;margin-top:10px}
.kpis{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin:20px 0}.kpis div{background:#fff;border:2px solid var(--line);border-radius:16px;padding:14px}.kpis b{display:block;font-size:16px}.kpis small{color:#5b6b85;font-size:12.5px}
@media(max-width:860px){.roles,.zig{grid-template-columns:1fr}.zig.rev .zig-img{order:0}.flow{grid-template-columns:1fr 1fr}.flow li:after{display:none}.shots4{grid-template-columns:1fr 1fr}.kpis{grid-template-columns:1fr 1fr}}
.preview{background:#fff4c2;text-align:center;font-size:13px;padding:6px}
"""

def esc(s): return html.escape(s, quote=True)

def logo():
    return '<a class="logo" href="/">'+LOGO_SVG+'</a>'

LOGO_SVG = '<svg class="logo-svg" role="img" aria-label="HELLO JAPAN" width="143" height="34" viewBox="0 0 270 64"><text x="0" y="46" font-family="Noto Sans, sans-serif" font-weight="900" font-size="38" fill="#14284b">HELL</text><circle cx="111" cy="33" r="14" fill="none" stroke="#14284b" stroke-width="7"></circle><circle cx="111" cy="33" r="6" fill="#ff5a4e"></circle><text x="134" y="46" font-family="Noto Sans, sans-serif" font-weight="900" font-size="38" fill="#1f7ae0">JAPAN</text><path d="M134 57h126" stroke="#ffd84d" stroke-width="6" stroke-linecap="round"></path></svg>'

def srcblock(srcs):
    if not srcs: return ''
    items = '／'.join(f'<a href="{u}" rel="nofollow noopener" target="_blank">{esc(t)}</a>' for t, u in srcs)
    return f'<p class="src">出典：{items}（{CHECKED}確認）</p>'

def cta():
    return (f'<div class="cta-box"><h2>生活オリエンテーションを、母国語のスマホ学習に</h2>'
            f'<p>教材・理解度テスト・電子署名・確認書まで、ひとつで完結します。</p>'
            f'<a class="btn" href="{DEMO}">無料でデモを触る</a><a class="btn sub" href="/download/">資料を見る</a></div>')

def page(path, title, desc, body, crumbs=None, jsonld=None, header=None, extra_css=''):
    url = BASE + path
    robots = '' if PUBLIC else '<meta name="robots" content="noindex, nofollow">'
    ld = []
    if crumbs:
        items = [{'@type': 'ListItem', 'position': 1, 'name': 'トップ', 'item': BASE + '/'}]
        for i, (p, n) in enumerate(crumbs, 2):
            items.append({'@type': 'ListItem', 'position': i, 'name': n, 'item': BASE + p})
        ld.append({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': items})
    if jsonld: ld.append(jsonld)
    ldtag = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    crumbhtml = ''
    if crumbs:
        parts = ['<a href="/">トップ</a>'] + [f'<a href="{p}">{esc(n)}</a>' if i < len(crumbs) - 1 else esc(n) for i, (p, n) in enumerate(crumbs)]
        crumbhtml = f'<nav class="crumb wrap" aria-label="パンくず">{" ＞ ".join(parts)}</nav>'
    nav = ''.join(f'<a href="{p}">{n}</a>' for p, n in NAV)
    prev = '' if PUBLIC else '<div class="preview">プレビュー版です（検索エンジンには表示されません）</div>'
    doc = f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">{robots}
<link rel="canonical" href="{url}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:site_name" content="HELLO JAPAN">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><meta name="theme-color" content="#1f7ae0">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Sans:wght@400;500;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">{extra_css}{ldtag}</head><body>{prev}
{header or f'<header class="site"><div class="wrap">{logo()}<nav class="g">{nav}</nav><a class="btn" href="{DEMO}">デモを触る</a></div></header>'}
{crumbhtml}<main>{body}</main>
<footer class="site"><div class="wrap cols">
<div><a class="logo" href="/" style="background:#fff;border-radius:10px;padding:6px 10px;display:inline-block">{LOGO_SVG}</a><p>特定技能外国人の生活オリエンテーションを、母国語のスマホ学習で。</p></div>
<ul><li><a href="/features/">機能</a></li><li><a href="/pricing/">料金</a></li><li><a href="/download/">資料</a></li><li><a href="/faq/">よくある質問</a></li></ul>
<ul><li><a href="/orientation/">生活オリエンテーションとは</a></li>{''.join(f'<li><a href="/orientation/{s}/">{esc(t)}</a></li>' for s, t, *_ in TOPICS)}</ul>
<ul><li><a href="/company/">運営者</a></li><li><a href="/privacy/">プライバシーポリシー</a></li><li><a href="/contact/">お問い合わせ</a></li></ul>
</div></footer></body></html>'''
    d = os.path.join(OUT, path.strip('/'))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(doc)
    PAGES.append(path)

def article(path, crumbs, h1, title, desc, answer, sections, srcs, related=None, jsonld=None):
    rel = ''
    if related:
        rel = '<div class="related"><h2>あわせて読む</h2><ul>' + ''.join(f'<li><a href="{p}">{esc(n)}</a></li>' for p, n in related) + '</ul></div>'
    ans = f'<div class="answer"><b>この記事の答え</b>{answer}</div>' if answer else ''
    body = f'<article class="wrap narrow"><h1>{esc(h1)}</h1>{ans}{sections}{srcblock(srcs)}{rel}{cta()}</article>'
    page(path, title, desc, body, crumbs, jsonld)

PAGES = []

# ---------------- 生活オリエンテーションの区分（運用要領別冊の「情報提供しなければならない事項」） ----------------
TOPICS = [
 ('life-rules', '生活ルール・マナーと違法になる行為', '生活オリエンテーションで伝える生活ルール｜ごみ・騒音・喫煙・買い物・違法になる行為',
  '特定技能の生活オリエンテーションで伝える「生活ルール・マナー」「生活必需品の買い方」「日本で違法になる行為の例」「出産・子育ての制度」を、入管庁の運用要領の項目どおりに整理しました。',
  '入管庁の運用要領は、ごみの分別・出し方・収集日・粗大ごみの捨て方、近所迷惑になる騒音を控えること、喫煙の制限、スーパー・コンビニ・ドラッグストア等の場所、日本で違法になる行為の例（在留カードの不携帯、口座や携帯電話の譲渡など）、出産・子育ての制度を、伝えなければならない事項に挙げています。',
  '''<h2>生活ルール・マナー</h2><p>運用要領は、就労・生活する地域について次のことを伝えるよう定めています。</p>
<ul><li>ごみの廃棄方法（分別・出し方、収集日、粗大ごみの捨て方など）</li><li>夜中に大声で騒いだり騒音を出したりするなど、近隣住民の迷惑になる行為は控えること</li><li>空き地や畑に無断で入らないこと</li><li>喫煙には一定の制限があること（喫煙・禁煙場所など）</li></ul>
<p>ごみの収集日や分け方は市区町村ごとに違います。HELLO JAPAN では、受入れ先ごとに「ごみの日」などの地域情報を入力し、受講者の教材の中に表示できます。</p>
<h2>生活必需品の買い方</h2><p>就労・生活する地域のスーパーマーケット、コンビニエンスストア、ドラッグストア、家電量販店などの所在地を伝えます。</p>
<h2>日本で違法になる行為の例</h2><p>運用要領が例として挙げているのは次のとおりです。</p>
<ul><li>原則として、銃砲刀剣類の所持が禁止されていること</li><li>大麻、覚醒剤などの違法薬物の所持などは犯罪であること</li><li>在留カードの不携帯は犯罪であること</li><li>在留カード、健康保険証などの貸し借りは禁止されていること</li><li>自分名義の銀行口座・預貯金通帳・キャッシュカード・携帯電話を他人に譲り渡すことは犯罪であること</li><li>ATMで他人名義の口座から無断で現金を引き出すことは犯罪であること</li><li>他人になりすまして配達伝票に署名したり、他人の宅配便を受け取ったりすることは犯罪であること</li><li>放置されている他人の自転車などを使うことは犯罪であること</li></ul>
<h2>出産・子育てに関する制度</h2><p>母子健康手帳の交付、産前産後休業、育児休業などを伝えます。</p>''',
  [SRC_YORYO]),
 ('bank', 'お金と銀行の使い方', '生活オリエンテーションで伝える銀行の使い方｜入出金・振込・ATM・帰国時の口座',
  '特定技能の生活オリエンテーションで伝える「金融機関の利用方法」を、入管庁の運用要領の項目どおりに整理しました。口座開設の支援との関係もまとめています。',
  '金融機関での入出金・振込の方法、利用できる時間、ATMの使い方、手数料を伝えます。出国などで口座が不要になるときは閉鎖の手続をすること、将来また入国するために口座を残したい場合は出国前に銀行に相談することも、伝えなければならない事項です。',
  '''<h2>伝えなければならないこと</h2><ul><li>金融機関での入出金・振込などの方法、利用可能な時間、ATMの使い方、手数料など</li><li>出国する場合など、自分名義の銀行口座が不要になるときは、口座を閉鎖する手続を行うこと</li><li>将来再び入国するときのために口座を使い続けたい場合は、出国前に銀行に相談すること</li></ul>
<h2>口座開設そのものは別の支援</h2><p>銀行口座の開設は、義務的支援10項目のうち「3. 住居確保・生活に必要な契約支援」で、案内や手続の補助を行う項目です。生活オリエンテーションでは、開設した口座の使い方を伝えます。</p>
<h2>あわせて伝えたい「違法になる行為」</h2><p>運用要領は、自分名義の口座・通帳・キャッシュカードを他人に譲り渡すことや、ATMで他人名義の口座から無断で現金を引き出すことが犯罪であることも、伝えるべき事項に挙げています（<a href="/orientation/life-rules/">生活ルールと違法になる行為</a>）。</p>''',
  [SRC_YORYO, SRC_SHIEN]),
 ('transport', '交通ルールと電車・バスの使い方', '生活オリエンテーションで伝える交通ルール｜自転車・運転免許・通勤経路・ICカード',
  '特定技能の生活オリエンテーションで伝える「交通ルール」「交通機関の利用方法」を、入管庁の運用要領の項目どおりに整理しました。',
  '歩行者は右側通行・車両は左側通行で歩行者優先であること、自転車に乗るなら自転車損害賠償責任保険への加入、車やバイクの運転には運転免許が必要なことを伝えます。あわせて、通勤に使う公共交通機関と勤務先までの経路・所要時間、定期や切符、ICカードの買い方・使い方を伝えます。',
  '''<h2>交通ルール</h2><ul><li>歩行者は右側通行、車両は左側通行・歩行者優先であること</li><li>自転車を運転する場合は、自転車損害賠償責任保険への加入など</li><li>自動車、バイクなどを運転する場合は運転免許が必要であること（必要に応じて、運転免許の取り方・任意の自動車保険への加入など）</li></ul>
<h2>交通機関の利用方法</h2><ul><li>就労・生活する地域の公共交通機関（通勤に最適な交通機関）と、その利用方法</li><li>勤務先までの経路と所要時間</li><li>通勤定期または切符の買い方・使い方</li><li>ICカードの買い方・使い方</li></ul>
<p>通勤経路は受入れ先ごとに違うため、HELLO JAPAN では担当者が地域情報として入力し、受講者の教材に表示します。</p>
<h2>自転車の防犯登録</h2><p>自転車の防犯登録の方法（店頭やインターネットで買った場合、人から譲り受けた場合の登録方法、盗まれたり撤去されたりした場合の対応）は、行政手続の事項として伝えます（<a href="/orientation/procedures/">届出・税・社会保障の手続</a>）。</p>''',
  [SRC_YORYO]),
 ('procedures', '役所の届出・税・社会保障の手続', '生活オリエンテーションで伝える届出と手続｜住居地の届出・健康保険・年金・住民税・マイナンバー',
  '特定技能の生活オリエンテーションで伝える「国や自治体への届出・手続」を、入管庁の運用要領の項目どおりに整理しました。所属機関・住居地の届出、社会保障と税、マイナンバーなど。',
  '所属機関に関する届出、住居地の届出、健康保険・厚生年金（または国民健康保険・国民年金）、所得税・住民税の天引きと住民税の仕組み、マイナンバー制度、自転車の防犯登録、母子健康手帳の交付手続を伝えます。保険料や税の未納があると在留の申請が不許可になる場合があることも伝える事項です。',
  '''<h2>所属機関・住居地の届出</h2><ul><li>所属機関に関する届出（入管法第19条の16）：特定技能所属機関の名称・所在地の変更、消滅、契約の終了や新たな契約の締結</li><li>住居地に関する届出（入管法第19条の7〜第19条の9）：新規上陸後の住居地の届出、在留資格の変更などに伴う届出、住居地の変更の届出</li></ul>
<h2>社会保障の手続</h2><p>未納があると、在留期間更新や在留資格変更の申請が不許可になる場合があること（申請時に保険料の納付状況が確認されること）を伝えます。</p>
<ul><li>健康保険・厚生年金保険の手続と制度（保険料は給与から天引きされること）※所属機関が適用事業所の場合</li><li>国民健康保険・国民年金の手続（外国人本人が手続をする必要があること）※所属機関が適用事業所以外の場合、または適用事業所を離職する場合</li></ul>
<h2>税の手続</h2><p>税の未納も、在留の申請が不許可になる場合があることを伝えます。</p>
<ul><li>源泉徴収・特別徴収（所得税・住民税は、原則として給与から天引きされること）</li><li>住民税の仕組み：前年の給与所得がない場合は入社2年目の年から納税が始まること、原則として離職後の翌年まで納税義務があること、離職後は一括納税や納税管理人制度も使えること、転職先で引き続き給与から天引きすることもできること</li></ul>
<h2>マイナンバー</h2><p>マイナンバーは日本国内の社会保障・税・災害対策の分野で使われること、住民票が作成された後に通知カードが自宅に郵送されること、申請すれば写真付きのマイナンバーカードを取得できること、市町村によってはコンビニで住民票の写しなどを取得できることを伝えます。</p>
<h2>その他の行政手続</h2><ul><li>自転車の防犯登録の方法など</li><li>妊娠が分かった場合の母子健康手帳の交付手続など</li></ul>
<h2>窓口への同行</h2><p>これらの届出・手続では、必要に応じて窓口へ同行し、書類作成を補助しなければなりません。国民健康保険・国民年金は本人が手続をする必要があるため、同行することが望ましいとされています。</p>''',
  [SRC_YORYO]),
 ('consultation', '困ったときの相談先', '生活オリエンテーションで伝える相談先｜支援担当者と入管・労基署・ハローワーク・法テラスなど',
  '特定技能の生活オリエンテーションで伝える「相談・苦情の連絡先」を、入管庁の運用要領の項目どおりに一覧にしました。',
  '支援担当者の氏名と電話番号・メールアドレスなどに加え、地方出入国在留管理局、労働基準監督署、ハローワーク、法務局、警察署、市区町村、弁護士会・法テラス、大使館・領事館などの公的な相談先を、何を相談する所かとあわせて伝えます。',
  '''<h2>受入れ側の相談窓口</h2><ul><li>支援担当者の氏名</li><li>支援担当者の電話番号、メールアドレスなど</li></ul>
<h2>公的な相談先と、相談できること</h2><table><tr><th>相談先</th><td>相談できること（運用要領の記載）</td></tr>
<tr><th>地方出入国在留管理局</th><td>入国・在留に関する相談</td></tr>
<tr><th>労働基準監督署</th><td>残業代を含む賃金の未払い、労働時間・休暇などの労働条件、仕事中のけがなど労働に関する相談</td></tr>
<tr><th>ハローワーク</th><td>失業等給付の受給手続、職業相談</td></tr>
<tr><th>法務局・地方法務局</th><td>差別、いじめなど人権に関する相談</td></tr>
<tr><th>警察署</th><td>犯罪被害の相談、交通事故の相談など</td></tr>
<tr><th>最寄りの市区町村</th><td>住民税、国民健康保険、国民年金、行政サービスに関する相談</td></tr>
<tr><th>弁護士会、日本司法支援センター（法テラス）</th><td>民事・刑事などの法的なトラブルの相談</td></tr>
<tr><th>大使館・領事館</th><td>パスポートの損傷・紛失など</td></tr></table>
<p>相談は、外国人が十分に理解できる言語で受けることが求められています（義務的支援「7. 相談・苦情への対応」）。HELLO JAPAN の受講者画面では、受講が終わった後もこの相談先の一覧をいつでも開けるようにしています。</p>''',
  [SRC_YORYO, SRC_SHIEN]),
 ('medical', '病院のかかり方', '生活オリエンテーションで伝える医療の情報｜受診方法・外国語で受診できる病院・医療保険',
  '特定技能の生活オリエンテーションで伝える「医療機関の利用方法」「十分に理解できる言語で受診できる医療機関」を、入管庁の運用要領の項目どおりに整理しました。',
  '症状別に使える医療機関、受診の方法、保険証を持っていくこと、アレルギーや宗教上の理由で治療に制限がある場合は医療機関に伝えることを説明します。さらに、通訳がいる・通訳サービスを導入しているなど外国人患者を受け入れる体制のある病院の名称・所在地・連絡先と、医療通訳の費用などをカバーする民間医療保険への加入案内が必要です。',
  '''<h2>医療機関の利用方法</h2><ul><li>利用可能な医療機関（症状別）、医療機関での受診方法、保険証を持参すること など</li><li>アレルギー・宗教上の理由で治療に制限がある場合は、医療機関にそのことを説明すること</li></ul>
<h2>十分に理解できる言語で受診できる医療機関</h2><ul><li>通訳人が配置されている、またはインターネットや電話による医療通訳サービスを導入しているなど、外国人患者の受入れ体制が整った病院の名称、所在地、連絡先</li><li>予期せぬ病気やけがで高額な医療費に不安を感じずに受診できるよう、医療通訳の雇入れ費用などをカバーする民間医療保険への加入の案内</li></ul>
<p>近くの病院は受入れ先によって違います。HELLO JAPAN では「最寄りの病院」を受入れ先ごとに入力し、教材の中に表示します。</p>
<h2>救急のとき</h2><p>119番への連絡方法や救急医療機関への連絡方法は、防災・緊急時の事項として伝えます（<a href="/orientation/disaster/">防災・防犯と緊急時の対応</a>）。</p>''',
  [SRC_YORYO]),
 ('disaster', '防災・防犯と緊急時の対応', '生活オリエンテーションで伝える防災・防犯｜地震・火災・110番119番118番・緊急速報メール',
  '特定技能の生活オリエンテーションで伝える「防災・防犯」「急病などの緊急時の対応」「気象・災害情報の入手方法」を、入管庁の運用要領の項目どおりに整理しました。',
  '地震・津波・台風などの自然災害や事件・事故への備え、火災の予防（たばこの不始末、コンロ・ストーブ、消火器の使い方）、110番・119番・118番や大使館・交番・救急医療機関への連絡方法、気象情報・避難情報の入手方法と避難場所を伝えます。携帯電話の緊急速報メールの使い方・受信設定の案内も求められています。',
  '''<h2>トラブルへの備えと身を守る方法</h2><ul><li>地震・津波・台風などの自然災害、事件・事故などへの備え</li><li>火災の予防（たばこの不始末、コンロ・ストーブの取扱い、消火器の使い方）</li></ul>
<h2>緊急時の連絡先と連絡方法</h2><table><tr><th>110番</th><td>警察</td></tr><tr><th>119番</th><td>消防・救急</td></tr><tr><th>118番</th><td>海上保安庁</td></tr></table>
<p>このほか、大使館・領事館、最寄りの警察署・交番、救急医療機関への連絡方法を伝えます。</p>
<h2>気象・災害情報の入手と避難</h2><ul><li>気象情報・避難指示などの把握方法、災害時の避難場所</li><li>気象情報・災害情報のホームページ、アプリ、出身国別の外国人向けコミュニティサイトなど</li></ul>
<p>運用要領は、携帯電話会社が無料で提供する緊急速報メールを使うよう案内し、対応機種や受信の設定方法も伝えるよう求めています。</p>
<p>避難場所は地域ごとに違うため、HELLO JAPAN では受入れ先ごとの地域情報として教材に表示できるようにしています。</p>''',
  [SRC_YORYO, SRC_PORTAL]),
 ('legal-protection', '法律で守られること', '生活オリエンテーションで伝える法的保護｜入管法・労働法の知識と違反を知ったときの相談先・年金',
  '特定技能の生活オリエンテーションで伝える「出入国・労働に関する法令に違反していると知ったときの対応方法」「法的保護に必要な事項」を、入管庁の運用要領の項目どおりに整理しました。',
  '在留手続・みなし再入国・在留資格の取消し・在留カードなどの入管法令の知識と、労働契約・労働保険・休業補償・労働安全衛生・未払賃金の立替払制度などの労働関係法令の知識を伝えます。違反や人権侵害があったときの相談先と連絡方法、年金の受給権と脱退一時金の知識も伝える事項です。',
  '''<h2>知っておくべき法令の知識</h2><ul><li>入管法令：在留手続、みなし再入国制度、在留資格の取消し、在留カードに関する手続など</li><li>労働関係法令：労働契約、労働保険制度、休業補償制度、労働安全衛生（必要な安全衛生教育の実施を含む）、未払賃金の立替払制度</li></ul>
<h2>違反を知ったときの相談先</h2><table><tr><th>入管法令の違反（資格外活動違反、不法就労者雇用など）</th><td>地方出入国在留管理局</td></tr>
<tr><th>労働に関する法令の違反（残業代を含む賃金の不払い、36協定を超えた時間外・休日労働など）</th><td>労働基準監督署または地方出入国在留管理局</td></tr>
<tr><th>特定技能雇用契約に反することがあった場合</th><td>地方出入国在留管理局または労働基準監督署</td></tr>
<tr><th>人権侵害があった場合</th><td>法務局・地方法務局または地方出入国在留管理局</td></tr></table>
<p>それぞれの連絡方法もあわせて伝えます。</p>
<h2>年金の受給権と脱退一時金</h2><ul><li>老齢年金の受給資格期間は10年であること、一定の要件を満たすと障害年金や遺族年金などの受給権が得られること</li><li>脱退一時金を受け取った場合、その計算の基礎になった被保険者期間は、被保険者でなかったものとみなされること</li><li>相談先は日本年金機構</li></ul>''',
  [SRC_YORYO]),
]

# ---------------- ページ ----------------
def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    open(os.path.join(OUT, 'style.css'), 'w').write(CSS)
    shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'top.css'), os.path.join(OUT, 'top.css'))
    shutil.copytree(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'img'), os.path.join(OUT, 'img'))
    open(os.path.join(OUT, 'favicon.svg'), 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#1f7ae0"/><circle cx="32" cy="32" r="17" fill="none" stroke="#fff" stroke-width="8"/><circle cx="32" cy="32" r="8" fill="#ff5a4e"/></svg>')

    # TOP
    # TOP（okina 12/16：元のデモのトップをそのまま採用。下に解説ページへの入口を足す）
    top = f'''<div class="top">
<section class="top-hero"><div>
<span class="top-badge">⭐ 特定技能の生活オリエンテーション</span>
<h1>8時間の説明を、<br><em>母国語のスマホ学習</em>に。</h1>
<p class="lead">教材・理解度テスト・電子署名・確認書まで、ひとつで完結。<br>担当者は「止まっている人」だけを見れば大丈夫です。</p>
<div class="top-cta"><a class="btn cta" href="{DEMO}#/admin">無料でデモを触る →</a><a class="btn" href="{DEMO}#/l/3w2m4p5s364a3q">受講者画面を見る</a></div>
<div class="top-langs" aria-label="対応言語"><span>日本語</span><span>Tiếng Việt</span><span>English</span><span>ほか順次</span></div></div>
<div class="top-vis" aria-hidden="true"><div class="top-sun"></div><div class="top-phone">
<div class="ph-h">Trang của tôi</div><div style="padding:0 14px"><div class="ph-bar"><b></b></div><small style="color:#5d6f8c">3/8 chương</small></div>
<div class="ph-go">Học tiếp ▶</div><div class="ph-ch"><i class="d">✓</i>Giới thiệu</div><div class="ph-ch"><i class="d">✓</i>Cuộc sống ở Nhật</div><div class="ph-ch"><i class="d">✓</i>Tiền và ngân hàng</div><div class="ph-ch"><i class="c">4</i>Thủ tục hành chính</div><div class="ph-ch"><i>5</i>Bệnh viện</div><div class="ph-ch"><i>6</i>Phòng chống thiên tai</div></div>
<div class="top-float" style="left:0;top:120px">進み具合を自動記録<b>3/8章 ✓</b></div><div class="top-float" style="right:0;bottom:70px">確認書を自動作成<b>PDF ✓</b></div></div></section>
<section class="top-feats" id="feats">
<a class="top-feat" href="/features/learning/"><i>📱</i><b>母国語のスマホ教材</b><small>日本語・ベトナム語・英語。受講者は自分のスマホで進めます。</small></a>
<a class="top-feat" href="/features/learning/"><i>✅</i><b>理解度テスト</b><small>章ごとに確認。間違えた問題はもう一度出ます。</small></a>
<a class="top-feat" href="/features/records/"><i>✍️</i><b>電子署名</b><small>受講の最後に、画面上で署名します。</small></a>
<a class="top-feat" href="/features/records/"><i>📄</i><b>確認書・記録</b><small>受講時間と署名から確認書を作成し、PDFで保存できます。</small></a></section>
</div>
<section class="band"><div class="wrap"><h2 class="sec">生活オリエンテーションで伝えること</h2><p>入管庁の運用要領が「情報提供しなければならない」と定める事項を、8つに分けて解説しています。</p><div class="cards">{''.join(f'<a class="card" href="/orientation/{s}/"><span class="n">{i}</span><h3>{esc(t)}</h3></a>' for i, (s, t, *_) in enumerate(TOPICS, 1))}</div>
<p style="margin-top:20px"><a href="/orientation/">生活オリエンテーションとは（全体のまとめ）</a>／<a href="/pricing/">料金</a>／<a href="/faq/">よくある質問</a></p></div></section>'''
    topnav = f'''<header class="top-nav"><a class="top-logo wordmark" href="/">{LOGO_SVG}</a><a class="lk" href="/features/">機能</a><a class="lk" href="/orientation/">生活オリエンテーションとは</a><a class="lk" href="/pricing/">料金</a><a class="lk" href="{DEMO}#/admin">デモ画面</a><span class="sp"></span><span class="pill-demo">デモ環境</span><a class="btn primary sm" href="{DEMO}#/admin">無料でデモを触る</a></header>'''
    page('/', 'HELLO JAPAN｜特定技能の生活オリエンテーションを母国語のスマホ学習に',
         '特定技能外国人の生活オリエンテーションを、母国語のスマホ教材・理解度テスト・電子署名・確認書までひとつで。登録支援機関・受入れ企業向けのサービスです。', top,
         jsonld={'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'HELLO JAPAN', 'url': BASE + '/'},
         header=topnav, extra_css='<link rel="stylesheet" href="/top.css"><style>a.top-feat{text-decoration:none;color:inherit}.top{min-height:0}.top .btn,.top-nav .btn{line-height:1;box-shadow:none}.top .btn.cta{box-shadow:0 5px 0 var(--orange-d)}.top-nav .btn.primary{box-shadow:0 4px 0 var(--blue-d)}</style>')

    # 生活オリエンテーションとは（ピラー）
    tl = ''.join(f'<li><a href="/orientation/{s}/">{esc(t)}</a></li>' for s, t, *_ in TOPICS)
    sec = f'''<h2>生活オリエンテーションとは</h2><p>特定技能1号の外国人を受け入れる機関（または支援を委託された登録支援機関）が行う「義務的支援10項目」のひとつです。入管庁は「円滑に社会生活を営めるよう日本のルールやマナー、公共機関の利用方法や連絡先、災害時の対応等の説明」と説明しています。</p>
<table><tr><th>いつ</th><td>入国後（在留資格の変更の場合は変更後）、遅滞なく</td></tr>
<tr><th>どの言語で</th><td>本人が十分に理解できる言語</td></tr>
<tr><th>何時間</th><td>少なくとも8時間以上が必要と考えられる（同じ機関で引き続き雇用し生活環境に変化がない場合でも、4時間に満たないときは適切に行ったとはいえない）</td></tr>
<tr><th>方法</th><td>テレビ電話や、DVDなどの動画視聴でもよい。ただし、質問に適切に答えられるようにコミュニケーションがとれる体制が必要</td></tr>
<tr><th>記録</th><td>確認書（参考様式第5-8号）を本人に示して確認し、署名を得て記録する</td></tr>
<tr><th>転職したとき</th><td>転職などで別の特定技能所属機関に変わった場合も実施が必要</td></tr></table>
<h2>伝えなければならない6つの区分</h2><p>特定技能基準省令第3条は、次の6つの事項の情報提供を求めています。</p>
<ol><li>日本での生活一般に関する事項</li><li>国や地方公共団体への届出その他の手続</li><li>相談・苦情の連絡先（支援担当者と、公的な相談先）</li><li>十分に理解できる言語で受診できる医療機関</li><li>防災・防犯と、急病その他の緊急時の対応</li><li>出入国・労働に関する法令違反を知ったときの対応方法など、法的保護に必要な事項</li></ol>
<p>このサイトでは、運用要領の項目を次の8つのページに分けて解説しています。</p><ul>{tl}</ul>
<h2>入管庁の動画や資料は使える？</h2><p>運用要領は、情報提供の参考として外国人生活支援ポータルサイトや生活・就労ガイドブックを挙げ、生活ルールなどを紹介する生活オリエンテーション動画の活用も案内しています。動画は入管庁のページで19言語で公開されています。動画を見せるだけでなく、質問に答えられる体制と、確認書への署名・記録が必要です。</p>
<h2>定期面談でもう一度伝える</h2><p>生活一般、防災・防犯、緊急時の対応などの情報は、必要に応じて、3か月に1回以上の定期面談で改めて提供することが求められています。</p>
<h2>HELLO JAPAN での進め方</h2><p>受講者は自分のスマホで、自分の言語の教材を読み、章ごとの理解度テストに答えます。分からない所は「わからない」ボタンで担当者に知らせ、対面やオンラインで補足します。受講時間と補足の時間を合わせて記録し、最後に電子署名をして確認書を作ります。</p>'''
    article('/orientation/', [('/orientation/', '生活オリエンテーションとは')], '特定技能の生活オリエンテーションとは｜8時間の要件・内容・確認書',
            '特定技能の生活オリエンテーションとは｜内容・8時間・確認書・動画の使い方',
            '特定技能1号の生活オリエンテーションについて、入管庁の運用要領をもとに、実施時期・言語・8時間の要件・動画での実施・確認書（参考様式第5-8号）・伝えなければならない6つの区分をまとめました。',
            '入国後（または在留資格の変更後）遅滞なく、本人が十分に理解できる言語で、少なくとも8時間以上を目安に行う情報提供です。動画やテレビ電話でもよいものの、質問に答えられる体制が必要で、実施後は確認書（参考様式第5-8号）に本人の署名を得て記録します。',
            sec, [SRC_YORYO, SRC_SHIEN, SRC_VIDEO],
            jsonld={'@context': 'https://schema.org', '@type': 'Article', 'headline': '特定技能の生活オリエンテーションとは', 'dateModified': '2026-12-16'})

    for i, (s, t, title, desc, ans, body, srcs) in enumerate(TOPICS):
        others = [(f'/orientation/{x[0]}/', x[1]) for x in TOPICS if x[0] != s][:4]
        article(f'/orientation/{s}/', [('/orientation/', '生活オリエンテーションとは'), (f'/orientation/{s}/', t)],
                f'生活オリエンテーションで伝える「{t}」', title, desc, ans, body, srcs,
                related=[('/orientation/', '生活オリエンテーションとは（全体のまとめ）')] + others)

    # 機能（okina 12/16「もっと視覚的に」→ デモの実画面＋流れの図）
    def shot(src, alt, kind='pc', cap=''):
        ver = int(os.path.getmtime(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'img', src + '.webp')))
        img = f'<img src="/img/{src}.webp?v={ver}" alt="{esc(alt)}" loading="lazy" width="{600 if kind=="phone" else 1400}" height="{1200 if kind=="phone" else 885}">'
        fr = f'<div class="phone-shot">{img}</div>' if kind == 'phone' else (f'<div class="doc-shot">{img}</div>' if kind == 'doc' else f'<div class="browser"><div class="bar"><i></i><i></i><i></i></div>{img}</div>')
        return f'<figure class="fig">{fr}<figcaption>{esc(cap)}</figcaption></figure>' if cap else fr
    def zig(img_html, title, points, rev=False):
        li = ''.join(f'<li>{p}</li>' for p in points)
        return f'<div class="zig{" rev" if rev else ""}"><div class="zig-img">{img_html}</div><div class="zig-txt"><h2>{title}</h2><ul class="checks">{li}</ul></div></div>'
    flow_steps = [('👤', '登録して招待', '担当者が受講者を登録し、招待URL・QRを送る'), ('📱', '母国語で受講', '本人が自分のスマホで、自分の言語の教材を読む'),
                  ('✅', '理解度テスト', '章ごとに確認。間違えた所は見直してから次へ'), ('🙋', '「わからない」', 'ボタン1つで担当者に届き、対面で補足'),
                  ('✍️', '電子署名', '総まとめテストの後、画面に手書きで署名'), ('📄', '確認書PDF', '受講時間・点数・署名から作成して保存')]
    flow = '<ol class="flow">' + ''.join(f'<li><span class="ic">{i}</span><b>{n}. {t}</b><small>{d}</small></li>' for n, (i, t, d) in enumerate(flow_steps, 1)) + '</ol>'
    roles = f'''<div class="roles">
<a class="role" href="/features/learning/"><div class="role-img">{shot('learner', '受講者のマイページ（ベトナム語）', 'phone')}</div><span class="n">受講者（外国人本人）</span><h3>母国語のスマホ教材とテスト</h3><p>進み具合と「続きから」だけの、迷わない画面。</p></a>
<a class="role" href="/features/dashboard/"><div class="role-img">{shot('staff', '担当者のダッシュボード')}</div><span class="n">担当者・管理者</span><h3>進捗ダッシュボード</h3><p>止まっている人・期限・「わからない」が一目で。</p></a>
<a class="role" href="/features/records/"><div class="role-img">{shot('admin_records', '確認書・記録の一覧')}</div><span class="n">記録</span><h3>電子署名と確認書</h3><p>受講時間・点数・署名日時から確認書を作成。</p></a></div>'''
    feat = f'''<section class="fhero"><div class="wrap"><p class="kicker">FEATURES</p><h1>HELLO JAPAN の機能</h1>
<p class="lead">受講者（外国人本人）・担当者・管理者の3つの画面で、生活オリエンテーションの「説明・確認・署名・記録」をひとつにまとめます。</p></div></section>
<section class="band"><div class="wrap"><h2 class="sec">3つの画面</h2>{roles}</div></section>
<section class="band alt"><div class="wrap"><h2 class="sec">受講の流れ</h2>{flow}</div></section>
<section class="band"><div class="wrap">
{zig(shot('learner_c_money', '教材の画面（ベトナム語＋日本語の併記）', 'phone'), '母国語で読める。日本語も一緒に', ['1画面1テーマ。本人の言語の下に日本語を小さく併記', '読み上げボタンつき', '分からない所は「わからない」ボタンで担当者へ'])}
{zig(shot('admin', '管理者のダッシュボード'), '遅れている人だけ、すぐ分かる', ['未着手・受講中・署名待ち・期限が近い・完了を数字で', '入社日の期限、テスト不合格、3日以上動きなしを一覧に', '受講時間が目安に足りない人も表示'], True)}
{zig(shot('cert', '確認書のPDF（デモ・架空データ）', 'doc'), '確認書はボタンひとつで', ['章ごとの標準時間・受講時間・テスト結果を記載', '省令・運用要領のどの項目を説明したかも記載', 'まとめて印刷／PDFで保存'])}
<p class="note">画面はデモのものです（団体名・人名はすべて架空。ベトナム語・英語の教材は機械翻訳の下書き）。</p>
{cta()}</div></section>'''
    page('/features/', '機能｜HELLO JAPAN（特定技能の生活オリエンテーション）',
         'HELLO JAPAN の機能。受講者の母国語スマホ教材・理解度テスト、担当者と管理者の進捗ダッシュボード、電子署名と確認書の作成を、実際の画面で紹介します。',
         feat, [('/features/', '機能')])

    fpages = [
     ('learning', '母国語のスマホ教材と理解度テスト', '受講者は、自分のスマホで、自分の言語で受講します。', lambda: f'''
<div class="shots4">{shot('learner', 'マイページ', 'phone', '① マイページ：進み具合と「続きから」')}{shot('learner_c_money', '教材', 'phone', '② 教材：母国語＋日本語の併記')}{shot('learner_q_money', '理解度テスト', 'phone', '③ 章末テスト：全問正解で次の章へ')}{shot('learner_help', '相談先', 'phone', '④ 相談先：受講後もいつでも開ける')}</div>
<div class="cards">
<div class="card"><span class="n">教材</span><ul class="checks"><li>招待URL・QRから開き、言語を選ぶだけ。ログインは不要</li><li>1画面1テーマ。本人の言語の下に日本語を併記</li><li>読み上げボタンつき</li><li>ごみの日・病院・役所など、受入れ先ごとの情報を表示</li></ul></div>
<div class="card"><span class="n">理解度テスト</span><ul class="checks"><li>章の終わりに3〜5問</li><li>間違えたら該当ページを見直してから再挑戦</li><li>何回目で合格したかも記録</li></ul></div>
<div class="card"><span class="n">相談先</span><ul class="checks"><li>支援担当者の名前と連絡先</li><li>110番・119番などの緊急連絡先</li><li>受講が終わった後も、いつでも開ける</li></ul></div></div>'''),
     ('dashboard', '進捗ダッシュボード（担当者・管理者）', '担当者は「今日やること」から。管理者は全体の遅れと偏りを見ます。', lambda: f'''
{zig(shot('staff', '担当者のダッシュボード'), '担当者の画面', ['自分の受け持ちの未着手・受講中・署名待ち・期限が近い・完了', '支援TODO（期限が近い順）', '入社日の期限を過ぎた人・近い人', '「わからない」が押された人', 'テスト不合格・3日以上動きなし・受講時間が目安に不足'])}
{zig(shot('admin', '管理者のダッシュボード'), '管理者の画面', ['受入れ先・担当者・受講者の全体の数字', '担当者ごとの受け持ちと遅れ', '受入れ先・担当者・TODO・確認書をメニューから管理'], True)}
<div class="kpis"><div><b>未着手</b><small>未招待を含む</small></div><div><b>受講中</b><small>途中で止まっている人も</small></div><div><b>署名待ち</b><small>全章を終えて署名がまだ</small></div><div><b>期限が近い</b><small>入社日を過ぎた／7日以内</small></div><div><b>完了</b><small>完了率つき</small></div></div>'''),
     ('records', '電子署名と確認書・記録', '受講時間・点数・署名日時を記録し、確認書を作ります。', lambda: f'''
{zig(shot('admin_records', '確認書・記録の一覧'), '確認書・記録の一覧', ['受入れ先・署名日で絞り込み', '受講者ごとの署名日時・合計時間・テスト・出力状況', '目安の時間に足りない人はオレンジ色で表示', '選んだ確認書をまとめて印刷／PDF'])}
{zig(shot('cert', '確認書のPDF', 'doc'), '確認書（PDF）', ['受講者・受入れ機関・入社日・実施言語・実施方法・実施担当者', '章ごとに、省令・運用要領のどの事項を説明したか', '標準時間・受講時間・確認テストの結果'], True)}
<h2>なぜ確認書が必要か</h2><p>入管庁の運用要領は、生活オリエンテーションを実施したら、確認書（参考様式第5-8号）を本人に示して確認し、署名を得て記録しておく必要があるとしています。HELLO JAPAN の確認書は、その作成と保存を補助するための受講記録です。正式な確認書は、入管庁が公表する参考様式などを用いて作成します。</p>
{srcblock([SRC_YORYO])}'''),
    ]
    for s, t, lead, body in fpages:
        others = ''.join(f'<a class="card" href="/features/{x[0]}/"><h3>{esc(x[1])}</h3></a>' for x in fpages if x[0] != s)
        html_ = f'''<section class="fhero"><div class="wrap"><p class="kicker">FEATURES</p><h1>{esc(t)}</h1><p class="lead">{esc(lead)}</p></div></section>
<section class="band"><div class="wrap">{body()}<p class="note">画面はデモのものです（団体名・人名はすべて架空。ベトナム語・英語の教材は機械翻訳の下書き）。</p>
<h2 class="sec" style="margin-top:40px">ほかの機能</h2><div class="cards">{others}<a class="card" href="/orientation/"><h3>生活オリエンテーションとは</h3></a></div>{cta()}</div></section>'''
        page(f'/features/{s}/', f'{t}｜HELLO JAPAN', f'HELLO JAPAN の{t}を、実際の画面で紹介します。{lead}', html_, [('/features/', '機能'), (f'/features/{s}/', t)])

    # 料金（okina 12/16「仮で料金入れて」。金額は仮・正式決定で差し替え）
    pr = f'''<p class="note">※ 下の金額は検討中の<b>仮の料金</b>です。正式な料金は決まりしだい、このページでお知らせします。</p>
<div class="cards" style="margin-top:20px">
<div class="card"><span class="n">まず試したい方</span><h3>スポット</h3><p style="font-size:28px;font-weight:900">9,800円<small style="display:block;font-size:14px;font-weight:500">／受講者1人（税別）</small></p><p>月額なし。受講する人の分だけ。</p></div>
<div class="card"><span class="n">小規模の受入れ先に</span><h3>ライト</h3><p style="font-size:28px;font-weight:900">10,000円<small style="display:block;font-size:14px;font-weight:500">／月（税別）</small></p><p>受講者 月5人まで。担当者1人。</p></div>
<div class="card" style="border:2px solid var(--blue)"><span class="n">登録支援機関におすすめ</span><h3>スタンダード</h3><p style="font-size:28px;font-weight:900">20,000円<small style="display:block;font-size:14px;font-weight:500">／月（税別）</small></p><p>受講者 月15人まで。担当者・管理者の画面。</p></div>
<div class="card"><span class="n">複数の拠点・担当者で</span><h3>プロ</h3><p style="font-size:28px;font-weight:900">30,000円<small style="display:block;font-size:14px;font-weight:500">／月（税別）</small></p><p>受講者 月30人まで。31人目からは1人あたりの追加料金。</p></div></div>
<h2>どのプランにも含まれるもの</h2><ul><li>母国語のスマホ教材（日本語・ベトナム語・英語。ほかの言語は順次）</li><li>章ごとの理解度テストと総まとめテスト</li><li>電子署名と確認書のPDF出力</li><li>進捗ダッシュボード（未着手・途中・テスト不合格・署名待ち）</li><li>受入れ先ごとの地域情報（ごみの日・病院・役所）の入力</li></ul>
<h2>デモは無料</h2><p>申し込みの前に、担当者・管理者・受講者の画面を無料で触れます。</p><p><a class="btn" href="{DEMO}#/admin">無料でデモを触る</a></p>'''
    article('/pricing/', [('/pricing/', '料金')], '料金プラン（仮）', '料金｜HELLO JAPAN（特定技能の生活オリエンテーション）',
            'HELLO JAPAN の料金プラン。受講者1人から使えるスポットと、月額のライト・スタンダード・プロ。※検討中の仮の料金です。', '', pr, [])
    # 資料
    article('/download/', [('/download/', '資料')], '資料', '資料｜HELLO JAPAN', 'HELLO JAPAN のサービス資料と、生活オリエンテーションの準備に使える資料のご案内。',
            '', f'''<p>次の資料を準備しています。</p><ul><li>HELLO JAPAN サービス紹介資料</li><li>生活オリエンテーション 8時間のカリキュラム表（運用要領の項目との対応つき）</li><li>確認書（参考様式第5-8号）の記入の流れ</li></ul>
<p>入管庁の様式・運用要領そのものは、出入国在留管理庁のページから入手できます。</p>''', [('出入国在留管理庁「特定技能運用要領・各種様式等」', 'https://www.moj.go.jp/isa/applications/ssw/nyuukokukanri07_00201.html')])
    # FAQ
    faqs = [
     ('生活オリエンテーションは動画だけで済ませてもよいですか？', '運用要領は、テレビ電話やDVDなどの動画視聴による実施も差し支えないとしています。ただし、内容について質問があった場合に適切に答えられるよう、コミュニケーションがとれる体制を整える必要があります。'),
     ('何時間行えばよいですか？', '運用要領は、十分に理解するためには少なくとも8時間以上行うことが必要と考えられるとしています。同じ機関で引き続き雇用し生活環境に変化がない場合でも、4時間に満たないときは適切に行ったとはいえないとしています。'),
     ('確認書は必要ですか？', '必要です。実施した場合は、確認書（参考様式第5-8号）を本人に示して確認の上、署名を得て記録しておく必要があります。'),
     ('転職してきた人にも必要ですか？', '必要です。転職などに伴い、異なる特定技能所属機関で特定技能1号に変更した場合も、生活オリエンテーションを実施する必要があります。'),
     ('どの言語に対応していますか？', 'デモでは日本語・ベトナム語・英語に対応しています（ベトナム語・英語は機械翻訳の下書き）。ほかの言語は順次追加します。'),
    ]
    fq = ''.join(f'<h2>{esc(q)}</h2><p>{esc(a)}</p>' for q, a in faqs)
    article('/faq/', [('/faq/', 'よくある質問')], 'よくある質問', 'よくある質問｜HELLO JAPAN（生活オリエンテーション）',
            '特定技能の生活オリエンテーションと HELLO JAPAN についてのよくある質問。動画での実施、8時間の要件、確認書、転職時の扱いなど。', '', fq, [SRC_YORYO],
            jsonld={'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]})
    # 運営者・プライバシー・お問い合わせ（正式公開前に要確定）
    article('/company/', [('/company/', '運営者')], '運営者', '運営者｜HELLO JAPAN', 'HELLO JAPAN の運営者情報。', '', '<p>運営者情報は正式公開時に掲載します。</p>', [])
    article('/privacy/', [('/privacy/', 'プライバシーポリシー')], 'プライバシーポリシー', 'プライバシーポリシー｜HELLO JAPAN', 'HELLO JAPAN のプライバシーポリシー。', '', '<p>正式公開時に掲載します。</p>', [])
    article('/contact/', [('/contact/', 'お問い合わせ')], 'お問い合わせ', 'お問い合わせ｜HELLO JAPAN', 'HELLO JAPAN へのお問い合わせ。', '', f'<p>お問い合わせ窓口は正式公開時にご案内します。それまではデモをお試しください。</p><p><a class="btn" href="{DEMO}">無料でデモを触る</a></p>', [])

    # robots / sitemap / 404
    if PUBLIC:
        robots = f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n'
    else:
        robots = 'User-agent: *\nDisallow: /\n'
    open(os.path.join(OUT, 'robots.txt'), 'w').write(robots)
    sm = ''.join(f'<url><loc>{BASE}{p}</loc><lastmod>2026-12-16</lastmod></url>' for p in PAGES)
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    print(len(PAGES), 'pages', 'PUBLIC' if PUBLIC else 'PREVIEW(noindex)')

build()
