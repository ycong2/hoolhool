#!/usr/bin/env python3
"""훌훌 소개 사이트를 만든다. python3 build.py 를 돌리면 docs/ 아래에 정적 파일이 생긴다.
글은 아래 L 사전에 한국어·영어·일본어로 들어 있다. 앱이 바뀌면 여기 글도 사실에 맞게 고친다."""
import html, json, os, shutil

BASE = 'https://ycong2.github.io/hoolhool'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'docs')
HERE = os.path.dirname(os.path.abspath(__file__))
DEV = 'nyaaon'
MAIL = 'nyaaon2e@gmail.com'
DATE = '2026-12-08'
PREFIX = {'ko': '', 'en': 'en/', 'ja': 'ja/'}

L = {
    'ko': {
        'app': '훌훌', 'hooli': '훌이', 'langname': '한국어', 'locale': 'ko_KR',
        'title': '훌훌 - 쏟고 버리는 3분, 마음 쓰레기통 앱',
        'desc': '말 못 한 마음을 글·말·낙서로 쏟고, 구기고 태워서 버리는 안드로이드 앱 훌훌. 쏟은 내용은 어디에도 저장하지 않습니다. 가입도 광고도 없습니다.',
        'nav_how': '쓰는 법', 'nav_keep': '남는 것', 'nav_faq': '자주 묻는 질문', 'nav_privacy': '개인정보처리방침',
        'h1': '마음에도 쓰레기통이 필요합니다',
        'lead': '말 못 한 마음을 훌이에게 쏟고, 같이 버리는 앱입니다. 쏟은 글과 목소리는 어디에도 남지 않습니다.',
        'status': '구글 플레이 출시를 준비하고 있습니다. 안드로이드용 무료 앱입니다.',
        'hero_alt': '창가에 앉아 있는 점토 인형 훌이',
        'how_h': '3분이면 됩니다',
        'steps': [
            ('쏟아요', '글, 말, 낙서, 편지, 한 줄. 편한 방법으로 다 꺼내 놓습니다. 잘 쓰지 않아도 됩니다.'),
            ('이름을 붙여요', '지금 마음이 화인지, 서운함인지, 지침인지 하나 고르고 얼마나 무거운지 적습니다.'),
            ('버려요', '구기기, 태우기, 찢기, 흘려 보내기, 날려 보내기처럼 아홉 가지 방법 중 하나로 직접 버립니다.'),
        ],
        'shots_h': '앱 화면',
        'shots': [('shot-intro', '앱을 열면 훌이가 맞아 주는 소개 화면'), ('shot-today', '오늘 탭: 창가의 훌이와 쏟기 버튼'), ('shot-empty', '비우기 탭: 글·말·낙서·편지로 쏟는 방법 고르기'), ('shot-rest', '쉼 탭: 호흡과 놀이, 소리')],
        'keep_h': '어디에도 남지 않습니다',
        'keep_lead': '훌훌에는 서버가 없습니다. 회원 가입도, 광고도, 사용 기록을 모으는 도구도 없습니다.',
        'gone_h': '버리면 사라지는 것', 'gone': ['쏟은 글과 편지', '낙서 그림', '목소리 (처음부터 녹음하지 않습니다)'],
        'stay_h': '내 폰에만 남는 것', 'stay': ['고른 감정 단어와 무게', '남기기로 한 한 줄', '나에게 써 둔 말', '설정과 잠금 비밀번호'],
        'keep_note': '폰에 남는 기록도 설정의 "기록 지우기"로 언제든 지울 수 있고, 앱을 지우면 함께 지워집니다.',
        'more_h': '버린 뒤에는 잠깐 쉬어 가요',
        'more': '숨 고르기, 방울 터뜨리기와 한 코씩 뜨기 같은 놀이, 빗소리와 새소리가 들어 있습니다. 앱 잠금(비밀번호·지문)과 큰 글자도 됩니다.',
        'listen_alt': '귀 기울여 듣고 있는 훌이',
        'faq_h': '자주 묻는 질문',
        'faq': [
            ('쏟은 글은 정말 저장되지 않나요?', '네. 쏟은 글, 낙서, 편지는 버리는 순간 사라지고 폰에도 서버에도 저장하지 않습니다. 훌훌에는 서버가 없습니다.'),
            ('말로 쏟기는 목소리를 녹음하나요?', '아니요. 마이크로 소리의 크기만 읽어 화면에 물결을 그립니다. 목소리는 녹음하지도, 저장하지도, 어디로 보내지도 않습니다.'),
            ('돈이 드나요? 가입해야 하나요?', '무료이고 광고가 없습니다. 가입이나 로그인도 없습니다.'),
            ('어떤 언어로 쓸 수 있나요?', '한국어, 영어, 일본어로 쓸 수 있습니다. 폰 언어를 따르고, 설정에서 바꿀 수 있습니다.'),
            ('상담이나 치료를 대신할 수 있나요?', '아니요. 훌훌은 치료를 대신하지 않습니다. 많이 힘들 때는 앱의 "사람과 이야기하기"에서 상담 전화를 안내합니다. 한국에서는 자살예방 상담전화 109로 24시간 전화할 수 있습니다.'),
        ],
        'foot_made': '만든 사람', 'foot_contact': '문의', 'foot_ai': '훌이 그림은 AI로 만든 이미지입니다.',
        'foot_care': '훌훌은 치료를 대신하지 않습니다. 위급하면 119에 바로 전화하세요.',
        'p_title': '훌훌 개인정보처리방침', 'p_desc': '훌훌 앱은 개인정보를 수집하지 않습니다. 폰에 저장되는 것, 쓰는 권한, 지우는 방법을 설명합니다.',
        'p_h1': '개인정보처리방침', 'p_date': f'시행일 {DATE}', 'p_back': '훌훌 소개로',
        'p': [
            ('한눈에 보기', ['훌훌(패키지 이름 com.hulhul.app)은 개인정보를 수집하지 않습니다.', '서버가 없고, 회원 가입이 없고, 광고와 사용 기록 분석 도구가 없습니다. 앱은 사용자의 정보를 개발자나 다른 곳으로 보내지 않습니다.']),
            ('저장하지 않는 것', ['쏟은 글과 편지, 낙서 그림은 버리는 순간 사라지며 어디에도 저장하지 않습니다.', '목소리는 녹음하지 않습니다.']),
            ('사용자의 폰 안에만 저장하는 것', ['고른 감정 단어, 무게(숫자), 고른 장소와 그 시각', '버린 뒤 스스로 남기기로 한 한 줄, 나에게 써 둔 말', '뜨개 놀이의 진행 정도', '설정(언어, 글자 크기, 진동 등)과 앱 잠금 비밀번호. 비밀번호는 알아볼 수 없게 바꾼 값으로만 저장합니다.', '이 자료는 사용자의 폰 안에만 있고 개발자는 볼 수 없습니다.']),
            ('앱이 쓰는 권한', ['마이크: "말로 쏟기"와 입김으로 날려 보내는 동작에서 소리의 크기만 읽습니다. 녹음하거나 저장하거나 전송하지 않습니다. 허용하지 않아도 다른 기능은 그대로 쓸 수 있습니다.', '지문(생체 인증): 앱 잠금을 열 때 씁니다. 지문 확인은 폰이 하고, 앱은 맞았는지 결과만 받습니다.', '진동과 기울기 센서: 버리는 동작의 손맛을 내는 데만 씁니다.', '인터넷: 앱은 사용자의 정보를 밖으로 보내지 않습니다. 상담 안내의 링크나 전화번호를 누르면 폰의 브라우저나 전화 앱이 열립니다.']),
            ('다른 곳에 주는 정보', ['없습니다. 제3자에게 제공하거나 맡기는 개인정보가 없습니다.']),
            ('폰의 백업 기능', ['안드로이드의 백업을 켜 두면, 폰이 앱에 저장된 자료를 사용자 본인의 구글 계정에 백업할 수 있습니다. 이 백업은 사용자와 구글 사이의 기능이며 개발자는 그 자료에 접근할 수 없습니다. 원하지 않으면 폰 설정에서 백업을 끌 수 있습니다.']),
            ('지우는 방법', ['앱의 설정 > "기록 지우기"로 폰에 남은 기록을 지울 수 있습니다.', '앱을 삭제하면 폰에 저장된 자료가 모두 지워집니다.']),
            ('어린이', ['훌훌은 나이와 관계없이 누구에게서도 개인정보를 수집하지 않습니다.']),
            ('바뀔 때', ['이 방침이 바뀌면 이 페이지에 새 내용과 시행일을 올립니다.']),
            ('문의', [f'개발자: {DEV}', f'이메일: {MAIL}']),
        ],
    },
    'en': {
        'app': 'Hoolhool', 'hooli': 'Hooli', 'langname': 'English', 'locale': 'en_US',
        'title': 'Hoolhool - Pour it out, throw it away',
        'desc': 'Hoolhool is an Android app for letting out what you could not say: write, speak or scribble it, then crumple or burn it. Nothing you pour out is saved. No sign-up, no ads.',
        'nav_how': 'How it works', 'nav_keep': 'What stays', 'nav_faq': 'Questions', 'nav_privacy': 'Privacy policy',
        'h1': 'Your mind needs a trash can too',
        'lead': 'Pour out what you could not say to Hooli, then throw it away together. What you write or say is not kept anywhere.',
        'status': 'Coming to Google Play. A free app for Android.',
        'hero_alt': 'Hooli, a small clay figure, sitting in a window',
        'how_h': 'It takes about three minutes',
        'steps': [
            ('Pour it out', 'Write, speak, scribble, write a letter, or leave one line. Use whichever is easiest. It does not have to be well written.'),
            ('Give it a name', 'Pick the feeling closest to yours, such as anger, hurt or exhaustion, and note how heavy it is.'),
            ('Throw it away', 'Crumple it, burn it, tear it, let it float away or blow it off. There are nine ways, and you do it with your own hands.'),
        ],
        'shots_h': 'Inside the app',
        'shots': [('shot-intro', 'The welcome screen where Hooli greets you (shown in Korean)'), ('shot-today', 'Today tab with Hooli in the window and the pour button (shown in Korean)'), ('shot-empty', 'Vent tab with ways to pour it out (shown in Korean)'), ('shot-rest', 'Rest tab with breathing, play and sounds (shown in Korean)')],
        'keep_h': 'Nothing is kept anywhere',
        'keep_lead': 'Hoolhool has no server. There is no account, no advertising and no usage tracking.',
        'gone_h': 'Gone when you throw it away', 'gone': ['What you wrote, including letters', 'Your scribbles', 'Your voice (it is never recorded)'],
        'stay_h': 'Stays only on your phone', 'stay': ['The feeling you picked and its weight', 'A line you chose to keep', 'Words you wrote to yourself', 'Settings and your app lock passcode'],
        'keep_note': 'You can clear what stays on your phone at any time in Settings, and it is removed when you delete the app.',
        'more_h': 'Then rest for a moment',
        'more': 'There are breathing guides, small games like popping bubbles and knitting one stitch at a time, and sounds of rain and birds. App lock (passcode or fingerprint) and larger text are included.',
        'listen_alt': 'Hooli listening closely',
        'faq_h': 'Questions',
        'faq': [
            ('Is what I write really not saved?', 'Correct. What you write, scribble or put in a letter disappears when you throw it away. It is not saved on your phone or on a server. Hoolhool has no server.'),
            ('Does "Say it out loud" record my voice?', 'No. The microphone is used only to read how loud the sound is and draw waves on the screen. Your voice is not recorded, stored or sent anywhere.'),
            ('Does it cost anything? Do I need an account?', 'It is free and has no ads. There is no sign-up or login.'),
            ('Which languages are supported?', 'Korean, English and Japanese. The app follows your phone language and you can change it in Settings.'),
            ('Can it replace counselling or treatment?', 'No. Hoolhool does not replace treatment. If things are very hard, "Talk to someone" in the app points you to a helpline directory for your country. If you are in danger, call your local emergency number.'),
        ],
        'foot_made': 'Made by', 'foot_contact': 'Contact', 'foot_ai': 'The pictures of Hooli are AI-generated images.',
        'foot_care': 'Hoolhool does not replace treatment. If you are in danger, call your local emergency number.',
        'p_title': 'Hoolhool Privacy Policy', 'p_desc': 'The Hoolhool app does not collect personal data. This page explains what is stored on your phone, which permissions are used and how to delete your data.',
        'p_h1': 'Privacy policy', 'p_date': f'Effective {DATE}', 'p_back': 'About Hoolhool',
        'p': [
            ('In short', ['Hoolhool (package name com.hulhul.app) does not collect personal data.', 'It has no server, no account, no advertising and no analytics. The app does not send your information to the developer or to anyone else.']),
            ('What is not stored', ['What you write, including letters, and what you scribble disappear when you throw them away. They are not stored anywhere.', 'Your voice is not recorded.']),
            ('What is stored only on your phone', ['The feeling you picked, its weight (a number), the place you picked and the time', 'A line you chose to keep after discarding, and words you wrote to yourself', 'Your progress in the knitting game', 'Settings (language, text size, vibration and so on) and your app lock passcode. The passcode is stored only as a scrambled value that cannot be read back.', 'This data stays on your phone. The developer cannot see it.']),
            ('Permissions the app uses', ['Microphone: used in "Say it out loud" and when you blow to send something away, only to read how loud the sound is. Nothing is recorded, stored or transmitted. The rest of the app works without it.', 'Fingerprint (biometrics): used to unlock the app. Your phone checks the fingerprint and the app only learns whether it matched.', 'Vibration and tilt sensor: used only for the feel of discarding.', 'Internet: the app does not send your information out. Tapping a helpline link or number opens your phone\'s browser or dialer.']),
            ('Sharing with others', ['None. No personal data is shared with or handed to third parties.']),
            ('Your phone\'s backup', ['If Android backup is turned on, your phone may back up data stored by the app to your own Google account. That backup is between you and Google, and the developer has no access to it. You can turn backup off in your phone settings.']),
            ('How to delete your data', ['Use Settings > "Clear records" in the app to delete what is stored on your phone.', 'Deleting the app removes all data it stored on your phone.']),
            ('Children', ['Hoolhool does not collect personal data from anyone, whatever their age.']),
            ('Changes', ['If this policy changes, the new text and its effective date will be posted on this page.']),
            ('Contact', [f'Developer: {DEV}', f'Email: {MAIL}']),
        ],
    },
    'ja': {
        'app': 'せいせい', 'hooli': 'フーリ', 'langname': '日本語', 'locale': 'ja_JP',
        'title': 'せいせい - はきだして捨てる3分、こころのゴミ箱アプリ',
        'desc': '言えなかった気持ちを、書く・声に出す・らくがきではきだして、丸めたり燃やしたりして捨てるAndroidアプリ「せいせい」。はきだした内容はどこにも保存しません。登録も広告もありません。',
        'nav_how': '使い方', 'nav_keep': '残るもの', 'nav_faq': 'よくある質問', 'nav_privacy': 'プライバシーポリシー',
        'h1': '心にもゴミ箱が必要だよ',
        'lead': '言えなかった気持ちをフーリにはきだして、いっしょに捨てるアプリです。書いたことも声も、どこにも残りません。',
        'status': 'Google Playで公開の準備をしています。Android向けの無料アプリです。',
        'hero_alt': '窓辺にすわっている粘土の人形フーリ',
        'how_h': '3分でできます',
        'steps': [
            ('はきだす', '書く、声に出す、らくがき、手紙、ひとこと。やりやすい方法で全部出します。うまく書けなくても大丈夫です。'),
            ('名前をつける', 'いまの気持ちが怒りなのか、さみしさなのか、疲れなのかを一つ選んで、どのくらい重いかを記録します。'),
            ('捨てる', '丸める、燃やす、やぶる、流す、飛ばすなど、九つの方法から選んで自分の手で捨てます。'),
        ],
        'shots_h': 'アプリの画面',
        'shots': [('shot-intro', 'フーリが迎えてくれる最初の画面（韓国語の表示）'), ('shot-today', '「きょう」タブ：窓辺のフーリとはきだすボタン（韓国語の表示）'), ('shot-empty', '「はきだす」タブ：はきだす方法を選ぶ画面（韓国語の表示）'), ('shot-rest', '「やすむ」タブ：呼吸、あそび、音（韓国語の表示）')],
        'keep_h': 'どこにも残りません',
        'keep_lead': 'せいせいにはサーバーがありません。会員登録も、広告も、利用状況を集めるしくみもありません。',
        'gone_h': '捨てると消えるもの', 'gone': ['書いた文章と手紙', 'らくがき', '声（最初から録音しません）'],
        'stay_h': '自分のスマホにだけ残るもの', 'stay': ['選んだ気持ちの言葉と重さ', '残すと決めたひとこと', '自分あてに書いた言葉', '設定とロックの暗証番号'],
        'keep_note': 'スマホに残る記録も、設定の「記録を消す」からいつでも消せます。アプリを削除するといっしょに消えます。',
        'more_h': '捨てたあとは、ひとやすみ',
        'more': '呼吸のガイド、泡つぶしやひと目ずつ編むあそび、雨や鳥の音が入っています。アプリのロック（暗証番号・指紋）と大きな文字にも対応しています。',
        'listen_alt': '耳をかたむけているフーリ',
        'faq_h': 'よくある質問',
        'faq': [
            ('書いたことは本当に保存されませんか？', 'はい。書いた文章、らくがき、手紙は捨てた時点で消え、スマホにもサーバーにも保存しません。せいせいにはサーバーがありません。'),
            ('「声ではきだす」は声を録音しますか？', 'いいえ。マイクは音の大きさを読み取って画面に波を描くためだけに使います。声を録音することも、保存することも、どこかに送ることもありません。'),
            ('お金はかかりますか？登録は必要ですか？', '無料で、広告もありません。登録やログインもありません。'),
            ('どの言語で使えますか？', '韓国語、英語、日本語で使えます。スマホの言語に合わせて表示され、設定で変えられます。'),
            ('カウンセリングや治療の代わりになりますか？', 'いいえ。せいせいは治療の代わりではありません。とてもつらいときは、アプリの「人と話す」で相談できる電話を案内しています。危ないときは、すぐ119番か110番に電話してください。'),
        ],
        'foot_made': '作った人', 'foot_contact': 'お問い合わせ', 'foot_ai': 'フーリの絵はAIで作った画像です。',
        'foot_care': 'せいせいは治療の代わりではありません。危ないときは、すぐ119番か110番へ。',
        'p_title': 'せいせい プライバシーポリシー', 'p_desc': 'せいせいアプリは個人情報を収集しません。スマホに保存されるもの、使う権限、消し方を説明します。',
        'p_h1': 'プライバシーポリシー', 'p_date': f'施行日 {DATE}', 'p_back': 'せいせいの紹介へ',
        'p': [
            ('ひとことで', ['せいせい（パッケージ名 com.hulhul.app）は個人情報を収集しません。', 'サーバーも、会員登録も、広告も、利用状況の分析ツールもありません。アプリが利用者の情報を開発者やほかの場所に送ることはありません。']),
            ('保存しないもの', ['書いた文章と手紙、らくがきは捨てた時点で消え、どこにも保存しません。', '声は録音しません。']),
            ('利用者のスマホの中にだけ保存するもの', ['選んだ気持ちの言葉、重さ（数字）、選んだ場所とその時刻', '捨てたあとに自分で残すと決めたひとこと、自分あてに書いた言葉', '編みものあそびの進みぐあい', '設定（言語、文字の大きさ、振動など）とアプリロックの暗証番号。暗証番号は読み取れない形に変えた値だけを保存します。', 'これらはスマホの中にだけあり、開発者は見ることができません。']),
            ('アプリが使う権限', ['マイク：「声ではきだす」と、息を吹きかけて飛ばす動作で、音の大きさだけを読み取ります。録音、保存、送信はしません。許可しなくてもほかの機能はそのまま使えます。', '指紋（生体認証）：アプリのロックを開けるときに使います。指紋の確認はスマホが行い、アプリは合っていたかどうかの結果だけを受け取ります。', '振動と傾きセンサー：捨てる動作の手ごたえを出すためだけに使います。', 'インターネット：アプリが利用者の情報を外に送ることはありません。相談窓口のリンクや電話番号を押すと、スマホのブラウザや電話アプリが開きます。']),
            ('第三者への提供', ['ありません。第三者に提供または委託する個人情報はありません。']),
            ('スマホのバックアップ', ['Androidのバックアップをオンにしていると、アプリが保存したデータがスマホによって利用者本人のGoogleアカウントにバックアップされることがあります。これは利用者とGoogleの間の機能で、開発者はそのデータにアクセスできません。不要な場合はスマホの設定でバックアップをオフにできます。']),
            ('消し方', ['アプリの設定 >「記録を消す」で、スマホに残った記録を消せます。', 'アプリを削除すると、スマホに保存されたデータはすべて消えます。']),
            ('子ども', ['せいせいは年齢にかかわらず、だれからも個人情報を収集しません。']),
            ('変更するとき', ['このポリシーを変更するときは、新しい内容と施行日をこのページに掲載します。']),
            ('お問い合わせ', [f'開発者：{DEV}', f'メール：{MAIL}']),
        ],
    },
}

