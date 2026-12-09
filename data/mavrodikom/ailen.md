# mavrodikom/ailen

## Resumen

Ailen es un motor de ajedrez neuronal distribuido como coleccion de pesos en formato ONNX y PyTorch, desarrollado por el autor mavrodikom. No es un modelo de lenguaje: es una red neuronal de evaluacion y politica de movimientos disenada para integrarse en un motor UCI escrito en Rust que combina `cozy-chess`, el runtime `ort` con soporte CUDA/FP16 y `shakmaty-syzygy` para tablas de finales. La arquitectura es una Dense ResNet con modulos Squeeze-and-Excitation, una cabeza Policy factorizada sobre 4168 movimientos y una cabeza Value con salida WDL (Win, Draw, Loss).

El repositorio publica una linea de modelos escalonada por tamano: desde `ailen-tiny-v1` con 615 388 parametros (2,4 MB en FP32) hasta `ailen-medium-v1.3` con 10 485 332 parametros (40,1 MB en FP32 o 20,4 MB en FP16 mixto). La entrada de la red son 20 planos de tablero de 8x8 orientados al lado que mueve, con forma `[B, 20, 8, 8]`.

La relevancia actual del proyecto radica en su enfoque de ingenieria: pesos ligeros exportados a ONNX para inferencia acelerada por GPU (el autor reporta mas de 8000 posiciones por segundo en GPU para el modelo insignia), un motor UCI nativo y un pipeline de entrenamiento por refuerzo con self-play y ajuste sobre partidas de Lichess. El modelo insignia alcanza, segun la model card, unos 2513 Elo frente a Stockfish 2650 en las condiciones de prueba del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense ResNet con Squeeze-and-Excitation, cabeza Policy factorizada (4168 movimientos) y cabeza Value WDL |
| Parametros totales | 10 485 332 (medium v1.3); 3 238 316 (small v3); 615 388 (tiny v1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada de 20 planos 8x8) |
| Tipos de cuantizacion | FP32 y FP16 (mixed FP16/FP32 en la variante insignia) |
| Idiomas soportados | No aplica (motor de ajedrez); la model card declara ru y en para la documentacion |
| Licencia | MIT |
| Formato de pesos | ONNX (inferencia), PyTorch `.pt` (entrenamiento/exportacion) |

Especificaciones adicionales por variante:

| Variante | Parametros | Formato y tamano | Tactica Top-1 / Top-3 | WDL |
|---|---:|---|---:|---:|
| medium-v1.3-fp16 | 10 485 332 | ONNX mixed FP16/FP32, 20,4 MB | 90,0% / 98,0% | 79,8% |
| medium-v1.3 | 10 485 332 | ONNX/PT FP32, 40,1 MB | 90,0% / 98,0% | 79,8% |
| medium-v1.2 | 10 485 332 | ONNX/PT FP32, 40,1 MB | 88,6% / 98,0% | 75,9% |
| medium-v1.1-fp16 | 10 485 332 | ONNX FP16, 20,1 MB | 86,5% / 97,4% | 75,0% |
| medium-v1-fp16 | 10 485 332 | ONNX FP16, 20,1 MB | 83,2% / 97,0% | 72,5% |
| small-v3-witty-fp16 | 3 238 316 | ONNX FP16, 6,2 MB | 79,7% / 93,8% | 89,9% |
| small-v3-gm-fp16 | 3 238 316 | ONNX FP16, 6,2 MB | 78,7% / 93,7% | 86,6% |
| small-v3-fp16 | 3 238 316 | ONNX FP16, 6,2 MB | 78,2% / 93,6% | 85,4% |
| tiny-v1 | 615 388 | ONNX FP32, 2,4 MB | 37,5% / 62,6% | 54,3% |

## Arquitectura y entrenamiento

