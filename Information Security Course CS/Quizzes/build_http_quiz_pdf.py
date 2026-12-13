from pathlib import Path
import fitz

OUT = Path(r'C:\Users\CodeTech\Desktop\HTTP_SQLi_Quiz_Interactive_Answer_Guide.pdf')
ASSETS = Path(r'C:\Users\CodeTech\AppData\Local\Temp\browser-use\assets\9d89e06c-5c58-4f3c-8069-5934b7eaba64')
IMAGES = {20: ASSETS/'d337edf025c08c70', 22: ASSETS/'c487b865aafda70f', 23: ASSETS/'45b421c1eb091b7e'}
FORM = 'https://docs.google.com/forms/d/e/1FAIpQLSfBzbMROZcc0Ay_cvzas7tC2UJjnjHEAMfK1SEOV8I6oZNkbw/viewform'

Q = [
('Which HTTP method sends data in the URL, making it visible in the address bar?', ['POST','GET','PUT','DELETE'], 'B', 'GET form submissions normally encode fields in the URL query string, which can appear in the address bar, browser history, and logs. A URL can technically carry a query string with other methods too; GET is the intended choice here.'),
('Which of the following is ALWAYS part of an HTTP request?', ['Status code','URL','Cookies','Response body'], 'B', 'A request identifies a target resource. In HTTP/1.1 the request line contains a request-target; the quiz calls this the URL. Status codes and response bodies belong to responses, while cookies are optional.'),
('From the CIA security perspective, which security property is MOST at risk when using the GET method, since data is exposed in the URL, browser history, and server logs?', ['Availability','Integrity','Confidentiality','None of the above'], 'C', 'Confidentiality means keeping information from unauthorized readers. Sensitive values in a URL are more likely to be exposed through history, logs, screenshots, and sharing.'),
('In HTTP GET requests, parameters are included in:', ['The message body','The response headers','The URL query string','A cookie file'], 'C', 'In a conventional GET form submission, parameters follow the ? in the URL as a query string, for example /search?q=books.'),
('Which header tells the server what format or content types the client can accept?', ['User-Agent','Accept','Cookie','Host'], 'B', 'The Accept request header lists media types the client can handle, such as application/json or text/html.'),
('Which HTTP method is generally preferred for sending passwords or sensitive information, because the data is sent in the request body?', ['GET','HEAD','POST','OPTIONS'], 'C', 'POST commonly carries submitted form data in the request body, keeping it out of the URL. POST alone does not encrypt it: HTTPS is still essential, and servers must handle logs safely.'),
('Which statement about HTTP is TRUE?', ['HTTP keeps session state automatically','HTTP is stateless','HTTP encrypts all data by default','HTTP does not allow headers'], 'B', 'Each HTTP request is independent at the protocol level. Applications add state with cookies, sessions, or tokens. Encryption comes from HTTPS/TLS, not plain HTTP.'),
('When an attacker modifies the content of a response in transit, what is threatened?', ['Availability','Confidentiality','Integrity','Authentication'], 'C', 'Integrity concerns whether data has been altered without authorization. Tampering with response content violates integrity.'),
('Which scenario represents a violation of Integrity in web security? A website A.com should NOT be able to alter or interfere with your session on B.com.', ['A.com and B.com open in separate browser tabs, working independently','A.com injects or modifies content inside the B.com page','A.com loads only its own content','B.com loads faster than A.com'], 'B', 'Changing another site\'s content is unauthorized modification. It violates the integrity of B.com\'s page or session.'),
('Which scenario represents a violation of Confidentiality in web security? A website A.com must NOT be able to read or steal data from B.com or from your device.', ['A.com cannot access cookies stored for B.com','A.com steals session cookies or data belonging to B.com','A.com loads images from its own server','B.com opens in a new tab'], 'B', 'Stealing B.com\'s session cookies or data discloses information to an unauthorized site, which is a confidentiality breach.'),
('A website uses HTTPS for its main page but loads images and scripts over HTTP. Which CIA property is MOST endangered?', ['Integrity','Confidentiality','Availability','Non-repudiation'], 'A', 'Unprotected subresources can be replaced or modified in transit, especially scripts; that directly threatens page integrity. Modern browsers often block active mixed content.'),
("In the DVWA screenshot, the payload 1' AND 1=1 is an example of which type of SQL Injection?", ['Error-Based SQL Injection','Boolean-Based SQL Injection','Time-Based SQL Injection','Union-Based SQL Injection'], 'B', 'The condition 1=1 evaluates TRUE. Comparing a true condition with a false one to observe different behavior is the basis of Boolean-based SQL injection.'),
("A web application retrieves a profile with SELECT * FROM users WHERE id = 'USER_INPUT'; and displays unsanitized SQL errors, such as Unknown column 'any value' in 'order clause'. Which payload below is MOST LIKELY to trigger an error-based SQL injection?", ["1' AND 1=1 --", '1 OR 1=1', "1' ORDER BY 100 --", "1' AND sleep(5) --"], 'C', 'ORDER BY 100 asks for a column position likely beyond the query\'s output columns. If the database exposes the resulting error, the attacker sees error-based feedback. The precise error depends on the actual query and DBMS.'),
('During a security test: (1) detailed database errors appear for invalid queries; (2) page content changes for TRUE/FALSE conditions; (3) the page has no output changes but slows for selected payloads; (4) results from multiple queries can be combined. Which mapping is correct?', ['A. 1 Error-based; 2 Boolean-based; 3 Time-based blind; 4 Union-based','B. 1 Boolean-based; 2 Error-based; 3 Union-based; 4 Time-based blind','C. 1 Time-based blind; 2 Union-based; 3 Error-based; 4 Boolean-based','D. 1 Union-based; 2 Time-based blind; 3 Boolean-based; 4 Error-based'], 'A', 'Errors reveal data through error-based injection; true/false page changes are Boolean-based; a conditional delay is time-based blind; combining result sets uses UNION.'),
("The DVWA SQL Injection (Blind) page says 'User ID exists in the database' for 1' AND 1=1-- - and 'User ID does not exist in the database' for 1' AND 1=2-- -. What does this demonstrate?", ['The application is blocking SQL keywords using a blacklist','The input field requires only numeric values to work correctly','The application leaks information through Boolean-based Blind SQL injection response behavior','The query is failing due to incorrect table names in the database'], 'C', 'The two conditions differ only in truth value. The change in response reveals a one-bit signal that can be used to infer data without directly displaying it.'),
("The payload 1' AND LENGTH(database()) > 5-- - produces the same positive/TRUE DVWA response. What information has been extracted?", ['The first table name in the database starts with the letter “u”',"The database name's length is greater than 5 characters, confirmed through a TRUE/FALSE response",'The database user has admin-level privileges','The number of tables in the database is greater than 5'], 'B', 'A TRUE response to LENGTH(database()) > 5 means the current database name contains at least six characters. It says nothing about table names or privileges.'),
("Boolean-based tests show: LENGTH(database()) > 3 is TRUE; LENGTH(database()) > 6 is FALSE; SUBSTRING(database(),1,1) = 'd' is TRUE; ASCII(SUBSTRING(database(),2,1)) > 110 is TRUE. Which interpretation is MOST accurate?", ["The database name is exactly 6 characters long and begins with a letter greater than 'd'","The database name length is between 4 and 6 characters, starts with 'd', and the second character has an ASCII value greater than 110",'The database uses encrypted table names, and the responses do not indicate length or characters','The database name is shorter than 3 characters, but DVWA forces TRUE responses for substring functions'], 'B', 'Greater than 3 and not greater than 6 bounds the length to 4–6. The substring test fixes the first character as d; the ASCII test places the second character above code point 110.'),
("Payload: 1' AND UPDATEXML(1, CONCAT(0x7e,(SELECT database()),0x7e), 1)-- -. An XML parsing error shows the database name between ~ characters. Why?", ['UPDATEXML automatically logs all database names to assist with debugging','The CONCAT output becomes a valid XPath expression that MySQL prints intentionally','UPDATEXML expects a valid XPath string, but the injected data creates an invalid XPath; MySQL throws an error and echoes the attacker-controlled content, exposing the database name','The error occurs because UPDATEXML can only accept numeric parameters'], 'C', 'CONCAT builds an invalid XPath expression containing the database name. The database error echoes part of that expression. This is error-based extraction, not an intentional database-name logging feature.'),
("Payload: 1' AND EXTRACTVALUE(1, CONCAT(0x7e,(SELECT user()),0x7e))-- -. An XPath error contains the current database user. Why?", ['EXTRACTVALUE always prints database user names when XPath parsing fails','The injected user() output breaks the XPath syntax, causing MySQL to include the attacker-controlled value inside the error message','The user() function overrides the XML parser and dumps full user credentials','CONCAT can only handle text data, so MySQL converts the username into an error'], 'B', 'The username is inserted into an invalid XPath expression. The resulting parser error reflects that expression; the user() function itself does not dump credentials.'),
("Image question: In an authorized DVWA lab, the payload 1' AND IF(LENGTH(database()) > 3, SLEEP(5), 0) -- - repeatedly adds about five seconds with no visible content change. What is the best interpretation?", ['The database name is exactly 5 characters long','The database name is longer than 3 characters, inferred using time-based blind SQL injection','The database contains more than 3 tables','The database username has been displayed'], 'B', 'The IF expression sleeps only when LENGTH(database()) > 3 is TRUE. A repeatable delay supports the inference that the name is longer than three characters. The exact length and username are not revealed.'),
("During a DVWA test, an EXTRACTVALUE payload produces an XPath error containing ~dvwa~. A second payload, IF(ASCII(SUBSTRING(database(),2,1)) > 110, SLEEP(5), 0), repeatedly adds five seconds without displaying data. Which interpretation is MOST accurate?", ['Both payloads reveal the complete database name through errors.','Payload 1 reveals the database name through an error; Payload 2 indicates that the second character’s ASCII value exceeds 110 through a delay.','Payload 1 is Boolean-based blind; Payload 2 proves the database name has five characters.','Payload 2 proves the second character is exactly ‘v’.'], 'B', 'The first payload causes visible error-based disclosure. The second gives only a timing signal for the predicate ASCII(second character) > 110; it does not, by itself, identify that character exactly.'),
("Image question: Three DVWA payloads produce (1) an XPath error containing ~dvwa~, (2) extra database and user rows via UNION SELECT, and (3) a repeatable conditional five-second delay. Which techniques are used, respectively?", ['Error-based → UNION-based → Time-based blind','UNION-based → Error-based → Boolean-based blind','Error-based → Time-based blind → UNION-based','Boolean-based blind → UNION-based → Error-based'], 'A', 'An echoed XPath error is error-based extraction; UNION SELECT appends result rows; a conditional SLEEP with no visible output is time-based blind inference.'),
("Image question: In a DVWA challenge, Test 1 uses AND 1=2 UNION SELECT to show database/user rows; Test 2 shows an XPath error; Test 3 suppresses visible output but gives a conditional delay; Test 4 sends a DNS marker to a lab-controlled domain. Which interpretation explains all four?", ['Test 1 is Boolean-based blind; Test 2 is error-based; Test 3 proves SQL injection is fixed; Test 4 is in-band.','Tests 1 and 2 are in-band UNION-based and error-based extraction; Test 3 is time-based blind inference; Test 4 uses an out-of-band channel.','Test 1 returns no rows because AND 1=2 cancels the UNION; Test 2 is out-of-band; Tests 3 and 4 are time-based blind.','Tests 1 and 2 are out-of-band because the database performs the queries; Test 3 is Boolean-based content inference; Test 4 is UNION-based.'], 'B', 'UNION returns visible rows even when the original SELECT yields none. The XPath error is visible in-band feedback; the delay is a blind timing channel; the DNS callback is a separate out-of-band channel.'),
]

