# dymoo/Qwen4-35B-A3B-Sensitivity

## Resumen

`dymoo/Qwen4-35B-A3B-Sensitivity` no es un modelo entrenado desde cero, sino un estudio abierto de sensibilidad a la cuantizacion publicado por el usuario `dymoo` sobre el modelo base `Qwen/Qwen4-35B-A3B`. El repositorio recoge resultados empiricos capa por capa y por grupo de tensores, con el objetivo de determinar que pesos de una arquitectura MoE ultra-dispersa (256 expertos, top-8) toleran cuantizaciones agresivas y cuales deben mantenerse en precision alta para no degradar la calidad.

El trabajo es relevante porque documenta un artefacto metodologico importante en MoE: las sondas aisladas de una sola capa en BF16 sobreestiman la sensibilidad de las capas tempranas debido a la cascada de cambios de ruteo en los 39 routers descendentes. La calibracion end-to-end real (con `llama-quantize --imatrix` y `llama-perplexity --kl-divergence`) muestra en cambio una curva en U invertida con pico en las capas medias-tardias `L20-29`. Ademas, el estudio valida variantes cuantizadas hasta 256K tokens de contexto real en tareas tipo MK-NIAH, RULER 4-Hop y un test de agente con ledger de incidentes.

La licencia es Apache-2.0 y el repositorio ocupa 0.0 GB, lo que indica que contiene principalmente artefactos de analisis (JSON, graficos) y referencias a variantes GGUF, no pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 40 capas con Gated DeltaNet + Qwen Sparse Attention + 4-Stream Hyper-Connections + Layer-1 PLE n-gram Engram + MoE de 256 expertos |
| Parametros totales | 35B (segun el identificador del modelo base) |
| Parametros activos | 3B (segun el identificador del modelo base) |
| Longitud de contexto | Hasta 256K tokens validados en el estudio (202.747 tokens reales de prompt) |
| Tipos de cuantizacion | Q4_K, Q8_0, Q5_K, Q6_K, IQ3_S, IQ4_XS, IQ4_NL, F32, BF16 (estudiados en el analisis) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (variantes cuantizadas); el repositorio de sensibilidad contiene JSON e imagenes de analisis |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` emplea una arquitectura hibrida de 40 capas que combina Gated DeltaNet (30 capas recurrentes segun el texto del estudio), Qwen Sparse Attention con un Lightning Indexer de 10 capas, 4-Stream Hyper-Connections (`hc_*`), un modulo PLE n-gram Engram en la capa 1 y una capa MoE con 256 expertos y ruteo top-8. El estudio no aporta datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

La innovacion tecnica del repositorio es metodologica: demuestra que las sondas aisladas de una sola capa en BF16 no son fiables para MoE ultra-dispersos, porque perturbar `L00` en aislamiento produce KL = 0.051 (frente a KL = 0.0008 en `L39`, 64x menor) debido a un suelo de ~0.045 provocado por cambios de ruteo en cascada. La calibracion end-to-end real revela que el pico de sensibilidad al degradar expertos ruteados de `Q4_K` a `IQ3_S` esta en la banda `L20-29` (2.53x la sensibilidad relativa de `L00-09` a `ctx=4096`). Tambien documenta asimetria SwiGLU (`ffn_down_exps >> ffn_gate_exps > ffn_up_exps`), la dominancia de `hc_*` en sensibilidad por byte (`ΔKLD/ΔGB = 0.01783`, 4.1x mas que `output.weight` y >1.000x mas que `token_embd`) y recomienda mantener en F32 `ffn_gate_inp`, `ffn_gate_inp_shexp` y `ssm_conv1d`, y en BF16 `ple_key/value` e `indexer`.

## Capacidades

- El objeto del repositorio es el analisis de sensibilidad a la cuantizacion del modelo base, no un modelo con capacidades propias adicionales.
- Hereda las capacidades del modelo base `Qwen/Qwen4-35B-A3B`: generacion de texto, razonamiento, codigo y matematicas (no detalladas en la informacion disponible).
- Procesamiento de contexto largo: validado en el estudio con prompts reales de hasta 202.747 tokens (256K) con resultados del 100% en MK-NIAH, RULER 4-Hop Variable Tracking y un test de agente con ledger de incidentes y grounding de tickets ausentes.
- Soporte de tool calling y agentes: el estudio incluye un escenario agentico ("Agentic Incident Ledger + Absent-Ticket Grounding"), lo que implica uso en flujos multi-paso, aunque no se detallan las capacidades nativas de function calling del modelo base.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Seleccion de esquemas de cuantizacion para despliegue en produccion: usar los datos de `e2e_band_calibration_v31.json` para decidir que bandas de capas degradar a `IQ3_S` y cuales mantener en `Q4_K`, priorizando proteger `L20-29` y `hc_*` en `Q8_0` para minimizar el KLD con el menor tamano posible.
- Auditoria de calidad de GGUF publicados por terceros: comparar la asignacion de precision por tensor de una variante GGUF concreta contra las recomendaciones del estudio (por ejemplo, verificar que `ffn_gate_inp`, `ffn_gate_inp_shexp` y `ssm_conv1d` estan en F32 y que `indexer.(q|k)_proj` esta en BF16).
- Despliegue de contexto largo (128K-256K) en GPUs consumer o de gama media: elegir variantes como `SG-IQ4_XS` v3.1 con KV cache `q8_0` o `q4_0`, que mantienen 100% en MK-NIAH y RULER 4-Hop hasta 256K tokens con prefill de 384-592 t/s en L4.
- Investigacion sobre metodologia de evaluacion de cuantizacion en MoE: reutilizar el hallazgo del artefacto de router-flip en sondas aisladas para disenar protocolos de calibracion end-to-end en otros modelos MoE ultra-dispersos.
- Optimizacion de presupuesto de VRAM en inferencia local: aplicar la asimetria SwiGLU (`ffn_up_exps` es el candidato mas seguro para bajar a `IQ4_XS`, con `-0.00009` ΔKLD a `ctx=4096` por 335 MB ahorrados) para reducir huella sin degradar calidad.
- Comparativa de formatos de cuantizacion a igual bitrate: usar el resultado de que `Q4_K` uniforme (21.201 GB, 4.721 bpw) supera a `IQ4_NL` uniforme en `ctx=512` (0.05982 vs 0.06698) y `ctx=4096` (0.04917 vs 0.04996) para elegir formato en pipelines de cuantizacion.
- Validacion de KV cache en despliegues de agentes de contexto largo: el estudio muestra que `q8_0`, `q4_0` y `f16` mantienen 100% en las tres tareas evaluadas a 128K, lo que permite reducir VRAM de KV cache sin perdida medible en esos escenarios.

## Benchmarks y rendimiento

Calibracion end-to-end por banda de 10 capas (`Q4_K -> IQ3_S`, `-1.069 GB` por banda):

| Banda | Tamano (GB) | ΔSize | c512 KLD | c512 ΔKLD | c4096 KLD | c4096 ΔKLD | Relativo (c4096) | Top-1 (c4096) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `ref_q4k_q8ne` (todo `Q4_K` + `Q8_0` no-exp) | 21.541 | 0.000 | 0.05636 | +0.00000 | 0.04654 | +0.00000 | — | 91.31% |
| `L00-09` (temprana) | 20.472 | -1.069 | 0.07277 | +0.01641 | 0.05390 | +0.00735 | 1.00x | 90.71% |
| `L30-39` (tardia) | 20.472 | -1.069 | 0.07490 | +0.01854 | 0.06019 | +0.01365 | 1.86x | 90.03% |
| `L10-19` (temprana-media) | 20.472 | -1.069 | 0.08029 | +0.02393 | 0.06108 | +0.01453 | 1.98x | 90.11% |
| `L20-29` (media-tardia, pico) | 20.472 | -1.069 | 0.08297 | +0.02661 | 0.06517 | +0.01863 | 2.53x | 89.50% |

Validacion de contexto largo:

| Variante | Contexto (tokens reales) | KV cache | MK-NIAH | RULER 4-Hop VT | Agentic Ledger + Grounding | Prefill (L4) |
|---|---:|---|---:|---:|---:|---:|
| `SG-IQ4_XS` v3.1 (`attn_qkv_gate=Q6_K`) | 80K (79.597) | q8_0 | 100.0% | 100.0% | 100.0% | 570 t/s |
| `SG-IQ4_XS` v3.1 (`attn_qkv_gate=Q6_K`) | 128K (101.175) | q8_0 | 100.0% | 100.0% | 100.0% | 572 t/s |
| `SG-IQ4_XS` v3.1 (`attn_qkv_gate=Q6_K`) | 128K (101.175) | q4_0 | 100.0% | 100.0% | 100.0% | 592 t/s |
| `SG-IQ4_XS` v3.1 (`attn_qkv_gate=Q6_K`) | 128K (101.175) | f16 | 100.0% | 100.0% | 100.0% | 479 t/s |
| `SG-IQ4_XS-GDN8` (`attn_qkv_gate=Q8_0`) | 128K (101.175) | q8_0 | 100.0% | 100.0% | 100.0% | 563 t/s |
| `UD-IQ4_XS` (`hc_*=Q6_K`) | 128K (101.175) | q8_0 | 100.0% | 100.0% | 100.0% | 567 t/s |
| `SG-IQ4_XS` v3.1 (`attn_qkv_gate=Q6_K`) | 256K (202.747) | q8_0 | 100.0% | 100.0% | 100.0% | 384 t/s |

Otros resultados: `Q4_K` uniforme (21.201 GB, 4.721 bpw) obtiene 0.05982 en `ctx=512` y 0.04917 en `ctx=4096` (Top-1 91.40%) frente a `IQ4_NL` uniforme con 0.06698 y 0.04996 (Top-1 91.17%). Bajar `ffn_up_exps` de `Q4_K` a `IQ4_XS` ahorra 335 MB con `-0.00009` ΔKLD a `ctx=4096` (Top-1 91.35%), mientras que bajar `ffn_gate_exps` por los mismos 335 MB cuesta +20% mas de ΔKLD en `ctx=512` (+0.00394 vs +0.00328) y -0.46 pp de Top-1 (90.89%). Bajar `hc_*` de `Q8_0` a `Q6_K` ahorra 86 MB (0.019 bpw) con +0.001533 de KLD (ΔKLD/ΔGB = 0.01783).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 20-22 GB para variantes cuantizadas de ~4.7 bpw (`Q4_K` uniforme ocupa 21.201 GB; las variantes con una banda en `IQ3_S` bajan a 20.472 GB). Variantes `SG-IQ4_XS` con `attn_qkv_gate=Q6_K` o `Q8_0` anaden 183 MB sobre la base.
- GPU recomendadas: el estudio reporta mediciones de prefill en L4 (24 GB). Por tamano, caben en A100 40/80 GB, H100, RTX 4090 (24 GB) y GPUs de 24 GB en general; en GPUs de 16 GB habria que reducir contexto o usar cuantizaciones mas agresivas.
- Cabe en consumer GPU: si, en RTX 4090 y GPUs de 24 GB con cuantizacion `Q4_K` o `IQ4_XS` y contexto moderado; para 256K de contexto con KV cache `q8_0` se necesita mas VRAM que los 24 GB de una 4090.
- Opciones de despliegue: llama.cpp (`llama-quantize`, `llama-perplexity`, `llama-cli`), Ollama, y otros motores compatibles con GGUF. El estudio se declara "engine-agnostic" pero las mediciones se hicieron con la toolchain de llama.cpp.
- Latencia y throughput estimados: prefill en L4 de 570-592 t/s a 80K-128K con KV cache `q8_0`/`q4_0`, 479 t/s con `f16`, y 384 t/s a 256K. No se reporta throughput de decodificacion (tokens/s de generacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dymoo/Qwen4-35B-A3B-Sensitivity` (estudio) | 35B totales / 3B activos (base) | Hasta 256K validados | 100% en MK-NIAH, RULER 4-Hop y Agentic Ledger a 80K-256K; Top-1 91.31% en `ref_q4k_q8ne` | Apache-2.0 | Hugging Face |
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales / 3B activos | No disponible en la informacion | No disponible en la informacion | Apache-2.0 | Hugging Face |
| `SG-IQ4_XS` v3.1 (variante cuantizada del suite) | 35B totales / 3B activos | 256K | 100% en las tres tareas a 80K-256K; prefill 384-592 t/s en L4 | Apache-2.0 | Coleccion del autor |
| `UD-IQ4_XS` (variante Unsloth, `hc_*=Q6_K`) | 35B totales / 3B activos | 128K evaluados | 100% en las tres tareas a 128K; prefill 567 t/s en L4 | Apache-2.0 | Coleccion del autor |

