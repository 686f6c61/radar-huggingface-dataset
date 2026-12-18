# AQ-MedAI/Ling-3.2-flash-DSpark

## Resumen

Ling-3.2-flash-DSpark es un modelo borrador (drafter) para decodificacion especulativa paralela en una sola pasada, disenado para acelerar la inferencia de `inclusionAI/Ling-3.2-flash`. Lo publica AQ-MedAI bajo licencia MIT y se apoya en el marco SpecForge de SGLang. Se trata de un drafter nativo de 3 capas con MLA (Multi-head Latent Attention) y Sparse MoE, con 24,55B parametros totales y aproximadamente 0,49B activos, lo que lo convierte en un modelo muy ligero en computo por token pese a su tamano nominal.

Su relevancia radica en que sustituye al mecanismo MTP (Multi-Token Prediction) nativo del modelo objetivo por una decodificacion especulativa que propone 5 tokens candidatos en una unica pasada paralela (ventana de verificacion V=6, incluyendo el token bonus del objetivo). Segun las mediciones del autor, esto eleva la longitud media de aceptacion de 2,19 a 3,34 tokens por paso de verificacion y mejora el throughput end-to-end entre un 28,5% y un 56,2% frente al MTP nativo en distintos conjuntos de benchmarks.

El modelo se condiciona a las ultimas 3 capas ocultas del modelo objetivo (indices 69, 70 y 71) y esta integrado de forma nativa en SGLang (PR #52593). No es un modelo de proposito general: es un componente de infraestructura de inferencia que debe desplegarse junto al modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter de 3 capas con MLA nativa y Sparse MoE (`LingV3ForCausalLMDSparkMLA`, tag `bailing_hybrid`) |
| Parametros totales | 24.552.713.985 (~24,55B) |
| Parametros activos | ~0,49B |
| Longitud de contexto | No disponible como valor propio del drafter; la configuracion de referencia usa `context_length=32768` sobre el modelo objetivo |
| Tipos de cuantizacion | Pesos publicados en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (10 shards, 49,11 GB / 45,73 GiB) |

## Arquitectura y entrenamiento

El drafter es un modelo de 3 capas con atencion MLA nativa y capas MoE dispersas, condicionado a las representaciones de las ultimas tres capas ocultas del modelo objetivo (`[69, 70, 71]`). En cada paso de verificacion genera de forma paralela un bloque de 5 tokens candidatos (`block_size=5`), que junto con el token bonus del modelo objetivo conforman una ventana de verificacion de V=6. El objetivo es `inclusionAI/Ling-3.2-flash` en FP8, y el drafter se sirve en BF16.

El entrenamiento se realizo por destilacion sobre trayectorias en modo No-Think (`enable_thinking=false`) utilizando SpecForge, el framework de SGLang para entrenar drafters de decodificacion especulativa. El autor indica que el modelo generaliza zero-shot al modo Thinking (`enable_thinking=true`), aunque no se detallan el volumen de tokens de entrenamiento ni la composicion del dataset. La integracion en produccion se realiza mediante el algoritmo `DSPARK` de SGLang, con opciones especificas como `SGLANG_DSPARK_ENABLE_STATIC_COMMIT=1` y `SGLANG_RAGGED_VERIFY_MODE=static`.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa paralela en una sola pasada (5 tokens por paso, V=6).
- Aceptacion condicionada a las capas ocultas 69, 70 y 71 del modelo objetivo, lo que alinea las propuestas con la distribucion del modelo grande.
- Funcionamiento en modo No-Think (regimen de entrenamiento) y generalizacion zero-shot a Thinking.
- Integracion nativa con SGLang mediante `--speculative-algorithm DSPARK` y el parser `ling3` para tool calling y razonamiento del modelo objetivo.
- Soporte de despliegue tensor-parallel (TP=8 en la configuracion de referencia) y de configuraciones con attention DP y DeepEP en SM90.
- No es un modelo autonomo: no genera respuestas finales por si mismo, sino propuestas que el modelo objetivo verifica.

## Casos de uso

- Servicio de chat de baja latencia en produccion: desplegando el drafter junto a Ling-3.2-flash en SGLang con `enable_thinking=false`, el throughput single-stream pasa de 130,8 tok/s (AR FP8) a 233,0 tok/s de media en 22 benchmarks, lo que reduce el tiempo hasta el primer token completo en cargas interactivas.
- Razonamiento matematico y generacion de codigo: en estos dominios el drafter alcanza una longitud de aceptacion de 4,92 y un pico de 346,6 tok/s (2,54x sobre AR), por lo que es adecuado para asistentes de programacion y resolucion de problemas con requisitos de latencia estrictos.
- Atencion medica asistida por IA (uso de investigacion): el modelo se evalua en 11 benchmarks medicos con una mejora del 27,7% frente al MTP nativo; encaja en pipelines de resumen clinico o apoyo a la decision donde el coste por token es critico, siempre con las advertencias sanitarias correspondientes.
- Servicio de alta concurrencia: con `c=32` y 1.772 prompts, el drafter reduce la latencia p95 un 33,4% de media frente al MTP nativo (29,1 s frente a 43,7 s) y un 48,7% en tareas de contexto largo como AA-LCR-26K, lo que lo hace apto para APIs multiusuario.
- Contextos largos (hasta 32K tokens): la configuracion de referencia con `context_length=32768` y `chunked-prefill-size=8192` permite acelerar tareas de recuperacion y analisis de documentos largos sin degradar la precision (80,00% frente a 78,83% del AR en el conjunto de evaluacion).
- Integracion en pipelines CI/CD de evaluacion de modelos: al ser un drafter ligero (0,49B activos) con licencia MIT, puede incorporarse a entornos de prueba para medir el impacto de la decodificacion especulativa antes de desplegar en produccion.
- Despliegue en clusters con tensor parallelism: con ~6,1 GB por GPU a TP=8, cabe en nodos de 8x H20 o H200 junto al modelo objetivo, lo que facilita su adopcion en infraestructura existente de inferencia.

## Benchmarks y rendimiento

Configuracion de referencia: 8x NVIDIA H20 (96 GB), TP=8, BF16, contexto 32.768, `mem_fraction_static=0,88`, `max_running_requests=32`, decodificacion greedy (T=0,0), No-Think, 0 errores. Objetivo: Ling-3.2-flash FP8. Baseline: MTP nativo `314` (NEXTN, steps=3, topk=1, V=4).

| Escenario | Metrica | DSpark (BF16) | MTP nativo 314 | AR FP8 |
|---|---|---|---|---|
| Single-stream (c=1, 22 benchmarks) | Throughput medio | 233,0 tok/s (1,77x vs AR) | 1,37x vs AR | 130,8 tok/s |
| Single-stream | Longitud de aceptacion (tau) | 3,34 | 2,19 | n/a |
| Single-stream | Mejora vs MTP | +28,5% throughput (21/22), +1,15 tau (22/22) | referencia | n/a |
| Code & Math (c=1) | Throughput | 2,47x vs AR (+56,2% vs MTP); pico 346,6 tok/s, tau=4,92 | referencia | n/a |
| Medical (11 benchmarks) | Throughput | 1,69x vs AR (+27,7% vs MTP) | referencia | n/a |
| General (10 benchmarks) | Throughput | 1,89x vs AR (+32,9% vs MTP) | referencia | n/a |
| High-concurrency (c=32, 8 benchmarks, 1.772 prompts) | Throughput | +31,6% medio vs MTP (hasta +63,1% en GSM8K; 1.741,2 tok/s en MATH-500) | referencia | superado en 7/8 |
| High-concurrency | Longitud de aceptacion | 3,94 | 2,37 | n/a |
| High-concurrency | Latencia p95 | 29,1 s (-33,4% vs MTP; -48,7% en AA-LCR-26K) | 43,7 s | n/a |
| Precision (conjunto de 8 benchmarks) | Exactitud | 80,00% | 78,46% | 78,83% |

No se han publicado resultados de benchmarks independientes fuera de los proporcionados por el autor en la model card.

## Requisitos de hardware

- VRAM del drafter: 49,11 GB en BF16 repartidos en 10 shards; aproximadamente 6,1 GB por GPU con TP=8.
- Configuracion de referencia del autor: 8x NVIDIA H20 de 96 GB con TP=8, sirviendo simultaneamente el modelo objetivo Ling-3.2-flash en FP8.
- Alternativa documentada: 8x H200 (SM90) con attention DP, `--ep-size 8`, `--attn-dp-size 8` y backend DeepEP.
- GPU consumer: no disponible; el drafter no esta pensado para ejecutarse en GPUs consumer, ya que requiere co-despliegue con el modelo objetivo y soporte de SGLang con el algoritmo DSPARK.
- Opciones de despliegue: SGLang `main` (commit `3051a62e87`, PR #52593) es la unica via documentada. No se mencionan llama.cpp, Ollama, vLLM ni TGI.
- Throughput y latencia: 233,0 tok/s de media single-stream (pico 346,6 tok/s en Code & Math); 1.741,2 tok/s en MATH-500 con c=32; p95 de 29,1 s en el conjunto de alta concurrencia.
- Variables de entorno relevantes: `SGLANG_ENABLE_JIT_DEEPGEMM=1`, `SGLANG_JIT_DEEPGEMM_FAST_WARMUP=1`, `SGLANG_ENABLE_FP8_BLOCK_GEMV=1`, `SGLANG_ENABLE_MAMBA_FORK_PREFILL_SPLIT=1`, `SGLANG_OPT_FUSED_KDA_VERIFY=1`, `SGLANG_RAGGED_VERIFY_MODE=static`, `SGLANG_DSPARK_ENABLE_STATIC_COMMIT=1`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ling-3.2-flash-DSpark | Drafter especulativo (MLA + Sparse MoE, 3 capas) | 24,55B totales / ~0,49B activos | Depende del objetivo (32K en la config de referencia) | tau=3,34; +28,5% throughput vs MTP nativo (c=1); +31,6% (c=32) | MIT | Hugging Face + SGLang main |
| MTP nativo 314 de Ling-3.2-flash | Multi-Token Prediction integrado en el objetivo | No disponible | El del modelo objetivo | tau=2,19; referencia base | La del modelo objetivo | Incluido en Ling-3.2-flash |
| AR FP8 (Ling-3.2-flash sin especulacion) | Decodificacion autorregresiva estandar | No disponible | El del modelo objetivo | 130,8 tok/s single-stream; referencia inferior | La del modelo objetivo | SGLang |

No se dispone de datos de otros drafters comparables (por ejemplo, variantes EAGLE o NEXTN de terceros) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es autonomo: solo tiene sentido desplegado junto a `inclusionAI/Ling-3.2-flash` y con el algoritmo DSPARK de SGLang; no puede usarse como generador de texto independiente.
- El entrenamiento se realizo exclusivamente sobre trayectorias No-Think; la generalizacion a Thinking es zero-shot y no se cuantifica su degradacion en ese modo.
- Los benchmarks son internos del autor, con una unica configuracion de hardware (8x H20) y decodificacion greedy; no hay evaluaciones independientes publicadas.
- No se documentan los idiomas soportados ni el comportamiento multilingue del drafter.
- Riesgo de alucinacion: no aplica de forma directa porque el modelo objetivo verifica cada propuesta, pero una tasa de aceptacion baja en dominios fuera de los evaluados reduciria la ganancia de throughput.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo objetivo y las dependencias de SGLang tienen sus propias condiciones que deben verificarse por separado.
- Advertencia medica explicita del autor: destinado solo a investigacion y aceleracion de inferencia; no sustituye a profesionales sanitarios cualificados.
- Requiere versiones muy recientes de SGLang (`main` posterior al PR #52593) y variables de entorno especificas; la compatibilidad con versiones estables no esta garantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AQ-MedAI/Ling-3.2-flash-DSpark
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Commit de SGLang con soporte nativo: https://github.com/sgl-project/sglang/commit/3051a62e87
- PR de SGLang #52593: https://github.com/sgl-project/sglang/pull/52593
- SpecForge (framework de entrenamiento de drafters): https://github.com/sgl-project/SpecForge