NAVY=(0.045,0.09,0.17); BLUE=(0.08,0.29,0.57); CYAN=(0.13,0.64,0.71); PALE=(0.93,0.97,0.98); INK=(0.12,0.17,0.23); MUTED=(0.37,0.43,0.50); WHITE=(1,1,1); GREEN=(0.10,0.42,0.32)
FONT = r'C:\Windows\Fonts\arial.ttf'; BOLD=r'C:\Windows\Fonts\arialbd.ttf'
doc=fitz.open()

def font(page):
    page.insert_font(fontname='Arial',fontfile=FONT)
    page.insert_font(fontname='ArialB',fontfile=BOLD)

def txt(page,x,y,s,size=10,color=INK,bold=False):
    page.insert_text((x,y),str(s),fontname='ArialB' if bold else 'Arial',fontsize=size,color=color)

def wrap(s,width,size,bold=False):
    f=fitz.Font(fontfile=BOLD if bold else FONT)
    result=[]
    for para in str(s).split('\n'):
        if not para.strip(): result.append(''); continue
        words=para.split(); line=''
        for w in words:
            new=(line+' '+w).strip()
            if f.text_length(new,fontsize=size)<=width: line=new
            else:
                if line: result.append(line)
                line=w
        if line: result.append(line)
    return result