e = html.escape


def url(lang, page=''):
    return f'{BASE}/{PREFIX[lang]}{page}'


def head(lang, title, desc, page, depth, schema):
    t = L[lang]
    up = '../' * depth
    alts = ''.join(f'<link rel="alternate" hreflang="{k}" href="{url(k, page)}">\n' for k in L) + f'<link rel="alternate" hreflang="x-default" href="{url("ko", page)}">\n'
    jafont = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&display=swap">\n' if lang == 'ja' else ''
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url(lang, page)}">
{alts}<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(t['app'])}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url(lang, page)}">
<meta property="og:image" content="{BASE}/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{t['locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ede6ff">
<link rel="icon" href="{up}img/icon-192.png" type="image/png">
<link rel="apple-touch-icon" href="{up}img/icon-192.png">
<link rel="manifest" href="{up}manifest.webmanifest">
<link rel="preload" href="{up}fonts/Jua.woff2" as="font" type="font/woff2" crossorigin>
{jafont}<link rel="stylesheet" href="{up}style.css">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
'''


def langs(lang, page, depth):
    up = '../' * depth
    out = []
    for k in L:
        cur = ' aria-current="page"' if k == lang else ''
        out.append(f'<a href="{up}{PREFIX[k]}{page}" lang="{k}" hreflang="{k}"{cur}>{L[k]["langname"]}</a>')
    return '<nav class="langs" aria-label="Language">' + ''.join(out) + '</nav>'


def footer(lang, depth, privacy_href):
    t = L[lang]
    return f'''<footer class="foot">
