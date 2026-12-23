# Milkes0/astro-gambit-1

## Resumen

Astro Gambit 1 es un motor de ajedrez compacto escrito en C++20 que combina una representacion de tablero bitboard con una red neuronal de evaluacion del tipo NNUE (Efficiently Updatable Neural Network). Lo desarrolla el usuario Milkes0 y se publica en Hugging Face bajo licencia MIT. El proyecto incluye tanto el codigo del motor como los pesos entrenados (`astro_gambit_nnue_v9.bin`), con un tamano de red de 393 KB y 200.968 parametros.

El motor implementa el protocolo UCI completo, lo que permite integrarlo en cualquier interfaz de ajedrez compatible (Arena, CuteChess, lichess-bot, etc.), y anade una CLI interactiva en Python. Su propuesta es ofrecer un motor de altisimo rendimiento por vatio y por byte: la red NNUE ocupa menos de 400 KB y el motor alcanza entre 7,0 y 8,26 millones de nodos por segundo en una unica vCPU gracias a una ruta rapida AVX-512 sin ramificaciones.

La relevancia actual reside en que demuestra que una red NNUE pequena entrenada sobre 24 millones de posiciones evaluadas por Stockfish (profundidad media 28,67) puede competir con Stockfish 17.1 limitado a 2700 Elo en partidas de 100 ms por jugada, con un consumo de memoria minimo. Es un caso de estudio util para quienes trabajan en motores de juego, redes de evaluacion compactas y optimizacion de bajo nivel en C++.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor bitboard C++20 + red NNUE de doble perspectiva `(768 → 256) × 2 → 8` con SCReLU y 8 buckets de salida por fase |
| Parametros totales | 200.968 parametros en la red NNUE |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el estado es el tablero de ajedrez) |
| Tipos de cuantizacion | Pesos en int16 con cuantizacion `QA=255, QB=128, scale=400`; `quant_mae = 4.40 cp` |
| Idiomas soportados | No disponible (no aplica; entrada/salida UCI) |
| Licencia | MIT |
| Formato de pesos | Binario propio `.bin` (`astro_gambit_nnue_v9.bin`, 393 KB) |

## Arquitectura y entrenamiento

El motor combina un generador de movimientos bitboard con verificacion perft (9/9 pruebas superadas; `startpos d5` = 4.865.609 nodos en 0,086 s, 60,6 M nps) y una busqueda alpha-beta moderna: tabla de transposicion con Zobrist (principal y quiescence), PVS, aspiration windows, Null-Move Pruning dinamico, Reverse Futility Pruning con flag `improving` y refinamiento por evaluacion de TT, Razoring, IIR, Futility y Late Move Pruning, SEE pruning, History con malus gravity, Countermove heuristic, killers, LMR ajustado por historia, extensiones de jaque y delta pruning. La ruta rapida AVX-512 sin ramificaciones (`L1=256`) eleva el rendimiento de 3,3M a 7,3M nps.

La red NNUE v9 tiene arquitectura `(768 → 256) × 2 → 8` con acumulador incremental de doble perspectiva en int16, activacion SCReLU (`clamp(x, 0, 1)^2`) sin ramificaciones y 8 buckets de salida basados en fase. Se entreno sobre 24.000.000 posiciones deduplicadas del conjunto `mateuszgrzybpl/lichess-chess-positions-ml-ready-and-deduplicated` (profundidad >= 20, `avg_depth = 28.67`, `sign_agree = 83.89%`, convencion `white`), con evaluaciones de Stockfish. Metricas de validacion: `best_val_wdl_mse = 0.01619`, `quant_mae = 4.40 cp` (maximo 31,8 cp) y simetria exacta de perspectiva (`startpos: +38 / −38 cp`, sin sesgo STM).

## Capacidades

- Juego de ajedrez completo bajo protocolo UCI, compatible con interfaces estandar.
- Evaluacion posicional mediante red NNUE pura (sin evaluacion handcrafted de respaldo en la version v9).
- Busqueda alpha-beta con poda agresiva y extensiones, orientada a partidas rapidas (100 ms por jugada).
- CLI interactiva en Python (`astro_gambit_cli.py`) para jugar en terminal.
- Demo jugable en navegador mediante un Space estatico de Hugging Face.
- Verificacion perft integrada para validar la correccion del generador de movimientos.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Integracion en interfaces de ajedrez (Arena, CuteChess, BanksiaGUI): el motor expone UCI completo, por lo que basta con apuntar la interfaz al binario `astro_gambit_nnue` con el fichero de pesos v9.
- Bots de ajedrez en linea (lichess-bot): su bajo consumo de memoria (393 KB de red, Hash configurable a 32 MB) y su velocidad en 1 vCPU lo hacen adecuado para instancias pequenas o contenedores.
- Analisis de partidas en tiempo real en dispositivos modestos: con 100 ms por jugada alcanza profundidad 16 en 0,71 s, suficiente para revisiones rapidas de partidas.
- Investigacion en NNUE: el proyecto documenta la progresion v5 a v9 con ganancias de Elo medidas (+108 vs PeSTO, +191 vs v5, +89 con v8, +168 con la ruta AVX-512, +70 con v9), lo que sirve como referencia reproducible de ingenieria de caracteristicas y datos.
- Educacion y ensenanza de motores de ajedrez: el codigo C++20 y la CLI en Python permiten estudiar bitboards, busqueda alpha-beta y redes NNUE en un repositorio pequeno.
- Benchmarking de hardware: la ruta AVX-512 sin ramificaciones permite medir throughput (7,0–8,26M nps) y comparar CPUs o configuraciones de compilacion.
- Demos web sin backend: el Space estatico permite probar el motor en navegador sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados publicados por el autor contra Stockfish 17.1 en 1 vCPU, 100 ms por jugada, Hash=32 MB, aperturas emparejadas (blancas/negras), NNUE v9 pura (393 KB):

