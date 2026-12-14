# Lucebox/LuceQwen4-35B-Fast-GGUF

## Resumen

LuceQwen4-35B-Fast es una compilacion GGUF optimizada del modelo Qwen/Qwen4-35B-A3B de Alibaba Qwen Team, publicada por Lucebox bajo licencia Apache 2.0. El modelo base es un MoE hibrido DeltaNet + QSA con 35B parametros totales y 3B activos, al que se anade una tabla PLE de n-gramas de 20,5B parametros y un drafter MTP embebido en el bloque 40. La contribucion de Lucebox es una variante de razonamiento conciso que reduce drasticamente la verbosidad del modo thinking sin degradar la precision.

El resultado declarado por el autor es un 2,62x de aceleracion extremo a extremo (reduccion del 50,6% en tokens generados, +18,0% en velocidad de decodificacion y +2,96 pp de aceptacion del drafter MTP) sobre 130 preguntas de test oficiales de Hugging Face mas 32 comprobaciones adicionales de seguridad y tool calling. La compilacion mantiene compatibilidad total con `luce_server` y `llama.cpp` sin cambios en prompts, plantillas ni runtime.

Es relevante ahora porque aborda uno de los cuellos de botella practicos de los modelos con modo razonamiento: el exceso de tokens de pensamiento que dispara la latencia y el coste en produccion. Ademas, la separacion en dos shards (tronco y tabla PLE) permite cargar la tabla PLE por `mmap` desde CPU, lo que hace viable el modelo en GPUs de 24-32 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido DeltaNet + QSA con tabla PLE de n-gramas y drafter MTP embebido (blk.40) |
| Parametros totales | 56.376.690.560 (incluye tronco 35B + tabla PLE de 20,5B) |
| Parametros activos | 3B (tronco MoE) |
| Longitud de contexto | Hasta 256K con KV cache Q8_0 (segun configuracion de referencia) |
| Tipos de cuantizacion | UD-Q4_K_XL (Q4_K/Q5_K/Q6_K MoE + Q8_0 dense + Q6_K head + Q5_K MTP + IQ4_NL PLE), IQ4_NL, Q8_0 |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoints en 2 shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas DeltaNet (atencion lineal con estado recurrente) y QSA (atencion completa) en una arquitectura hibrida, con capas MoE de 35B parametros totales y 3B activos por token. Lucebox anade dos componentes: una tabla PLE (`per_layer_token_embd`) de 20,5B parametros que actua como memoria de n-gramas y se carga por `mmap` sin syscalls desde CPU, y un drafter MTP (multi-token prediction) embebido en el bloque 40 que permite decodificacion especulativa nativa.

