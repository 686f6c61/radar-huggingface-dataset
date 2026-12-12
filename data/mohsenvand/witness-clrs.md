# mohsenvand/witness-clrs

## Resumen

Witness-clrs es una coleccion de 125 modelos pequenos (aproximadamente 150.000 parametros cada uno) entrenados sobre las 30 tareas algoritmicas del benchmark CLRS-30 de DeepMind. El autor, mohsenvand, los publica como material de reproduccion del articulo "Attention at absolute zero" (arXiv:2611.11937), donde se propone un mecanismo de atencion denominado cold attention: una capa que suma evidencia sobre sus testigos y lee la suma a una temperatura; al descender la temperatura a cero, la suma conserva dos cantidades exactas (la puntuacion del mejor testigo y el numero de testigos que la alcanzan) y solo transmite al resto de la red sus comparaciones.

Cada modelo se entrena por separado en una tarea concreta, con entradas de como maximo 16 elementos y evaluacion a 64, lo que convierte al repositorio en un banco de pruebas de generalizacion en longitud sobre razonamiento algoritmico. El bloque `census` (configuracion general) alcanza un 97,04 % de precision media en las 30 tareas, superando ligeramente a FloydNet (96,64 %) segun los datos de la model card.

Es relevante ahora porque ofrece una alternativa interpretable y de bajo coste computacional a los transformers genericos para tareas de razonamiento algoritmico, con pesos en safetensors y codigo JAX reproducible. Este repositorio esta marcado como sustituido por `cold-attention-clrs30`, una version posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque de atencion con testigos (cold attention), apilado en bucle; tres configuraciones: `census`, `compare_first`, `pair_numbers` |
| Parametros totales | Aproximadamente 150.000 por modelo (un bloque, una configuracion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada de hasta 16 elementos en entrenamiento; evaluacion a 64 elementos (80 en los emparejadores de cadenas) |
| Tipos de cuantizacion | No disponible (pesos en float32) |
| Idiomas soportados | No disponible (modelo no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) + config.json + reference_predictions.npz |

## Arquitectura y entrenamiento

Cada par ordenado de elementos (u, v) porta un vector de 128 numeros. En cada iteracion el bloque formula dos preguntas aprendidas de si/no a cada elemento intermedio k: un test sobre el par (u, k) y otro sobre (k, v); un elemento que supera ambos es un testigo de (u, v). La mitad de los 128 canales cuenta sus testigos de forma exacta y solo propaga comparaciones entre dos recuentos ("mas", "igual"); la otra mitad conserva el mejor testigo. El bloque se ejecuta en bucle y su respuesta se lee mediante una regla fija.

La configuracion `census` (general) introduce los numeros de entrada a traves del embedding aprendido y lee tras 8 bucles. Las configuraciones `compare_first` y `pair_numbers` (cold) mantienen los numeros de entrada en registros exactos y solo reciben comparaciones en el estado aprendido; se leen cuando sus bits dejan de cambiar (como maximo n bucles, o 4n en `pair_numbers`, que ademas construye un numero por par, como una suma de camino optima o un cuello de botella). Los datos proceden de la libreria dm-clrs 2.0.3: splits oficiales de test (64 elementos, 80 en los emparejadores) y validacion (16), y pools de entrenamiento de tamano 4 a 16. No se usan pistas (pasos intermedios). Se entrenaron tres semillas por tarea y bloque (menos en algunos casos).

## Capacidades

- Razonamiento algoritmico sobre 30 tareas de CLRS-30: ordenacion (bubble, insertion, heapsort, quicksort), busqueda (BFS, DFS, binary search, quickselect), caminos minimos (Bellman-Ford, Dijkstra, Floyd-Warshall, DAG shortest paths), arboles de expansion (Kruskal, Prim), geometria (Graham scan, Jarvis march, segments intersect), cadenas (KMP, naive string match, LCS length), grafos (articulation points, bridges, SCC, topological sort) y otros.
- Generalizacion en longitud: entrenado con hasta 16 elementos, evaluado a 64.
- Dos modos de computo: general (`census`, con embedding aprendido) y cold (numeros en registros exactos, solo comparaciones en el estado aprendido).
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: es un modelo de investigacion por tarea, no un modelo de lenguaje.
- Lectura determinista mediante regla registrada (`registered_read`), con salida por bucle y por lectura final.

## Casos de uso

- Investigacion en generalizacion en longitud: usar los 125 modelos como referencia reproducible para medir como distintas arquitecturas mantienen precision al pasar de 16 a 64 elementos en tareas algoritmicas.
- Estudio de mecanismos de atencion interpretables: el diseno de testigos y comparaciones exactas permite analizar que informacion retiene una capa de atencion cuando la temperatura tiende a cero.
- Docencia de algoritmos: ejecutar los modelos sobre entradas concretas y comparar sus predicciones con la traza del algoritmo de referencia en CLRS-30.
- Benchmarking de arquitecturas alternativas: emplear los resultados por tarea (por ejemplo, 100,00 en BFS o 72,97 en DFS con `census`) como linea base frente a nuevos disenos de bloques.
- Validacion de implementaciones JAX: el repositorio incluye `reference_predictions.npz` por modelo, generado en una NVIDIA L4, para verificar que una reimplementacion reproduce las salidas.
- Demostracion interactiva en navegador: la pagina del repositorio companero ejecuta estos modelos en el cliente, util para talleres y presentaciones sin infraestructura de servidor.

## Benchmarks y rendimiento

Precision (%) en el split oficial de test de CLRS-30 (64 elementos; 80 en los emparejadores de cadenas), media sobre semillas (3 salvo indicacion entre parentesis), con la regla de lectura registrada de cada bloque y el scorer de la libreria. FloydNet: arXiv 2601.19094, tabla 9.

| Metrica | FloydNet | Census block |
|---|---:|---:|
| Precision media en 30 tareas (64 elementos) | 96,64 | 97,04 (semillas 97,14 / 97,07 / 96,91) |
| Tareas por encima / igual / por debajo de FloydNet | - | 10 / 7 / 13 |

| Tarea | FloydNet | Census | Compare-first | Exact pair numbers |
|---|---:|---:|---:|---:|
| Activity Selector | 95,30 | 99,40 | 99,94 |  |
| Articulation Points | 100,00 | 100,00 |  |  |
| Bellman-Ford | 100,00 | 99,67 |  | 100,00 |
| BFS | 100,00 | 100,00 |  |  |
| Binary Search | 94,47 | 98,89 | 100,00 |  |
| Bridges | 100,00 | 100,00 |  |  |
| Bubble Sort | 100,00 | 100,00 | 100,00 |  |
| DAG Shortest Paths | 100,00 | 99,84 |  | 100,00 |
| DFS | 100,00 | 72,97 |  |  |
| Dijkstra | 97,67 | 99,63 |  | 100,00 |
| Find Max. Subarray | 86,20 | 87,86 |  |  |
| Floyd-Warshall | 96,20 | 99,71 |  |  |
| Graham Scan | 99,63 | 99,80 |  |  |
| Heapsort | 100,00 | 100,00 | 100,00 |  |
| Insertion Sort | 100,00 | 100,00 | 100,00 |  |
| Jarvis' March | 99,50 | 99,92 |  |  |
| KMP Matcher | 99,43 | 99,15 |  |  |
| LCS Length | 95,70 | 95,66 |  |  |
| Matrix Chain Order | 91,50 | 99,80 |  |  |
| Minimum | 100,00 | 100,00 | 100,00 |  |
| MST-Kruskal | 99,63 | 99,49 |  | 100,00 |
| MST-Prim | 99,67 | 98,93 |  |  |
| Naive String Match | 100,00 | 99,07 |  |  |
| Optimal BST | 82,87 | 82,71 |  |  |
| Quickselect | 80,33 | 99,77 | 16,19 (2) |  |
| Quicksort | 100,00 | 99,98 | 100,00 |  |
| SCC | 90,07 | 90,61 |  |  |
| Segments Intersect | 99,90 | 99,33 |  |  |
| Task Scheduling | 91,05 | 89,00 |  |  |
| Topological Sort | 100,00 | 99,99 |  |  |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB por modelo (aproximadamente 150.000 parametros en float32, unos 0,6 MB de pesos), mas el estado intermedio del bucle, que escala con el numero de pares de elementos.
- GPU recomendadas: cualquier GPU moderna es suficiente; los modelos de referencia se generaron en una NVIDIA L4. Tambien funcionan en CPU y en el navegador mediante el demo del repositorio companero.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en entornos integrados.
- Opciones de despliegue: JAX como libreria principal; no hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de lenguaje.
- Latencia y throughput: no disponible; el coste depende del tamano de entrada (maximo n bucles en `compare_first`, 4n en `pair_numbers`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tamano de entrada | Precision media CLRS-30 (64) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Witness-clrs (census) | ~150.000 | 16 en entrenamiento, 64 en test | 97,04 | Apache 2.0 | Hugging Face (este repo) |
| FloydNet | No disponible | No disponible | 96,64 | No disponible | Referencia en arXiv 2601.19094 |
| Cold-attention-clrs30 | No disponible | No disponible | No disponible | No disponible | Hugging Face (version posterior que sustituye a esta) |

## Limitaciones y advertencias

- Repositorio sustituido: la model card indica que esta version queda superada por `cold-attention-clrs30`; conviene usar la nueva para trabajo en produccion o comparativas.
- Tareas con precision baja en `census`: DFS (72,97), Optimal BST (82,71), Find Max. Subarray (87,86) y Task Scheduling (89,00). El autor senala que las tareas cuya respuesta depende de sumas de numeros no reducibles a comparaciones (Optimal BST, subarray maximo, LCS) y DFS (inherentemente secuencial) quedan fuera del alcance del diseno.
- `compare_first` falla de forma marcada en Quickselect (16,19 con 2 semillas), lo que evidencia que la configuracion cold no cubre todas las tareas.
- Modelo de investigacion por tarea: no es un modelo de lenguaje general, no genera texto libre ni admite instrucciones en lenguaje natural.
- Sin datos de sesgo, alucinacion o comportamiento multilingue; no aplica en el sentido habitual, pero tampoco hay evaluaciones al respecto.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta pensado para produccion; no hay garantias de soporte ni mantenimiento.
- No se han publicado resultados de benchmarks fuera de CLRS-30 en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohsenvand/witness-clrs
- Version posterior: https://huggingface.co/mohsenvand/cold-attention-clrs30
- Paper: https://arxiv.org/abs/2611.11937
- Codigo, entrenamiento y demo: https://github.com/NeoVand/cold-attention
- Referencia FloydNet: arXiv 2601.19094
- Libreria de datos: dm-clrs 2.0.3
