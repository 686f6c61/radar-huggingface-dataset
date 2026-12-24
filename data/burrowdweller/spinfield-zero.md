# burrowdweller/spinfield-zero

## Resumen

SpinFieldZero es una red neuronal ligera para jugar al ajedrez publicada por el usuario burrowdweller en Hugging Face bajo el identificador `burrowdweller/spinfield-zero`. Con 2,01 millones de parámetros (4,01 MB en fp16 y 9,42 MB en fp32 en formato ONNX opset 17), el autor afirma que alcanza unos 2710 puntos de Elo frente a Stockfish 16 sin usar etiquetas de Stockfish, destilación de profesor ni refuerzo por autoéfrentamiento: se entrena exclusivamente con partidas humanas de enero a marzo de 2026.

La propuesta técnica combina una arquitectura denominada "Symmetry-Lifted 2-Stage Non-Local SO(3) Rodrigues–Gilbert Spin-Field" (el campo de espín se modela con ticks de precesión SO(3) y amortiguamiento geodésico de Gilbert) con un módulo de geometría de ajedrez exacta de cero pesos en GPU que calcula matrices de incidencia legales (ataques, defensas y clavadas por rayos X) a partir de los identificadores de casilla. El paquete se distribuye con un gemelo de navegador (`chess-gpt-package-v1`) que ejecuta inferencia con ONNX Runtime sobre WebGPU o WebAssembly y aplica una búsqueda Best-First Minimax con Lower Confidence Bound.

Su relevancia para desarrolladores e investigadores radica en que es un ejemplo de motor de ajedrez neuronal de tamaño mínimo, ejecutable en navegador y con un protocolo de evaluación reproducible frente a Stockfish 16. No obstante, el repositorio aparece con 0 descargas y 0 "likes" en el momento de la consulta, y el tamaño de repositorio reportado es 0,0 GB, por lo que los datos de rendimiento proceden íntegramente de la model card del autor y no han sido verificados de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de campo de espín SO(3) no local en dos etapas ("Rodrigues–Gilbert Spin-Field") más módulo de geometría exacta de ajedrez sin pesos; `d_model = 240`, `n_heads = 10`, `d_head = 32`, `d_aniso = 480` con SwiGLU |
| Parámetros totales | 2.005.573 (2,01 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija de 64 casillas: `square_ids` int64 [B, 64] más `state_features` float32 [B, 8]) |
| Tipos de cuantización | fp16 (4,01 MB) y fp32 (9,42 MB) en ONNX; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (uso restringido al dominio del ajedrez; no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17); incluye paquete de navegador `chess-gpt-package-v1` con `browser/manifest.json`, `browser/entry.js` y `browser/spinfield_zero.onnx` |

Mucha de la información de la model card sobre el entrenamiento está expresada en notación matemática no renderizada (por ejemplo, el nombre de la arquitectura aparece con comandos LaTeX sin procesar).

## Arquitectura y entrenamiento

La red se estructura en dos etapas no locales sobre un campo de espín: 80 espines unitarios tridimensionales por casilla, con `d_model = 240`, 10 cabezas de atención de dimensión 32 (alineadas con Tensor Cores), capa de anisotropía SwiGLU de dimensión 480 y 6 ticks exactos (2 × 3) de precesión SO(3) de Rodrigues combinados con amortiguamiento geodésico de Gilbert (`alpha_init = 0.08`, `gamma_init = 0.8`). Incorpora además un tensor de Green relativo del tablero de 15 × 15 aprendido en 2D. Acoplado al bloque neuronal hay un módulo de geometría exacta que calcula, por lotes, 6 matrices de incidencia normalizadas por grado (`B × 6 × 64 × 64`) mediante un GEMM estático de conteo de bloqueadores: ataques y defensas del jugador al turno hacia la casilla objetivo, objetivos vistos por cada atacante del jugador al turno, los dos equivalentes para el oponente, y acoplamientos de clavada o enfilamiento por rayo X con un bloqueador para ambos bandos. Según el autor, este módulo no tiene parámetros aprendidos.

La interfaz ABI `cflite-stm` (marco canónico del jugador al turno) expone como entradas `square_ids` (int64 [B, 64]) y `state_features` (float32 [B, 8]), y como salidas `policy` (float32 [B, 4272], marco canónico del jugador al turno) y `wdl` (float32 [B, 3], probabilidades de victoria, tablas y derrota desde el punto de vista del jugador que mueve). El entrenamiento consume `2,0865 × 10^17` FLOPs (200.431 pasos con tamaño de lote 512, equivalentes a 102,62 millones de posiciones) en 5 horas, 22 minutos y 53 segundos sobre una única NVIDIA RTX 4070, con un pico de unos 3,9 GB de VRAM y 5.310 posiciones por segundo. El optimizador es `Muon-Core` (tasa 1,5e-3, actualizaciones ortogonales de Newton–Schulz sobre el núcleo del campo de espín y las matrices 2D de la política) combinado con `AdamW-Value` (tasa 6e-4 sobre embeddings, normas, tablas de Green y la cabeza de valor para preservar la calibración WDL). El autor insiste en que no se empleó ninguna señal docente externa: ni etiquetas de Stockfish, ni destilación, ni refuerzo por autoéfrentamiento, ni libro de aperturas, ni tablas de finales.