La red es una ResNet densa con bloques Squeeze-and-Excitation, un diseno habitual en motores de ajedrez neuronales (similar en espiritu a Leela Chess Zero o KataGo) que permite recalibrar canales de caracteristicas segun su relevancia. La entrada son 20 planos de 8x8 orientados al lado que mueve, lo que codifica piezas, turno y derechos de enroque de forma canonica. La cabeza Policy es factorizada y produce logits sobre 4168 movimientos posibles, mientras que la cabeza Value emite tres probabilidades WDL (victoria, tablas, derrota) en lugar de un escalar de evaluacion.

El entrenamiento combina aprendizaje por refuerzo con self-play y ajuste fino sobre partidas de Lichess (la variante v1.2 se describe explicitamente como "tras reentrenamiento en partidas de Lichess"). La model card menciona que la base medium-v1 se entreno sobre 5,31 millones de posiciones y que la v1.1 incorporo self-play y finales. No se detalla el numero total de tokens ni la composicion exacta del dataset, ni si se empleo RLHF o DPO (no aplica en el sentido de LLM). El proyecto incluye un pipeline de entrenamiento y una arena web en el repositorio de GitHub.

## Capacidades

- Evaluacion de posiciones de ajedrez y seleccion de movimientos mediante las cabezas Policy y Value.
- Busqueda con MCTS integrada en el motor UCI (el modelo aporta priors y evaluacion; la busqueda la gestiona el motor).
- Salida WDL calibrada para decisiones de riesgo (util en gestion de tiempo y estilo de juego).
- Soporte de tablas de finales Syzygy a traves de `shakmaty-syzygy` en el motor.
- Inferencia por lotes (BatchSize configurable, p. ej. 256) para acelerar la busqueda en GPU.
- Ejecucion en CPU o GPU mediante ONNX Runtime (`CUDAExecutionProvider` / `CPUExecutionProvider`).
- Protocolo UCI estandar, compatible con GUIs de ajedrez y herramientas de analisis.
- Variantes de estilo: `witty` (agresivo, orientado a bullet/blitz) y `gm` (posicional).
- No dispone de capacidades de lenguaje, vision, audio, tool calling ni agentes; es un motor de ajedrez especializado.

## Casos de uso

- Analisis de partidas en GUI de ajedrez (Arena, CuteChess, BanksiaGUI): el motor expone UCI y puede configurarse con `setoption name WeightsFile value ...` para seleccionar la red; util para revisar partidas con evaluacion WDL.
- Motor de entrenamiento para jugadores de club: la variante `small-v3-gm` ofrece un estilo posicional con solo 6,2 MB y ~1956 Elo frente a SF 2000, adecuada para sparring en portatiles sin GPU.
- Sparring de bullet y blitz: `small-v3-witty` prioriza agresividad y velocidad, con 6,2 MB que caben en cualquier equipo y latencia baja.
- Investigacion en RL para ajedrez: el repositorio incluye pipeline de entrenamiento y arena, y los pesos `.pt` permiten reentrenar o hacer fine-tuning sobre nuevas posiciones.
- Despliegue en servicios de analisis por lotes: con ONNX Runtime y `BatchSize` alto (256) y FP16 en GPU, el modelo insignia procesa mas de 8000 posiciones por segundo, apto para evaluar corpus de partidas a gran escala.
- Integracion en plataformas web de ajedrez: el formato ONNX y el tamano reducido (20,4 MB) permiten servir inferencia en contenedores ligeros o incluso en el navegador con runtime ONNX.
- Benchmarking de tecnicas de evaluacion: la salida WDL y la cabeza Policy factorizada sirven para estudiar calibracion y seleccion de movimientos frente a motores clasicos.

## Benchmarks y rendimiento

Datos reportados en la model card (condiciones de prueba del autor, no verificables de forma independiente):

