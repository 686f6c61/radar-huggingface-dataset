# aminwoo/bughouse-twin-s

## Resumen

Bughouse TwinBoard-S es una red neuronal pequeña y rápida desarrollada por aminwoo para Hivemind, un motor UCI de bughouse (ajedrez a cuatro jugadores en dos tableros donde las piezas capturadas se pasan al compañero). La red alimenta una búsqueda Monte Carlo Graph Search (MCGS) que evalúa ambos tableros de forma conjunta, lo que la convierte en una pieza específica para esta variante y no en un motor de ajedrez estándar.

La arquitectura, denominada TwinBoardNet, aplica el mismo tronco con pesos compartidos a cada tablero por separado y permite el intercambio explícito de información entre ambos mediante dos intercambios pooled de escala y desplazamiento. Con 0,97 M de parámetros en formato ONNX (1,25 M en checkpoint), es unas 14 veces más pequeña que la red RISEv3.3 de 13,6 M de la que fue destilada, y busca aproximadamente tres veces más nodos por segundo.

El modelo se distribuye como pesos ONNX (opset 18, IR versión 8, batch dinámico, FP32) y se integra en el motor Hivemind, que construye planes TensorRT en FP16 en tiempo de ejecución. Su relevancia radica en que demuestra que una red muy compacta, destilada y luego refinada con aprendizaje por refuerzo auto-jugado, puede superar a su maestra en condiciones de tiempo limitado (100 ms por movimiento) en un dominio tan específico como el bughouse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TwinBoardNet, tamaño twin-s, sin atención ni ECA; tronco compartido por tablero con intercambio cruzado |
| Parámetros totales | 0,97 M (ONNX, BatchNorm plegado) · 1,25 M (checkpoint) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 74 planos de 8x8) |
| Tipos de cuantización | FP32 en ONNX; el motor genera planes TensorRT FP16 en tiempo de ejecución |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18, IR versión 8, batch dinámico) |

## Arquitectura y entrenamiento

TwinBoardNet ejecuta el mismo tronco en cada tablero por separado con pesos compartidos: 8 bloques residuales bottleneck por tablero con 128 canales (anchura operativa 256). Tras los bloques 3 y 6 se realizan dos intercambios cruzados de escala y desplazamiento con pooling, de modo que los tableros se comunican de forma explícita. La cabeza de valor ve A + B y |A − B|. A diferencia de las redes estilo RISE, que apilan ambos tableros como canales de una única imagen 8x8 y mezclan casillas sin relación espacial, el diseño twin es exactamente simétrico bajo el intercambio de tableros: al permutar las entradas se intercambian `pi_a` y `pi_b` y se mantienen valor, WDL y movimientos restantes.

El entrenamiento tuvo dos fases. La iteración 0 consistió en destilación sobre 30 M de posiciones etiquetadas por la red RISEv3.3 (política sobre todos los movimientos legales, valor, WDL y movimientos restantes), con objetivos promediados sobre ambos órdenes de tablero porque la maestra no es simétrica al intercambio. Eliminar la capa de atención cruzada aportó cerca de un 32 % de velocidad de búsqueda y esta variante superó a las versiones con atención a igual tiempo. Después, el aprendizaje por refuerzo auto-jugado ejecutó 100.000 partidas por iteración con la red vigente (800 nodos ±5 % por movimiento, ruido de Dirichlet y temperatura para exploración, sin abandono), entrenando sobre las políticas de conteo de visitas, los resultados WDL y los movimientos restantes. Desde la iteración 2 se rejuegan las partidas de las tres iteraciones anteriores (1,5 pasadas sobre las nuevas y 0,5 sobre cada anterior) para evitar el olvido. Una red nueva sustituye a la actual si logra al menos el 50 % en un match de 160 partidas a 100 ms por movimiento.

## Capacidades

- Evaluación conjunta de dos tableros de bughouse con una única red y pesos compartidos.
- Emisión de política separada para cada tablero (`pi_a` y `pi_b`, 4672 logits cada una, codificación AlphaZero estándar de movimientos de ajedrez).
- Cabeza de valor escalar, cabeza WDL de tres clases (victoria, tablas, derrota) y cabeza de movimientos restantes (plies hasta el final).
- Entrada de 74 planos de 8x8 que codifican ambos tableros, las piezas en mano (pockets) y el contexto del lado al que le toca mover (representación versión 3, compatible con bughouse-rise-v3).
- Simetría exacta bajo el intercambio de tableros, propiedad del juego que la red respeta por construcción.
- Integración con búsqueda MCGS en el motor Hivemind mediante el flag `--model`.
- Inferencia ONNX con batch dinámico y ejecución acelerada mediante planes TensorRT FP16 generados en tiempo de ejecución.
- No dispone de capacidades de lenguaje, visión, audio ni tool calling: es una red de evaluación de posiciones para un motor de ajedrez.

## Casos de uso

