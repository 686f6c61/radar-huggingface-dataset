# Ibrahim2005Mohsin/lost-in-the-dark-ariadne

## Resumen

ARiADNE (ONNX) es la red de política del método ARiADNE, publicada por el MARMot Lab de la National University of Singapore en ICRA 2023, convertida a ONNX por un tercero (Ibrahim2005Mohsin) sin reentrenamiento. No es un modelo de lenguaje: es un agente de exploración autónoma que, dado un grafo del mapa ya conocido, decide el siguiente nodo al que desplazarse para cartografiar un laberinto 2D desconocido con el mínimo recorrido posible.

La arquitectura es una red de atención sobre grafos que recibe nodos, máscaras de aristas, el índice del nodo actual y el historial de movimientos, y devuelve log-probabilidades sobre hasta 20 movimientos candidatos. El modelo tiene 1.450.624 parámetros (6,0 MB) y se distribuye como un único fichero `ariadne.onnx`.

Su relevancia es práctica: al estar en ONNX y pesar 6 MB, puede ejecutarse tanto en Python con `onnxruntime` como en navegador, lo que permite reproducir la comparativa de exploradores del proyecto Lost in the Dark sin GPU ni infraestructura de entrenamiento. La licencia es MIT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de atención sobre grafo (graph attention) para política de exploración; entrenada con Soft Actor-Critic |
| Parametros totales | 1.450.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; la entrada es un grafo de `n` nodos con hasta 20 movimientos candidatos por paso |
| Tipos de cuantizacion | no disponible (pesos en float32; el fichero ONNX ocupa 6,0 MB) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (copyright MARMot Lab @ NUS-ME) |
| Formato de pesos | ONNX (`ariadne.onnx`) |

Entradas y salida del grafo ONNX:

| Entrada | Tipo | Forma | Significado |
|---|---|---|---|
| `node_inputs` | float32 | [1, n, 4] | x/640, y/640, utility/50, visited |
| `edge_mask` | float32 | [1, n, n] | 0 donde existe arista, 1 en caso contrario |
| `current_index` | int64 | [1, 1, 1] | nodo del explorador |
| `edge_inputs` | int64 | [1, 1, 20] | nodo del explorador, sus movimientos y ceros |
| `edge_padding_mask` | int64 | [1, 1, 20] | 1 en la posición 0 y en las posiciones no usadas |

Salida: `logp`, float32 de forma [1, 20], con la log-probabilidad de cada movimiento.

## Arquitectura y entrenamiento

ARiADNE utiliza una red de atención sobre el grafo del mapa conocido: cada nodo se codifica con cuatro características (posición normalizada, utilidad y marca de visitado), las aristas se enmascaran con `edge_mask` y la atención agrega información del vecindario para puntuar los movimientos disponibles desde el nodo actual. La política se entrenó con Soft Actor-Critic (SAC), un algoritmo de aprendizaje por refuerzo off-policy, según la información del repositorio y del artículo original.

No se dispone de datos sobre el número de tokens, la composición del dataset ni el uso de RLHF o DPO, porque no es un modelo de lenguaje. El autor del repositorio indica explícitamente que no ha reentrenado el modelo: solo ha convertido a ONNX la red de política liberada por los autores del artículo (MARMot Lab). El proyecto Lost in the Dark aporta un simulador propio que construye el grafo a partir del mapa del explorador y ejecuta la política.

## Capacidades

- Selección de siguiente nodo en un grafo de mapa parcialmente conocido para exploración autónoma de laberintos 2D.
- Producción de log-probabilidades por movimiento (hasta 20 candidatos) para políticas estocásticas o de muestreo.
- Funcionamiento en entornos con reglas dinámicas: los resultados del autor incluyen escenarios con muros eliminados o destruidos a mitad de ejecución.
- Inferencia en Python mediante `onnxruntime` y en navegador (el autor lo menciona expresamente).
- Ejecución ligera: 1,45 M de parámetros y 6,0 MB de pesos.
- No implementa generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling, agentes conversacionales ni capacidades multilingües.

## Casos de uso

- Simulación de exploración de laberintos en investigación: integrar `ariadne.onnx` en un simulador de cuadrícula 2D para reproducir o comparar políticas de exploración con métricas de recorrido medio y tasa de finalización.
- Robots móviles de interior con mapa parcial: usar el grafo construido a partir de la ocupación acumulada para decidir el siguiente waypoint en tareas de cobertura (almacenes, plantas de oficinas) priorizando minimizar la distancia recorrida.
- Benchmarking de algoritmos de RL para exploración: comparar la política ARiADNE frente a planificadores clásicos o frente a los otros dos papers del proyecto Lost in the Dark bajo las mismas reglas de simulación.
- Pruebas de robustez ante cambios de entorno: el modelo se ha evaluado con muros eliminados y destruidos a mitad de ejecución (99,7 % y 97,7 % de laberintos completados), útil para estudiar degradación de políticas cuando el mapa cambia.
- Demostración interactiva en navegador: al ser ONNX y pesar 6 MB, puede incrustarse en una aplicación web para visualizar decisiones de exploración en tiempo real sin servidor de inferencia.
- Educación en aprendizaje por refuerzo: como ejemplo autocontenido de política SAC con atención sobre grafos, con el código de entrenamiento y evaluación original en GitHub.
- Prototipado de pipeline de decisión basado en grafo: los tensores de entrada (`node_inputs`, `edge_mask`, `edge_inputs`) sirven de plantilla para conectar el modelo a un planificador de waypoints en un robot real con SLAM 2D.