## Capacidades

- Evaluación de posiciones de ajedrez: produce una distribución de política sobre 4272 movimientos candidatos en el marco canónico del jugador al turno y una estimación calibrada WDL (victoria, tablas, derrota) desde su perspectiva.
- Búsqueda integrada en el paquete de navegador mediante `BFM-Turbo + LCB` (Best-First Minimax con Lower Confidence Bound) y búsqueda MCTS (300 simulaciones) con lotes de 16 o 96, según se documenta en los benchmarks.
- Ejecución de partidas completas a través de la API JS del paquete (`loadPackage`, `pkg.newGame()`, `game.chooseMove({ history, legalMoves })`), con formato de respuesta en notación san.
- Cálculo exacto de legalidad y geometría de ataques, defensas y clavadas integrado en el modelo, lo que reduce la dependencia de un generador de movimientos externo.
- Ejecución multiplataforma: sesión ONNX Runtime con selección automática `["webgpu", "wasm"]` → `["wasm"]` → CPU.
- No se documentan capacidades de generación de lenguaje, razonamiento general, matemáticas, visión, audio, llamada a herramientas, agentes, ni soporte multilingüe; el modelo está especializado exclusivamente en ajedrez.

## Casos de uso

- Motores de ajedrez en el navegador: el paquete `chess-gpt-package-v1` incluye un cargador ONNX Runtime con respaldo a WebAssembly y CPU, de modo que la inferencia puede ejecutarse íntegramente en cliente sin backend, usando el modelo de 4,01 MB en fp16.
- Torneos y arenas de ajedrez automatizados: el repositorio se puede cargar directamente por identificador (`burrowdweller/spinfield-zero`) en cualquier ejecutor compatible con `chess-gpt-package-v1`, lo que permite enfrentar la red a otros motores con presupuesto de tiempo configurable (`timeBudgetMs`).
- Evaluación de técnicas de entrenamiento sin profesor: sirve como referencia para investigar si una red de 2,01 M de parámetros puede alcanzar un nivel estimado cercano a 2710 Elo de Stockfish 16 con datos exclusivamente humanos, sin destilación ni refuerzo.
- Investigación en representaciones físicas para tableros: el diseño con campo de espín SO(3) y tensor de Green de 15 × 15 es un caso de estudio para probar sesgos inductivos inspirados en física en problemas de grafos y tableros.
- Aplicaciones educativas y de análisis de partidas: la salida WDL calibrada y la distribución de política permiten comentar la calidad de una jugada humana comparando la elección real con las principales probabilidades del modelo.
- Dispositivos y entornos con recursos muy limitados: con 4,01 MB en fp16 y un pico de entrenamiento de 3,9 GB de VRAM, el modelo cabe holgadamente en GPU de consumo (incluida la RTX 4070 con la que se entrenó) y en dispositivos sin GPU mediante CPU.

## Benchmarks y rendimiento

Holdout estricto de abril de 2026 sobre 10.000 posiciones humanas no vistas:

| Métrica | SpinFieldZero (2,01 M) |
|---|---|
| Precisión Top-1 de política (sin enmascarar) | 53,54 % |
| Precisión Top-3 de política (sin enmascarar) | 81,22 % |
| Entropía cruzada de política (`polCE`) | 1,4227 |
| Entropía cruzada de valor (`valCE`) | 0,8525 (57,04 % de precisión WDL) |

Pérdida en centipeones sobre el conjunto `suite_fens.json`, con Stockfish 16 como referencia:

| Modo | FEN | Profundidad SF | Tiempo medio por jugada | CPL medio | CPL mediano | Mejor jugada SF | Errores graves (≥ 150 cp) |
|---|---|---|---|---|---|---|---|
| Sin búsqueda (`sims = 1`) | 100 | 12 | 0,018 s | 20,9 | 0,0 | 46,0 % | 3,0 % |
| MCTS-300 (`bs = 16`) | 100 | 12 | 0,292 s | 16,1 | 0,0 | 55,0 % | 3,0 % |
| MCTS-300 (`bs = 16`, protocolo 500 FEN d16 de `ROOK-6`) | 500 | 16 | 0,285 s | 12,2 | 0,0 | 48,0 % | 0,8 % |
| `BFM-Turbo + LCB` (`bs = 96`, 1,0 s por jugada) | 100 | 12 | 1,005 s | 9,9 | 0,0 | 58,0 % | 1,0 % |

