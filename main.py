import os

LINE = "I remembered your birthday three times yesterday — in the shower, staring at the group chat, and at 11:57pm — I just forgot that silently remembering doesn't count."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
