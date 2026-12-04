# LeonardoPlazzogna/PlazDraughts

## Resumen

PlazDraughts es un motor de juego para damas italianas entrenado mediante aprendizaje por refuerzo y autojuego, siguiendo el paradigma de AlphaZero. Lo desarrolla Leonardo Plazzogna en el marco de su tesis de grado en Ingeniería Matemática en el Politecnico di Milano (curso 2025-26). El modelo combina una red neuronal residual que propone jugadas y evalúa posiciones con una búsqueda en árbol Monte Carlo (MCTS) que verifica y refina esas propuestas. Partió únicamente de las reglas del juego y nunca vio una partida humana.

El repositorio publica los campeones de dos ejecuciones de entrenamiento independientes, tanto en formato ONNX (para inferencia en navegador) como en pesos PyTorch (para el código de entrenamiento). La red es compacta: unos 1,13 millones de parámetros, 6 bloques residuales de 96 canales con squeeze-and-excitation. No es un modelo de lenguaje ni un transformer generativo: es una red de política y valor específica para un juego de tablero de 8x8.

Su relevancia es doble: por un lado, demuestra que un AlphaZero funcional para damas italianas cabe en una sola GPU y en 4,5 MB de pesos; por otro, sirve como referencia reproducible para investigadores que quieran estudiar autojuego, MCTS y destilación de política en dominios de reglas finitas. El proyecto tiene un hermano para ajedrez (PlazChess).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual convolucional (6 bloques, 96 canales, squeeze-and-excitation) con cabezas de politica, valor y WDL |
| Parametros totales | ~1,13 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija `[batch, 7, 8, 8]`, tablero de damas 8x8) |
| Tipos de cuantizacion | no disponible (solo se publican pesos float32 en ONNX y PyTorch) |
| Idiomas soportados | no aplica (modelo de juego, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | ONNX (`runA-c100.onnx`, `runB-c200.onnx`) y PyTorch (`runA-c100.pt`, `runB-c200.pt`) |

## Arquitectura y entrenamiento

La red es una CNN residual con 6 bloques de 96 canales e inserción de squeeze-and-excitation. La entrada es un tensor float32 de forma `[batch, 7, 8, 8]` que codifica siete planos: peones y damas del lado que mueve, peones y damas del rival, casillas jugables, disponibilidad de captura y tiempo desde la última captura o promoción. El tablero se gira siempre para que el lado que mueve juegue hacia arriba, lo que da invariancia a la orientación. La red produce tres salidas: `policy` de 256 logits (8 por casilla jugable: 4 direcciones × paso o salto), `value` escalar en [−1, 1] con el resultado esperado para el lado que mueve, y `wdl` de 3 logits (victoria, tablas, derrota).

El entrenamiento sigue el bucle AlphaZero: en cada ciclo, el campeón reinante juega 400 partidas contra sí mismo; una red candidata aprende de las partidas de los últimos ciclos y solo sustituye al campeón si lo supera en una arena de evaluación. La ejecución A completó 100 ciclos (40.000 partidas, 31 horas); la B, 200 ciclos (80.000 partidas, 68 horas). Todo se entrenó en una sola máquina con una GPU. No se documenta el número de tokens ni composición de dataset porque no aplica: los datos son partidas generadas por autojuego, no texto. No se menciona uso de RLHF ni DPO; el aprendizaje es puramente por refuerzo con MCTS como profesor de política.

## Capacidades

- Juego de damas italianas completo: genera jugadas legales, evalúa posiciones y estima resultado esperado.
- Política de 256 acciones que cubre movimientos y capturas en las cuatro direcciones.
- Evaluación de valor continua en [−1, 1] y distribución WDL de tres clases.
- Integración con MCTS para búsqueda en árbol durante la partida.
- Inferencia en navegador vía ONNX Runtime Web (el sitio de Plaz lo usa).
- Inferencia en Python vía `onnxruntime` o carga directa de pesos PyTorch.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento en lenguaje natural.
- No tiene capacidades multilingües ni de visión, audio o texto.
- No dispone de modo "thinking" ni etiquetas think: el razonamiento es la búsqueda MCTS externa.

## Casos de uso

- Motor de juego web: el ONNX de 4,5 MB se carga en el navegador con ONNX Runtime Web y permite jugar contra el campeón sin backend, como hace el sitio oficial de Plaz.
- Referencia docente de AlphaZero: el código en Python, C++ y JavaScript del repositorio sirve para enseñar autojuego, MCTS y entrenamiento por refuerzo en un dominio de reglas cerradas.
- Investigación en destilación de política: comparar los campeones de las ejecuciones A (100 ciclos) y B (200 ciclos) permite estudiar el efecto del número de ciclos sobre la fuerza de juego.
- Benchmark de motores de damas: enfrentar PlazDraughts contra motores clásicos como Kingsrow Italian con límite de tiempo permite medir la brecha entre AlphaZero y búsqueda alpha-beta.
- Análisis de posiciones: usar la salida `value` y `wdl` como evaluador estático de posiciones de damas italianas en herramientas de análisis o entrenadores.
- Generación de datos de entrenamiento: el motor puede jugar partidas etiquetadas para alimentar otros modelos o para aumentar datasets de damas.
- Integración en competiciones o torneos locales: al ser MIT y ONNX, se puede desplegar en servidores modestos o en el cliente.

## Benchmarks y rendimiento

| Enfrentamiento | Resultado |
|---|---|
| Run A vs alpha-beta profundidad 4, 6 y 8 (desde ~40-60 ciclos) | Gana prácticamente todas las partidas |
| Run B vs alpha-beta profundidad 4, 6 y 8 (desde ~40-60 ciclos) | Gana prácticamente todas las partidas |
| Run B vs Run A, 100 partidas | 36 victorias, 47 tablas, 17 derrotas para B |
| Run A vs Kingsrow Italian (0,01 s/jugada, sin libro), 50 partidas | 27 tablas, 23 derrotas, 0 victorias |
| Run B vs Kingsrow Italian (0,01 s/jugada, sin libro), 50 partidas | 30 tablas, 20 derrotas, 0 victorias |
| Red con búsqueda vs red sola, 40 partidas | 37 victorias, 3 tablas, 0 derrotas para la versión con búsqueda |

No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, porque el modelo no es lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB; los pesos ONNX ocupan 4,5 MB y el grafo es diminuto.
- GPU recomendadas: cualquier GPU con soporte CUDA o DirectML; también funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU moderna; el cuello de botella es la búsqueda MCTS, no la red.
- Despliegue: ONNX Runtime (Python, C++, Web), PyTorch para carga de pesos, y el runtime JavaScript del sitio de Plaz para navegador.
- Latencia y throughput: no se publican cifras; por el tamaño (1,13 M parámetros) se espera latencia de milisegundos por evaluación en GPU y de decenas de milisegundos en CPU, pero son estimaciones no verificadas.
- Entrenamiento: se realizó en una sola máquina con una GPU; no se especifica el modelo exacto.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlazDraughts | AlphaZero para damas italianas | ~1,13 M | tablero 8x8 | MIT | ONNX y PyTorch en HF |
| PlazChess (hermano) | AlphaZero para ajedrez | no disponible en la información | tablero 8x8 | MIT (según tesis) | repositorio del autor |
| Kingsrow Italian | Motor alpha-beta clásico | no disponible | no aplica | propietaria | binario comercial |
| AlphaZero (DeepMind) | AlphaZero general | no disponible para damas | no aplica | no publicada | no disponible |

No se dispone de datos de parámetros ni licencia de Kingsrow Italian ni de AlphaZero en la información proporcionada; las celdas correspondientes se marcan como no disponibles.

## Limitaciones y advertencias

- Solo juega damas italianas; no es un modelo de lenguaje ni sirve para tareas de texto, código o visión.
- No supera a Kingsrow Italian con 0,01 s/jugada: pierde todas las partidas y solo empata, y los empates provienen de una regla de no-progreso simplificada que acorta las partidas.
- La regla de no-progreso del proyecto no es la oficial; los resultados frente a otros motores pueden no ser directamente comparables.
- La fuerza depende críticamente del MCTS: sin búsqueda, la red sola pierde claramente (37-3-0 a favor de la versión con búsqueda).
- No hay datos publicados sobre sesgos, alucinación o robustez fuera del dominio del juego; esos conceptos no aplican igual que en modelos generativos.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el código de reglas, codificador y búsqueda está en el repositorio de GitHub, no en el de Hugging Face.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto académico reciente, no un motor con comunidad consolidada.
- No se publican mediciones de latencia, throughput ni consumo de VRAM; las estimaciones de hardware son inferencias a partir del tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/LeonardoPlazzogna/PlazDraughts
- Demo de juego: https://leonardoplazzogna.github.io/draughts/play/
- Repositorio GitHub: https://github.com/LeonardoPlazzogna/PlazDraughts
- Tesis: *The Algorithmic Emergence of Strategic Reasoning: An End-to-End Deep Reinforcement Learning Approach to Chess and Italian Draughts*, Leonardo Plazzogna, Politecnico di Milano, 2025-26 (no se proporciona URL directa).
