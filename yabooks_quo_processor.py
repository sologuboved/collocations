from helpers import CsvWriter, read_csv


def main(src_fname, color, target_fname=None):
    rows = list()
    for row in read_csv(src_fname, as_dict=True, has_headers=True):
        if row['color'] == color:
            rows.append([row['content'], row['comment']])
    if target_fname:
        with CsvWriter(target_fname) as writer:
            writer.bulk(rows)
    else:
        for row in rows:
            print("{},{}".format(*row))


if __name__ == '__main__':
    main(
        'quotes-l-amour-et-l-occident.csv',
        color='green',
        target_fname='quotes-l-amour-et-l-occident_processed.csv'
    )