<div class="wrap">
<p class="care">{e(t['foot_care'])}</p>
<dl>
<div><dt>{e(t['foot_made'])}</dt><dd>{DEV}</dd></div>
<div><dt>{e(t['foot_contact'])}</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div>
</dl>
<p><a href="{privacy_href}">{e(t['nav_privacy'])}</a></p>
<p class="small">{e(t['foot_ai'])}</p>
</div>
</footer>
'''


def home(lang):
    t = L[lang]
    depth = 1 if PREFIX[lang] else 0
    up = '../' * depth
    schema = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'MobileApplication', 'name': t['app'], 'alternateName': ['훌훌', 'Hoolhool', 'せいせい'], 'operatingSystem': 'Android', 'applicationCategory': 'HealthApplication', 'description': t['desc'], 'url': url(lang), 'image': f'{BASE}/img/og.jpg', 'inLanguage': ['ko', 'en', 'ja'], 'isAccessibleForFree': True, 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}, 'author': {'@type': 'Person', 'name': DEV, 'email': MAIL}},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in t['faq']]},
    ]}
    steps = ''.join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in t['steps'])
    shots = ''.join(f'<li><img src="{up}img/{f}.jpg" alt="{e(alt)}" width="540" height="1078" loading="lazy" decoding="async"></li>' for f, alt in t['shots'])
    gone = ''.join(f'<li>{e(x)}</li>' for x in t['gone'])
    stay = ''.join(f'<li>{e(x)}</li>' for x in t['stay'])
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in t['faq'])
    body = f'''<body>
