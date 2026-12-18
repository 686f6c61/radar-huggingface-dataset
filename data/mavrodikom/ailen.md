# mavrodikom/ailen

## Resumen

Ailen es un motor de ajedrez neuronal escrito en Rust que combina una red Dense ResNet con bloques Squeeze-and-Excitation (SE), una cabeza Policy factorizada de 4168 movimientos y una cabeza Value con salida WDL ([Win, Draw, Loss]). Lo desarrolla el usuario mavrodikom y se distribuye como una coleccion de pesos en formato ONNX y PyTorch bajo licencia MIT, con soporte de interfaz UCI y busqueda MCTS.

El repositorio aloja una familia completa de redes de distintos tamanos: desde el baseline `ailen-tiny-v1` (615.388 parametros, ~1030 Elo) hasta el modelo profesor `ailen-large-v1.1` (25.736.268 parametros, 90,0 % Top-1 en puzzles), pasando por la linea `medium` de 10.485.332 parametros que constituye el nucleo de la familia. El modelo insignia actual es `ailen-medium-v6`, resultado de un ajuste fino directo sobre salidas de Stockfish MultiPV=4 y finales de 6-7 piezas, que reporta +88,7 Elo frente a la version v3 en un match pareado.

Su relevancia practica radica en que ofrece motores de ajedrez con calidad de maestro en ficheros de apenas 20 MB en FP16, ejecutables via ONNX Runtime con CUDA o CPU, lo que permite desplegar analisis de ajedrez de alto nivel en hardware modesto y en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense ResNet con bloques Squeeze-and-Excitation (SE); cabeza Policy factorizada (4168 movimientos) y cabeza Value WDL |
| Parametros totales | 615.388 (tiny) / 3.238.316 (small) / 10.485.332 (medium) / 25.736.268 (large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada = tablero 20x8x8 orientado al lado que mueve) |
| Tipos de cuantizacion | FP32, FP16 y mixta FP16/FP32 |
| Idiomas soportados | No aplica (motor de ajedrez); la model card declara ru, en para documentacion |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime) y PyTorch (.pt) |

## Arquitectura y entrenamiento

La red es una ResNet densa con modulos Squeeze-and-Excitation que recibe el tablero como tensor `[B, 20, 8, 8]` orientado al lado que mueve. La cabeza Policy esta factorizada en 4168 movimientos y la cabeza Value produce probabilidades WDL. El motor completo es un binario Rust (`ailen.exe`) que usa `cozy-chess`, `ort` con CUDA/FP16 y `shakmaty-syzygy` para tablas de finales, con busqueda MCTS y protocolo UCI.

El entrenamiento combina reinforcement learning y destilacion: la base `medium` se entreno sobre 5,31 millones de posiciones; `v3` se destila de `large-v1.1` (que uso un corpus de 10,12 millones de posiciones a profundidad >= 20); `v6` hace ajuste fino directo sobre salidas de Stockfish MultiPV=4 mas finales de 6-7 piezas. Las variantes `small` incluyen estilos diferenciados (`Witty_Alien` agresivo para bullet/blitz y un estilo posicional GM). Se reportan mejoras de +88,7 Elo de v6 sobre v3 en un match pareado 9/2/5.

## Capacidades

- Generacion de movimientos de ajedrez via cabeza Policy factorizada (4168 movimientos) y evaluacion de posiciones via WDL.
- Busqueda MCTS integrada en el motor UCI.
- Soporte de protocolo UCI para integracion con GUIs y herramientas de ajedrez estandar.
- Uso de tablas Syzygy de 6-7 piezas para finales.
- Inferencia via ONNX Runtime con proveedores CUDA y CPU, y via PyTorch.
- Estilos de juego diferenciados en la linea `small` (agresivo y posicional).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Analisis de partidas en escritorio: el motor UCI con `ailen-medium-v6-fp16.onnx` (20,4 MB) puede integrarse en GUIs como Arena o CuteChess para analisis de posiciones con calidad cercana a maestro usando solo CPU o una GPU consumer.
- Entrenamiento de jugadores: las variantes `small` con estilos `Witty_Alien` y GM permiten generar partidas de practica con perfiles tacticos o posicionales distintos, utiles para drills de apertura y tactica.
- Bot de ajedrez en linea: el binario Rust con MCTS y Syzygy puede servir de oponente en plataformas o torneos propios, con control de tiempo (`movetime`) para bullet, blitz o rapido.
- Generacion de datos sinteticos: la cabeza Policy y WDL de `large-v1.1` (25,7 M de parametros) puede usarse para etiquetar posiciones y construir datasets de entrenamiento de otras redes de ajedrez.
- Investigacion en RL para juegos: el pipeline de entrenamiento y la arquitectura SE-ResNet son reproducibles desde el repositorio, sirviendo de base para experimentos de MCTS + redes neuronales.
- Despliegue en dispositivos con recursos limitados: `ailen-tiny-v1.onnx` (2,4 MB, FP32) y `ailen-small-v3-fp16.onnx` (6,2 MB) caben en Raspberry Pi o moviles para ajedrez educativo o apps ligeras.
- Evaluacion comparativa de motores: la familia de modelos con Elo reportado (~1030 a ~2561 vs Stockfish 2650) permite montar benchmarks internos de fuerza de juego.

