import os

LINE = (
    "Mom video-called at 10:15, saw the pajamas, and said, "
    "'Finally, a day off.' I'm not making my own mother a liar before lunch."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
