import GDReq
import textwrap

# Config
page = 1
minPercent = 0
maxPercent = 100
levelID = 151712436
boxWidth = 65

r = GDReq.getGJComments21(levelID=levelID, page=page, mode=0)
p = GDReq.Parse.getGJComments21(r)

for comment in p["comments"]:
    percent = comment["content"]["percent"]

    if not minPercent <= percent <= maxPercent:
        continue

    username = comment["sender"]["userName"]
    message = comment["content"]["comment"]
    likes = comment["content"]["likes"]
    age = comment["content"]["age"]
    messageID = comment["content"]["messageID"]

    innerWidth = boxWidth - 2
    header = f" {username} [{percent}%]"
    likesText = f"[{likes}] "
    header = header.ljust(innerWidth - len(likesText)) + likesText

    messageWidth = innerWidth - 2
    wrappedMessage = textwrap.wrap(
        message,
        width=messageWidth,
        break_long_words=True,
        break_on_hyphens=False
    ) or [""]

    ageText = f"[{age} ago] "
    messageIDText = f"[{messageID}] "

    print()
    print(" " + "-" * (boxWidth - 2))
    print("|" + header[:innerWidth].ljust(innerWidth) + "|")
    print("|" + " " * innerWidth + "|")

    for line in wrappedMessage:
        print("| " + line.ljust(messageWidth) + " |")

    print("|" + (messageIDText + ageText).rjust(innerWidth) + "|")
    print(" " + "-" * (boxWidth - 2))

input()