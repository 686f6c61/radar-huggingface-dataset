# Honkware/ponder-51m

## Resumen

Ponder-51M es un modelo neuronal de predicción de movimientos humanos de ajedrez desarrollado por Honkware. No es un motor de ajedrez orientado a jugar de forma óptima, sino un modelo de clonación de comportamiento (behavioral cloning) entrenado para predecir qué movimiento haría un humano en una posición dada, junto con la probabilidad de victoria/empate/derrota (WDL), la probabilidad de abandono y el tiempo de pensamiento. Con 50,92 millones de parámetros, emplea una arquitectura denominada `looped_gab` (looped transformer con atención de grafos), con `d_model=768`, 12 cabezas y 5 bloques únicos repetidos 3 veces, lo que da 15 capas efectivas.

El modelo se distribuye en formato ONNX cuantizado, con dos variantes: una INT8 para escritorio (49,41 MiB) y una W4 con `MatMulNBits` para navegador (28,01 MiB), ambas acompañadas de un reranker System-2 guiado por Stockfish y un binario WASM de Stockfish 19. La latencia reportada en CPU es de aproximadamente 21 ms (p50), lo que lo hace adecuado para inferencia en tiempo real tanto en servidor como en el navegador mediante `onnxruntime-web` con WebGPU o WASM.

