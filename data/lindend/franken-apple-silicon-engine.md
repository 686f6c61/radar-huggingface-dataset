# lindend/franken-apple-silicon-engine

## Resumen

Franken es un stack de inferencia bare-metal para Apple Silicon que combina, en un único proyecto, las ideas de mayor rendimiento medidas en Sushi v1.11.2, DankAttn, Splash, TensorFold, Jaynes (qwen4-rs) y Frankenstein (danveloper/frankenstein-engine). El objetivo declarado es ejecutar modelos de la familia DeepSeek, Qwen4 y Mistral 5 de forma simultánea sobre los tres recursos de cómputo del chip: GPU con Metal 4 NAX, Neural Engine (h17g/h16g) y CPU con AMX_FMA16, sin pérdida de calidad verificable (0-ULP, greedy SHA-verified).

El proyecto no es un modelo de pesos propio sino un runtime de inferencia de código abierto bajo licencia MIT, con el repositorio alojado en Hugging Face con un tamaño de solo 0,4 GB, lo que confirma que contiene lógica, binarios y scripts más que pesos. Incluye especializaciones por hardware (por ejemplo, el suelo de rendimiento para M5 Pro en DankAttn Qwen4-35B-A3B), decodificación especulativa con drafters DFlash2, caché de prefijos KV/SSM y un router automático de esfuerzo de razonamiento basado en entropía de logprobs.

Su relevancia actual radica en que ataca el cuello de botella de memoria y ancho de banda en Macs con Apple Silicon mediante offload jerárquico de expertos calientes, presupuestos de memoria y pesos configurables, prefetch desde SSD y RDMA multi-Mac, con mejoras medidas de hasta +48 % en prefilling en frío sobre DeepSeek V4.1 552B en un clúster de tres Macs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Runtime/stack de inferencia; soporta modelos transformer y MoE (DeepSeek V4.1 552B, Qwen4-35B-A3B, Mistral 5 95B/7B), con decodificación especulativa MTP y DFlash2 |
| Parámetros totales | No aplica (stack); modelos soportados: hasta 552B (DeepSeek V4.1), 35B-A3B (Qwen4), 95B/7B (Mistral 5) |
| Parámetros activos | No aplica (stack); Qwen4-35B-A3B es MoE activo, DeepSeek V4.1 552B según el modelo base (no disponible en detalle) |
| Longitud de contexto | No disponible de forma explícita; benchmarks reportados a 16K, 32K, 36K y 5,7K tokens |
| Tipos de cuantización | EXL3, MXFP4, STQ-2.7bpw (DeepSeek V4.1), W5g128 (lm_head), `mixed48` (Qwen4), BF16 en prefill/decodificación selectiva |
| Idiomas soportados | No disponible (heredados de los modelos base; no especificados en el repo) |
| Licencia | MIT |
| Formato de pesos | No disponible en el repo (los pesos se consumen de los modelos base); binarios y scripts propios |

## Arquitectura y entrenamiento

El stack distribuye la carga de inferencia entre tres motores de ejecución heterogéneos de Apple Silicon: la GPU vía Metal 4 NAX con GEMM INT8 agrupados (PAIR1 unificado de cuatro grupos), el Apple Neural Engine (`h17g`/`h16g`) mediante `_ANEInMemoryModel` en un modelo de ejecución en memoria de tipo cleanroom, y la CPU con AMX_FMA16. Sobre ese sustrato combina técnicas concretas: decodificación especulativa con drafters DFlash2 (con especialización `EPI=3`, `DF2_SUB_MERGE` extendido a `N=65536` y commit/lanzamiento de 4 carriles `lane_df2_batch` 2× más rápido), MTP con verificación greedy fusionada, `coarse2` shortlist de 2 bits, CED SWA-skip, cuantizaciones sin pérdida EXL3/MXFP4 y caching de prefijos KV/SSM con ahorro de prefijo en SSD tras 90 s de inactividad.

El sistema de memoria es el rasgo más distintivo: presupuestos composables `--memory-budget-gb` y `--weight-budget-gb`, `--expert-cache-bias auto` en lazo cerrado, `--ssd-prefetch auto`, pinning de expertos calientes del 20 % superior con protección por frecuencia (`hits >= 4`) y rollback exacto de caché (`CacheSnapshot` y `CacheUndo`), además de truncado de escala L2-óptimo (`[-16..+15]`) en la sombra `W5g128` del `lm_head`, que reduce en un 40,3 % los candidatos de recálculo exacto (de 140,8 a 84,1 de media, con 0 overflows y 100 % bit-exact). No se describe entrenamiento de pesos: es un proyecto de inferencia, no una publicación de modelo entrenado.

