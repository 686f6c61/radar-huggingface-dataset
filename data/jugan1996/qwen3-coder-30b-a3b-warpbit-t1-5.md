# Jugan1996/Qwen3-Coder-30B-A3B-WarpBit-T1.5

## Resumen

Qwen3-Coder-30B-A3B-WarpBit-T1.5 es una cuantizacion extrema del modelo Qwen3-Coder-30B-A3B-Instruct de Alibaba, publicada por el usuario Jugan1996. El modelo base es un transformer MoE (Mixture of Experts) con 30.500 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado especificamente para generacion de codigo. Esta version comprime los pesos BF16 originales (56,87 GiB) hasta 6,664 GiB mediante la tecnica WarpBit v0.6, una cuantizacion sin calibracion ni destilacion (100% data-free) que reduce los expertos MoE a 1,50 bits por peso y las capas densas de atencion y lm_head a 4,125 bits por peso.

La relevancia de esta ficha radica en que permite ejecutar un modelo de codigo de 30B parametros en GPUs de consumo de 8 GB de VRAM sin offload, algo inviable con el checkpoint original en BF16. El autor reporta 6,79 GiB de VRAM residente y 6,89 GiB de pico en una RTX 3060 de 12 GB, con una velocidad de decodificacion de 19,84 tokens por segundo en modo eager con batch 1. La licencia de los pesos es Apache-2.0, heredada del modelo base, aunque el runtime WarpBit necesario para ejecutar el checkpoint tiene licencia dual AGPL-3.0/comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 48 capas x 128 expertos enrutados |
| Parametros totales | 30.500 millones (30,5B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-Coder soporta contexto extendido, pero la ficha no lo confirma) |
| Tipos de cuantizacion | WarpBit v0.6 T1.5: 1,50 bits/peso en expertos MoE (bits=3, 1024-State F2-FastReg-v3), 4,125 bits/peso en atencion densa y lm_head (H4-Chirp), routers y norms en BF16/FP32 sin perdida |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 (pesos); runtime WarpBit con licencia dual AGPL-3.0/comercial |
| Formato de pesos | Safetensors (2 shards), 7,2 GB de tamano total del repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen3-Coder-30B-A3B-Instruct emplea una arquitectura MoE con 48 capas y 128 expertos enrutados por capa, de los cuales se activan aproximadamente 3.000 millones de parametros por token. Los expertos enrutados suman 28,99B de parametros y las capas densas de atencion y lm_head suman 1,53B. Los routers y las capas de normalizacion representan 12,8M de parametros y se mantienen en BF16/FP32 sin cuantizar en esta version.

La innovacion tecnica principal de esta ficha es el esquema de cuantizacion WarpBit v0.6, que aplica una representacion de 1,50 bits por peso a los expertos MoE mediante un esquema de 1024 estados con 8,871 dB de SQNR, y 4,125 bits por peso a las capas densas mediante H4-Chirp con 19,844 dB de SQNR. El proceso es completamente data-free: no requiere conjunto de calibracion ni destilacion post-hoc. Ademas, el checkpoint incluye un VaultKey de 384 bytes (384B Native64 Vault) para el enlace de codebooks. El autor indica que el modelo base fue entrenado con RLHF para instrucciones de codigo, aunque no se proporcionan detalles sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de codigo en Python y otros lenguajes, con evaluacion reportada de 90,0% pass@1 en una suite de pruebas unitarias con ejecucion real (exec()) sobre 10 problemas algoritmicos.
- Razonamiento algoritmico: el autor menciona problemas como LRU Cache, Kadane, Merge Intervals y Binary Search.
- Generacion de texto conversacional (pipeline text-generation).
- Soporte multilingue limitado a ingles y chino.
- Capacidad de ejecucion en GPUs de consumo de 8 GB mediante el runtime WarpBit.
- Soporte de contexto extendido mediante la integracion con WarpInf-F2 (256K-1M+ tokens) del runtime WarpBit, aunque esta capacidad depende del runtime y no del checkpoint en si.
- No se menciona soporte explicito de tool calling, function calling, agentes o modo thinking en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en portatiles con GPU de 8 GB: el modelo cabe en 6,79 GiB de VRAM residente, lo que permite ejecutar un modelo de codigo de 30B parametros en equipos con RTX 3060 12 GB o GPUs de portatil de 8 GB sin offload a CPU, algo imposible con el checkpoint BF16 original.
- Generacion de codigo en entornos con recursos limitados: con 19,84 tokens/s en decodificacion eager, es adecuado para autocompletado y generacion de fragmentos de codigo en estaciones de trabajo sin GPUs de datacenter.
- Prototipado y pruebas locales de algoritmos: la evaluacion reportada de 90% pass@1 en problemas algoritmicos (LRU Cache, Kadane, etc.) sugiere utilidad para generar soluciones de codigo verificables en entornos de desarrollo local.
- Evaluacion de tecnicas de cuantizacion extrema: el checkpoint sirve como caso de estudio para investigadores que comparan esquemas data-free de 1,5 bits en arquitecturas MoE frente a cuantizaciones tradicionales (GPTQ, AWQ, GGUF).
- Despliegue en GPUs AMD via ROCm: el autor indica soporte nativo para ROCm/HIP en GPUs RX 7900 XTX, W7900D 48 GB y RX 9070 XT, lo que amplia las opciones de hardware frente a checkpoints que solo funcionan en CUDA.
- Contexto de repositorio completo en GPU de 12-16 GB: combinado con WarpInf-F2 del runtime WarpBit (compresion KV 2-bit de 7,11x y spillover a NVMe), el autor propone su uso para analisis de repositorios completos con contexto de 256K-1M+ tokens en GPUs de consumo.
- Investigacion sobre inferencia MoE de bajo bitwidth: el kernel 3D MoE v5 de WarpBit permite estudiar el rendimiento de expertos enrutados a 1,5 bits en hardware consumer.