Escalera de Elo calibrada de 50 partidas frente a Stockfish 16 (`BFM-Turbo + LCB`, 1,0 s por jugada frente a 100 ms de Stockfish, parejas ECO con colores invertidos):

| Rival | Partidas | V - T - D | Puntuación | Elo estimado |
|---|---|---|---|---|
| Stockfish 16 `UCI_Elo = 2200` | 20 | +17 =3 -0 | 92,5 % (18,5/20) | ~2635 |
| Stockfish 16 `UCI_Elo = 2500` | 10 | +5 =4 -1 | 70,0 % (7,0/10) | ~2647 |
| Stockfish 16 `UCI_Elo = 2700` | 10 | +0 =10 -0 | 50,0 % (5,0/10) | 2700 |
| Stockfish 16 `UCI_Elo = 2850` | 10 | +0 =7 -3 | 35,0 % (3,5/10) | ~2742 |
| Agregado de 50 partidas (2200–2850) | 50 | +22 =24 -4 | — | ~2710 Elo SF16 |

Todos los datos de esta sección proceden de la model card y no cuentan con verificación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo ocupa 4,01 MB en fp16 y 9,42 MB en fp32, por lo que el peso de los parámetros es despreciable frente al estado de la búsqueda.
- Consumo durante el entrenamiento: 3,9 GB de pico en una única NVIDIA RTX 4070, con 5.310 posiciones por segundo.
- GPU recomendadas: cualquier GPU con soporte de WebGPU o de ONNX Runtime; el entrenamiento se realizó en una RTX 4070 de consumo. No se documentan pruebas en A100, H100 ni otras GPU de centro de datos.
- Cabe en GPU de consumo: sí, con un margen amplio, dado el tamaño de 2,01 M de parámetros.
- Opciones de despliegue: ONNX Runtime (`onnxruntime-node` en Node.js y `onnxruntime-web` en navegador, con respaldo a WebAssembly y CPU) y el paquete de navegador `chess-gpt-package-v1`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,018 s por jugada sin búsqueda, 0,285–0,292 s con MCTS-300 en lotes de 16 y 1,005 s por jugada con `BFM-Turbo + LCB` en lotes de 96 y presupuesto de 1,0 s (protocolo de evaluación sobre el conjunto de FEN indicado). El rendimiento bruto de referencia es de 5.310 posiciones por segundo durante el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpinFieldZero | 2,01 M | No disponible (entrada fija de 64 casillas) | ~2710 Elo SF16 en 50 partidas; 53,54 % Top-1 en holdout | MIT | ONNX y paquete de navegador en Hugging Face |
| ROOK-6 (referencia citada por el autor) | 3,05 M | No disponible | Protocolo 500 FEN d16: CPL medio 12,2 con MCTS-300 (dato citado por el autor para SpinFieldZero en el mismo protocolo) | No disponible | No disponible |
| Stockfish 16 | No disponible (no neuronal) | No aplica | Referencia de la escalera de Elo (2000–2850) | GPL-3.0 (según distribución estándar; no verificado en esta ficha) | Distribución estándar de motores UCI |

No se dispone de datos comparativos con otras redes de ajedrez pequeñas (por ejemplo, variantes tipo NNUE o Leela) en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de Elo y benchmarks proceden únicamente de la model card del autor; el repositorio figura con 0 descargas, 0 "likes" y un tamaño reportado de 0,0 GB, por lo que las cifras no están verificadas de forma independiente.
- La escalera de Elo se basa en 50 partidas con control de tiempo asimétrico (1,0 s por jugada para SpinFieldZero frente a 100 ms de Stockfish), lo que introduce sesgo de tiempo a favor de la red y una muestra reducida.
- El entrenamiento usa exclusivamente partidas humanas de enero a marzo de 2026; la distribución de posiciones fuera de ese periodo, o en variantes y formatos distintos del ajedrez estándar, no está caracterizada.
- El modelo está especializado exclusivamente en ajedrez: no es generalista, no procesa lenguaje natural y no se le conocen capacidades multilingües.
- No se documentan análisis de sesgos, robustez frente a posiciones ilegales ni comportamiento ante entradas malformadas; el ABI exige entradas concretas (`square_ids` int64 [B, 64] y `state_features` float32 [B, 8]).
- La licencia MIT permite uso comercial, pero el paquete de navegador y el script de carga (`browser/entry.js`) son código del autor y conviene revisar su contenido antes de integrarlo en producción.
- Parte de la documentación técnica de la model card está en LaTeX sin renderizar, lo que dificulta verificar detalles de la arquitectura.
- No se documentan requisitos de cuantización más allá de fp16 y fp32, ni pruebas en plataformas distintas de ONNX Runtime.

## Enlaces

- Hugging Face: https://huggingface.co/burrowdweller/spinfield-zero
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos asociados al modelo.