## Capacidades

- Inferencia multi-modelo simultánea: DeepSeek V4.1 552B, Qwen4-35B-A3B y Mistral 5 NemoChonk-Nano 95B/7B.
- Ejecución híbrida GPU + ANE + CPU AMX con reparto dinámico y especializaciones por chip (M5 Pro, M5 Ultra, M4 Pro).
- Decodificación especulativa (DFlash2 y MTP) con verificación greedy y resultados bit-idénticos.
- Caché de prefijos KV/SSM con reutilización del 90,8–98,5 % entre turnos y saltos de dominio.
- Router automático de esfuerzo de razonamiento (capítulos 11 y 13 de E.T. Jaynes) basado en entropía normalizada de logprobs y pérdida esperada asimétrica (5:1 clínico, 2:1 general), que selecciona `off`/`low`/`high`/`max` en 30–150 ms.
- Router de herramientas con tarjetas de notas (`examples/notecard_tool_router.py`), inspirado en MCP-Zero, Dynamic ReAct, Looking Is Not Picking y Don't Break the Cache: congela el esquema inicial de herramientas y añade tarjetas de parámetros al final como resultados de herramienta para no invalidar las cachés de prefijo.
- Salida estructurada JSON estricta con `json_schema` (OPFF), validación del 100 % en los benchmarks reportados.
- Sampling natural con temperatura mediante shortlist y scatter de GPU (`T > 0`).
- Configuración de herramientas adicionales a mitad de conversación preservando la caché KV/GDN (91,6–100 % de reutilización).
- Gestión de ediciones de código en ráfaga con rampa AIMD `burst_edit` sin rollback.
- Soporte de clúster multi-Mac por RDMA con tensor parallelism TP3.

## Casos de uso

- Asistente de código local en Mac Studio o Mac Mini: el stack ejecuta Qwen4-35B-A3B con `burst_edit` a 451,8 tok/s en M5 Pro, lo que permite aplicar ediciones de código en ráfagas con latencia baja y salida reproducible bit a bit, adecuado para bucles de refactorización asistida en el editor.
- Atención al cliente multicanal con herramientas: el router de tarjetas de notas reduce el coste de cambio de dominio de ~7.700 a 1.093 tokens con un 90,8–94,3 % de reutilización de caché KV/SSM, lo que hace viable mantener conversaciones largas con decenas de herramientas disponibles sin re-prefill completo.
- Generación de JSON estricto para integraciones: con `json_schema` (OPFF) y 91,4 tok/s medidos, el stack sirve respuestas validadas al 100 % para pipelines que consumen datos estructurados (pedidos, tickets, extracción de entidades) sin postprocesado correctivo.
- Enrutado clínico o de razonamiento con coste controlado: el router automático basado en entropía selecciona `off` a `max` en 30–150 ms, útil para triaje donde ciertas consultas requieren razonamiento profundo y otras deben responderse con latencia mínima (`<350 ms` de TTFA con el bypass de razonamiento en Mistral 5).
- Servicio multi-stream concurrente en un solo Mac Mini M5 Pro: 207,8 tok/s agregados en 4 flujos concurrentes (51,9 tok/s por flujo) permiten atender varias sesiones de usuarios o agentes en una sola máquina sin clúster.
- Inference de modelos muy grandes distribuidos en Mac: DeepSeek V4.1 552B cuantizado a 2,7 bpw en un clúster de 3 Mac por RDMA alcanza 1.194 tok/s de prefilling en frío a 16K y 68,7–73 tok/s de decodificación, apto para batch offline de documentos largos.
- Agentes autónomos multi-paso con caché persistente: el guardado en SSD del prefijo tras 90 s de inactividad y la reutilización de caché entre sesiones reducen el coste de retomar tareas largas en entornos de desarrollo de agentes.
- Servidor local de herramientas sobre Apple Silicon: el modo `additional_tools` a mitad de conversación sirve para asistentes que descubren herramientas dinámicamente sin invalidar la caché de contexto.

## Benchmarks y rendimiento

