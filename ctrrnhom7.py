# ===================== NHẬP ĐỒ THỊ =====================
def input_graph():
    n = int(input("Số cạnh: "))
    graph = {}

    for _ in range(n):
        u, v = input("Cạnh (u v): ").split()
        graph.setdefault(u, []).append(v)
        graph.setdefault(v, []).append(u)

    return graph


# ===================== BFS =====================
def bfs(graph, start):
    visited = set()
    queue = [start]

    while queue:
        u = queue.pop(0)
        if u not in visited:
            print(u, end=" ")
            visited.add(u)
            queue.extend(graph[u])
    print()


# ===================== DFS =====================
def dfs(graph, u, visited):
    if u not in visited:
        print(u, end=" ")
        visited.add(u)
        for v in graph[u]:
            dfs(graph, v, visited)


# ===================== SHORTEST PATH =====================
def shortest_path(graph, start, end):
    from collections import deque
    queue = deque([(start, [start])])
    visited = set()

    while queue:
        node, path = queue.popleft()
        if node == end:
            return path

        if node not in visited:
            visited.add(node)
            for v in graph[node]:
                queue.append((v, path + [v]))


# ===================== BIPARTITE =====================
def is_bipartite(graph):
    color = {}

    for node in graph:
        if node not in color:
            queue = [node]
            color[node] = 0

            while queue:
                u = queue.pop(0)
                for v in graph[u]:
                    if v not in color:
                        color[v] = 1 - color[u]
                        queue.append(v)
                    elif color[v] == color[u]:
                        return False
    return True


# ===================== PRIM =====================
def prim(graph, start):
    visited = {start}
    edges = []
    mst = []

    for v in graph[start]:
        w = int(input(f"Weight {start}-{v}: "))
        edges.append((start, v, w))

    while edges:
        edges.sort(key=lambda x: x[2])
        u, v, w = edges.pop(0)

        if v not in visited:
            visited.add(v)
            mst.append((u, v, w))

            for next_v in graph[v]:
                if next_v not in visited:
                    w = int(input(f"Weight {v}-{next_v}: "))
                    edges.append((v, next_v, w))

    return mst


# ===================== KRUSKAL =====================
def find(parent, x):
    if parent[x] != x:
        parent[x] = find(parent, parent[x])
    return parent[x]

def union(parent, rank, x, y):
    x = find(parent, x)
    y = find(parent, y)

    if x != y:
        if rank[x] > rank[y]:
            parent[y] = x
        else:
            parent[x] = y
            if rank[x] == rank[y]:
                rank[y] += 1

def kruskal(graph):
    edges = []

    for u in graph:
        for v in graph[u]:
            if (v, u) not in [(e[0], e[1]) for e in edges]:
                w = int(input(f"Weight {u}-{v}: "))
                edges.append((u, v, w))

    parent = {u: u for u in graph}
    rank = {u: 0 for u in graph}

    edges.sort(key=lambda x: x[2])
    mst = []

    for u, v, w in edges:
        if find(parent, u) != find(parent, v):
            union(parent, rank, u, v)
            mst.append((u, v, w))

    return mst


# ===================== FORD-FULKERSON =====================
def ford_fulkerson(graph, source, sink):
    from collections import deque

    residual = {u: dict(v) for u, v in graph.items()}
    parent = {}
    max_flow = 0

    def bfs():
        visited = set()
        queue = deque([source])

        while queue:
            u = queue.popleft()
            for v in residual[u]:
                if v not in visited and residual[u][v] > 0:
                    visited.add(v)
                    parent[v] = u
                    queue.append(v)
                    if v == sink:
                        return True
        return False

    while bfs():
        path_flow = float('inf')
        v = sink

        while v != source:
            u = parent[v]
            path_flow = min(path_flow, residual[u][v])
            v = u

        v = sink
        while v != source:
            u = parent[v]
            residual[u][v] -= path_flow
            residual[v].setdefault(u, 0)
            residual[v][u] += path_flow
            v = u

        max_flow += path_flow

    return max_flow


