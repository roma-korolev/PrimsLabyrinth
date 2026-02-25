import random

class Edge:
    """Класс, хранящий ребро, соединяющее клетку матрицы [parent_i][parent_j] и [cur_i][cur_j]."""

    def __init__(self, parent_i: int, parent_j: int, cur_i: int, cur_j: int):
        """
        Инициализация ребра.
        parent_i: строка родительской клетки
        parent_j: столбец родительской клетки
        cur_i: строка текущей клетки
        cur_j: столбец текущей клетки
        """

        self.parent_i = parent_i
        self.parent_j = parent_j
        self.cur_i = cur_i
        self.cur_j = cur_j

a, b = map(int, input().split())
labyrinth = []
for i in range(a + 2):  # Заполняем лабиринт стенами (1) и перекрёстками (0)
    temp = []
    for j in range(b + 2):
        if i % 2 == 1 and j % 2 == 1:
            temp.append(0)
        else:
            temp.append(1)
    labyrinth.append(temp)

visited = []  # Матрица, хранящая была ли клетка [i][j] уже посещена алгоритмом
for i in range(a + 2):
    temp = []
    for j in range(b + 2):
        temp.append(False)
    visited.append(temp)

visited[1][1] = True  # Начинаем с вершины 1,1
front = []  # Массив, в котором будут храниться все обрабатываемые рёбра
if 3 < b + 2:
    front.append(Edge(1, 1, 1, 3))  # По возможности добавляем соседа клетки 1, 1 справа
if 3 < a + 2:
    front.append(Edge(1, 1, 3, 1))  # По возможности добавляем соседа клетки 1, 1 снизу

while len(front) != 0:
    random_edge_index = random.randint(0, len(front) - 1)  # Выбираем случайное ребро из списка обрабатываемых рёбер
    # Для лучшей асимптотики меняем местами выбранное и последнее ребро
    front[random_edge_index], front[len(front) - 1] = front[len(front) - 1], front[random_edge_index]
    current_edge: Edge = front[len(front) - 1]   # Запоминаем выбранное ребро
    front.pop()  # Удаляем выбранное ребро из списка обрабатываемых рёбер
    if visited[current_edge.cur_i][current_edge.cur_j]:  # Если вершина уже посещена, заканчиваем обработку этого ребра
        continue
    visited[current_edge.cur_i][current_edge.cur_j] = True  # Отмечаем вершину как посещённую
    # Соединяем вершину с её родителем
    if current_edge.parent_i > current_edge.cur_i:
        labyrinth[current_edge.cur_i + 1][current_edge.cur_j] = 0
    elif current_edge.parent_i < current_edge.cur_i:
        labyrinth[current_edge.cur_i - 1][current_edge.cur_j] = 0
    elif current_edge.parent_j > current_edge.cur_j:
        labyrinth[current_edge.cur_i][current_edge.cur_j + 1] = 0
    else:
        labyrinth[current_edge.cur_i][current_edge.cur_j - 1] = 0
    # Если вершина находится в необрабатываемой зоне, заканчиваем обработку ребра
    if current_edge.cur_i == 0 or current_edge.cur_i == a + 1:
        continue
    if current_edge.cur_j == 0 or current_edge.cur_j == b + 1:
        continue
    # Добавляем в список обрабатываемых рёбер рёбра, ведущие к не посещённым соседям вершины
    if current_edge.cur_i + 2 < a + 2 and not visited[current_edge.cur_i + 2][current_edge.cur_j]:
        front.append(Edge(current_edge.cur_i, current_edge.cur_j, current_edge.cur_i + 2, current_edge.cur_j))
    if current_edge.cur_i - 2 >= 0 and not visited[current_edge.cur_i - 2][current_edge.cur_j]:
        front.append(Edge(current_edge.cur_i, current_edge.cur_j, current_edge.cur_i - 2, current_edge.cur_j))
    if current_edge.cur_j + 2 < b + 2 and not visited[current_edge.cur_i][current_edge.cur_j + 2]:
        front.append(Edge(current_edge.cur_i, current_edge.cur_j, current_edge.cur_i, current_edge.cur_j + 2))
    if current_edge.cur_j - 2 >= 0 and not visited[current_edge.cur_i][current_edge.cur_j - 2]:
        front.append(Edge(current_edge.cur_i, current_edge.cur_j, current_edge.cur_i, current_edge.cur_j - 2))

for i in range(1, a + 1):  # Выводим обрабатываемую зону
    for j in range(1, b + 1):
        print(labyrinth[i][j], end="")
    print()
