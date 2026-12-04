# Convergent-ch/Arkonium-2.0-Nano

## Resumen

Arkonium 2.0 Nano es una red neuronal de ajedrez de tamano muy reducido desarrollada por Convergent, con tan solo 79.565 parametros y un fichero ONNX de 0,2 MB. No es un modelo de lenguaje: es una red de evaluacion de posiciones de ajedrez que se integra en un motor de busqueda PUCT Monte Carlo tree search (MCTS) escrito en C++ (el motor de Arkonium 2.0 Lightning) y que se ejecuta integramente en CPU, sin necesidad de GPU. Resuelve el problema de disponer de un motor de ajedrez competitivo en hardware modesto.

La red se entrena en dos fases: primero con posiciones de Lichess etiquetadas con evaluaciones de Stockfish, y despues por destilacion del modelo mayor Arkonium 1.6-Max (58,3M de parametros). Su fuerza medida es de 2574 puntos en la escala `UCI_Elo` de Stockfish 18 (intervalo del 95 %: 2437-2708) a 1 segundo por jugada en CPU, sobre 48 partidas.

Es relevante por su extrema eficiencia: demuestra que con menos de 80K parametros y busqueda MCTS barata se puede alcanzar un nivel de juego notable, lo que lo hace util para entornos con recursos limitados, ajedrez embebido, investigacion sobre destilacion y evaluacion de motores ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNet (trunk de 24 canales y 6 bloques residuales) con cabeza de politica from-to attention y cabeza de valor |
| Parametros totales | 79.565 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada: 18 planos de 8 x 8 desde el lado al turno) |
| Tipos de cuantizacion | FP16 (fichero ONNX); no se documentan otras |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP16) y safetensors (motor Python) |

## Arquitectura y entrenamiento

La red sigue el diseno de la familia Arkonium escalado a la baja: un trunk SE-ResNet con 24 canales y 6 bloques residuales, una cabeza de politica con atencion from-to (dimension de clave 16, 4168 logits que codifican from*64+to mas 72 subpromociones) y una cabeza de valor pequena con 4 canales y 28 unidades ocultas. La evaluacion de valor se obtiene como `tanh(logit / 2)`. La entrada son 18 planos de 8 x 8 desde la perspectiva del lado al turno. Se entrenaron tres formas de ~79,5K parametros durante 5M posiciones; la mas profunda y estrecha (24 x 6) gano por un margen pequeno y se entreno a fondo.

El entrenamiento uso unas 83M posiciones en total en una sola RTX 3060 Ti, en menos de una hora de GPU. La fase 1 (16 minutos) uso 40M posiciones de Lichess/chess-position-evaluations con evaluaciones de Stockfish como objetivo, con schedule WSD, lr 2e-3 y batch 1024. La fase 2a (11 minutos) anadio 29M posiciones de destilacion de Arkonium 1.6-Max, mezclando su politica y valor con los objetivos de Stockfish, lr 1e-3. La fase 2b (unos 5 minutos) anadio 13,7M posiciones mas de destilacion a lr 4e-4, con ganancias ya practicamente planas (top-1 de 37,63 % a 37,69 %). Los pesos se inicializaron aleatoriamente.

## Capacidades

- Evaluacion de posiciones de ajedrez: devuelve politica (4168 logits de movimientos) y valor (logit de puntuacion esperada).
- Juego de ajedrez mediante busqueda PUCT MCTS integrada en el motor C++ de Arkonium 2.0 Lightning.
- Ejecucion en CPU pura: el paquete solo incluye la build CPU de ONNX Runtime (`UseGPU=false`).
- Protocolo UCI: se puede cargar en cualquier GUI de ajedrez compatible con UCI mediante `bin/lightning.exe`.
- Opciones UCI configurables: `CPuct`, `FPU`, `PolicyTemp`, `Batch` y `Move Overhead`.
- Motor Python alternativo (`python/uci.py`) que carga el fichero safetensors y permite jugar en terminal.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: es exclusivamente una red de ajedrez.

## Casos de uso

- Motor de ajedrez en hardware modesto: desplegar `lightning.exe` con la red Nano en un PC sin GPU para jugar a nivel de club (~2574 en escala UCI_Elo de Stockfish) con un consumo de recursos minimo.
- Integracion en GUI de ajedrez: cargar el motor como cualquier engine UCI en Arena, CuteChess o similar para analisis y partidas.
- Ajedrez embebido o en entornos con restricciones: el fichero ONNX de 0,2 MB y los 79,5K parametros permiten ejecutarlo en dispositivos de bajos recursos mediante ONNX Runtime CPU.
- Investigacion sobre destilacion de conocimiento: el modelo documenta con detalle el proceso de destilacion desde un modelo mayor (58,3M) a uno diminuto, con metricas de holdout, util como referencia reproducible.
- Benchmarking de motores ligeros: sirve como linea base de bajo coste para comparar tecnicas de busqueda y evaluacion en CPU.
- Educacion y experimentacion: el codigo de entrenamiento (`training/`) y el motor C++ (`engine/`) permiten estudiar el pipeline completo de un motor neuronal de ajedrez.
- Analisis de posiciones por lotes: usar la salida de politica y valor directamente en Python para etiquetar o evaluar conjuntos de posiciones sin busqueda.