| Rival | Registro (`+ = −`) | Puntuacion | Diferencia Elo |
|---|---:|---:|---:|
| Stockfish 17.1 (`UCI_Elo 2700`, v9 base) | `+2 =2 −2` | 0,500 | 0 |
| Stockfish 17.1 (`UCI_Elo 2900`, v9 base / v1) | `+0 =5 −3` | 0,312 | −137 |
| Stockfish 17.1 (`UCI_Elo 3190`, v9 v1) | `+0 =5 −3` | 0,312 | −137 |
| Stockfish 17.1 (`UCI_Elo 3190`, v9 v2) | `+0 =1 −7` | 0,062 | −470 |
| Stockfish 17.1 completo (sin limite, v9 v2, 6g) | `+0 =2 −4` | 0,167 | −280 |

El propio autor advierte de que, con 6–8 partidas a 100 ms por jugada, la varianza estadistica es grande (aproximadamente ±120 Elo). La version anterior v6 obtuvo `+0 =0 −6` contra Stockfish 17.1 completo.

Metricas de entrenamiento y validacion de la red v9: `best_val_wdl_mse = 0.01619`, `quant_mae = 4.40 cp` (maximo 31,8 cp), `sign_agree = 83.89%` sobre 24M posiciones con `avg_depth = 28.67`.

Rendimiento del motor: 7,0–8,26M nps en bruto, profundidad 16 en 0,71 s en 1 vCPU; perft `startpos d5` = 4.865.609 nodos en 0,086 s (60,6M nps).

## Requisitos de hardware

- VRAM: no aplica; es una CPU engine. La red NNUE ocupa 393 KB en memoria y la tabla de transposicion se configura por UCI (32 MB en los benchmarks).
- CPU: cualquier x86-64 moderno; la ruta rapida AVX-512 requiere soporte AVX-512, aunque existe compilacion sin esa ruta (el autor reporta 3,3M nps sin ella frente a 7,3M con ella).
- GPU: no requiere GPU; no se ha publicado soporte GPU.
- Cabe en cualquier equipo consumer, incluidos mini-PC y contenedores de 1 vCPU.
- Opciones de despliegue: binario nativo C++20 (`./engine/astro_gambit_nnue --model models/astro_gambit_nnue_v9.bin --nn-weight 100`), CLI Python (`astro_gambit_cli.py`) y Space estatico en navegador. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no aplican a un motor de ajedrez.
- Latencia y throughput: profundidad 16 en 0,71 s en 1 vCPU; 7,0–8,26M nps en bruto; perft a 60,6M nps.

## Comparativa con modelos similares

| Motor | Tipo de evaluacion | Tamano de red | Velocidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astro Gambit 1 (v9) | NNUE pura, `(768→256)×2→8` | 393 KB, 200.968 parametros | 7,0–8,26M nps en 1 vCPU | MIT | Hugging Face (repo y Space) |
| Stockfish 17.1 | NNUE + busqueda muy optimizada | No disponible en la informacion | No disponible en la informacion | GPL-3.0 (conocida fuera de la ficha) | Descarga oficial |
| C++ PeSTO (referencia del autor) | Evaluacion handcrafted PeSTO | Sin red | No disponible | No disponible | Usado como baseline interno |
| NNUE v5/v6/v8 del mismo autor | NNUE versiones previas | 386–393 KB | Menor (sin ruta AVX-512) | MIT | Repositorio del autor |

La comparativa directa disponible es la del propio autor: Astro Gambit 1 v9 empata a 0,500 contra Stockfish 17.1 con `UCI_Elo 2700` a 100 ms por jugada, y pierde aproximadamente 137 Elo contra `UCI_Elo 2900` y 3190 en la misma condicion. No se dispone de comparativas con otros motores NNUE de codigo abierto (p. ej. Stockfish, Berserk, Ethereal) en la informacion proporcionada.

## Limitaciones y advertencias

- Las comparativas contra Stockfish se basan en 6–8 partidas por configuracion a 100 ms por jugada; la varianza es alta (aproximadamente ±120 Elo) y no debe interpretarse como una medida precisa de fuerza.
- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones; no tiene capacidades multilingues ni de vision.
- La evaluacion depende completamente de la red NNUE v9; no hay evaluacion handcrafted de respaldo documentada, por lo que un fichero de pesos ausente o corrupto deja al motor sin evaluacion.
- La ruta rapida AVX-512 solo se aprovecha en CPUs con ese conjunto de instrucciones; en otras arquitecturas el rendimiento cae (3,3M nps reportados sin la ruta).
- El entrenamiento usa posiciones de Lichess evaluadas por Stockfish; los sesgos de esas evaluaciones pueden trasladarse a la red, aunque el autor reporta simetria exacta de perspectiva y `sign_agree = 83.89%`.
- Los datos brutos de terceros no se redistribuyen; el dataset de Kaggle se cita como fuente (CC0).
- Licencia MIT: permite uso comercial y modificacion con atribucion; no hay restricciones adicionales documentadas.
- El repositorio tiene 0,0 GB reportados y 57 descargas en el momento de la consulta; el proyecto es muy reciente (creado el 2026-12-18) y cuenta con poca validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Milkes0/astro-gambit-1
- Demo jugable en navegador (Space): https://huggingface.co/spaces/Milkes0/astro-gambit-1-demo
- Dataset de entrenamiento (Kaggle): `mateuszgrzybpl/lichess-chess-positions-ml-ready-and-deduplicated`
- No se han encontrado otros enlaces (paper, blog o repositorio externo) en la informacion disponible.