## Limitaciones y advertencias

- El repositorio es un estudio de sensibilidad, no un modelo listo para inferencia: el tamano de 0.0 GB indica que no contiene pesos, solo artefactos de analisis (JSON e imagenes). Para usar el modelo hay que descargar `Qwen/Qwen4-35B-A3B` o una variante GGUF de la coleccion del autor.
- Los resultados de KLD y de las tareas de contexto largo corresponden a configuraciones especificas de llama.cpp y a prompts concretos (MK-NIAH con 5 passkeys, RULER 4-Hop, Agentic Ledger); no garantizan el mismo comportamiento en otras tareas o dominios.
- El hallazgo del artefacto de router-flip implica que las sondas aisladas de una sola capa no son fiables en este modelo; cualquier evaluacion de cuantizacion debe hacerse end-to-end.
- Las recomendaciones de precision por tensor (`hc_*` en `Q8_0`, `ffn_gate_inp`/`ffn_gate_inp_shexp`/`ssm_conv1d` en F32, `ple_key/value` e `indexer` en BF16) son heuristicas derivadas de este estudio y pueden no transferirse a otras arquitecturas MoE.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni capacidades de vision/audio del modelo base en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el estudio no ofrece garantias sobre el comportamiento del modelo base en produccion.
- El modelo tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica que es un trabajo reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dymoo/Qwen4-35B-A3B-Sensitivity
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion "Qwen4-35B-A3B Open Speculative & Quantization Suite": https://huggingface.co/collections/dymoo/qwen4-35b-a3b-open-speculative-and-quantization-suite-6b1320b154a19681daddba0f