## Benchmarks y rendimiento

Resultados en el holdout compartido de Arkonium de 200.000 posiciones:

| Modelo | Parametros | Top-1 | Value MSE | Policy CE |
|---|---|---|---|---|
| Nano tras fase 1 | 79.565 | 37,0 % | 0,093 | 2,160 |
| Nano tras fase 2 | 79.565 | 37,7 % | 0,089 | 2,129 |
| Arkonium 2.0 Lightning | 5,4M | 52,8 % | 0,036 | 1,536 |

Seleccion de forma (5M posiciones):

| Forma | Parametros | Holdout policy CE | Holdout value BCE | Top-1 |
|---|---|---|---|---|
| 32 canales x 3 bloques | 79.489 | 2,452 | 0,601 | 31,2 % |
| 28 x 4 | 79.685 | 2,441 | 0,602 | 31,3 % |
| 24 x 6 | 79.565 | 2,439 | 0,601 | 31,5 % |

Fuerza medida frente a Stockfish 18 a 1 s por jugada:

| Ajuste de Stockfish 18 | Victorias | Tablas | Derrotas | Inacabadas |
|---|---|---|---|---|
| 1900 | 9 | 2 | 1 | 0 |
| 2200 | 8 | 1 | 2 | 1 |
| 2500 | 6 | 1 | 5 | 0 |
| 2800 | 5 | 2 | 3 | 2 |

Estimacion: 2574 [2437, 2708] en la escala `UCI_Elo` de Stockfish 18.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para CPU. El fichero ONNX ocupa 0,2 MB.
- GPU recomendadas: no se requiere GPU. El paquete solo incluye la build CPU de ONNX Runtime.
- Cabe en cualquier CPU de consumo; no necesita GPU dedicada.
- Rendimiento medido: unos 7.000 nodos por segundo por partida con tres partidas en paralelo en la misma CPU, y unos 12.700 nodos por segundo en solitario.
- Opciones de despliegue: motor C++ UCI (`bin/lightning.exe`, Windows, recomendado) y motor Python (`python/uci.py`) con ONNX Runtime o safetensors.
- Tiempo de entrenamiento de referencia: menos de una hora en una RTX 3060 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Rating (escala Stockfish 18) | Notas |
|---|---|---|---|
| Arkonium 2.0 Nano | 79.565 | 2574 a 1 s | CPU, ONNX 0,2 MB, Apache 2.0 |
| Arkonium 2.0 Lightning | 5,4M | 2922 a 0,1 s | Mayor, mismo motor |
| Arkonium 0.9 | 25,2M | 2910 a 0,5 s | Mayor |
| Arkonium 1.6-Max | 58,3M | 3096 a 1,5 s | Modelo mayor de la familia |

No se dispone de datos de benchmarks frente a motores de ajedrez de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La calificacion esta en la escala `UCI_Elo` de Stockfish 18; no es comparable con ratings FIDE ni en linea.
- El tamano de muestra es pequeno (48 partidas), por lo que el intervalo es amplio (2437-2708).
- El resultado depende de la CPU y del control de tiempo; se midio con tres partidas compartiendo una CPU.
- La calidad de la red por si sola es mucho menor que la de los modelos mayores (top-1 37,7 % frente a 52,8 % de Lightning); la mayor parte de la fuerza proviene de la busqueda.
- El motor C++ solo se distribuye para Windows y con build CPU de ONNX Runtime.
- El campo `player_device` de `results/rate-sf18-1s.json` indica "cuda" por defecto del script, pero las partidas se jugaron en CPU segun el campo `search`.
- Licencia Apache 2.0, que permite uso comercial; conviene revisar las condiciones de los datos de entrenamiento (Lichess/chess-position-evaluations es CC0).

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Arkonium-2.0-Nano
- Arkonium 2.0 Lightning: https://huggingface.co/Convergent-ch/Arkonium-2.0-Lightning
- Arkonium 1.6-Max: https://huggingface.co/Convergent-ch/Arkonium-1.6-Max
- Arkonium 0.9: https://huggingface.co/Convergent-ch/Arkonium-0.9
- Dataset Lichess/chess-position-evaluations: https://huggingface.co/datasets/Lichess/chess-position-evaluations