def lines(page,x,y,s,width,size=10,leading=None,color=INK,bold=False):
    leading=leading or size*1.37
    for line in wrap(s,width,size,bold):
        if line: txt(page,x,y,line,size,color,bold)
        y+=leading
    return y

def page_base(label=None,num=None):
    p=doc.new_page(width=612,height=792); font(p)
    p.draw_rect(fitz.Rect(0,0,612,792),color=None,fill=WHITE)
    p.draw_rect(fitz.Rect(0,0,612,8),color=None,fill=CYAN)
    p.draw_line((42,750),(570,750),color=(0.83,0.87,0.91),width=.8)
    txt(p,42,766,'HTTP  /  WEB SECURITY  /  SQL INJECTION',7.5,MUTED,True)
    if num is not None: txt(p,546,766,f'{num:02d}',8,MUTED,True)
    if label: txt(p,42,34,label.upper(),8,BLUE,True)
    return p

# Cover
p=page_base()
p.draw_rect(fitz.Rect(0,8,612,530),color=None,fill=NAVY)
p.draw_rect(fitz.Rect(42,92,122,98),color=None,fill=CYAN)
txt(p,42,74,'INTERACTIVE STUDY GUIDE',9,(0.60,0.84,0.88),True)
txt(p,42,159,'HTTP BASICS',28,WHITE,True)
txt(p,42,197,'& SQL INJECTION',28,WHITE,True)
txt(p,42,248,'23 questions  •  verified answers  •  concise reasoning',11,(0.80,0.88,0.94))
txt(p,42,281,'Includes the three original image-only questions.',10,(0.80,0.88,0.94))
txt(p,42,584,'HOW TO USE',10,BLUE,True)
lines(p,42,607,'Select a question from the clickable answer map on the next page, or use your PDF viewer’s bookmarks. Each page shows the original choices, the best answer, and the reason. The source form is linked here for comparison.',525,10.5,15.5)
p.insert_link({'kind':fitz.LINK_URI,'from':fitz.Rect(42,358,333,386),'uri':FORM})
p.draw_rect(fitz.Rect(42,358,333,386),color=CYAN,fill=CYAN,overlay=False)
txt(p,54,377,'OPEN THE ORIGINAL GOOGLE FORM  ↗',9,NAVY,True)
txt(p,42,718,'Self-study copy  •  12 December 2026',8,MUTED)