| Modelo | Tactica Top-1 / Top-3 (`puzzles_sf`) | WDL | Elo reportado |
|---|---:|---:|---:|
| medium-v1.3-fp16 | 90,0% / 98,0% | 79,8% | ~2513 vs SF 2650 |
| medium-v1.2 | 88,6% / 98,0% | 75,9% | No disponible |
| medium-v1.1-fp16 | 86,5% / 97,4% | 75,0% | ~2755 vs SF 2500 |
| medium-v1-fp16 | 83,2% / 97,0% | 72,5% | No disponible |
| small-v3-witty-fp16 | 79,7% / 93,8% | 89,9% | No disponible |
| small-v3-gm-fp16 | 78,7% / 93,7% | 86,6% | No disponible |
| small-v3-fp16 | 78,2% / 93,6% | 85,4% | ~1956 vs SF 2000 |
| tiny-v1 | 37,5% / 62,6% | 54,3% | ~1030 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo. El throughput reportado es de mas de 8000 posiciones por segundo en GPU para el modelo insignia.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo insignia ocupa 20,4 MB (FP16 mixto) o 40,1 MB (FP32) en disco, y la VRAM en inferencia es del orden de decenas o pocos cientos de MB segun el tamano de lote.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA para el proveedor `CUDAExecutionProvider`; A100/H100 no son necesarias, una RTX 4090 o incluso GPUs de gama media son suficientes. La CPU es una alternativa viable para las variantes small y tiny.
- Cabe en cualquier GPU de consumo e incluso en CPU; `tiny-v1` (2,4 MB) funciona en entornos muy limitados.
- Opciones de despliegue: ONNX Runtime (Python, C++, Rust via `ort`), motor UCI `ailen.exe`, y exportacion a PyTorch para entrenamiento.
- Latencia y throughput: el autor reporta mas de 8000 posiciones por segundo en GPU con el modelo insignia; el rendimiento en CPU no se detalla. El uso de `BatchSize` alto (256) mejora la utilizacion de GPU durante la busqueda.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Elo / rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Ailen medium-v1.3 | 10,5 M | ONNX / PT | ~2513 vs SF 2650 | MIT | Hugging Face + GitHub |
| Leela Chess Zero (redes pequenas) | Variable (millones) | Protocolo LC0 | Elo alto segun red y hardware | GPL / varias | lczero.org |
| Stockfish NNUE | Variable (redes NNUE) | NNUE | Referencia de fuerza; Elo superior en configuraciones grandes | GPLv3 | stockfishchess.org |
| KataGo (redes pequenas) | Variable | ONNX / otros | Fuerte en Go, no en ajedrez | MIT / otras | GitHub |

La comparacion directa es limitada: las cifras de Elo de Ailen son las reportadas por el autor frente a Stockfish con niveles concretos, y no hay datos independientes. Frente a LC0 y Stockfish NNUE, Ailen destaca por su licencia MIT permisiva y su tamano muy reducido, no por fuerza absoluta.

## Limitaciones y advertencias

- Fuerza de juego moderada: el modelo insignia se situa en torno a 2513 Elo segun el autor, por debajo de Stockfish y LC0 en configuraciones fuertes.
- Cifras no verificadas de forma independiente; los Elo y porcentajes de tactica provienen de la model card y de la arena del propio autor.
- El rendimiento depende del motor de busqueda (MCTS) y de la configuracion de tiempo; los pesos por si solos no determinan la fuerza.
- Riesgo de errores tacticos en posiciones complejas, especialmente en las variantes small y tiny (tiny-v1 con 37,5% Top-1).
- La evaluacion WDL puede estar mal calibrada fuera de la distribucion de entrenamiento (por ejemplo, posiciones de estudio o finales poco frecuentes).
- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta tool calling; cualquier uso fuera del ajedrez no esta soportado.
- Licencia MIT permisiva para uso comercial, pero se recomienda citar el proyecto y revisar las dependencias del motor (cozy-chess, ort, shakmaty-syzygy) por sus propias licencias.
- Para produccion, conviene validar el rendimiento en el hardware objetivo y fijar la version de los pesos, ya que el repositorio ha evolucionado rapidamente (v1 a v1.3).

## Enlaces

- Hugging Face: https://huggingface.co/mavrodikom/ailen
- Repositorio del motor, pipeline de entrenamiento y arena web: https://github.com/mavrodikomsd-eng/ailen
- No se han encontrado papers, blogs o demos adicionales en la informacion proporcionada.
