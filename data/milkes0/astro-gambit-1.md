# Milkes0/astro-gambit-1

## Resumen

Astro Gambit 1 es un motor de ajedrez compacto publicado por el usuario Milkes0 en Hugging Face. No es un modelo de lenguaje: se trata de un motor UCI escrito en C++20 con representacion bitboard, combinado con evaluadores neuronales ligeros (una red NNUE de tipo SCReLU y un MLP denso en NumPy). El objetivo del proyecto es conseguir fuerza de juego competitiva con un binario de apenas 143 KB y pesos de menos de 400 KB, ejecutandose en una sola CPU sin GPU.

El motor destaca por su velocidad: entre 9 y 13 millones de nodos por segundo (nps) en modo Turbo con auto-vectorizacion AVX-512, y 7,7-9,2M nps en modo NNUE puro con evaluacion 100 % neuronal. Incluye busqueda alpha-beta moderna (PVS, aspiration windows, Null-Move Pruning, LMR logaritmico, quiescence con delta pruning, tabla de transposicion Zobrist, killers e historia) y un libro de aperturas con 2.331 posiciones y 1.876 aperturas nombradas.

Es relevante para desarrolladores interesados en motores de ajedrez de bajo coste computacional, en tecnicas de evaluacion neuronal cuantizada en int16 y en integraciones UCI para bots de Lichess, CuteChess o Arena. La licencia MIT y la ausencia de dependencias pesadas facilitan su reutilizacion y su despliegue en entornos modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de ajedrez bitboard C++20 + evaluador NNUE SCReLU int16 (8 output buckets) y MLP NumPy denso |
| Parametros totales | 197.377 en NNUE v5 (386 KB); 552.321 en MLP v4-wide-dense; NNUE v6 ocupa 393 KB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | int16 para NNUE (QA=255, QB=64, scale=400); float32 para pesos C++ del MLP |
| Idiomas soportados | No disponible (motor de ajedrez, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | `.npz` (NumPy, 2,0 MB) y `.bin` (float32 crudo, 2,2 MB); NNUE en `models/astro_gambit_nnue.bin` (386 KB) |

## Arquitectura y entrenamiento

El componente de busqueda es un motor bitboard en C++20 con verificacion perft (9/9 tests superados; `startpos d5` = 4.865.609 nodos en 0,086 s, 60,6M nps). La busqueda implementa Zobrist TT, PVS, aspiration windows, Null-Move Pruning, Reverse Futility Pruning, Futility Pruning, Log LMR, extensiones de jaque, quiescence con delta pruning y heuristicas de killers e historia. El binario compilado ocupa 143 KB.

El evaluador neuronal tiene dos variantes. La NNUE v5 usa arquitectura `(768 → 256) × 2 → 1` con doble perspectiva de acumulador, activacion SCReLU (`clamp(x, 0, 1)^2`) y cuantizacion int16; se entreno durante 35 epocas en GPU Kaggle en 239,3 s con perdida WDL sigmoid MSE sobre 2.546.873 posiciones deduplicadas (SF18 + fen_analysis con peso 2×, chessData 1×, excluyendo `tactic_evals.csv` por ruido en las etiquetas). La validacion reporta `best_val_wdl_mse = 0,00978`, `corr(material_stm, wdl_stm) = +0,591` y `quant_mae = 10,07 cp`, con sesgo STM matematicamente nulo (`startpos: +55 / −55 cp`). La NNUE v6 introduce 8 output buckets sobre `(768→256)×2→8` con 393 KB.

El MLP legacy (`v4-wide-dense`) tiene arquitectura `789 → 512 → 256 → 64 → 1` (552.321 parametros, 773 caracteristicas dispersas del tablero mas 16 caracteristicas densas de ajedrez), entrenado sobre 1.349.320 posiciones deduplicadas con `best_val_mse = 0,0616`, `best_val_mae = 0,1588` y `corr(material, y) = +0,628`. La suite estatica `bench.py` supera 7/7 pruebas con `+8 cp` en posicion inicial y `corr(NN, PeSTO) = 0,836`.

## Capacidades

- Juego de ajedrez completo mediante protocolo UCI, compatible con CuteChess, Arena, bots de Lichess y una CLI de terminal incluida (`astro_gambit_cli.py`).
- Tres modos de evaluacion seleccionables: NNUE v6 hibrido (`--backend nnue --nn-weight 75`, por defecto), NNUE v6 puro (`--nn-weight 100`, 100 % neuronal a 7,7-9,2M nps, profundidad 14 en 0,83 s en 1 vCPU) y Turbo (`--backend cpp --nn-weight 0`, PeSTO con bishop pair y estructura de peones a 9-13M nps).
- Busqueda alpha-beta con poda avanzada y quiescence search.
- Libro de aperturas con 2.331 posiciones y 1.876 aperturas nombradas.
- Backend Python alternativo con bitboards y evaluador NumPy.
- Verificacion perft integrada y suite de benchmarks (`bench.py --suite eval,tactics,speed` y `--suite match`).
- No dispone de generacion de texto, vision, audio, tool calling ni capacidades multilingues.

## Casos de uso

- Bot de ajedrez en Lichess: el binario expone UCI y puede conectarse a la API de bots de Lichess con un wrapper ligero; su velocidad de 9-13M nps en 1 vCPU permite jugar partidas con controles de tiempo rapidos sin GPU.
- Analisis de partidas en local: la CLI interactiva (`astro_gambit_cli.py`) permite explorar posiciones y variantes con profundidades de 14 plies en menos de un segundo, util para estudio personal o para generar etiquetas de evaluacion.
- Integracion en torneos automaticos con CuteChess o Arena: el protocolo UCI completo y el tamano reducido del binario (143 KB) facilitan ejecutar muchas instancias en paralelo en un servidor modesto.
- Generacion de datasets de ajedrez etiquetados: el evaluador NNUE puro puede servir para puntuar posiciones a millones de posiciones por segundo, alimentando pipelines de entrenamiento de otros motores o de modelos de analisis.
- Investigacion en evaluacion neuronal cuantizada: la implementacion NNUE int16 con SCReLU y 8 output buckets es un caso de estudio reproducible para medir el impacto de la cuantizacion (`quant_mae = 10,07 cp`) y del numero de buckets en fuerza de juego.
- Ensenanza de motores de ajedrez: el codigo C++20 con bitboards, perft verificado y busqueda alpha-beta moderna sirve como material didactico para cursos de programacion de motores.
- Evaluacion de hardware y SIMD: los benchmarks de nps permiten medir el rendimiento de AVX-512 y de la cache de evaluacion en distintas CPU, util para pruebas de rendimiento de compiladores o de CPUs.

## Benchmarks y rendimiento

Progresion reportada por el autor (partidas contra la linea base indicada en cada fila):

| Version | Backend | Récord vs baseline | Score | Elo | Notas |
|---|---|---|---:|---:|---|
| `v1-broken` | Python | 1-0-9 vs PeSTO | 0,100 | −382 | Etiquetas sesgadas por `tactic_evals.csv` |
| `v3-clean` | Python | 2-1-7 vs PeSTO | 0,250 | −191 | Elimina CSV ruidoso |
| `v4` (w=0,75, sin opt.) | Python | 0-2-8 vs PeSTO | 0,100 | −382 | `val_mse = 0,0616`, 7,9k eval/s |
| `v4` (w=0,75, rapido) | Python | 1-4-5 vs PeSTO | 0,300 | −147 | Evaluacion bitboard de una pasada (+235 Elo) |
| `v4` (w=0,25, rapido) | Python | 5-3-2 vs PeSTO | 0,650 | +108 | Eval 7/7, `stm_bias = 36 cp`, 41k eval/s |
| `C++ NN=25` | C++20 | 5-1-0 vs Python v4 | 0,917 | ≈ +418 | 708k nps, d10 en 0,76 s |
| `C++ Turbo (NN=0)` | C++20 | 8-2-0 vs C++ NN=25 | 0,900 | +382 | 9-13M nps, d14 en <1 s en 1 vCPU |
| `NNUE v5 (100 % NN)` | C++20 | 5-8-7 vs C++ Turbo | 0,450 | −35 | +477 Elo vs MLP v4 puro, 8,3M nps, 386 KB |
| `NNUE v5 (75 % NN)` | C++20 | 10-6-4 vs C++ Turbo | 0,650 | +108 | NNUE SCReLU int16 incremental, 386 KB |
| `NNUE v6 (100 % NN)` | C++20 | 8-5-7 vs NNUE v5 (100 %) | 0,525 | +17 | 8 output buckets, 393 KB, d14 en 0,83 s |
| `NNUE v6 (75 % NN)` | C++20 | 12-6-2 vs NNUE v5 (75 %) | 0,750 | +191 | Campeon; +35 Elo vs C++ Turbo (9-4-7) |

Metricas de perft: 9/9 tests superados; `startpos d5` = 4.865.609 nodos en 0,086 s (60,6M nps). Metricas del evaluador NNUE v5: `best_val_wdl_mse = 0,00978`, `corr(material_stm, wdl_stm) = +0,591`, `quant_mae = 10,07 cp`. Metricas del MLP v4: `best_val_mse = 0,0616`, `best_val_mae = 0,1588`, `corr(material, y) = +0,628`.

## Requisitos de hardware

- VRAM: no requiere GPU. El motor corre integramente en CPU; los pesos NNUE ocupan 386-393 KB y el MLP 2,0-2,2 MB, por lo que caben en cache L2/L3 de cualquier CPU moderna.
- GPU recomendadas: no aplica. El entrenamiento del NNUE se realizo en GPU Kaggle (35 epocas en 239,3 s), pero la inferencia es solo CPU.
- CPU: cualquier x86-64 con C++20; AVX-512 acelera la auto-vectorizacion hasta 9-13M nps en modo Turbo. En 1 vCPU se alcanza profundidad 14 en 0,83 s con NNUE puro.
- Despliegue: binario nativo `engine/astro_gambit_cpp` con protocolo UCI, wrapper Python `engine/uci_wrapper.py`, CLI `astro_gambit_cli.py` y backend Python puro. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: 9-13M nps en Turbo, 7,7-9,2M nps en NNUE v6 puro, 708k nps en la variante `C++ NN=25` inicial, 41k eval/s en el backend Python `v4` (w=0,25).

## Comparativa con modelos similares

| Motor | Parametros / tamano | Evaluacion | Velocidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astro Gambit 1 (NNUE v6, 75 %) | 393 KB NNUE | Hibrida NNUE + PeSTO | 9-13M nps (Turbo), 7,7-9,2M nps (NNUE puro) | MIT | Hugging Face, repo con C++20 y Python |
| C++ PeSTO Turbo (incluido en el mismo repo) | Sin red neuronal | PeSTO con bishop pair y estructura de peones | 9-13M nps | MIT | Incluido en Astro Gambit 1 |
| MLP v4-wide-dense (legacy del mismo repo) | 552.321 parametros, 2,0-2,2 MB | MLP NumPy puro | 41k eval/s (Python) | MIT | Incluido en Astro Gambit 1 |
| Stockfish 18 | No disponible en la informacion | NNUE propia | No disponible en la informacion | GPL-3.0 (segun conocimiento general, no verificado en la informacion) | Usado como fuente de etiquetas de entrenamiento |

No se dispone de datos de benchmarks frente a motores externos como Stockfish, Leela Chess Zero o Komodo en la informacion proporcionada; las comparativas del autor son internas entre versiones del propio proyecto.

## Limitaciones y advertencias

- El modo C++ Turbo (`NN=0`) es mas fuerte que el modo hibrido MLP (`NN=25`) en controles de tiempo fijos, porque un MLP de 552K parametros sin actualizaciones incrementales NNUE int16 cuesta aproximadamente 4 plies de profundidad de busqueda.
- El proyecto es experimental y con 0 descargas y 2 likes en Hugging Face; no hay evidencia de uso en produccion ni de validacion externa independiente.
- Los Elo reportados son relativos a lineas base internas del propio proyecto (PeSTO, versiones previas), no a ratings absolutos de listas como CCRL o TCEC.
- El dataset de entrenamiento excluye `tactic_evals.csv` tras una auditoria de convenciones de signo; versiones anteriores con ese fichero mostraban sesgo y ruido en las etiquetas.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma porque no es un modelo de lenguaje.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte.
- La model card queda truncada en la seccion de limitaciones ("A natural next step is"), por lo que puede haber caveats adicionales no publicados.
- No se especifican requisitos minimos de CPU ni compatibilidad con arquitecturas ARM; la auto-vectorizacion AVX-512 depende de la CPU objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Milkes0/astro-gambit-1
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