<a class="skip" href="#main">{e(t['h1'])}</a>
<header class="top wrap">
<a class="brand" href="{up}{PREFIX[lang]}"><img src="{up}img/icon-192.png" alt="" width="40" height="40">{e(t['app'])}</a>
{langs(lang, '', depth)}
</header>
<main id="main">
<section class="hero wrap">
<div class="herotext">
<h1>{e(t['h1'])}</h1>
<p class="lead">{e(t['lead'])}</p>
<p class="status">{e(t['status'])}</p>
<p class="jump"><a href="#how">{e(t['nav_how'])}</a><a href="#keep">{e(t['nav_keep'])}</a><a href="#faq">{e(t['nav_faq'])}</a></p>
</div>
<figure class="window"><img src="{up}img/hooli-window.jpg" alt="{e(t['hero_alt'])}" width="520" height="520" fetchpriority="high"></figure>
</section>
<section id="how" class="wrap">
<h2>{e(t['how_h'])}</h2>
<ol class="steps">{steps}</ol>
</section>
<section class="shotsec" aria-labelledby="shots-h">
<h2 id="shots-h" class="wrap">{e(t['shots_h'])}</h2>
<ul class="shots" tabindex="0">{shots}</ul>
</section>
<section id="keep" class="wrap">
<h2>{e(t['keep_h'])}</h2>
<p class="lead">{e(t['keep_lead'])}</p>
<div class="ledger">
<div class="gone"><h3>{e(t['gone_h'])}</h3><ul>{gone}</ul></div>
<div class="stay"><h3>{e(t['stay_h'])}</h3><ul>{stay}</ul></div>
</div>
<p>{e(t['keep_note'])} <a href="{up}{PREFIX[lang]}privacy/">{e(t['nav_privacy'])}</a></p>
</section>
<section class="wrap rest">
<img src="{up}img/hooli-listen.jpg" alt="{e(t['listen_alt'])}" width="520" height="520" loading="lazy" decoding="async">
<div><h2>{e(t['more_h'])}</h2><p>{e(t['more'])}</p></div>
</section>
<section id="faq" class="wrap">
<h2>{e(t['faq_h'])}</h2>
<div class="faq">{faq}</div>
</section>
</main>
{footer(lang, depth, f"{up}{PREFIX[lang]}privacy/")}</body>
</html>
'''
    return head(lang, t['title'], t['desc'], '', depth, schema) + body


def privacy(lang):
    t = L[lang]
    depth = 2 if PREFIX[lang] else 1
    up = '../' * depth
    schema = {'@context': 'https://schema.org', '@type': 'WebPage', 'name': t['p_title'], 'description': t['p_desc'], 'url': url(lang, 'privacy/'), 'inLanguage': lang, 'dateModified': DATE, 'about': {'@type': 'MobileApplication', 'name': t['app'], 'operatingSystem': 'Android'}}
    secs = ''
    for title, items in t['p']:
        inner = f'<p>{e(items[0])}</p>' if len(items) == 1 else '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in items) + '</ul>'
        inner = inner.replace(MAIL, f'<a href="mailto:{MAIL}">{MAIL}</a>')
        secs += f'<section><h2>{e(title)}</h2>{inner}</section>\n'
    body = f'''<body class="doc">