Sobre el ajuste de razonamiento conciso, la model card no detalla el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si documenta es el efecto medido: la variante Fast reduce la generacion de tokens de razonamiento un 49,6-57,9% segun el benchmark, con un impacto minimo en precision (0,8 pp de caida en el combinado de 130 problemas en `luce_server`, y una mejora de 5,4 pp en el escenario BF16 sin terminador forzado de thinking, donde el base truncaba 6 de 130 respuestas por limite de tokens). La preservacion de prosa generica se mantiene en 0,0179 nats de KL y 92,8% de Top-1 sobre 16 pasajes no vistos.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modos `reasoning_effort` (`off`, `low`, `high`); el modo `off` emite 0 tokens de razonamiento.
- Codigo: 39/40 en HumanEval con ejecucion real; el base obtiene 40/40, por lo que la perdida es de un problema.
- Matematicas: 31/40 en MATH-500 (niveles 1-5) y 46/50 en MMLU-Pro.
- Tool calling y function calling: 8/8 en las pruebas del autor (llamada simple, paralela, SQL, edicion de ficheros, restriccion de no-herramienta y multi-turno con resultado de herramienta).
- Cumplimiento de restricciones multi-regla en system prompts largos: 12/12 en LongSysPrompt-12.
- Decodificacion especulativa nativa mediante drafter MTP embebido (blk.40), con tasa de aceptacion media del 77,63%.
- Soporte de contexto largo (hasta 256K con KV cache Q8_0) y hasta 10 slots concurrentes en configuracion dual-GPU.
- Capacidades multilingues: solo ingles declarado en la model card.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite mantener historiales largos y bases de conocimiento en el mismo contexto; el modo `reasoning_effort=off` reduce latencia en respuestas simples.
- Generacion de codigo en produccion: soporta tool calling y ejecucion verificada en HumanEval, por lo que puede integrarse en pipelines de CI/CD para generar parches, editar ficheros o consultar bases de datos SQL mediante herramientas.
- Agentes autonomos con multi-step reasoning: el drafter MTP y la reduccion del 50,6% en tokens hacen viable ejecutar cadenas de razonamiento largas con menor coste por tarea y mayor throughput por GPU.
- Razonamiento matematico asistido: adecuado para resolver problemas de nivel competicion (MATH-500) en entornos donde la latencia importa, con una perdida de precision de 2,5 pp respecto al base a cambio de 1,69x de aceleracion.
- Evaluacion de cumplimiento normativo: las pruebas de restricciones multi-regla (12/12) y de integridad (5/6) lo hacen util para generar respuestas que deban respetar un conjunto de reglas estrictas definidas en system prompt.
- Despliegue en hardware de consumo o workstation: la version IQ4_NL cabe en GPUs de 24 GB con la tabla PLE en CPU por `mmap`, y la UD-Q4_K_XL en 32 GB, lo que permite servir el modelo en estaciones de trabajo AMD ROCm sin cluster.
- Servicio multi-tenant: con `--max-concurrency 10` en configuracion dual-GPU (R9700 + Strix Halo) se pueden atender hasta 10 slots concurrentes de 256K tokens, adecuado para plataformas de inferencia interna.

## Benchmarks y rendimiento

Resultados declarados por el autor en `luce_server` sobre ROCm (UD-Q4_K_XL, KV Q8_0, MTP activo, concurrencia 4, `reasoning_effort=high`, temperatura 0,0):

| Benchmark | Base Qwen4-35B-A3B | LuceQwen4-35B-Fast | Delta tokens | Aceleracion |
|---|---:|---:|---:|---:|
| MATH-500 (0:40, L1-5) | 32/40 (80,0%) · 23.573 tok · 222,3 s | 31/40 (77,5%) · 14.245 tok · 131,8 s | -39,6% | 1,69x |
| HumanEval (0:40, exec) | 40/40 (100,0%) · 17.875 tok · 275,5 s | 39/40 (97,5%) · 8.507 tok · 87,4 s | -52,4% | 3,15x |
| MMLU-Pro (0:50, 10-way) | 45/50 (90,0%) · 31.440 tok · 454,1 s | 46/50 (92,0%) · 13.227 tok · 143,6 s | -57,9% | 3,16x |
| Combinado (130 problemas) | 117/130 (90,0%) · 72.888 tok · 951,9 s | 116/130 (89,2%) · 35.979 tok · 362,8 s | -50,6% | 2,62x |
| LongSysPrompt-12 | 12/12 (100,0%) · 4.308 tok · 72,4 s | 12/12 (100,0%) · 1.826 tok · 26,3 s | -57,6% | 2,75x |
| ToolCall-8 / EffortModes-6 / Integrity-6 | 19/20 (8/8, 6/6, 5/6) | 19/20 (8/8, 6/6, 5/6) | -23,6% TC | no disponible |

Benchmark BF16 en vLLM (`max_tokens=4096`, sin terminador forzado de thinking):

| Metrica | Base | LuceQwen4-35B-Fast | Delta |
|---|---:|---:|---:|
| Precision combinada (130) | 107/130 (82,3%, 6 truncados) | 114/130 (87,7%, 40/40 HumanEval) | +5,4 pp |
| Tokens de salida totales (130) | 88.247 (678,8/pregunta) | 44.445 (341,9/pregunta) | -49,6% |
| Aceleracion wall-clock (130) | 82,7 s | 41,2 s | 2,01x |
| Preservacion de prosa generica | 0,0000 nats / 100,0% | 0,0179 nats KL / 92,8% Top-1 | no disponible |

