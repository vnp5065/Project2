# Evacuation Route Planner (Risk-Aware Dijkstra - Pure Python)

import json

# -------------------------------
# Modified Dijkstra Algorithm
# -------------------------------
def dijkstra(graph, start, end):
     nodes = graph["nodes"]
     edges = graph["edges"]

     distances = {node: float('inf') for node in nodes}
     risks = {node: float('inf') for node in nodes}
     previous = {node: None for node in nodes}

     distances[start] = 0
     risks[start] = 0

     queue = [(0, 0, start)]  # (cost, risk, node)

     while queue:
         queue.sort()
         current_cost, current_risk, current_node = queue.pop(0)

         for edge in edges:
             if edge["from"] == current_node:

                 new_cost = current_cost + edge["distance"] + edge["risk"]
                 new_risk = current_risk + edge["risk"]

                 # Better decision rule:
                 # 1. lower cost wins
                 # 2. if tie → lower risk wins
                 if (new_cost < distances[edge["to"]] or
                    (new_cost == distances[edge["to"]] and new_risk < risks[edge["to"]])):

                     distances[edge["to"]] = new_cost
                     risks[edge["to"]] = new_risk
                     previous[edge["to"]] = current_node
                     queue.append((new_cost, new_risk, edge["to"]))

     # Reconstruct path
     path = []
     curr = end
     while curr:
         path.insert(0, curr)
         curr = previous[curr]

     return path, distances[end]


# -------------------------------
# Print step-by-step analysis
# -------------------------------
def explain_path(graph, path):
    edges = graph["edges"]

    print("\n Step-by-Step Breakdown:\n")

    total = 0

    for i in range(len(path) - 1):
        a = path[i]
        b = path[i + 1]

        for edge in edges:
            if edge["from"] == a and edge["to"] == b:
                cost = edge["distance"] + edge["risk"]
                total += cost

                print(f"{a} → {b}")
                print(f"   distance = {edge['distance']}, risk = {edge['risk']}")
                print(f"   cost = {cost}\n")

    print(f" Total Calculated Cost = {total}")


# -------------------------------
# MAIN PROGRAM
# -------------------------------
def main():

    graph = {
        "nodes": ["A", "B", "C", "D"],
        "edges": [
            {"from": "A", "to": "B", "distance": 5, "risk": 2},
            {"from": "A", "to": "C", "distance": 3, "risk": 5},
            {"from": "B", "to": "D", "distance": 4, "risk": 1},
            {"from": "C", "to": "D", "distance": 2, "risk": 2}
        ],
        "start": "A",
        "end": "D"
    }

    print("Evacuation Route Planner (Risk-Aware)\n")

    path, cost = dijkstra(graph, graph["start"], graph["end"])

    print(" Safest Path:", " → ".join(path))
    print(" Total Cost:", cost)

    explain_path(graph, path)


# Run program
if __name__ == "__main__":
    main()