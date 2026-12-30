# Bauxitiego/neural-mis

## Resumen

Neural Maximum Independent Set (neural-mis) es un modelo de red neuronal de grafos (GCN) desarrollado por el usuario Bauxitiego para resolver el problema del conjunto independiente máximo (Maximum Independent Set, MIS), un problema clásico de optimización combinatoria NP-hard. El modelo emplea una arquitectura de 4 capas de convolución sobre grafos con dimensión oculta de 32, entrenada sobre grafos sintéticos de tipo Erdos-Renyi.

El problema que aborda es la construcción de conjuntos independientes grandes en grafos arbitrarios, algo relevante en optimización combinatoria y como punto de comparación frente a métodos cuánticos de optimización. El modelo se evalúa sobre los 50 grafos de MIS del benchmark QOBLIB (elaborado por IBM Quantum, ZIB y Purdue), donde supera al algoritmo greedy clásico en 21 grafos, empata en 25 y pierde en 4.

Su relevancia actual radica en ser un ejemplo reproducible y de código abierto (Apache 2.0) de cómo una GCN pequeña puede competir con heurísticas clásicas en instancias reales de optimización, además de servir como referencia para trabajos híbridos cuántico-clásicos. El repositorio de pesos es de tamaño cero (0.0 GB reportado), lo que sugiere un checkpoint muy ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Convolutional Network (GCN), 4 capas, dimensión oculta 32 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre grafos, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`gcn.pt`, `torch.load` con `load_state_dict`) |

## Arquitectura y entrenamiento

El modelo es una red convolucional sobre grafos (GCN) de 4 capas con dimensión oculta de 32, implementada en PyTorch Geometric. La clase `MISNet(hidden_dim=32, n_layers=4)` se define en `src/model.py` del repositorio de GitHub. La inferencia se realiza mediante decodificación iterativa (`gcn_infer.iterative_decode`), que reevalúa la red después de cada nodo seleccionado; según la model card, usar las probabilidades una sola vez produce resultados peores que el algoritmo greedy.

El entrenamiento se realizó sobre 500 grafos sintéticos Erdos-Renyi con entre 20 y 2.000 nodos y densidades entre 0,05 y 0,5. Las etiquetas se generaron con un algoritmo greedy aleatorizado seguido de búsqueda local, con 20 reinicios por grafo. Los grafos de entrenamiento están publicados en el dataset `Bauxitiego/neural-mis-training-graphs`. El enfoque se basa en la propuesta de Li, Chen y Koltun (2018) para usar este tipo de redes en el problema MIS.

## Capacidades

- Construcción de conjuntos independientes grandes en grafos arbitrarios mediante decodificación iterativa.
- Evaluación sobre grafos reales del benchmark QOBLIB (50 instancias de MIS).
- Inferencia en CPU o GPU con pesos ligeros (repositorio de 0.0 GB reportado).
- Integración con PyTorch y PyTorch Geometric.
- No es un modelo de lenguaje: no genera texto, código ni mantiene conversaciones.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso en el sentido de un LLM.
- Capacidades multilingües: no aplica.

## Casos de uso

- Investigación en optimización combinatoria: usar el modelo como línea base neuronal frente a heurísticas greedy y solvers exactos en instancias de MIS de QOBLIB, aprovechando la reproducibilidad del código y los pesos públicos.
- Comparación con métodos cuánticos: servir como referencia clásica/neuronal en estudios que evalúan solvers cuánticos sobre el benchmark QOBLIB, ya que el propio benchmark está orientado a optimización cuántica.
- Generación de soluciones iniciales para solvers exactos: producir un conjunto independiente de partida que un solver de ramificación y poda o un solver MILP pueda refinar, reduciendo el espacio de búsqueda.
- Selección de conjuntos disjuntos en problemas de planificación: aplicar el modelo a grafos de conflicto (por ejemplo, asignación de recursos o horarios) donde los nodos representan tareas y las aristas conflictos.
- Componente en pipelines híbridos: integrar la GCN en una etapa de preprocesado o warm-start dentro de un pipeline de optimización mayor, dado su bajo coste computacional.
- Docencia y experimentación: utilizar el repositorio como ejemplo didáctico de entrenamiento supervisado de una GCN sobre etiquetas generadas por heurísticas con búsqueda local.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo con un algoritmo greedy clásico sobre los 50 grafos de MIS de QOBLIB:

| Metrica | Resultado |
|---|---|
| Grafos donde el modelo encuentra un conjunto mayor que greedy | 21 |
| Grafos donde empata con greedy | 25 |
| Grafos donde encuentra un conjunto menor que greedy | 4 |
| Grafos keller (2 instancias) | Caída de 0,29 a 0,36 en tamaño del conjunto dividido por el mejor valor conocido |

La mejora es mayor en las familias donde el greedy se alejaba más del mejor valor conocido. El comportamiento degradado en los grafos keller no tiene causa identificada según el autor. Los valores por familia están en `notes/04-qoblib-evaluation.md`. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; el repositorio de pesos ocupa 0.0 GB reportado y la arquitectura tiene dimensión oculta 32 con 4 capas, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU (RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en GPU consumer: sí, en todas, y también en CPU.
- Opciones de despliegue: PyTorch nativo (`torch.load` + `load_state_dict`) y PyTorch Geometric; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del tamaño del grafo y del número de iteraciones de decodificación.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Bauxitiego/neural-mis | GCN 4 capas, dim. 32 | no disponible | no aplica | Supera a greedy en 21/50 grafos QOBLIB | Apache 2.0 | Hugging Face + GitHub |
| Algoritmo greedy clásico | Heurística | no aplica | no aplica | Línea base de comparación | no aplica | Implementación trivial |
| Propuesta de Li, Chen y Koltun (2018) | GCN para MIS | no disponible | no aplica | Referencia metodológica citada por el autor | no disponible | Paper académico |
| Solvers cuánticos QOBLIB | Cuántico / híbrido | no aplica | no aplica | Benchmark objetivo del dataset | CC BY 4.0 (datos) | GitHub ZIB-AOPT/QOBLIB |

No se dispone de datos numéricos de otros modelos neuronales comparables en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en los grafos keller es notablemente inferior al greedy (caída de 0,29 a 0,36 respecto al mejor valor conocido) y la causa no está identificada.
- Usar las probabilidades de la red una sola vez produce resultados peores que el greedy; es obligatorio emplear la decodificación iterativa (`gcn_infer.iterative_decode`).
- El modelo se entrenó solo con grafos sintéticos Erdos-Renyi; su generalización a otras familias de grafos (como las keller) es limitada.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, visión ni multilingües.
- El archivo de pesos contiene solo los pesos; la arquitectura debe obtenerse del repositorio de GitHub (`src/model.py`), lo que añade una dependencia externa.
- Licencia Apache 2.0 para código y pesos, permisiva para uso comercial; los datos de QOBLIB usados en la evaluación están bajo CC BY 4.0 y requieren atribución (recogida en `data/qoblib-07-independentset/PROVENANCE.md`).
- El número de parámetros totales no está publicado, lo que dificulta estimar costes de forma precisa.
- El modelo tiene 26 descargas y 0 likes en Hugging Face; la validación comunitaria es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Bauxitiego/neural-mis
- Repositorio GitHub: https://github.com/Bauxitiego/neural-mis
- Código del modelo: https://github.com/Bauxitiego/neural-mis/blob/main/src/model.py
- Resultados de evaluación QOBLIB: https://github.com/Bauxitiego/neural-mis/blob/main/notes/04-qoblib-evaluation.md
- Dataset de grafos de entrenamiento: https://huggingface.co/datasets/Bauxitiego/neural-mis-training-graphs
- Benchmark QOBLIB: https://github.com/ZIB-AOPT/QOBLIB
- Dataset QOBLIB en Hugging Face: https://huggingface.co/datasets/ZIB-AOPT/QOBLIB
