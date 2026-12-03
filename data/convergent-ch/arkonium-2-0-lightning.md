# Convergent-ch/Arkonium-2.0-Lightning

## Resumen

Arkonium 2.0 Lightning es una red neuronal de ajedrez de 5.398.425 parametros desarrollada por Convergent, disenada para jugar al ajedrez con tiempos de reflexion muy cortos (0,01 s, 0,1 s y 1 s por jugada). Se distribuye como modelo ONNX junto con un motor UCI escrito en C++ para Windows x64, y emplea busqueda PUCT MCTS sobre la red. No es un modelo de lenguaje: es un evaluador de posiciones de ajedrez con cabezas de politica (4168 logits de jugada) y de valor (score esperado como `tanh(logit / 2)`).

La red se entreno en dos fases. La primera uso analisis de Stockfish procedentes de la base de datos de evaluaciones en la nube de Lichess (117,9 millones de posiciones). La segunda destilo Arkonium 1.6-Max, mezclando objetivos de Stockfish y de Max (62,3 millones de posiciones). El resultado es un modelo que, segun el autor, alcanza 2922 Elo en la escala `UCI_Elo` de Stockfish 18 a 0,1 s por jugada, con una latencia de red de 0,85 ms por llamada en una RTX 3060 Ti.

Su relevancia practica esta en el rendimiento por vatio y por milisegundo: la arquitectura squeeze-and-excitation ResNet de 10 bloques x 160 canales se eligio tras medir candidatos de 8x128, 10x128, 10x160 y 12x192 en GPU, buscando el mayor tamano que mantuviera baja la latencia. El repositorio ocupa 0,4 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Squeeze-and-excitation ResNet (10 bloques residuales x 160 canales) con cabeza de politica from-to attention y cabeza de valor |
| Parametros totales | 5.398.425 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 18 planos de 8x8 desde el lado al que le toca mover) |
| Tipos de cuantizacion | FP16 en inferencia (ONNX Runtime con CUDA y CUDA graphs); no se documentan otras |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`lightning.onnx`), distribuido con motor C++ (`bin/lightning.exe`) |
| Entradas | 18 planos de 8x8 desde la perspectiva del lado al que le toca mover |
| Salidas | 4168 logits de jugada (incluye subpromociones) y un logit de valor |
| Busqueda | PUCT MCTS con batching, virtual loss y tree reuse |

## Arquitectura y entrenamiento

La red sigue la arquitectura de Arkonium 1.6: un ResNet con modulos squeeze-and-excitation sobre 18 planos de entrada de 8x8, una cabeza de politica con atencion from-to que produce 4168 logits (incluidas las subpromociones) y una cabeza de valor cuyo logit se transforma en score esperado mediante `tanh(logit / 2)`. El tamano 10x160 se selecciono midiendo variantes en GPU (8x128, 10x128, 10x160, 12x192) y eligiendo la mayor que mantuviera baja la latencia por llamada.

El entrenamiento tuvo dos fases. La fase 1 uso la base `Lichess/chess-position-evaluations` (CC0), con 117,9 millones de posiciones y unas 1,9 pasadas, learning rate 2e-3, 220.821 pasos y 7,5 horas en una RTX 3060 Ti. El objetivo de politica fueron las jugadas candidatas de Stockfish ponderadas por su diferencia de evaluacion, y el de valor el score esperado de la mejor linea. La fase 2 destilo Arkonium 1.6-Max sobre 62,3 millones de posiciones (101.521 pasos, 3,2 horas): Max etiqueto previamente las posiciones en Kaggle (2x T4, 3,8 horas) almacenando sus 8 mejores probabilidades de jugada y su evaluacion, con checksum por bloque de datos. La perdida de politica fue 0,5 x objetivos de Stockfish + 0,5 x probabilidades de Max, y la de valor 0,7 x Stockfish + 0,3 x Max, con learning rate 4e-4 partiendo de los pesos de la fase 1. Se excluyeron las 200.000 posiciones reservadas de Arkonium 0.9.

## Capacidades