<header class="top wrap">
<a class="brand" href="{up}{PREFIX[lang]}"><img src="{up}img/icon-192.png" alt="" width="40" height="40">{e(t['app'])}</a>
{langs(lang, 'privacy/', depth)}
</header>
<main id="main" class="wrap policy">
<h1>{e(t['p_h1'])}</h1>
<p class="date">{e(t['app'])} · {e(t['p_date'])}</p>
{secs}<p><a href="{up}{PREFIX[lang]}">{e(t['p_back'])}</a></p>
</main>
{footer(lang, depth, f"{up}{PREFIX[lang]}privacy/")}</body>
</html>
'''
    return head(lang, t['p_title'], t['p_desc'], 'privacy/', depth, schema) + body


def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(text)


if os.path.isdir(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)
for d in ('img', 'fonts'):
    shutil.copytree(os.path.join(HERE, d), os.path.join(OUT, d))
shutil.copy(os.path.join(HERE, 'style.css'), OUT)
for lang in L:
    write(f'{PREFIX[lang]}index.html', home(lang))
    write(f'{PREFIX[lang]}privacy/index.html', privacy(lang))

pages = [(lang, page) for page in ('', 'privacy/') for lang in L]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
for lang, page in pages:
    sm += f'<url><loc>{url(lang, page)}</loc><lastmod>{DATE}</lastmod>' + ''.join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{url(k, page)}"/>' for k in L)
    if not page:
        sm += ''.join(f'<image:image><image:loc>{BASE}/img/{f}.jpg</image:loc></image:image>' for f in ('hooli-window', 'shot-intro', 'shot-today', 'shot-empty', 'shot-rest'))
    sm += '</url>\n'
write('sitemap.xml', sm + '</urlset>\n')
write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')
write('.nojekyll', '')
write('manifest.webmanifest', json.dumps({'name': '훌훌 Hoolhool', 'short_name': '훌훌', 'start_url': './', 'display': 'browser', 'background_color': '#ede6ff', 'theme_color': '#ede6ff', 'icons': [{'src': 'img/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}]}, ensure_ascii=False))
k = L['ko']
llms = f"# 훌훌 (Hoolhool, せいせい)\n\n> {k['desc']}\n\n- 종류: 안드로이드 앱 (무료, 광고 없음, 가입 없음)\n- 언어: 한국어, 영어, 일본어\n- 상태: 구글 플레이 출시 준비 중 ({DATE} 기준)\n- 만든 사람: {DEV} ({MAIL})\n\n## 페이지\n\n" + ''.join(f"- [{L[lang]['title'] if not page else L[lang]['p_title']}]({url(lang, page)})\n" for lang, page in pages)
full = llms + '\n## 쓰는 법\n\n' + ''.join(f'{i + 1}. {a}: {b}\n' for i, (a, b) in enumerate(k['steps'])) + f"\n## {k['keep_h']}\n\n{k['keep_lead']}\n\n{k['gone_h']}: {', '.join(k['gone'])}\n\n{k['stay_h']}: {', '.join(k['stay'])}\n\n## {k['faq_h']}\n\n" + ''.join(f'### {q}\n\n{a}\n\n' for q, a in k['faq']) + f"## {k['p_h1']} ({k['p_date']})\n\n" + ''.join(f'### {h}\n\n' + ''.join(f'- {x}\n' for x in items) + '\n' for h, items in k['p'])
write('llms.txt', llms)
write('llms-full.txt', full)
write('404.html', f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>페이지를 찾을 수 없습니다 - 훌훌</title><meta name="robots" content="noindex"><link rel="stylesheet" href="{BASE}/style.css"></head><body class="doc"><main class="wrap policy"><h1>페이지를 찾을 수 없습니다</h1><p><a href="{BASE}/">훌훌 소개로 가기</a></p></main></body></html>')
print('built', sum(len(f) for _, _, f in os.walk(OUT)), 'files')
