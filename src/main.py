from pathlib import Path


def main() -> None:
    project = "Kafka Streaming"
    print(f"{project} - portfolio project by Salaheddine Abbar")
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)


if __name__ == "__main__":
    main()