## Benchmarks y rendimiento

Resultados publicados por el autor de la conversión (300 laberintos de prueba, sensor de 80 px, mismas reglas para todos los exploradores; recorrido medio calculado sobre los laberintos que todos los exploradores comparados completaron):

| Condición | Laberintos completados | Recorrido medio |
|---|---|---|
| Muros sin cambios | 99,7 % | 1221 px |
| Muros eliminados a mitad de ejecución | 97,7 % | 1219 px |
| Muros destruidos a mitad de ejecución | 99,7 % | 1231 px |
| Ambas condiciones | 99,3 % | 1227 px |

Estos resultados proceden del simulador y la regla de finalización propios del proyecto Lost in the Dark, por lo que difieren de las cifras del artículo original. No se han publicado en la información disponible resultados comparativos adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a este modelo).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1,45 M de parámetros en float32 y 6,0 MB de pesos el consumo es mínimo y cabe en cualquier dispositivo con unos pocos cientos de MB libres.
- GPU recomendadas: no disponible; el modelo no requiere GPU y está pensado para inferencia en CPU vía `onnxruntime`.
- GPU de consumo: cabe en cualquier GPU de consumo e incluso en CPU o navegador.
- Opciones de despliegue: `onnxruntime` en Python (según el README) y en navegador; el simulador del proyecto aporta `darklab.robots.Policy` y `run_race`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato y tarea.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARiADNE (esta conversión ONNX) | 1.450.624 | Grafo de mapa con hasta 20 movimientos candidatos | 99,7 % de laberintos completados, 1221 px de recorrido medio (simulador propio) | MIT | Hugging Face (ONNX) y GitHub del proyecto |
| ARiADNE original (MARMot Lab) | mismo modelo | misma entrada | cifras del artículo ICRA 2023 bajo su propio simulador | según el repositorio original | GitHub `marmotlab/ARiADNE` |
| Otros exploradores comparados en el proyecto Lost in the Dark | no disponible | no disponible | no disponible (no se desglosan en la información) | no disponible | GitHub `ibrahimmohsin2005/lost-in-the-dark` |

No se dispone de datos para comparar con planificadores clásicos ni con políticas de otros tamaños; esa información no figura en la ficha proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de propósito general: solo resuelve selección de nodos en un grafo de mapa 2D.
- Requiere un grafo construido por un simulador o un sistema de SLAM externo; el ONNX por sí solo no procesa mapas en bruto.
- Las métricas publicadas dependen del simulador y de la regla de finalización del proyecto Lost in the Dark y no son directamente comparables con las del artículo ICRA 2023.
- Las entradas incluyen normalizaciones fijas (x/640, y/640, utility/50) y un máximo de 20 movimientos por paso; entradas fuera de ese supuesto pueden degradar la política.
- No se dispone de información sobre sesgos, alucinación o cobertura lingüística; son categorías no aplicables a esta tarea, pero cualquier uso fuera del ámbito de exploración 2D no está validado.
- El modelo no ha sido reentrenado por el autor de la conversión; la responsabilidad de los pesos y del comportamiento de la política recae en los autores originales.
- Licencia MIT, permisiva para uso comercial, con atribución a MARMot Lab @ NUS-ME según el fichero `LICENSE`.
- Fecha de creación 2026-12-26, sin descargas ni likes registrados: no hay evidencia pública de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ibrahim2005Mohsin/lost-in-the-dark-ariadne
- Proyecto Lost in the Dark (código): https://github.com/ibrahimmohsin2005/lost-in-the-dark
- Demo 3D en navegador: https://ibrahimmohsin2005.github.io/lost-in-the-dark/
- Artículo original: Y. Cao, T. Hou, Y. Wang, X. Yi, G. Sartoretti, "ARiADNE: A Reinforcement learning approach using Attention-based Deep Networks for Exploration", ICRA 2023 — https://doi.org/10.1109/ICRA48891.2023.10160565
- Código y pesos originales: https://github.com/marmotlab/ARiADNE
- Página de competición ICRA sobre exploración multi-robot: https://marmotlab.github.io/ICRA2023_Competition/
