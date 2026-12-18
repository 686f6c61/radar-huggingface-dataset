# Jugan1996/GLM-5.3-Flash-WarpBit-T1.5

## Resumen

GLM-5.3-Flash-WarpBit-T1.5 es un checkpoint cuantizado de forma agresiva del modelo MoE GLM-5.3-Flash (zai-org), publicado por el usuario Jugan1996 bajo licencia MIT. El modelo base tiene aproximadamente 328.000 millones de parámetros totales con arquitectura de mezcla de expertos de 288 expertos enrutados y ocupa unos 305,8 GiB en FP8 (unos 611 GiB en BF16). Esta versión aplica el formato de cuantizacion propietario WarpBit v0.6 para reducir el peso a 68,657 GiB, lo que permite ejecutar un modelo de 328B en una única GPU de 80-96 GB.

La relevancia de esta ficha radica en que demuestra una compresion de 4,45x respecto a FP8 (unas 8,9x respecto a BF16) manteniendo el modelo operativo en hardware de centro de datos de una sola tarjeta, algo inusual para un MoE de este tamano. El checkpoint se distribuye en formato safetensors con etiquetas de compatibilidad para CUDA, ROCm y vLLM, y requiere el runtime WarpBit (AGPL-3.0 con licencia comercial alternativa) para su carga y ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (288 expertos enrutados, Top-8; 45 capas) |
| Parametros totales | ~328B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit v0.6: 1,50 b/w payload + 0,25 b/w side-info (1,75 b/w efectivo) en expertos MoE; WarpBit-H4 4,125 b/w en capas densas, atencion, expertos compartidos y embeddings; BF16/FP32 sin perdida en routers, norms, Conv1D, gates y MTP |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); runtime WarpBit AGPL-3.0 / comercial |
| Formato de pesos | safetensors (formato nativo `warpbit_v6_moe_native`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base GLM-5.3-Flash: un transformer de mezcla de expertos con 45 capas y 288 expertos enrutados con Top-8. La cuantizacion WarpBit v0.6 se aplica de forma diferenciada por tipo de capa: las capas 3 a 45 (los 288 expertos MoE enrutados) usan Mod-01 F2-Chirp y Mod-02/12 con un "Gauge Key Vault" nativo de 384 bytes y decodificacion CUDA Viterbi F2-FastReg-v3, con un payload de 1,50 b/w y un SQNR medido de 8,872 dB. Las capas densas 0-2, la atencion, los expertos compartidos y los embeddings usan WarpBit-H4 a 4,125 b/w F2-Chirp con SQNR de 19,872 dB. Routers, normas, Conv1D, gates y MTP se mantienen en BF16/FP32 sin perdida.

El autor describe el proceso como "100% Data-Free, Zero-Distillation": no se emplean datos de calibracion ni destilacion de un modelo profesor. Como prueba de sensibilidad del forward, se reporta una similitud coseno de SwiGLU de 0,817 en A100-40GB, que reduce el MSE relativo un 43% frente a un "cliff" de 1,00 bit. No se dispone de informacion sobre los datos de entrenamiento originales del modelo base, el numero de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base GLM-5.3-Flash (las capacidades concretas del base no se detallan en la informacion disponible).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidad especial: decodificacion con CUDA Graph (49,51 tok/s medianos en `n=5`), modo Eager y modo Lean (Triton mHC Sinkhorn-20, Triton KDA B=1, Triton 288E TopK).
- Ejecucion en una sola GPU de 80-96 GB y en configuraciones multi-GPU (2x Hygon DCU 64 GB, AMD MI300X 192 GB).

## Casos de uso

- Despliegue de un MoE de 328B en una unica GPU de centro de datos: el checkpoint cabe en 67,33 GiB residentes (68,93 GiB pico) en una RTX PRO 6000 96 GB, lo que permite servir un modelo de esta escala sin sharding ni infraestructura multi-nodo.
- Investigacion en cuantizacion extrema de MoE: el checkpoint sirve como referencia reproducible para estudiar el efecto de bitrates de 1,50 b/w en expertos enrutados frente a capas densas a 4,125 b/w, con telemetria JSON publicada.
- Evaluacion de calidad bajo compresion: util para medir perplejidad (WikiText-2 PPL 9,1973 en un subconjunto de 16.352 tokens con ctx=512) y comparar con el modelo base FP8/BF16.
- Prototipado de inferencia de alto rendimiento: el runtime WarpBit con CUDA Graph alcanza 49,51 tok/s en decodificacion de 45 capas, adecuado para pruebas de latencia en entornos Blackwell `sm_120`.
- Pruebas de portabilidad CUDA/ROCm: las etiquetas del repo indican soporte para CUDA y ROCm/HIP, lo que permite validar el mismo checkpoint en NVIDIA y AMD (MI300X) con el mismo runtime.
- Benchmarking de kernels: la telemetria de micro-kernels (H4 LM-Head 0,226 ms a 1.444,7 GB/s; 42L 288E MoE 8,78 ms/tok) permite comparar implementaciones de decodificacion Viterbi y TopK.

## Benchmarks y rendimiento

| Metrica | Valor medido |
|---|---|
| Bitrate efectivo (expertos MoE) | 1,75 b/w (1,50 payload + 0,25 side-info) |
| Bitrate efectivo (capas densas H4) | 4,125 b/w |
| SQNR expertos / densas | 8,872 dB / 19,872 dB |
| VRAM residente / pico | 67,33 GiB / 68,93 GiB |
| Decodificacion CUDA Graph (n=5) | 49,51 tok/s mediana (IQR 0,35) |
| Decodificacion Eager / Lean | 30,67 tok/s / 35,25 tok/s |
| WikiText-2 PPL (16.352 tok, ctx=512) | 9,1973 |
| H4 LM-Head | 0,226 ms (1.444,7 GB/s) |
| 42L 288E MoE | 8,78 ms/tok |
| Similitud coseno SwiGLU (A100-40GB) | 0,817 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 67,33 GiB residentes y 68,93 GiB pico para el checkpoint T1.5 completo.
- GPU recomendadas: NVIDIA A100/H100/H800 80 GB, RTX PRO 6000 96 GB (verificado en `sm_120`), AMD MI300X 192 GB, 2x Hygon DCU 64 GB.
- Consumer GPU: no cabe en GPUs de consumo (24 GB o menos); el requisito minimo practico es una tarjeta de 80 GB.
- Opciones de despliegue: runtime WarpBit (build con `warpbit build`, autodetecta CUDA o ROCm/HIP); etiquetas de vLLM presentes en el repo; no se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 49,51 tok/s en decodificacion CUDA Graph; 30,67 tok/s en Eager y 35,25 tok/s en Lean; 8,78 ms/tok en el bloque MoE de 42 capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-WarpBit-T1.5 | ~328B (MoE 288E) | no disponible | WarpBit v0.6, 68,657 GiB | MIT (pesos) | Hugging Face, ModelScope |
| GLM-5.3-Flash (base) | ~328B (MoE 288E) | no disponible | FP8 ~305,8 GiB / BF16 ~611 GiB | MIT | Hugging Face |
| Alternativas de 300B+ MoE cuantizado | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,50 b/w en expertos produce un SQNR de 8,872 dB, muy bajo en terminos absolutos; la calidad final depende del modelo base y no se han publicado benchmarks de tareas que la validen.
- El checkpoint requiere el runtime WarpBit, cuya licencia es AGPL-3.0 con licencia comercial alternativa; el uso en produccion puede exigir la licencia comercial del runtime aunque los pesos sean MIT.
- El modelo base tiene 328B de parametros y 288 expertos; el checkpoint solo es viable en GPUs de 80 GB o superiores, no en hardware de consumo.
- La perplejidad WikiText-2 reportada (9,1973) se midio sobre un subconjunto no estandar de 16.352 tokens con contexto 512, por lo que no es directamente comparable con evaluaciones estandar.
- No hay informacion sobre idiomas soportados, sesgos, riesgo de alucinacion ni contexto maximo; estos aspectos deben validarse con el modelo base.
- El repo tiene 56 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- La prueba de sensibilidad del forward (coseno 0,817) se realizo en A100-40GB y no garantiza el mismo comportamiento en otras arquitecturas.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/GLM-5.3-Flash-WarpBit-T1.5
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetria JSON (Blackwell 96 GB): https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/verify_blackwell_g4_96g_3models.json
- Portal y licencias enterprise: https://github.lishudijun.com
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/GLM-5.3-Flash-WarpBit-T1.5
