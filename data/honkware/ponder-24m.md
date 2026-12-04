# Honkware/ponder-24m

## Resumen

Ponder-24M es un modelo de predicción de movimientos de ajedrez humano desarrollado por Honkware. No es un motor de ajedrez tradicional orientado a maximizar la fuerza de juego, sino un modelo de clonación de comportamiento entrenado para predecir qué movimiento haría un humano en una posición dada, condicionado por su Elo, el tiempo restante y el tiempo pensado. Con 24,23 millones de parámetros, se posiciona como la variante compacta de la familia Ponder, empaquetada en INT8 para ejecución en navegador.

La arquitectura es un transformer con bucles (`looped_gab`) de 4 bloques únicos repetidos 3 veces (12 capas efectivas), con `d_model=576` y 9 cabezas de atención. El modelo se distribuye como un bundle ONNX de 25,57 MiB que incluye el modelo System-1 en INT8, un reranker System-2 guiado por Stockfish y el binario WASM de Stockfish 19, lo que permite inferencia completamente del lado del cliente con un p50 de 29,9 ms en CPU.

Su relevancia radica en la combinación de tamaño reducido, cuantización INT8 pura y soporte para `onnxruntime-web` con WebGPU y WASM, lo que lo hace adecuado para aplicaciones web interactivas de análisis de ajedrez humano, entrenadores y simuladores de jugadores sin necesidad de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `looped_gab` (looped transformer), `d_model=576`, 9 cabezas, 4 bloques únicos x 3 bucles = 12 capas efectivas |
| Parametros totales | 24.230.000 (24,23M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada estructurada: tablero 64x18, temporal 24, historial 20x12) |
| Tipos de cuantizacion | INT8 (System-1); bundle completo con reranker System-2 y Stockfish 19 WASM |
| Idiomas soportados | no disponible (modelo especifico de ajedrez, sin procesamiento de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, `ponder_1_24m_int8.onnx` de 23,88 MiB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer con bucles (`looped_gab`): 4 bloques únicos que se aplican 3 veces, dando 12 capas efectivas con solo 4 conjuntos de pesos. La entrada es estructurada y específica del ajedrez: `board_feats [B, 64, 18]` (representación del tablero), `temporal_feats [B, 24]` (información temporal como relojes y Elo) e `history_feats [B, 20, 12]` con máscara de historial. Las salidas incluyen `policy_logits [B, 1858]` (movimientos legales), `wdl_logits [B, 3]` (victoria/tablas/derrota), `resign_logit [B]` y `think_logits [B, 64]` (bins logarítmicos de 0 a 300 s).

El entrenamiento se realizó mediante clonación de comportamiento sobre partidas humanas verificadas por BOT/TOS de Lichess, con un corte estricto de datos en 2026-08. El bundle incorpora un reranker System-2 de 0,49 MiB guiado por Stockfish y un proyector convexo `HpdInfoProjector` de 10 parámetros. La cuantización INT8 usa operaciones estándar de ONNX (Cast + Mul con descompresión de pesos plegada en la inicialización de sesión), sin operadores personalizados, lo que garantiza compatibilidad con todas las builds de `onnxruntime-web`.

## Capacidades

- Predicción de movimientos de ajedrez humano condicionada por Elo, relojes y tiempo pensado.
- Estimación de probabilidad por movimiento (`policy_logits` sobre 1858 movimientos legales) y distribución de resultados WDL.
- Predicción de tiempo de reflexión (`think_logits`, bins de 0 a 300 s) y logit de abandono (`resign_logit`).
- Reranking opcional System-2 guiado por Stockfish 19 para mejorar la calidad de la selección de movimientos.
- Proyección de información HPD (`HpdInfoProjector`) para ajuste de comportamiento.
- Ejecución en navegador mediante `onnxruntime-web` con WebGPU y WASM.
- Inferencia en CPU con p50 de 29,9 ms.
- No soporta tool calling, agentes, visión, audio ni procesamiento de lenguaje natural.

## Casos de uso

- Análisis de partidas humanas: el modelo predice el movimiento más probable de un jugador de un Elo dado, permitiendo identificar errores típicos y comparar la jugada real con la esperada para ese nivel.
- Entrenadores de ajedrez web: integrado en el navegador vía `onnxruntime-web`, puede mostrar al usuario qué jugaría un humano de su nivel en cada posición sin enviar datos a un servidor.
- Simulación de jugadores para entrenamiento: genera movimientos plausibles de rangos de Elo concretos para practicar contra perfiles humanos realistas en lugar de motores perfectos.
- Análisis de gestión del tiempo: la salida `think_logits` permite estudiar patrones de reflexión y detectar anomalías en el uso del reloj.
- Detección de trampas y comportamiento anómalo: comparar la probabilidad asignada por el modelo a las jugadas reales frente a las esperadas para el Elo declarado puede señalar partidas sospechosas.
- Aplicaciones educativas offline: el bundle de 25,57 MiB cabe en una PWA y funciona sin conexión, útil para plataformas de enseñanza en entornos con conectividad limitada.
- Investigación en clonación de comportamiento: sirve como referencia compacta para estudiar cómo modelos pequeños capturan sesgos humanos en dominios estructurados.

## Benchmarks y rendimiento

Datos publicados en la model card sobre splits post-corte (2026-09 y 2026-10) verificados BOT/TOS de Lichess:

| Variante | Tamano bundle | `cal4k` Top-1 / NLL | `elite2600` Top-1 / NLL | `mHPD-80` | SF19 Class L1 | Rapid 10+0 SF19 Elo |
|---|---|---|---|---|---|---|
| Maia-3-79M (raw) | 316,0 MiB | 55,59% / 1,3632 | 59,51% / 1,2434 | 0,34 pp | 2,80 pp | 1642 (0/12) |
| Temporal-23M | 92,0 MiB | 56,85% / 1,3253 | 62,96% / 1,1270 | 1,03 pp | 2,90 pp | 1474 (0/12) |
| Ponder-24M (INT8 Sys1) | 23,88 MiB | 56,92% / 1,3410 | 61,63% / 1,1531 | 0,18 pp | 3,01 pp | 1413 (1/12) |
| Ponder-24M + Sys2 v1 + HPD | 25,57 MiB | 56,72% / 1,3378 | 62,02% / 1,1450 | 0,11 pp | 1,05 pp | 1749 (0/12) |
| Ponder-24M + Sys2 v2 m96_3l | 26,45 MiB | 57,00% / 1,3386 | 62,26% / 1,1391 | 0,44 pp | 1,68 pp | 1309 |
| Ponder-24M + Sys2 v2 l128_3l | 27,39 MiB | 57,05% / 1,3380 | 62,10% (16k) | 0,69 pp | 1,54 pp | 1696 (0/12) |

El modelo System-1 en FP32 alcanza 55,85% / 1,3551 en `eval35k`. La latencia p50 en CPU es de 29,9 ms para la variante INT8 de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en INT8; el bundle completo ocupa 25,57 MiB en disco.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU; en servidor, CPU es suficiente dada la latencia de 29,9 ms.
- Cabe en cualquier GPU de consumo e incluso en navegadores sin GPU dedicada mediante WASM.
- Opciones de despliegue: `onnxruntime` (Python), `onnxruntime-web` con WebGPU/WASM, paquete `ponder[onnx]` desde GitHub.
- Latencia: p50 de 29,9 ms en CPU para System-1 INT8; el reranker System-2 añade una pasada adicional con Stockfish 19 WASM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 `elite2600` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ponder-24M | 24,23M | Tablero + temporal + historial | 61,63% (Sys1) / 62,02% (con Sys2) | MIT | ONNX, navegador |
| Ponder-51M | no disponible (variante superior) | Igual que Ponder-24M | 61,63% (W4) / 62,57% (INT8 desktop) | MIT | ONNX, navegador y escritorio |
| Temporal-23M | 23M | Serie temporal de posiciones | 62,96% | no disponible | no disponible |
| Maia-3-79M | 79M | Tablero | 59,51% | no disponible | no disponible |

Ponder-24M ofrece el mejor equilibrio tamano/rendimiento de la comparativa en su rango, con la ventaja adicional de licencia MIT y ejecución en navegador.

## Limitaciones y advertencias

- Modelo específico de ajedrez: no procesa lenguaje natural, imágenes ni audio; no admite tool calling ni razonamiento multi-paso general.
- Sesgos de los datos de Lichess: el comportamiento aprendido refleja la distribución de jugadores de esa plataforma y puede no generalizar a otros contextos o estilos de juego.
- Riesgo de predicciones poco realistas fuera del rango de Elo o formatos de tiempo representados en el entrenamiento.
- El rendimiento en `cal4k` (56,92%) es inferior al de Temporal-23M (56,85% en Top-1 pero mejor NLL) y al de la variante System-2 v2 l128_3l (57,05%); la elección de variante afecta al equilibrio precisión/latencia.
- El reranker System-2 depende de un binario de Stockfish 19 WASM, lo que añade una dependencia externa y consume recursos adicionales.
- Licencia MIT permite uso comercial, pero el binario de Stockfish 19 incluido tiene su propia licencia (GPL) que debe verificarse por separado.
- Corte de entrenamiento en 2026-08: no incorpora patrones de juego posteriores a esa fecha.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/ponder-24m
- Repositorio GitHub: https://github.com/Honkware/ponder
- Modelo hermano Ponder-51M: https://huggingface.co/Honkware/ponder-51m