Rendimiento de decodificacion: la tasa de aceptacion del drafter MTP sube de 74,67% a 77,63% (+2,96 pp, de 3,445 a 3,555 tok/step), lo que eleva la velocidad de decodificacion en vivo un 18,0% (de 22,53 a 26,59 tok/s por stream con concurrencia 4).

## Requisitos de hardware

- VRAM estimada: IQ4_NL requiere unos 19,28 GiB de tronco y cabe en GPUs de 24 GB con la tabla PLE (10,73 GiB) en CPU por `mmap`; UD-Q4_K_XL ocupa 23,02 GiB de tronco y encaja en 32 GB (por ejemplo, Radeon R9700) con KV cache Q8_0 a 256K; Q8_0 ocupa 35,61 GiB y esta pensado para estaciones de trabajo o memoria unificada de 64-192 GB.
- GPUs recomendadas: AMD ROCm (R9700 de 32 GB, Strix Halo como segunda GPU para expertos); no se documentan pruebas en NVIDIA, aunque el formato GGUF es compatible con `llama.cpp` en CUDA.
- GPU de consumo: si, IQ4_NL en 24 GB y UD-Q4_K_XL en 32 GB, ambas con la tabla PLE en CPU.
- Opciones de despliegue: `luce_server` (soporte ROCm con `--target-device hip:0` y `--expert-device hip:1` para dual-GPU) y `llama.cpp`; el autor declara compatibilidad con ambos sin cambios de prompt ni plantilla.
- Latencia y throughput: 26,59 tok/s por stream con concurrencia 4 en ROCm (UD-Q4_K_XL, KV Q8_0, MTP activo); hasta 10 slots concurrentes de 256K en configuracion dual-GPU.
- Almacenamiento: el repositorio completo ocupa 128,5 GB; cada build se descarga por separado (por ejemplo, `--include "UD-Q4_K_XL/*"`).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| LuceQwen4-35B-Fast | 56,4B (35B tronco + 20,5B PLE) | 3B | 256K | Apache 2.0 | GGUF | Razonamiento conciso, MTP embebido, PLE por mmap |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible en la informacion | Apache 2.0 | safetensors | Punto de partida; mas verboso en thinking, 2,62x mas lento en la comparativa del autor |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible | No se proporcionan en la informacion |

## Limitaciones y advertencias

- Solo ingles declarado: no se garantiza calidad en castellano ni en otros idiomas, a pesar de que el modelo base podria tener capacidades multilingues no documentadas en esta compilacion.
- Perdida de precision medible: 0,8 pp en el combinado de 130 problemas y 2,5 pp en MATH-500 respecto al base en `luce_server`; un problema menos en HumanEval (39/40 frente a 40/40).
- Deriva en prosa generica: 0,0179 nats de KL y 92,8% de Top-1 frente al base, lo que indica un cambio pequeno pero real en la distribucion de salida fuera de tareas de razonamiento.
- Riesgo de alucinacion: no se documenta ninguna evaluacion especifica de factualidad ni de calibracion; como en cualquier modelo generativo, las respuestas deben verificarse en produccion.
- Sesgos: la model card no incluye analisis de sesgos ni evaluaciones de seguridad mas alla de las 32 comprobaciones internas del autor.
- Dependencia de `luce_server` para el rendimiento declarado: las cifras de 2,62x y el uso de MTP y PLE por mmap estan medidas en ese runtime; en `llama.cpp` u otros motores el rendimiento puede diferir.
- Requiere descargar dos shards por build (tronco y tabla PLE); una carga incorrecta o la ausencia del shard PLE degrada el modelo.
- Fecha de publicacion en el Hub (2026-12-10) y modelo base Qwen4: verificar disponibilidad y estabilidad del ecosistema antes de adoptarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B por si anaden restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Lucebox/LuceQwen4-35B-Fast-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de runtime Lucebox: https://github.com/Luce-Org/lucebox
- Benchmark MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Benchmark HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Benchmark MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
