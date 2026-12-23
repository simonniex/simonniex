# 头图：左 DIRECTION 三方向，右 TECH STACK 五项，均为「名称 + 五星」，无副标题

DIRS = [
    ("Android",  5),
    ("AOSP",     5),
    ("AI Agent", 3),
]
STACK = [
    ("Android Application",   5),
    ("Android Framework",     5),
    ("C++",                   5),
    ("Kotlin Multiplatform",  4),
    ("Harmony",               3),
]

def svg(dark):
    c = dict(
        bg="#0d1117" if dark else "#ffffff",
        glow="#3ddc8426" if dark else "#0a7d5a1a",
        grid="#3ddc841f" if dark else "#0a7d5a17",
        border="#21262d" if dark else "#d8dee4",
        ink="#e6edf3" if dark else "#1f2328",
        muted="#8b949e" if dark else "#5b6570",
        accent="#3ddc84" if dark else "#0a7d5a",
        soft="#12261d" if dark else "#eaf7f1",
        faint="#0f1620" if dark else "#f7f9fa",
        faintline="#1d242d" if dark else "#e4e8eb",
    )
    W,H = 1100,332
    mono = "ui-monospace,SFMono-Regular,'JetBrains Mono',Menlo,Consolas,monospace"
    sans = "'Segoe UI','PingFang SC','Microsoft YaHei',Helvetica,Arial,sans-serif"
    p=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Simon Nie · 技术方向与掌握度">']
    p.append(f'''<defs>
<pattern id="g" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="{c['grid']}"/></pattern>
<radialGradient id="gl" cx="13%" cy="8%" r="62%"><stop offset="0%" stop-color="{c['glow']}"/><stop offset="100%" stop-color="{c['glow']}" stop-opacity="0"/></radialGradient>
</defs>''')
    p.append(f'<rect width="{W}" height="{H}" rx="18" fill="{c["bg"]}"/>')
    p.append(f'<rect width="{W}" height="{H}" rx="18" fill="url(#g)"/>')
    p.append(f'<rect width="{W}" height="{H}" rx="18" fill="url(#gl)"/>')
    p.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="17" fill="none" stroke="{c["border"]}"/>')
    p.append(f'<line x1="452" y1="32" x2="452" y2="{H-26}" stroke="{c["faintline"]}"/>')

    def stars(xr, y, n, size):
        s = f'<text x="{xr}" y="{y}" text-anchor="end" font-size="{size}" letter-spacing="1.4" font-family="{sans}">'
        if n: s += f'<tspan fill="{c["accent"]}">{"★"*n}</tspan>'
        s += f'<tspan fill="{c["muted"]}" opacity="0.38">{"☆"*(5-n)}</tspan>'
        return s + '</text>'

    # 左：身份
    p.append(f'<text x="44" y="50" font-family="{mono}" font-size="12.5" fill="{c["muted"]}">simon@aosp:~/frameworks/base$</text>')
    p.append(f'<text x="44" y="50" font-family="{mono}" font-size="12.5" fill="{c["accent"]}" dx="228">whoami</text>')
    p.append(f'<text x="44" y="94" font-family="{sans}" font-size="32" font-weight="700" letter-spacing="2.6" fill="{c["ink"]}">SIMON NIE</text>')
    # 姓名下方：三个方向
    p.append(f'<text x="44" y="122" font-family="{mono}" font-size="13">'
             f'<tspan fill="{c["accent"]}">Android</tspan><tspan fill="{c["muted"]}"> · </tspan>'
             f'<tspan fill="{c["accent"]}">AOSP</tspan><tspan fill="{c["muted"]}"> · </tspan>'
             f'<tspan fill="{c["accent"]}">AI</tspan></text>')
    # DIRECTION
    p.append(f'<text x="44" y="156" font-family="{mono}" font-size="10" letter-spacing="1.8" fill="{c["muted"]}">DIRECTION</text>')
    y=166
    for name, n in DIRS:
        hot = n>=4; warm = n==3
        p.append(f'<rect x="44" y="{y}" width="390" height="44" rx="9" fill="{c["soft"] if hot else c["faint"]}" stroke="{c["accent"] if (hot or warm) else c["faintline"]}" stroke-opacity="{1 if hot else (0.42 if warm else 1)}" stroke-width="{1.5 if hot else 1}"/>')
        p.append(f'<rect x="44" y="{y+9}" width="3" height="26" rx="1.5" fill="{c["accent"]}"/>')
        p.append(f'<text x="64" y="{y+28}" font-family="{sans}" font-size="14" font-weight="600" fill="{c["ink"]}">{name}</text>')
        p.append(stars(418, y+28, n, 13))
        y += 54

    # 右：TECH STACK
    p.append(f'<text x="476" y="50" font-family="{mono}" font-size="10" letter-spacing="1.8" fill="{c["muted"]}">TECH STACK</text>')
    x0,w2,ys,lh,gap = 476,580,60,44,8
    for i,(name,n) in enumerate(STACK):
        y = ys + i*(lh+gap)
        hot = n>=4; warm = n==3
        p.append(f'<rect x="{x0}" y="{y}" width="{w2}" height="{lh}" rx="9" fill="{c["soft"] if hot else c["faint"]}" stroke="{c["accent"] if (hot or warm) else c["faintline"]}" stroke-opacity="{1 if hot else (0.42 if warm else 1)}" stroke-width="{1.5 if hot else 1}"/>')
        p.append(f'<rect x="{x0}" y="{y+9}" width="3" height="26" rx="1.5" fill="{c["accent"]}"/>')
        p.append(f'<text x="{x0+18}" y="{y+28}" font-family="{sans}" font-size="14" font-weight="600" fill="{c["ink"]}">{name}</text>')
        p.append(stars(x0+w2-18, y+28, n, 12.5))
    p.append('</svg>')
    return "".join(p)

open("header-dark.svg","w",encoding="utf-8").write(svg(True))
open("header-light.svg","w",encoding="utf-8").write(svg(False))
print("ok")