# ===================== HIERHOLZER =====================
def hierholzer(graph, start):
    g = {u: list(v) for u, v in graph.items()}
    stack = [start]
    path = []

    while stack:
        u = stack[-1]
        if g[u]:
            v = g[u].pop()
            g[v].remove(u)
            stack.append(v)
        else:
            path.append(stack.pop())

    return path[::-1]
# ===================== FLEURY =====================
def remove_edge(graph, u, v):
    graph[u].remove(v)
    graph[v].remove(u)

def fleury(graph, start):
    g = {u: list(v) for u, v in graph.items()}
    path = []
    u = start

    while g[u]:
        v = g[u][0]
        path.append((u, v))
        remove_edge(g, u, v)
        u = v
    return path
# ===================== Vẽ đồ thị =====================
def draw_ascii(graph):
    nodes = list(graph.keys())
    n = len(nodes)

    print("\n===== ĐỒ THỊ  =====")

    # In các đỉnh trên 1 hàng
    for u in nodes:
        print(f"{u}", end="   ")
    print()

    for i in range(n):
        for j in range(n):
            if i != j and nodes[j] in graph[nodes[i]]:
                print(f"{nodes[i]} -- {nodes[j]}")

# ===================== Chuyển đổi biểu diễn =====================
def list_to_matrix(graph):
    nodes = list(graph.keys())
    n = len(nodes)
    index = {node: i for i, node in enumerate(nodes)}

    matrix = [[0]*n for _ in range(n)]

    for u in graph:
        for v in graph[u]:
            matrix[index[u]][index[v]] = 1

    return matrix, nodes
def matrix_to_list(matrix, nodes):
    graph = {node: [] for node in nodes}
    n = len(nodes)

    for i in range(n):
        for j in range(n):
            if matrix[i][j] == 1:
                graph[nodes[i]].append(nodes[j])

    return graph

# ===================== MENU =====================
def menu():
    graph = input_graph()

    while True:
        print("\n===== MENU =====")
        print("1. BFS")
        print("2. DFS")
        print("3. Đường đi ngắn nhất")
        print("4. Kiểm tra 2 phía")
        print("5. Prim")
        print("6. Kruskal")
        print("7. Ford-Fulkerson")
        print("8. Euler (Hierholzer or Fleury)")
        print("9. Vẽ đồ thị (Dạng Text )")
        print("10. Chuyển đổi biểu diễn")
        print("0. Thoát")

        choice = input("Chọn: ")

        if choice == "1":
            start = input("Start: ")
            bfs(graph, start)

        elif choice == "2":
            start = input("Start: ")
            dfs(graph, start, set())
            print()

        elif choice == "3":
            s = input("Start: ")
            e = input("End: ")
            print(shortest_path(graph, s, e))

        elif choice == "4":
            print("Bipartite:", is_bipartite(graph))

        elif choice == "5":
            print("MST Prim:", prim(graph, list(graph.keys())[0]))

        elif choice == "6":
            print("MST Kruskal:", kruskal(graph))

        elif choice == "7":
            print("Demo max flow:")
            g = {
                'S': {'A': 10, 'B': 5},
                'A': {'B': 15, 'T': 10},
                'B': {'T': 10},
                'T': {}
            }
            print("Max Flow:", ford_fulkerson(g, 'S', 'T'))

        elif choice == "8":
            print("\n--- EULER ---")
            print("1. Fleury")
            print("2. Hierholzer")
            sub = input("Chọn thuật toán: ")
            start = list(graph.keys())[0]
            if sub == "1":
                print("Fleury:", fleury(graph, start))
            elif sub == "2":
                print("Hierholzer:", hierholzer(graph, start))
        
        elif choice == "9":
            draw_ascii(graph)
        
        elif choice == "10":
            matrix, nodes = list_to_matrix(graph)
            print("\nMa trận kề:")
            for row in matrix:
                print(row)

            new_graph = matrix_to_list(matrix, nodes)

            print("\nDanh sách kề sau khi chuyển lại:")
            print(new_graph)
        elif choice == "0":
            break


menu()