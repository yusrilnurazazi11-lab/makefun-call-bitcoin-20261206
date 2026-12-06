from pathlib import Path

CALL = "45058.25"


def output_dir() -> Path:
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    (output_dir() / "entry.txt").write_text(CALL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