- Evaluacion de posiciones de ajedrez y seleccion de jugada mediante PUCT MCTS sobre la red.
- Generacion de jugadas legales con politica de 4168 logits que cubre promociones y subpromociones.
- Estimacion de valor de posicion como score esperado en el rango [-1, 1] via `tanh(logit / 2)`.
- Integracion como motor UCI (`bin/lightning.exe`) con opciones `NetFile`, `UseGPU`, `CudaGraphs`, `Batch`, `CPuct`, `CPuctShort`, `FPU`, `PolicyTemp` y `Move Overhead`.
- Gestion de tiempo por jugada con margen de seguridad de hasta una decima parte del tiempo asignado y batch adaptado a la latencia medida (unas seis batches por jugada).
- Ajuste de exploracion para tiempos muy cortos: `CPuctShort` 1,4 por debajo de 50 ms frente a 1,8 por defecto.
- Fallback a CPU cuando no hay GPU disponible (unas 800 evaluaciones por segundo frente a unas 6400 en RTX 3060 Ti).
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: es un motor de ajedrez especializado.

## Casos de uso

- Analisis de partidas en tiempo real: con 0,85 ms por llamada en batch 1 y unas 6400 evaluaciones por segundo, el motor puede evaluar posiciones de forma continua mientras un usuario revisa una partida, sin bloquear la interfaz.
- Ajedrez por correspondencia y entrenamiento: a 1 s por jugada el modelo ofrece un nivel alto segun las mediciones del autor, adecuado para sesiones de practica con feedback inmediato.
- Motores embebidos en aplicaciones de escritorio: el motor UCI para Windows x64 y el modelo ONNX de 0,4 GB permiten integrar el ajedrez en apps nativas sin infraestructura de servidor.
- Investigacion en busqueda MCTS: el codigo de entrenamiento en `training/` y los registros en `results/` permiten reproducir las dos fases y experimentar con PUCT, virtual loss y tree reuse.
- Benchmarking de hardware para inferencia ONNX: la latencia documentada por batch (0,85 ms en batch 1, 1,98 ms en batch 16) sirve como referencia para medir GPUs y configuraciones de CUDA graphs.
- Destilacion y ajuste fino: al estar los pesos en ONNX y la licencia ser Apache 2.0, se puede partir de esta red para destilar modelos mayores o especializar en variantes (por ejemplo, ajedrez 960) reentrenando las cabezas.
- Educacion y analisis tactico: la cabeza de politica con 4168 logits y la de valor permiten mostrar al usuario las jugadas candidatas y su evaluacion esperada en una interfaz didactica.

## Benchmarks y rendimiento

Resultados publicados por el autor (RTX 3060 Ti, una partida a la vez):

| Metrica | Valor |
|---|---|
| Rating a 0,1 s por jugada (escala `UCI_Elo` de Stockfish 18) | 2922 (IC 95 %: 2863-2986), 64 partidas contra Stockfish 18 a 2400, 2600, 2800 y 3000 |
| Contra Arkonium 1.6-Max, mismo motor C++ | +173 Elo a 0,01 s (100 partidas, IC 95 % +116 a +240); +168 Elo a 0,1 s (60 partidas, +110 a +237) |
| Contra Arkonium 1.6-Lite, mismo motor | +135 Elo a 0,01 s; +154 Elo a 0,1 s; +56 Elo a 1 s (44 partidas, -15 a +131, no significativo) |
| Fase 2 contra fase 1 a 0,1 s | 31,5 : 18,5 en 50 partidas (+92 Elo, IC 95 % +15 a +180) |
| Contra Arkonfish 1.0 (build de Stockfish 19) a 0,1 s | 0,5 : 19,5 (derrota) |

Resultados en posiciones reservadas (200.000 posiciones de Arkonium 0.9):

| Metrica | Lightning fase 1 | Lightning fase 2 (publicada) | 1.6-Lite | 1.6-Max |
|---|---:|---:|---:|---:|
| Top-1 de acuerdo con la mejor jugada de Stockfish | 51,86 % | 52,75 % | 48,96 % | 56,69 % |
| Error de valor (MSE) | 0,0389 | 0,0363 | 0,0477 | 0,0268 |
| Entropia cruzada de politica | 1,5626 | 1,5361 | 1,6598 | 1,4136 |

