# Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave

## Resumen

NemoChonk-Nano-95B-A7B-2.25bpw-Weave es una cuantizacion de 2.2527 bits por peso del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano), publicado por el usuario Grawnch el 18 de diciembre de 2026. Se trata de un modelo MoE de 95.000 millones de parametros totales con 7.000 millones activos, pensado para ejecutarse en una unica GPU de consumo de 32 GB (como la RTX 5090) o en Apple Silicon de 36 a 48 GB, con un pico de VRAM medido de 29,45 GiB.

La cuantizacion emplea el formato propietario Weave WV-v8.1 (QTIP-V3) y reduce el checkpoint de los 43 shards a 31,97 GiB en disco, incluyendo torre de vision Pixtral y un drafter nativo de prediccion multi-token de profundidad 3. La relevancia inmediata es que permite servir un MoE de casi 100B con capacidades de vision entrada-imagen-salida-texto en hardware de consumo, algo que en su precision nativa requeriria aproximadamente 190 GB en BF16.

Es una adaptacion no oficial: requiere el runtime propio wv_runtime >= v1.6.6 y no es ejecutable con vLLM, llama.cpp ni Ollama. La audiencia objetivo son desarrolladores que buscan rendimiento MoE en una sola GPU y no les importa asumir un toolchain propietario y un formato de pesos no estandarizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaProduct (GDP) + Sparse MQA + Shortcut MoE de 512 expertos + Wide Residual (num_residuals=3), con MTP de profundidad 3 |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (7.000 millones, top-10 de 512 expertos) |
| Longitud de contexto | 8192 tokens verificados en el registro de VRAM (Q8 Paged KV); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | QTIP-V3 (V3_FROB_G256, cb_mode=2, L=16 Frobenius-optimal 256-entry Gaussian trellis) a 2.2527 bpw en las 29 bloques MoE; ejecucion SWZ8_G32 (aprox. 8,5 bpw) en spine, lm_head y torre de vision; SWZ4_G32 en el drafter IsoWreath; BF16 en embeddings |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi (12 idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en HF) |
| Formato de pesos | safetensors (43 shards) en el directorio del repo; runtime propietario wv_runtime, no compatible con formatos GGUF ni safetensors estandar de HF |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano), un transformer hibrido. Incluye 29 bloques Shortcut-MoE con 512 expertos enrutados y activacion top-10, un spine hibrido de atencion Sparse MQA combinado con estado recurrente Gated DeltaProduct de rango 3 (Householder), FFNs compartidas y densas, y residuales anchos con num_residuals=3. La torre de vision es un encoder Pixtral con proyector, cuantizado a SWZ8_G32. Dispone tambien de un drafter nativo de Multi-Token Prediction de profundidad 3 (mtp_layer_00.safetensors, 0,75 GiB) y un drafter paralelo aparte, IsoWreath-Parallel v2 (5 capas SWZ4_G32, shortlist de 64K, router_prefetch_head).

El proceso de cuantizacion es de tipo post-entrenamiento (PTQ) con el esquema Weave WV-v8.1: trellis gaussiana de 256 entradas optimizada por norma de Frobenius en las capas MoE y ejecucion SWZ8_G32 en el spine y el lm_head, mas FP32/BF16 sin perdida para residuales anchos y routers. El autor indica una "Stage 2C Unseen-Shard Gentle Polish", aunque no detalla cuantos tokens de calibracion se usaron ni la composicion del dataset. Se evaluo contra los logits nativos del modelo base en 40.920 posiciones, con filtro de solapamiento de 12-gramas respecto a la calibracion. No hay informacion sobre RLHF, DPO ni datos de entrenamiento del modelo base en esta ficha.

## Capacidades

- Generacion de texto en 12 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi).
- Vision entrada-imagen-salida-texto: pipeline image-text-to-text con encoder Pixtral y proyector.
- Razonamiento y matematicas, evaluados en el dominio "Math & Reasoning" con una KLD de 0,0653 frente al modelo base.
- Generacion de codigo en Python, Rust y C++ (dominios Python Code, Rust Code, C++ Code en la evaluacion).
- JSON y tool calling: uno de los dominios OOD-6 evaluados es JSON tool-call.
- Modo thinking: no disponible.
- Decodificacion especulativa con drafter IsoWreath-Parallel y MTP nativo de profundidad 3.
- Ejecucion en CUDA (incluida Blackwell sm_120a), Vulkan, Metal y Apple Silicon.
- Reparto automatico multi-GPU mediante Peer-SLRU (demostrado con RTX 5060 Ti 16 GB + RTX 3060 12 GB) y opcion --turbo-offload.
- Soporte de agentes: no consta de forma explicita en la informacion disponible; el JSON tool-call evaluado sugiere soporte de function calling, pero no se documenta un modo agente.