## Benchmarks y rendimiento

| Modelo | Parametros | Top-1 / Top-3 (puzzles_sf) | WDL | Elo reportado |
|---|---:|---|---:|---|
| ailen-medium-v6-fp16 | 10.485.332 | 88,8 % / 98,3 % | 77,5 % | +88,7 Elo vs v3 |
| ailen-medium-v3.2-fp16 | 10.485.332 | 88,9 % / 98,5 % | 76,9 % | No disponible |
| ailen-medium-v3-fp16 | 10.485.332 | 88,6 % / 98,6 % | 77,5 % | ~2561 vs SF 2650 (12 partidas) |
| ailen-large-v1.1-fp16 | 25.736.268 | 90,0 % / 98,5 % | 77,8 % | No disponible |
| ailen-medium-v1.3-fp16 | 10.485.332 | 90,0 % / 98,0 % | 79,8 % | ~2513 vs SF 2650 |
| ailen-medium-v2.1-fp16 | 10.485.332 | 88,6 % / 98,4 % | 76,8 % | ~2459 vs SF 2650 |
| ailen-small-v3-witty-fp16 | 3.238.316 | 79,7 % / 93,8 % | 89,9 % | No disponible |
| ailen-small-v3-fp16 | 3.238.316 | 78,2 % / 93,6 % | 85,4 % | ~1956 vs SF 2000 |
| ailen-tiny-v1 | 615.388 | 37,5 % / 62,6 % | 54,3 % | ~1030 Elo |

No se han publicado resultados de benchmarks estandar de LLM (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: los ficheros FP16 de la linea `medium` ocupan 20,4 MB y los FP32 40,1 MB; `large-v1.1-fp16` ocupa 49,5 MB. La memoria de inferencia es minima (decenas de MB) y el cuello de botella es la busqueda MCTS, no los pesos.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA para el proveedor `CUDAExecutionProvider` de ONNX Runtime; el motor declara soporte CUDA/FP16. Tambien funciona en CPU con `CPUExecutionProvider`.
- Cabe en GPU consumer: si, cualquier RTX o GPU integrada con suficiente memoria para el batch configurado (`BatchSize` configurable, por ejemplo 256).
- Opciones de despliegue: binario `ailen.exe` (UCI), ONNX Runtime (Python/C++/Rust), PyTorch para los `.pt`. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un motor de ajedrez.
- Latencia y throughput: no disponibles de forma agregada; el control de tiempo se gestiona con `go movetime` en UCI (por ejemplo 2000 ms por jugada).

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Ailen (medium v6) | 10.485.332 | ResNet+SE, MCTS, UCI, ONNX | MIT | Hugging Face + GitHub |
| Stockfish (referencia) | No aplica (motor clasico) | Alpha-beta + NNUE | GPLv3 | stockfishchess.org |
| Leela Chess Zero | Redes de decenas de millones | ResNet + MCTS | GPLv3 / CC | lczero.org |
| Maia Chess | Redes de ~10-20 M | ResNet estilo humano | MIT/GPL segun variante | maiachess.com |

Los datos de parametros de Stockfish y Leela no se han extraido de la informacion proporcionada; se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni capacidades multilingues; cualquier uso fuera del ajedrez no esta soportado.
- El Elo reportado se mide contra Stockfish en muestras pequenas (por ejemplo 12 partidas para v3), por lo que la varianza de las estimaciones es alta.
- La fuerza depende en gran medida de la busqueda MCTS y de las tablas Syzygy; sin ellas el rendimiento baja.
- Los modelos `tiny` y `small` tienen calidad tactica muy inferior (Top-1 de 37,5 % en tiny) y no son adecuados para analisis serio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la validacion externa de la comunidad es practicamente inexistente.
- Licencia MIT permite uso comercial, pero conviene revisar las dependencias del motor (por ejemplo `shakmaty-syzygy` y tablas Syzygy) por si imponen condiciones adicionales.
- No hay documentacion sobre sesgos de estilo mas alla de las variantes declaradas; el comportamiento en aperturas puede estar sesgado por la distribucion del corpus de Stockfish.

## Enlaces

- Hugging Face: https://huggingface.co/mavrodikom/ailen
- Repositorio del motor, pipeline y arena web: https://github.com/mavrodikomsd-eng/ailen
