# burrowdweller/spinfield-zero

## Resumen

SpinFieldZero es un motor de ajedrez neuronal de 2,01 millones de parametros publicado por el usuario burrowdweller en Hugging Face. Su particularidad es que sustituye una capa de geometria ajedrecistica por un sistema fisico interno: cada casilla mantiene 80 espines tridimensionales (vectores unitarios) que se rotan y relajan bajo un campo magnetico efectivo a lo largo de seis rondas de evolucion interna, en lugar de sumar vectores de caracteristicas como en un transformer convencional.

El modelo se distribuye como un ONNX de 9,42 MB en fp32 (4,01 MB en fp16) orientado a ejecucion en navegador, con un motor de busqueda `BFM-Turbo` que vive en `browser/entry.js`. Ha sido entrenado en tres fases: `v1` sobre 102,6 millones de posiciones de partidas humanas, `v2` con 27.731 partidas de self-play y `v3`/`v3.1` mediante destilacion suave de 2,0 millones de evaluaciones de Stockfish 19 con `MultiPV=5`.

La relevancia de esta version `v3.1` es que alcanza, segun el autor, unos 2975 Elo en la escala de Stockfish 16 con 10,45 CPL en el holdout de 100 FEN a 1,0 s por jugada, manteniendo exactamente la misma arquitectura y tamano de grafo que versiones anteriores. Es un experimento de investigacion sobre inductivos fisicos aplicados a ajedrez, no un motor de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de ajedrez con capa de geometria exacta sin pesos y dinamica de espines 3D (80 espines unitarios por casilla, 6 rondas de evolucion tipo LLG); no es un transformer |
| Parametros totales | 2,01 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por posicion de tablero) |
| Tipos de cuantizacion | no disponible; se publican pesos fp16 (4,01 MB) y fp32 ONNX (9,42 MB) |
| Idiomas soportados | no disponible (dominio ajedrez, sin idioma natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (`browser/spinfield_zero.onnx`, 9.416.794 bytes) y checkpoint PyTorch (`checkpoint_best.pt`, compatible `strict=True` con `spinfield_zero_geom.py`) |

## Arquitectura y entrenamiento

La arquitectura combina dos piezas. Por un lado, una capa de geometria ajedrecistica exacta y sin pesos que calcula ataques legales, defensas, rayos bloqueados y clavadas por rayos X directamente a partir del layout de piezas. Por otro, un nucleo recurrente en el que cada casilla aloja 80 espines unitarios tridimensionales independientes; durante seis rondas cada casilla agrega influencias procedentes de la atencion y del grafo exacto de ataques ajedrecisticos, forma un campo magnetico efectivo y rota y relaja sus espines bajo ese campo, con tasas fisicas (`gamma`, `alpha`, `dt`) entrenables con un LR 0,2x para proteger la estabilidad de los atractores. Las cabezas de politica y valor reciben LR 1,0x y el tronco 0,5x con un anclaje L2 suave hacia `v2`.

El entrenamiento se apoya en los 102,6 millones de posiciones de partidas humanas de `v1`, las 27.731 partidas de self-play de `v2` y, para `v3.1`, una destilacion suave sobre 2,0 millones de evaluaciones de Stockfish 19 con `MultiPV=5`. El optimizador `Muon` se sustituye por `MP-2S`, con precondicionamiento de gradiente de Kronecker bilateral a p = 1/4, amortiguacion automatica de Marchenko-Pastur y raices cuartas inversas de Newton-Schulz sin SVD en FP32 IEEE-754, amortiguadas por Frobenius RMS. El LR sigue un enfriamiento `WSD` con `1 - sqrt(q)` en el ultimo 20% del entrenamiento, temperatura Boltzmann decaida de 0,045 a 0,025, y ponderacion 1,5x en valor para posiciones `Q ≈ 0.5` y 1,5x en politica para huecos de solo-jugada (`top1_q - top2_q`). El autor reporta 45 minutos de entrenamiento en 1x RTX 4070 para la fase de destilacion.

## Capacidades

- Evaluacion de posiciones de ajedrez: politica sobre movimientos legales y estimacion de valor de la posicion.
- Busqueda con mejor minimax primero (`BFM-Turbo`) con bandas de confianza (LCB) implementada en JavaScript (`browser/entry.js`).
- Extraccion automatica de relaciones ajedrecisticas exactas (ataques, defensas, clavadas, rayos bloqueados) sin coste de parametros.
- Ejecucion en navegador mediante ONNX (compatible con el flujo de `browser/manifest.json`).
- Soporte de self-play y destilacion como parte del pipeline de entrenamiento publicado.
- No se documentan capacidades de lenguaje natural, generacion de texto, vision, audio, tool calling ni agentes.

## Casos de uso

- Motor de ajedrez en navegador: al distribuirse como un unico ONNX de 9,42 MB mas `browser/entry.js`, puede integrarse en una web ligera sin backend; adecuado para analisis interactivo de partidas y puzzles.
- Analisis de huecos tacticos: el entrenamiento pondera 1,5x posiciones de solo-jugada, por lo que el modelo es util para localizar errores graves y unicas secuencias de movimientos en partidas humanas.
- Reentrenamiento e investigacion sobre arquitecturas fisicas: el codigo y el pipeline (entrenamiento, self-play, destilacion de Stockfish) permiten estudiar inductivos alternativos a la atencion estandar.
- Sistemas de evaluacion offline en el cliente: al no requerir GPU ni red, encaja en entornos con computo local (por ejemplo analizadores de partidas empaquetados en escritorio).
- Benchmark de tecnicas de optimizacion de segundos orden: `MP-2S` y el enfriamiento `WSD` pueden reproducirse sobre el mismo dato para estudiar destilacion con modelos diminutos.
- Integracion en pipelines de analisis de partidas: el valor de posicion y la politica pueden usarse para ranking de movimientos en herramientas educativas de ajedrez.

## Benchmarks y rendimiento

Datos reportados en la model card para `v3.1` (no verificados de forma independiente):

| Prueba | Resultado | Contexto |
|---|---|---|
| H2H vs `v3` (20 partidas, 0,50 s/mv) | `+2 =17 -1` (52,5%, +17 Elo) | Mismo motor `BFM-Turbo` |
| Holdout 100 FEN, `BFM-Turbo` 1,0 s | 10,45 CPL | Mejor registro frente a 10,66 en `v3` |
| Top-1 en validacion SF19 (10k posiciones) | 47,40% | Base 46,79% en `v3` |
| vs Stockfish 16 (1,0 s vs 100 ms), Elo 2850 | `+5 =5 -0` (75,0%) | Sin derrotas |
| vs Stockfish 16 (1,0 s vs 100 ms), Elo 3000 | `+0 =8 -2` (40,0%) | 8 tablas |
| Elo estimado SF16 | ~2975 | +67 frente a `v3` |
| vs Stockfish 19 (1,0 s vs 100 ms), Elo 2850 | `+1 =8 -1` (50,0%) |  |
| vs Stockfish 19 (1,0 s vs 100 ms), Elo 3000 | `+0 =6 -4` (30,0%) | Elo estimado SF19 ~2852 |
| Combinado SF16 + SF19 (40 partidas) | 19,5/40 | Empate exacto con `v3` |

La ablacion de busqueda documenta que el batch ramping dinamico al estilo Othello y el early-stopping inteligente fueron descartados por rendir `-108 Elo` (`+0 =14 -6` frente a `BFM-Turbo` plano).

## Requisitos de hardware

- Inferencia en CPU: el modelo es un ONNX de 9,42 MB en fp32 (4,01 MB fp16), ejecutable en navegador sin GPU.
- VRAM para entrenamiento: la fase de destilacion de `v3.1` se realizo en 1x RTX 4070 durante 45 minutos.
- GPU recomendadas: RTX 4070 o superior para reentrenamiento; no se documentan requisitos minimos.
- Cabe en GPU consumer: si, con margen amplio (4,01 MB de pesos fp16).
- Despliegue: ONNX en navegador via `browser/entry.js` + `browser/manifest.json`; `checkpoint_best.pt` para PyTorch; se desconoce soporte de vLLM, llama.cpp, Ollama o TGI (no son servidores de LLM, el pipeline es `other`).
- Latencia y throughput: no disponibles; el entrenamiento reporta `537 ms` frente a `531 ms` por jugada en partidas de control `0.50s/mv` comparando `v3.1` y `v3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Notas |
|---|---|---|---|---|
| SpinFieldZero `v3.1` | 2,01 M | Posicion de tablero | MIT | ONNX, ~2975 Elo SF16 (1,0 s vs 100 ms) |
| `burrowdweller/spinfield-weightless` | 0 (capa geometrica sin entrenamiento) | Posicion de tablero | no disponible | Sibling sin pesos segun el autor |
| Stockfish 16 / 19 | no aplica (alpha-beta clasico) | Posicion de tablero | GPLv3 (Stockfish) | Referencia contra la que se mide |
| Modelos de ajedrez tipo Leela Chess Zero | decenas de millones | Posicion de tablero | GPL (proyecto Lc0) | No hay datos comparativos en esta ficha |

No hay benchmarks cruzados contra otros modelos neuronales de ajedrez en la informacion disponible; la comparativa se limita a las referencias contra Stockfish y a las versiones propias del autor.

## Limitaciones y advertencias

- El propio autor aclara que pese al nombre "Zero" el modelo tiene 2,01 millones de parametros aprendidos; "Zero" se refiere solo a la capa geometrica sin pesos.
- Los resultados Elo son autodeclarados y provienen de partidas cortas (20 a 40) contra Stockfish con control desbalanceado (1,0 s frente a 100 ms); la varianza es alta.
- El rendimiento contra Stockfish 19 queda en ~2852 Elo, es decir, por debajo del estimado frente a Stockfish 16; la cifra de ~2975 Elo debe leerse como estimacion en la escala SF16.
- No se documentan capacidades fuera del dominio ajedrez ni soporte multilingue.
- El estado `Q ≈ 0.5` y los pesos de valor/politica estan ajustados a posiciones de juego; el comportamiento en posiciones artificiales o de composicion no esta documentado.
- Licencia MIT, sin restricciones conocidas para uso comercial.
- La verificacion del checkpoint `checkpoint_best.pt` depende de `spinfield_zero_geom.py` (compatibilidad `strict=True`).
- Riesgo de alucinacion en el sentido clasico no aplica (no genera texto), pero la politica puede producir movimientos no optimos en posiciones fuera de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/burrowdweller/spinfield-zero
- Modelo hermano sin pesos: https://huggingface.co/burrowdweller/spinfield-weightless
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