## Casos de uso

- Despliegue de un MoE de 95B en una sola GPU de consumo: con 29,45 GiB de pico y --embed-in-ram cabe en una RTX 5090 de 32 GB, permitiendo servir un modelo de esta escala sin infraestructura de centro de datos.
- Asistente multimodal en local: el pipeline image-text-to-text permite analizar imagenes (capturas, documentos) y generar texto a continuacion, con la torre de vision de solo 1,65 GiB que se libera tras codificar la imagen.
- Inferencia de baja latencia por token con decodificacion especulativa: el drafter IsoWreath-Parallel alcanza entre 204,5 y 331,9 tok/s a T=0.0 y 196,49 tok/s con CUDA Graph B=1, apto para interfaz conversacional interactiva.
- Serving por lotes en produccion: 1.586,8 tok/s agregados con BS=64 en Blackwell, adecuado para pipelines de enriquecimiento de datos o clasificacion masiva de imagen y texto.
- Generacion de codigo en lenguajes de sistemas: los dominios Rust y C++ muestran un aumento de perplejidad del 4,75 % y del 4,5 %aproximadamente frente al modelo base, suficiente para autocompletado y generacion asistida en entornos con hardware unico.
- Procesamiento multilingue y JSON estructurado: 12 idiomas con perplejidad controlada (subidas de 3,91 % en DE/ES/FR/JA y 5,41 % en ZH), util para generacion de payloads JSON y tool calls en servidores de aplicaciones.
- Investigacion sobre cuantizacion extrema: la evaluacion con 40.920 posiciones y KLD medido (0,0766 global, Top-1 91,30 %, Top-5 99,37 %) sirve como referencia para estudiar trellis gaussianas a 2,25 bpw en MoE.

## Benchmarks y rendimiento

Evaluacion de calidad frente a los logits del modelo base (teacher) en 40.920 posiciones:

| Dominio | Grupo | PPL teacher | KLD v8.1 | PPL v8.1 | Delta PPL | Top-1 | Top-5 |
|---|---|---:|---:|---:|---:|---:|---:|
| WikiText-2 Test | CORE-4 | 8,2867 | 0,0596 | 8,3509 | +0,78 % | 89,52 % | 99,58 % |
| C4 Validation | CORE-4 | 10,9274 | 0,0463 | 11,2432 | +2,89 % | 88,66 % | 99,73 % |
| Math & Reasoning | CORE-4 | 2,0880 | 0,0653 | 2,1254 | +1,79 % | 92,67 % | 99,63 % |
| Python Code | CORE-4 | 3,1577 | 0,0376 | 3,1716 | +0,44 % | 91,84 % | 99,12 % |
| Chinese Prose | OOD-6 | 7,6440 | 0,0598 | 8,0573 | +5,41 % | 89,64 % | 99,78 % |
| Multilingual Prose (DE/ES/FR/JA) | OOD-6 | 6,2395 | 0,0572 | 6,4835 | +3,91 % | 89,49 % | 99,32 % |
| Rust Code | OOD-6 | 2,7574 | 0,0963 | 2,8883 | +4,75 % | 90,08 % | 99,32 % |
| C++ Code | OOD-6 | 2,6627 | 0,0963 | no disponible | no disponible | no disponible | no disponible |

Los valores de C++ Code tras KLD no aparecen completos en la informacion disponible. Global: KLD ALL-10 de 0,076633 frente a 0,136827 de WV-v8.0 (-43,99 %); CORE-4 -49,37 %; OOD-6 -41,67 %; Top-1 91,30 % y Top-5 99,37 %.

Rendimiento medido en Blackwell sm_120a:

| Metrica | Valor |
|---|---|
| Prefill (4K+) | 12.776,1 tok/s |
| IsoWreath-Parallel T=0.0 | 204,5 - 331,9 tok/s |
| CUDA Graph B=1 | 196,49 tok/s |
| Batch 64 | 1.586,8 tok/s agregados |

## Requisitos de hardware

- VRAM en inferencia: pico de 29,45 GiB con n_cold_in_ram=0, --embed-in-ram y KV Q8 de 8192 tokens mas estados GDP y MTP de profundidad 3.
- Desglose de VRAM: MoE cuantizado 23,65 GiB, spine 4,42 GiB, MTP 0,75 GiB, drafter IsoWreath 0,09 GiB, scratch y KV 0,625 GiB; torre de vision 1,65 GiB en VRAM perezosa; embeddings BF16 de 1,50 GiB en RAM del host.
- GPU recomendadas: RTX 5090 de 32 GB (Blackwell sm_120a, la referencia de medida) o Apple Silicon de 36 a 48 GB.
- Multi-GPU: reparto Peer-SLRU verificado en RTX 5060 Ti 16 GB + RTX 3060 12 GB con --turbo-offload opcional.
- No cabe en GPUs consumer de 16 GB o 24 GB individuales; el autor ofrece tier separado de 1,74 bpw para 24 GB.
- Despliegue: runtime propietario wv_runtime >= v1.6.6 (binarios en Grawnch/wv-runtime-binaries). No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Backends de ejecucion: CUDA (incluida sm_120a), Vulkan y Metal.
- Latencia y throughput: prefill de 12.776,1 tok/s en 4K+, decodificacion de 196,49 a 331,9 tok/s en B=1 y 1.586,8 tok/s agregados con batch 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave | 95B totales, 7B activos | 8192 verificados | Weave WV-v8.1, wv_runtime | 2,25 bpw (QTIP-V3) | mistral-5-ecosystem-open-weight-license |
| Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave | 95B totales, 7B activos | no disponible | Weave WV, wv_runtime | 1,74 bpw | mistral-5-ecosystem-open-weight-license |
| Grawnch/NemoChonk-Nano-95B-A7B-3.01bpw-Weave | 95B totales, 7B activos | no disponible | Weave WV, wv_runtime | 3,01 bpw | mistral-5-ecosystem-open-weight-license |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales, 7B activos | no disponible | BF16 safetensors | sin cuantizar | no disponible |

La unica comparativa cuantitativa publicada es frente al propio tier WV-v8.0 del mismo formato: el 2,25 bpw v8.1 mejora la KLD global un 43,99 %. No hay comparacion frente a modelos MoE de otros autores en la informacion disponible.

## Limitaciones y advertencias

- Formato y runtime propietarios: requiere wv_runtime >= v1.6.6 y no puede ejecutarse con vLLM, llama.cpp, Ollama ni TGI; el repositorio declara library_name: custom.
- La etiqueta de licencia de HF es "other" con licencia mistral-5-ecosystem-open-weight-license: las condiciones exactas de uso comercial deben revisarse en el LICENSE.md del repositorio antes de produccion.
- Es una adaptacion no oficial de un autor individual (Grawnch), no un release de Mistral AI; no hay garantia de soporte ni de actualizaciones.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; la cuantizacion a 2,25 bpw introduce degradacion medible (KLD de 0,0766 global, hasta 0,0963 en Rust Code y +5,41 % de perplejidad en chino).
- Contexto limitado a 8192 tokens en la configuracion verificada de VRAM; el contexto maximo del modelo base no esta disponible.
- Idiomas: los 12 idiomas declarados no tienen evaluacion de calidad extensiva; los idiomas distintos de los dominios evaluados (ar, hi, ko, ru, it, pt) no aparecen en los benchmarks.
- No hay informacion disponible sobre sesgos, filtros de seguridad, cartas de datos, ni sobre el entrenamiento del modelo base.
- La torre de vision ocupa 1,65 GiB en VRAM durante la codificacion y se libera despues; en escenarios con imagenes frecuentes conviene considerar la latencia de carga.
- El repo ocupa 68,3 GiB en disco, aunque el checkpoint completo suma 31,97 GiB, porque incluye ficheros adicionales y drafters empaquetados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Binarios del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
- Tier de 24 GB: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave
- Tier de 40/48 GB: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-3.01bpw-Weave
- Paper, blog o demo: no disponible