- Motor de bughouse para análisis y juego: se carga el ONNX en Hivemind con `--model models/twin-s-noattn.onnx` y la red guía la MCGS que evalúa ambos tableros, adecuada para partidas a ritmos rápidos por su bajo coste por nodo.
- Entrenamiento de jugadores humanos de bughouse: el motor puede analizar posiciones con piezas en mano y sugerir movimientos considerando la coordinación entre tableros, algo que un motor de ajedrez estándar no modela.
- Investigación en aprendizaje por refuerzo aplicado a juegos de información imperfecta y multiagente: el repositorio documenta el ciclo completo de destilación, auto-jugado, rejuego de partidas y promoción por match, reutilizable como referencia metodológica.
- Benchmarking de arquitecturas de evaluación: la comparación entre el diseño twin y el apilado estilo RISE (con y sin atención) ofrece un caso concreto para medir el efecto de la simetría estructural en la velocidad de búsqueda y la fuerza.
- Despliegue en hardware modesto: con menos de 1 M de parámetros y planes FP16 de TensorRT, cabe en GPU de consumo como la RTX 4070 usada en los matches, lo que permite ejecutar el motor en estaciones de trabajo convencionales.
- Desarrollo de herramientas de análisis de variantes: la salida WDL y la de movimientos restantes permiten construir interfaces que estimen la probabilidad de victoria y la duración esperada de la partida en cada posición.
- Base para destilación o fine-tuning en otras variantes de ajedrez con múltiples tableros o información oculta, aprovechando la licencia MIT y el formato ONNX abierto.

## Benchmarks y rendimiento

Los datos disponibles son matches internos de 160 partidas a 100 ms por movimiento en una RTX 4070, con ambos bandos a unos 72–77 kNPS. Cada red se compara con la anterior y con la red destilada fija (iteración 0).

| Iteración | vs anterior | vs iteración 0 (Elo, IC 95 %) |
|---|---|---|
| 1 | 90–64–6 (+57) | +57 (+22 a +93) |
| 2 | 79–78–3 (+2) | +46 (+9 a +83) |
| 3 | 80–76–4 (+9) | +68 (+31 a +107) |

No se han publicado resultados frente a otros motores externos ni benchmarks estándar de ajedrez (MMLU, HumanEval, GSM8K no aplican a este modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 0,97 M de parámetros en FP32 el peso de la red ronda los 4 MB, y los planes TensorRT en FP16 son aún menores. El consumo dominante proviene del motor de búsqueda y del batch, no de la red.
- GPU recomendadas: cualquier GPU compatible con TensorRT y ONNX Runtime; el autor reporta mediciones en una RTX 4070.
- Cabe holgadamente en GPU de consumo; también puede ejecutarse en CPU mediante ONNX Runtime, aunque con menor rendimiento.
- Opciones de despliegue: motor Hivemind (compilación con Ninja, `./engine/build-ninja/hivemind --model ...`), ONNX Runtime en Python (`onnxruntime.InferenceSession`) y planes TensorRT FP16 generados en tiempo de ejecución. No se publican planes precompilados porque dependen de la GPU, la versión de TensorRT y el tamaño de batch.
- Latencia y throughput: el autor reporta unos 72–77 kNPS en la RTX 4070 con ambos bandos; la variante sin atención aporta cerca de un 32 % más de velocidad de búsqueda que las versiones con atención.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Fuerza relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bughouse TwinBoard-S | 0,97 M (ONNX) | TwinBoardNet sin atención | Referencia; +68 Elo sobre iteración 0 | MIT | Hugging Face (ONNX) |
| Bughouse RISEv3.3 | 13,6 M | RISE con atención cruzada | Maestra de destilación; superada por twin-s a 100 ms | no disponible en la información | Hugging Face (bughouse-rise-v3) |
| Variantes twin con atención | no disponible | TwinBoardNet con atención | Inferiores a twin-s a igual tiempo según el autor | MIT (repo Hivemind) | Repositorio del autor |

No se dispone de comparaciones con motores de bughouse de terceros ni con redes de ajedrez estándar en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de bughouse: no es un motor de ajedrez estándar ni un modelo de lenguaje; no genera texto, código ni responde a instrucciones.
- Dependencia de la representación de entrada: exige los 74 planos de la versión 3; codificar mal la posición (pockets, lado al que le toca mover) produce evaluaciones inválidas.
- Fuerza medida solo en condiciones internas: los Elo proceden de matches de 160 partidas a 100 ms contra versiones propias, con intervalos de confianza amplios (±31 a ±107 Elo), no de torneos externos.
- Riesgo de sobreajuste al estilo de la maestra: la iteración 0 se destila de RISEv3.3 y las primeras iteraciones de RL parten de ese sesgo; el rejuego de partidas mitiga el olvido, pero no elimina posibles puntos ciegos heredados.
- Sin datos publicados sobre sesgos, robustez ante posiciones atípicas ni comportamiento en ritmos de tiempo muy distintos de 100 ms.
- Los planes TensorRT no se distribuyen precompilados; el rendimiento depende de la GPU, la versión de TensorRT y el batch, lo que complica la reproducibilidad exacta de las cifras.
- Licencia MIT: permite uso comercial y modificación, pero el modelo se ofrece sin garantías; conviene validar su comportamiento antes de integrarlo en productos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: comunidad y soporte muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aminwoo/bughouse-twin-s
- Red maestra RISEv3.3: https://huggingface.co/aminwoo/bughouse-rise-v3
- Repositorio del motor Hivemind: https://github.com/aminwoo/hivemind
- Bughouse chess (Wikipedia): https://en.wikipedia.org/wiki/Bughouse_chess