| Carga / modelo | Hardware | Baseline | Resultado del stack | Mejora |
|---|---|---|---|---|
| DeepSeek V4.1 552B (`STQ-2.7bpw`) prefill en frío, 16K / 32K | 3 Mac RDMA (2× M5 Pro + 1× M4 Pro) | 807,1 tok/s (16K) / 804,0 (32K) | 1.194,3 tok/s (16K) / 1.183,9 (32K); decodificación 68,7–73 tok/s | +48 % (1,48×) |
| DeepSeek V4.1 552B salto de dominio con Note-Card | 3 Mac RDMA | ~7.700 tok (36 herramientas) / 1.491 tok (9 herramientas), 0 % de caché entre dominios | 1.093 tok en frío, 94,3 %→90,8 % de reutilización KV/SSM (303 ms de prefill) | −86 % tokens, 5,3× prefill en caliente |
| Qwen4-35B-A3B (`mixed48`) + Note-Card | Mac Mini M5 Pro 64 GB | ~2.805 tok/s (36K), arranque ANE 7.863 ms, prompt 1.484 tok | 2.978–3.188 tok/s, arranque ANE 358 ms, 1.025 tok, 98,5 % de reutilización (297 ms) | 20,4× arranque ANE, 4,5× turno en caliente |
| Mistral 5 NemoChonk-Nano 95B/7B | Mac Mini M5 Pro 64 GB | 54,9 tok/s plano (73,5 con MTP de serie); 1.648,8 tok/s prefill | 75,5 tok/s media (77,9 clínico); 1.687,3 tok/s prefill a 5,7K | +37,5 % frente a plano, +2,7 % frente a MTP de serie |
| Qwen4-35B-A3B (`mixed48`), flujo único en `:8081` | Mac Mini M5 Pro | 99,4 tok/s | 109,7 tok/s | +10,4 % |
| Qwen4-35B-A3B (`mixed48`), prosa 256 tokens con especulación | Mac Mini M5 Pro | 114,6 tok/s wall (117,9 dec) | 125,7 tok/s wall (129,8 dec); 256/256 idénticos | +9,7 % |
| Qwen4-35B-A3B (`mixed48`), 4 flujos concurrentes | Mac Mini M5 Pro | 134,0→188,8 tok/s agregados | 207,8 tok/s agregados (51,9/flujo) | +55,1 % total (+10,1 % vs oMLX089) |
| Edición de código en ráfaga (`burst_edit` AIMD) | Mac Mini M5 Pro | 355,8 tok/s | 451,8 tok/s | +27,0 % |
| JSON estricto (`OPFF`, `json_schema`) | Mac Mini M5 Pro | Sin restricciones | 91,4 tok/s, 100 % válido | — |

Optimizaciones internas medidas: reducción del 40,3 % de candidatos de recálculo exacto en la sombra `W5g128` del `lm_head` (0 overflows, 100 % bit-exact); trims del drafter DFlash2 (`df2.gu` de 0,326 a 0,291 ms, −10,7 %; `df2.tk1` de 0,095 a 0,026 ms, −73 %); `DF2_SUB_MERGE` para `N=65536`; y calibración de `Df2RowCost` para M5 Pro (1,45 ms/fila frente a 0,526 de M5 Ultra).

## Requisitos de hardware

- Hardware objetivo declarado: Apple Silicon con GPU Metal 4 NAX, Neural Engine `h17g`/`h16g` y CPU con AMX_FMA16. Todas las cifras medidas corresponden a Mac Mini M5 Pro de 64 GB (un nodo) o a un clúster de 3 Mac (2× M5 Pro + 1× M4 Pro) unido por RDMA.
- VRAM/UNIFIED MEMORY: no se publica un requisito mínimo explícito. El repo integra `--memory-budget-gb` y `--weight-budget-gb` composables, y los modelos se sirven con pesos repartidos entre memoria unificada y almacenamiento, por lo que la memoria de partida la fija el usuario. Las mediciones con Qwen4-35B-A3B y Mistral 5 95B/7B se hicieron con 64 GB unificados.
- GPU equivalentes: no aplica; el stack no está preparado para CUDA. La comparativa de mercado son Mac con chip M4 Pro, M5 Pro, M5 Ultra y clústers RDMA.
- CABE EN CONSUMER: sí en equipos Apple Silicon de 64 GB; los modelos de 552B requieren clúster multi-Mac por RDMA (al menos 3 nodos según los benchmarks).
- OPCIONES DE DESPLIEGUE: binarios propios `bin/sushi` y `bin/dankattn`, servidor HTTP en `:8081`, oMLX v0.8.9 integrado, RDMA TP3 para multi-Mac y acceso a caché de prefijos en SSD.
- LATENCIA Y RENDIMIENTO: prefill de 5,7K a 1.687,3 tok/s (Mistral 5 en M5 Pro); 1.194 tok/s de prefill a 16K (DeepSeek V4.1 en 3 Mac); decodificación de 68,7–73 tok/s (DeepSeek V4.1), 109,7 tok/s en flujo único y 207,8 tok/s agregados en 4 flujos (Qwen4-35B-A3B), 75,5 tok/s medios (Mistral 5); TTFA inferior a 350 ms con razonamiento desactivado; arranque ANE de 358 ms.