## Benchmarks y rendimiento

| Benchmark | Resultado | Protocolo |
|---|---|---|
| Live Python exec() Coding pass@1 | 90,0% (9/10) | Suite de pruebas unitarias con ejecucion real (LRU Cache, Kadane, Merge Intervals, Binary Search, etc.) |
| Velocidad de decodificacion eager B=1 | 19,84 tok/s | Generacion de 128 tokens de codigo Python, sin CUDA Graph |
| WikiText-2 Test PPL | 18,0161 | Protocolo no estandar: 16.352 tokens, contexto 512, split Parquet de wikitext-2-raw-v1 |
| VRAM residente / pico | 6,79 / 6,89 GiB | Medido en NVIDIA RTX 3060 12 GB |
| SQNR expertos MoE | 8,871 dB | Cuantizacion 1,50 bits/peso (bits=3, 1024 estados) |
| SQNR capas densas | 19,844 dB | Cuantizacion 4,125 bits/peso (H4-Chirp) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores provienen de la evaluacion propia del autor con el runtime WarpBit.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,79 GiB residente y 6,89 GiB de pico segun medicion del autor en RTX 3060 12 GB.
- GPU recomendadas: NVIDIA RTX 3060 12 GB (medicion verificada), RTX 4090, RTX 5090; el autor indica compatibilidad con Ampere/Ada/Hopper/Blackwell (sm_80-sm_120). En AMD, ROCm/HIP verificado en RX 7900 XTX, W7900D 48 GB (gfx1100) y RX 9070 XT (gfx1201).
- Cabe en GPU de consumo: si, en GPUs de 8 GB sin offload (el autor afirma "fits 8 GB laptop GPUs zero-offload").
- Opciones de despliegue: runtime WarpBit v0.6 (repositorio GitHub Lishu-Technologies/WarpBit) con kernels CUDA compilados mediante `warpbit build` o `csrc/build_hip.sh` para ROCm. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 19,84 tokens/s en decodificacion eager B=1 en RTX 3060 12 GB, sin CUDA Graph. No se proporcionan datos de latencia ni throughput para otras GPUs.
- Espacio libre para KV cache: el autor indica 1-5 GiB libres en GPUs de 8-12 GB tras cargar los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-WarpBit-T1.5 | 30,5B totales / 3B activos (1,5 bits en expertos) | No disponible | 90% pass@1 en suite propia; 19,84 tok/s en RTX 3060 | Apache-2.0 (pesos) | Hugging Face, ModelScope |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (BF16) | 30,5B totales / 3B activos | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Otros modelos de codigo de 30B en cuantizacion 4-bit | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de benchmarks estandar frente a alternativas en la informacion proporcionada. La comparativa principal es con el checkpoint BF16 original: la version WarpBit reduce el tamano de 56,87 GiB a 6,664 GiB (8,53x) a cambio de una perdida de precision cuantificada en 8,871 dB SQNR en expertos y 19,844 dB SQNR en capas densas.

## Limitaciones y advertencias

- La cuantizacion a 1,50 bits por peso en los expertos MoE introduce una perdida de precision significativa (SQNR de 8,871 dB), lo que puede degradar tareas fuera del dominio de codigo evaluado.
- Los benchmarks reportados son limitados: 10 problemas de codigo en una suite propia y una medicion de perplejidad en WikiText-2 con protocolo no estandar (16.352 tokens, contexto 512). No hay datos de MMLU, HumanEval ni GSM8K que permitan comparacion directa con otros modelos.
- El modelo solo soporta ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- El checkpoint requiere el runtime WarpBit v0.6 con kernels CUDA o HIP especificos; no es compatible con herramientas estandar como llama.cpp, vLLM, Ollama o TGI, lo que limita su integracion en pipelines convencionales.
- La licencia de los pesos es Apache-2.0, pero el runtime WarpBit tiene licencia dual AGPL-3.0/comercial; el uso comercial del runtime puede requerir licencia comercial adicional.
- El autor reconoce que las mediciones de rendimiento se realizaron en NVIDIA RTX 3060 12 GB; los datos de rendimiento en GPUs AMD ROCm se documentan aparte y no se incluyen en esta ficha.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente incrementado por la cuantizacion agresiva.
- La fecha de creacion del repositorio (2026-12-14) y el bajo numero de descargas (68) y likes (0) indican que es un modelo reciente y poco validado por la comunidad.
- El contexto maximo del checkpoint no se especifica en la informacion disponible; las capacidades de contexto extendido (256K-1M+ tokens) dependen del runtime WarpBit y su modulo WarpInf-F2, no del checkpoint en si.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3-Coder-30B-A3B-WarpBit-T1.5
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial de WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetria de evaluacion (Raw JSON): https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/eval_wave3_moes.json
- Documentacion de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/Qwen3-Coder-30B-A3B-WarpBit-T1.5