Su relevancia radica en que combina predicción de comportamiento humano con señales auxiliares (Elo de ambos jugadores, relojes, historial de 20 plies) en un paquete ligero y desplegable en web, algo poco habitual en modelos de ajedrez humano, que suelen ser mucho más grandes (por ejemplo, Allie 2.1 con 9,2B de parámetros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `looped_gab` (looped transformer, `d_model=768`, 12 cabezas, 5 bloques unicos x 3 loops = 15 capas efectivas) |
| Parametros totales | 50.922.247 (50,92M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Historial de 20 plies (`history_feats [B, 20, 12]`) |
| Tipos de cuantizacion | INT8 (escritorio), W4A16 con `MatMulNBits` (navegador) |
| Idiomas soportados | no disponible (modelo especializado en ajedrez, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (`ponder_51m_int8.onnx`, `ponder_51m_w4a16_matmul_nbits.onnx`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura `looped_gab`: un transformer con pesos compartidos entre bloques que se aplica en bucle (5 bloques únicos repetidos 3 veces, 15 capas efectivas), lo que reduce el número de parámetros manteniendo profundidad efectiva. La entrada se compone de características del tablero (`board_feats [B, 64, 18]`), características temporales (`temporal_feats [B, 24]`) e historial de 20 plies (`history_feats [B, 20, 12]` con máscara). Las salidas incluyen logits de política sobre 1858 movimientos legales, WDL, logit de abandono y logits de tiempo de pensamiento en 64 bins logarítmicos de 0 a 300 s.

El entrenamiento se realizó estrictamente con datos hasta 2026-08, según la model card, y la evaluación se hizo sobre particiones de Lichess posteriores al corte (2026-09 y 2026-10) verificadas con BOT/TOS. El modelo se acompaña de un reranker System-2 compacto (`sys2_l128_3l`, 2,69 MiB en escritorio) que utiliza Stockfish 19 como guía, y de un `HpdInfoProjector` jerárquico. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de que proviene de partidas humanas de Lichess con información de Elo, relojes y tiempos de pensamiento.

## Capacidades

- Predicción de distribución de movimientos humanos legales (1858 clases) condicionada a posición, historial, Elo y relojes.
- Predicción de resultado WDL (victoria/empate/derrota) desde la perspectiva del jugador.
- Predicción de probabilidad de abandono (resign).
- Predicción de tiempo de pensamiento en bins logarítmicos de 0 a 300 s.
- Reranking opcional System-2 guiado por Stockfish 19 para mejorar la selección de movimientos.
- Inferencia en navegador mediante `onnxruntime-web` con WebGPU/WASM.
- No soporta tool calling, agentes ni capacidades multilingües (es un modelo especializado en ajedrez).

## Casos de uso

- Análisis de partidas humanas: estimar qué movimiento era más probable para un jugador de un Elo dado en cada posición, útil para herramientas de coaching y revisión de partidas.
- Simulación de oponentes humanos: generar movimientos con distribución realista según Elo y reloj, para entrenamiento o evaluación de motores y agentes.
- Detección de trampas o comportamiento anómalo: comparar la probabilidad asignada por el modelo a los movimientos jugados frente a la distribución esperada para el Elo declarado.
- Predicción de tiempos de pensamiento: modelar la gestión de reloj humana en estudios de comportamiento o en interfaces de análisis.
- Aplicaciones web interactivas: gracias al bundle W4 de 29,77 MiB y la inferencia ONNX en navegador, se puede integrar en visores de ajedrez sin backend.
- Investigación en clonación de comportamiento: servir como modelo base ligero para estudiar cómo influyen Elo, relojes e historial en la toma de decisiones humanas.
- Predicción de abandono: estimar la probabilidad de que un jugador abandone en función de la posición y el contexto temporal.

## Benchmarks y rendimiento

Datos de la model card sobre particiones post-corte de Lichess:

| Modelo | Tamano | `cal4k` Top-1 / NLL | `elite2600` Top-1 / NLL | `eval35k` Top-1 / NLL | Think MAE | Resign F1 | SF19 `Class L1` (`mHPD-80`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Allie 2.1` (9.2B MoE) | 18.400 MiB | 57,26% / 1,3025 | 63,43% / 1,0412 | n/a | n/a | n/a | 2,79 pp (0,84) |
| `Temporal-79M` | 316 MiB | 57,54% / 1,3203 | 62,18% / 1,1091 | 56,57% / 1,3280 | 6,36 s | 0,734 | 3,10 pp (1,03) |
| `Temporal-23M` | 92 MiB | 56,85% / 1,3253 | 62,96% / 1,1270 | 56,24% / 1,3370 | 6,45 s | 0,728 | 2,90 pp (1,03) |
| `Maia-3-79M` (raw) | 316 MiB | 55,59% / 1,3632 | no disponible | no disponible | n/a | n/a | no disponible |
| **Ponder-51M Desktop INT8** | 53,30 MiB | **57,28% / 1,3282** | **62,57% / 1,1319** | no disponible | no disponible | no disponible | no disponible |
| **Ponder-51M Browser W4** | 29,77 MiB | 56,72% / 1,3338 | 61,63% / 1,1400 | no disponible | no disponible | no disponible | no disponible |

Latencia CPU p50 reportada: 21,0 ms (INT8 escritorio) y 20,5 ms (W4 navegador).

## Requisitos de hardware

- VRAM estimada: el modelo es muy pequeño; en INT8 ocupa 49,41 MiB y en W4 28,01 MiB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para navegador, WebGPU o WASM.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (RTX 4090, RTX 3060, etc.), aunque no es necesario.
- Opciones de despliegue: `onnxruntime` (CPU), `onnxruntime-web` (WebGPU/WASM), con paquete Python `ponder[onnx]` desde GitHub.
- Latencia y throughput: 21,0 ms p50 en CPU (INT8 escritorio) y 20,5 ms p50 (W4 navegador), según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | `cal4k` Top-1 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Ponder-51M | 50,92M | 20 plies de historial | 57,28% (INT8) | MIT | ONNX en HF |
| Allie 2.1 | 9,2B (MoE) | no disponible | 57,26% | no disponible | no disponible |
| Temporal-79M | 79M | no disponible | 57,54% | no disponible | no disponible |
| Temporal-23M | 23M | no disponible | 56,85% | no disponible | no disponible |
| Maia-3-79M | 79M | no disponible | 55,59% | no disponible | no disponible |

Ponder-51M ofrece un rendimiento Top-1 comparable a modelos mucho mayores (Allie 2.1, 9,2B) con una fracción del tamaño y latencia de 21 ms en CPU, además de licencia MIT y despliegue ONNX en navegador.

## Limitaciones y advertencias

- Modelo especializado en ajedrez: no es un modelo de lenguaje ni soporta tareas generales.
- La predicción de movimientos humanos puede reflejar sesgos presentes en los datos de Lichess (nivel de juego, distribución de Elo, estilos).
- Riesgo de alucinación no aplica en el sentido lingüístico, pero la distribución de movimientos puede ser poco fiable en posiciones atípicas o fuera de la distribución de entrenamiento.
- El historial está limitado a 20 plies; posiciones que dependan de información anterior no se capturan.
- La evaluación se realizó sobre particiones post-corte de Lichess; el rendimiento en otras plataformas o poblaciones no está verificado.
- Licencia MIT permite uso comercial, pero se recomienda revisar las dependencias (Stockfish 19, binario WASM) y sus licencias.
- No se dispone de datos sobre sesgos demográficos ni sobre robustez frente a trampas o motores.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/ponder-51m
- Repositorio GitHub: https://github.com/Honkware/ponder
- Modelo hermano Ponder-24M: https://huggingface.co/Honkware/ponder-24m