# Answer map: two pages for spacious links.
for start,end in [(1,13),(14,23)]:
    p=page_base('Quick answer map')
    txt(p,42,77,'Answer map',22,NAVY,True)
    lines(p,42,103,'Click any row to jump to its question and explanation.',520,10,color=MUTED)
    y=137
    for n in range(start,end+1):
        stem=Q[n-1][0]
        short=stem if len(stem)<81 else stem[:78].rstrip()+'…'
        bg=PALE if n%2 else (0.97,0.98,1)
        p.draw_rect(fitz.Rect(42,y-15,570,y+27),color=None,fill=bg)
        txt(p,53,y+1,f'{n:02d}',10,BLUE,True)
        lines(p,83,y-1,short,418,8.6,11.1)
        txt(p,538,y+3,Q[n-1][2],12,GREEN,True)
        y+=45

# Question pages
for n,(stem,opts,answer,why) in enumerate(Q,1):
    p=page_base('Question / '+('HTTP foundations' if n<=8 else 'Web security' if n<=11 else 'SQL injection'),n)
    p.draw_rect(fitz.Rect(42,52,570,83),color=None,fill=NAVY)
    txt(p,55,72,f'QUESTION {n:02d} / 23',10,WHITE,True)
    txt(p,446,72,'SELF-CHECK',8,(0.67,0.85,0.89),True)
    is_image=n in IMAGES
    # Prompts vary in length; reduce font for dense case descriptions.
    psize=11 if len(stem)<250 else 10 if len(stem)<420 else 9.2
    y=lines(p,47,111,stem,518,psize,psize*1.38,INK,True)+12
    if is_image:
        image=IMAGES[n]
        if image.exists():
            pix=fitz.Pixmap(str(image)); iw,ih=pix.width,pix.height
            height=220 if n==23 else 195
            width=height*iw/ih
            if width>420: width=420; height=width*ih/iw
            x=(612-width)/2
            p.insert_image(fitz.Rect(x,y,x+width,y+height),filename=str(image),keep_proportion=True)
            y+=height+12
    option_size=9.5 if max(len(x) for x in opts)<95 else 8.8
    for j,opt in enumerate(opts):
        optlines=wrap(opt,463,option_size)
        h=max(25,9+len(optlines)*option_size*1.26)
        p.draw_rect(fitz.Rect(46,y-5,566,y+h-5),color=(0.87,0.90,0.93),fill=(0.976,0.985,0.992),width=.5)
        txt(p,56,y+12,'ABCD'[j]+'.',option_size,BLUE,True)
        lines(p,84,y+12,opt,470,option_size,option_size*1.26)
        y+=h+5
    y+=10
    answer_text=f'BEST ANSWER  {answer} — {opts["ABCD".index(answer)]}'
    # Compact the answer card on unusually dense pages.
    why_size=9.1 if y<630 else 8.5
    answer_lines=wrap(answer_text,491,9.3,True)
    reason_lines=wrap(why,491,why_size)
    card_h=21+len(answer_lines)*12+len(reason_lines)*why_size*1.35+11
    if y+card_h>737:
        # Add a continuation page, preserving full source text without clipping.
        p2=page_base('Answer / continued',n)
        p2.draw_rect(fitz.Rect(42,52,570,83),color=None,fill=NAVY)
        txt(p2,55,72,f'QUESTION {n:02d} / ANSWER',10,WHITE,True)
        p=p2; y=104
    p.draw_rect(fitz.Rect(42,y-6,570,y+card_h),color=(0.60,0.77,0.71),fill=(0.92,0.97,0.95),width=.8)
    yy=lines(p,55,y+12,answer_text,491,9.3,12,GREEN,True)+9
    lines(p,55,yy,why,491,why_size,why_size*1.35)
    # destination links inserted after all pages are assembled

