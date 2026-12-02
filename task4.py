"""
Модуль 2, вариант 4.
Седловые точки квадратной матрицы N x N: элементы, которые являются
минимумом в своей строке и одновременно максимумом в своём столбце.
"""


def find_saddle_points(matrix):
    """Возвращает список (значение, строка, столбец) для всех седловых точек."""
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        raise ValueError("Матрица должна быть квадратной (N x N)")

    row_min = [min(row) for row in matrix]
    col_max = [max(matrix[i][j] for i in range(n)) for j in range(n)]

    points = []
    for i in range(n):
        for j in range(n):
            value = matrix[i][j]
            if value == row_min[i] and value == col_max[j]:
                points.append((value, i, j))
    return points


def read_matrix():
    """Ввод матрицы с клавиатуры: сначала N, затем N строк по N чисел."""
    n = int(input("Введите размер матрицы N: "))
    matrix = []
    for i in range(n):
        row = list(map(int, input(f"Строка {i + 1} (через пробел): ").split()))
        matrix.append(row)
    return matrix


def print_result(matrix):
    print("Матрица:")
    for row in matrix:
        print("  ", row)

    points = find_saddle_points(matrix)
    if not points:
        print("Седловых точек нет.")
        return
    print(f"Седловых точек: {len(points)}")
    for value, i, j in points:
        # координаты выводим и с нуля (как в Python), и с единицы (как в математике)
        print(f"  значение {value}, строка {i}, столбец {j} "
              f"(нумерация с 1: строка {i + 1}, столбец {j + 1})")


if __name__ == "__main__":
    # Пример из задания: седловая точка 7 (строка 2, столбец 0)
    example = [[1, 2, 3],
               [4, 5, 6],
               [7, 8, 9]]
    print_result(example)

    print()
    choice = input("Ввести свою матрицу? (y/n): ").strip().lower()
    if choice == "y":
        print()
        print_result(read_matrix())