## Comparativa con modelos similares

| Aspecto | Franken (este stack) | Sushi v1.11.2 (upstream) | oMLX v0.8.9 | Frankenstein (danveloper) |
|---|---|---|---|---|
| Tipo | Stack de inferencia Apple Silicon | Stack de inferencia Apple Silicon | Runtime MLX | Stack de inferencia |
| Modelos soportados | DeepSeek V4.1 552B, Qwen4-35B-A3B, Mistral 5 95B/7B | DeepSeek V4.1, Mistral 5 | Modelos del ecosistema MLX | Según documento del proyecto (no disponible) |
| Motores | Metal 4 NAX + ANE + CPU AMX | Metal 4 NAX + CPU | GPU Metal (MLX) | No disponible |
| Licencia | MIT | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada |
| Rendimiento declarado | Ver tabla de benchmarks: +48 % prefill, +55,1 % agregado en 4 flujos, +27 % en edición de código | Base comparativa | 188,8 tok/s agregados en el escenario medido | No disponible |
| Caché de prefijos | KV/SSM con guardado en SSD y tarjetas de notas | Caché PAIR1 + ledger estático | Caché con ahorro en SSD | No disponible |

No se han publicado comparativas homogéneas con motores CUDA equivalentes (vLLM, TGI, llama.cpp) en la información disponible; la afinidad al hardware Apple hace que la comparación directa con esos runtimes no sea significativa.

## Limitaciones y advertencias

- Exclusividad de plataforma: todas las optimizaciones dependen de Metal 4 NAX, ANE `h17g`/`h16g` y AMX_FMA16; no hay soporte CUDA ni de GPUs de otros fabricantes descrito.
- Repositorio con 0 descargas y 0 likes y fecha de creación muy reciente (20 de diciembre de 2026): no hay evidencia de uso en producción ni de auditoría externa.
- Las cifras de rendimiento proceden del propio autor y se midieron en escenarios concretos (M5 Pro de 64 GB y clúster de 3 Mac); no hay reproducciones independientes disponibles.
- Caché de prefijos y guardado en SSD implican datos persistentes en disco: conviene auditar contenido sensible antes de desplegarlo en entornos multiusuario.
- Dependencia de cuantizaciones agresivas (2,7 bpw en DeepSeek V4.1, W5g128 en `lm_head`, `mixed48` en Qwen4) que el autor declara sin pérdida verificada bit a bit, pero que no se han validado de forma independiente en tareas de calidad.
- El pinning de expertos calientes del 20 % superior y el prefetch automático desde SSD introducen comportamiento adaptativo difícil de predecir; conviene validar latencias en p99 antes de fijar SLA.
- Al no publicarse los idiomas soportados ni el pipeline, las capacidades multilingües y la compatibilidad con el entorno `transformers` quedan sin confirmar.
- La licencia MIT cubre el código de este repositorio; los pesos de DeepSeek, Qwen y Mistral tienen licencias propias que el usuario debe revisar antes de uso comercial.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el router de razonamiento no los corrige.

## Enlaces

- Hugging Face: https://huggingface.co/lindend/franken-apple-silicon-engine
- Sushi v1.11.2 Combo (GitHub): https://github.com/lindendoss/sushi-combo (rama `main`)
- DankAttn Franken (GitHub): https://github.com/lindendoss/dankattn-franken
- Referencias citadas en la model card: arXiv:2506.01056 (MCP-Zero), arXiv:2509.20386 (Dynamic ReAct), arXiv:2606.16364 (Looking Is Not Picking), arXiv:2601.06007 (Don't Break the Cache), arXiv:2508.21433 (sin título en la información proporcionada)