# Sources and interpretation notes
p=page_base('References and notes')
txt(p,42,78,'Sources & reading notes',22,NAVY,True)
notes=[
('MDN: HTTP messages','https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Messages'),
('MDN: HTTP overview','https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview'),
('MDN: Accept header','https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept'),
('MDN: Mixed content','https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Mixed_content'),
('OWASP: SQL injection testing','https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/07-Input_Validation_Testing/05-Testing_for_SQL_Injection'),
('OWASP: Blind SQL injection','https://owasp.org/www-community/attacks/Blind_SQL_Injection'),
('RFC 9110: HTTP semantics','https://www.rfc-editor.org/rfc/rfc9110'),
]
y=118
for title,url in notes:
    txt(p,50,y,title,10,BLUE,True)
    p.insert_link({'kind':fitz.LINK_URI,'from':fitz.Rect(45,y-12,550,y+5),'uri':url})
    y+=35
txt(p,42,y+28,'Important precision',11,NAVY,True)
lines(p,42,y+52,'The answer for “URL always part of a request” follows the quiz’s wording. In HTTP protocol terms, the request identifies a target resource; it need not transmit a full absolute URL. POST is the intended sensitive-form method, but confidentiality still requires HTTPS. SQL injection examples are interpreted only in the authorized DVWA training context.',520,9.8,14)
txt(p,42,696,'Original form and image prompts were checked on 12 December 2026.',8,MUTED)

# Clickable answer-map navigation after exact page positions are known.
question_pages={}
for i,page in enumerate(doc):
    text=page.get_text()
    for n in range(1,24):
        if f'QUESTION {n:02d} / 23' in text: question_pages[n]=i
for mi,(start,end) in enumerate([(1,13),(14,23)],1):
    p=doc[mi]; y=137
    for n in range(start,end+1):
        p.insert_link({'kind':fitz.LINK_GOTO,'from':fitz.Rect(42,y-15,570,y+27),'page':question_pages[n]})
        y+=45
for n,page_i in question_pages.items():
    p=doc[page_i]
    p.insert_link({'kind':fitz.LINK_GOTO,'from':fitz.Rect(424,51,570,84),'page':1 if n<=13 else 2})
toc=[[1,'Start here',1],[1,'Answer map',2],[1,'HTTP foundations',question_pages[1]+1],[1,'Web security',question_pages[9]+1],[1,'SQL injection',question_pages[12]+1]]
toc += [[2,f'Question {n:02d} — {Q[n-1][2]}',question_pages[n]+1] for n in range(1,24)]
toc += [[1,'References',len(doc)]]
doc.set_toc(toc)
doc.set_metadata({'title':'HTTP Basics & SQL Injection — Interactive Quiz Answer Guide','author':'Study guide prepared from the supplied Google Form','subject':'23 MCQs with verified answers and explanations','keywords':'HTTP, web security, SQL injection, DVWA, interactive quiz'})
doc.save(str(OUT),garbage=4,deflate=True)
print(f'{OUT}\n{len(doc)} pages; {len(Q)} questions; {len(question_pages)} linked question destinations')