Latencia de red (C++ engine, RTX 3060 Ti):

| Modelo | Batch 1 | Batch 16 |
|---|---:|---:|
| Arkonium 2.0 Lightning | 0,85 ms | 1,98 ms |
| Arkonium 1.6-Lite | 0,75 ms | 1,29 ms |
| Arkonium 1.6-Max | 3,42 ms | 8,47 ms |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo pesa unos 0,4 GB en el repositorio y se ejecuta en FP16, por lo que la huella de pesos es del orden de decenas o pocos cientos de MB, mas el overhead de ONNX Runtime y las CUDA graphs.
- GPU de referencia del autor: RTX 3060 Ti, con 0,85 ms por llamada en batch 1 y unas 6400 evaluaciones por segundo en partida.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA y ONNX Runtime 1.23.2 (por ejemplo RTX 3060 Ti, RTX 4090, A100, H100); no se documentan pruebas en otras.
- Cabe en GPU de consumo: si, la RTX 3060 Ti es la plataforma de referencia.
- Opciones de despliegue: motor UCI propio `bin/lightning.exe` (Windows x64) con ONNX Runtime 1.23.2 (CUDA, FP16) y CUDA graphs por tamano de batch (1 a 32); fallback a CPU con unas 800 evaluaciones por segundo.
- Latencia y throughput: 0,85 ms por llamada en batch 1 y 1,98 ms en batch 16; aproximadamente 6400 evaluaciones por segundo en juego real con GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Bloques x canales | Latencia batch 1 (RTX 3060 Ti) | Top-1 en reservadas | Licencia |
|---|---:|---|---:|---:|---|
| Arkonium 2.0 Lightning | 5.398.425 | 10 x 160 | 0,85 ms | 52,75 % | Apache 2.0 |
| Arkonium 1.6-Lite | 3.655.753 | 10 x 128 | 0,75 ms | 48,96 % | no disponible en la informacion |
| Arkonium 1.6-Max | 58.311.785 | 30 x 320 | 3,42 ms | 56,69 % | no disponible en la informacion |

Frente a 1.6-Lite, Lightning es mas preciso (52,75 % frente a 48,96 % de Top-1) con una latencia solo ligeramente superior (0,85 ms frente a 0,75 ms) y una ventaja de +135 a +154 Elo a tiempos cortos. Frente a 1.6-Max, Lightning es mucho mas rapido (0,85 ms frente a 3,42 ms) y mas ligero (5,4 M frente a 58,3 M de parametros), pero menos preciso en Top-1 (52,75 % frente a 56,69 %) y en error de valor (0,0363 frente a 0,0268). No se dispone de comparativas con motores de ajedrez neuronales de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El rating de 2922 es en la escala `UCI_Elo` de Stockfish 18, no un rating FIDE; el autor lo advierte explicitamente.
- Contra Stockfish completo no es competitivo: a 0,1 s perdio 0,5 : 19,5 contra Arkonfish 1.0, un build de Stockfish 19.
- A 1 s por jugada la ventaja sobre Arkonium 1.6-Lite deja de ser significativa (+56 Elo, IC 95 % -15 a +131), por lo que el modelo esta pensado para tiempos muy cortos.
- El motor distribuido es solo para Windows x64; no se documentan builds para Linux o macOS.
- Depende de ONNX Runtime 1.23.2 con CUDA y CUDA graphs para alcanzar la latencia anunciada; sin GPU cae a unas 800 evaluaciones por segundo.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez frente a posiciones anomalas o ilegales.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan condiciones adicionales sobre los datos de Lichess (CC0) ni sobre la destilacion desde Arkonium 1.6-Max.
- El repositorio tiene 35 descargas y 0 likes en el momento de la consulta, lo que limita la validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Arkonium-2.0-Lightning
- Dataset de entrenamiento: https://huggingface.co/datasets/Lichess/chess-position-evaluations
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
