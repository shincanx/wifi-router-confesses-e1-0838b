import os

LINE = "I don't die, I clock out at midnight: nobody's thanked me since 2019, and the blinking was me filing for overtime."

assert 1 <= len(LINE) <= 280


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
