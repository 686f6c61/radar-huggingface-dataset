# JMNI-Labs/Qwen4-35B-A3B-FLARE

## Resumen

Qwen4-35B-A3B-FLARE es un paquete de inferencia cuantizado y firmado, publicado por JMNI-Labs, que empaqueta el checkpoint QAD `local-inference-lab/Qwen4-35B-A3B` (destilado de `Qwen/Qwen4-35B-A3B`, licencia Apache-2.0) junto con el drafter causal de 7 cabezas `RadixArk/Qwen4-35B-A3B-Dflash2`. No es un modelo entrenado desde cero: es una distribucion optimizada para el runtime NVIDIA Flare (HyperFlare) v0.7.0, con kernels especificos para RTX 5090 (SM120) y DGX Spark (SM121).

El paquete emplea cuantizacion NVFP4 para la tabla de embeddings PLE (10,73 GiB en RAM, frente a 19,1 GiB en FP8 en la version anterior), un `lm_head` en MXFP8 compartido con el drafter DFlash2, compresion de escalas CSF sin perdida y MXFP8 en linea. La arquitectura subyacente es un transformer MoE con 35B parametros totales y aproximadamente 3B activos (segun la nomenclatura A3B), con soporte multimodal image-text-to-text.

Su relevancia practica es que permite servir un MoE de 35B en una unica GPU de consumo (RTX 5090, 32 GiB) con 786.432 tokens de KV cache viva y 40 GB de cache de prefijo en host, o en un DGX Spark con 7.041.024 tokens de KV. El repositorio ocupa 146,3 GB e incluye todas las variantes por hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con decodificacion especulativa DFlash2 (7 cabezas draft) |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | ~3B (MoE, segun nomenclatura A3B) |
| Longitud de contexto | 1M tokens (configuracion de runtime); needles validados hasta 345K en RTX 5090 y 128K en DGX Spark |
| Tipos de cuantizacion | NVFP4 (PLE), MXFP8 (`lm_head`), W4A16 CSF inline MoE (W4A4 prefill), QAD |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquetes firmados Flare (cores sellados); no safetensors/GGUF estandar |
| Tamano del repo | 146,3 GB |
| Pipeline | image-text-to-text |
| Runtime requerido | Flare >= v0.7.0 (build `a2606642`) |
| Firma | JMNI-Labs (`db3c7645da6e0e04b4ca6dcc031286f476827d15d58b461d6db522f966f2d44d`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35B parametros totales y aproximadamente 3B activos por token. El checkpoint incluido es un QAD (quantization-aware distillation) de `local-inference-lab/Qwen4-35B-A3B`, en el paso `3,375/3,391`, destilado desde `Qwen/Qwen4-35B-A3B`. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

Sobre esa base, JMNI-Labs aplica varias innovaciones de inferencia: la tabla de embeddings PLE se cuantiza a NVFP4 (10,73 GiB, ahorrando 8,4 GiB de RAM host frente a FP8), el `lm_head` se almacena en MXFP8 y se comparte con el drafter DFlash2 para eliminar VRAM duplicada (-1,07 GiB cargados en RTX 5090), y se anaden compresion de escalas CSF sin perdida y MXFP8 en linea. Los kernels estan ajustados por arquitectura: en `gb202-tp1` (SM120) se usa decodificacion MoE inline W4A16 CSF con prefill W4A4, hyperconexiones PDL para M<=64 y parches de `flashinfer` (#246, #255, #266); en `gb10-tp1` (SM121) se aplica `--force-moe-decode-a16` y hyperconexiones PDL para M<=32. La decodificacion especulativa DFlash2 de 7 cabezas draft acelera la generacion.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text, hasta 4 imagenes por peticion segun configuracion).
- Razonamiento matematico: 20/20 en MATH20 y 10/10 en problemas `hard` en las pruebas de sanity.
- Razonamiento de contexto largo: needles 15/15 (100%) entre 10K y 345K tokens en RTX 5090; 3/3 entre 10K y 128K en DGX Spark.
- Generacion de codigo: prueba de Quicksort en CJK a 551,7 tok/s sin regresiones.
- Decodificacion especulativa integrada (DFlash2, 7 cabezas draft) para reducir latencia.
- Soporte multilingue: no disponible (la model card solo reporta pruebas CJK sin regresiones).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque la ventana de 1M y la KV cache de 786K tokens lo hacen viable.
- Aislamiento entre peticiones concurrentes: xtalk C=8 = 8/8 sin fugas.

## Casos de uso

- Servicio de un MoE de 35B en una RTX 5090: el paquete `gb202-tp1` carga 22,17 GiB en GPU y 10,7 GiB en RAM, dejando 786.432 tokens de KV viva, lo que permite atender un modelo de 35B en hardware de consumo sin degradar a cuantizaciones extremas.
- Procesamiento de documentos largos y RAG: con 1M de contexto configurado y needles validados hasta 345K, es adecuado para resumir contratos, analizar repositorios completos o hacer preguntas sobre corpus extensos en una sola pasada.
- Atencion al cliente multi-turno de alta concurrencia: con C=8 sostenido a 1.473-1.628 tok/s en contextos de 0-32K, puede gestionar varias conversaciones simultaneas con cache de prefijo de 40 GB en host.
- Analisis de imagenes con texto: el pipeline image-text-to-text admite hasta 4 imagenes por peticion, util para extraccion de informacion de capturas, documentos escaneados o diagramas.
- Despliegue en DGX Spark para cargas de trabajo de larga duracion: la variante `gb10-tp1` ofrece 7.041.024 tokens de KV viva con el PLE NVFP4 fijado en RAM unificada (0 lecturas de disco, 3,90 us/lectura), adecuada para agentes que mantienen sesiones muy largas.
- Generacion de codigo asistida en IDE o CI/CD: el rendimiento de prefill (28,6K-30,8K tok/s entre 8K y 128K) y la decodificacion especulativa permiten autocompletado y revision de codigo con baja latencia.
- Evaluacion de tecnicas de cuantizacion (QAD, NVFP4, MXFP8, CSF): el paquete sirve como referencia reproducible para investigadores que comparan precisiones y kernels en SM120 y SM121.

## Benchmarks y rendimiento

Calidad:

| Evaluacion | Resultado | Notas |
|---|---|---|
| GSM8K-1319 Expected Accuracy (`gb202-tp1`, v3) | 97,72% (1.288,9/1.319) | Empate exacto con v2 en 53 problemas limite (183/424 vs 183/424, p=1,0000); single-shot 1.274/1.319 (96,59%) a 1.936 tok/s, 0 truncamientos, 0 CJK |
| Long-Context Needles (10%/50%/90%) | 15/15 (100%) | 10K-345K tokens en `gb202-tp1`; 3/3 (10K-128K) en `gb10-tp1` |
| Sanity / Isolation / CJK (`gb202-tp1`) | PASS | MATH20 20/20, hard 10/10, xtalk C=8 8/8 (0 fugas), CJK Quicksort 551,7 tok/s |
| Sanity / CJK (`gb10-tp1`) | PASS | 3/3 needles (10K-128K), 20/20 matematicas, 120,1 tok/s CJK |

Decodificacion sostenida en RTX 5090 (`gb202-tp1` v3, 786.432 KV / 108 slots, 5.083 kernels, 9,59 s de arranque, LIL 30 s/celda, 8K max tok):

| Contexto \ Concurrencia | C=1 | C=2 | C=4 | C=8 |
|---|---:|---:|---:|---:|
| 0k | 435,5 | 711,6 | 1.070,5 | 1.583,1 |
| 8k | 429,6 | 690,7 | 1.085,6 | 1.628,7 |
| 32k | 416,4 | 680,3 | 1.100,0 | 1.605,9 |
| 128k | 390,2 | 638,4 | 1.011,4 | 1.473,2 |

Prefill: 8k = 28,6K-30,0K; 32k = 30,0K; 64k = 30,8K; 128k = 29,3K-29,5K tok/s. No se proporcionan datos de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- RTX 5090 (SM120, 32 GiB): variante `gb202-tp1`, 20,7 GiB de pesos en GPU (22,17 GiB cargados) mas 10,7 GiB de PLE en RAM host; KV viva de 786.432 tokens; cache de prefijo de 40 GB en host; arranque en 9,59 s.
- DGX Spark (SM121, 121 GiB): variante `gb10-tp1`, 20,7 GiB en GPU (35,6 GiB cargados con 10,73 GiB de PLE NVFP4 en RAM), 0 lecturas de disco, 3,90 us por lectura, KV viva de 7.041.024 tokens, arranque en 16,2 s.
- GPU de datacenter (A100, H100): no disponible en la informacion proporcionada; los paquetes solo cubren SM120 y SM121.
- Despliegue: exclusivamente mediante Flare >= v0.7.0 (`git checkout v0.7.0`, `cargo build --release --manifest-path flare-cli/Cargo.toml`, `flare run JMNI-Labs/Qwen4-35B-A3B-FLARE`). No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el throughput de prefill se mantiene en 28,6K-30,8K tok/s entre 8K y 128K, y la decodificacion escala hasta 1.628,7 tok/s con C=8 en 8K.
- Opcion adicional: variante WARMIND DUO en `JMNI-Labs/Qwen4-35B-A3B-WARMIND-DUO-FLARE` (revision `gb10-tp1`) para DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FLARE (este) | 35B totales / ~3B activos (MoE) | 1M configurado; needles hasta 345K | GSM8K 97,72%; 1.583-1.628 tok/s C=8 en RTX 5090 | Apache-2.0 | Paquete Flare firmado, solo SM120/SM121 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face, pesos estandar |
| local-inference-lab/Qwen4-35B-A3B (QAD) | 35B totales / ~3B activos | no disponible | paso QAD 3.375/3.391; sin metricas publicadas aqui | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter de 7 cabezas | no disponible | no disponible | no disponible | Hugging Face |

La comparativa con modelos de otros autores (por ejemplo, otros MoE de ~30-40B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del runtime: los paquetes v3 requieren Flare >= v0.7.0; versiones anteriores (<= 0.6.x) no pueden cargar los cores v3. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Cobertura de hardware limitada: solo se ofrecen kernels para SM120 (RTX 5090) y SM121 (DGX Spark); no hay variantes para A100, H100 u otras GPU.
- El checkpoint QAD estaba en el paso 3.375/3.391 en el momento de la publicacion, es decir, entrenamiento de destilacion no finalizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de calibracion; las pruebas reportadas son de matematicas, needles, aislamiento y CJK.
- Idiomas: no se declara la lista de idiomas soportados; solo hay evidencia de pruebas en CJK sin regresiones.
- La cuantizacion NVFP4 del PLE y el `lm_head` en MXFP8 pueden introducir perdida de precision no cuantificada en la model card (solo se reporta empate con v2 en GSM8K).
- El repositorio ocupa 146,3 GB, lo que exige espacio en disco considerable aunque la inferencia use 20,7 GiB en GPU.
- Tool calling, function calling y modo agente no estan documentados; no deben asumirse en produccion sin validacion previa.
- La licencia Apache-2.0 permite uso comercial, pero el software de inferencia (HyperFlare/Flare) tiene su propia licencia en el repositorio NVIDIA/hyperflare-inference, que debe revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-FLARE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint QAD: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante WARMIND DUO: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-WARMIND-DUO-FLARE
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
- Recetas HyperFlare: https://github.com/local-inference-lab/hyperflare-recipes
- PR #216: https://github.com/local-inference-lab/hyperflare-recipes/pull/216
- PR #240: https://github.com/local-inference-lab/hyperflare-recipes/pull/240
- PR #211: https://github.com/local-inference-lab/hyperflare-recipes/pull/211
- FlashInfer PR #246: https://github.com/flashinfer-ai/flashinfer/pull/246
- FlashInfer PR #255: https://github.com/flashinfer-ai/flashinfer/pull/255
- FlashInfer PR #266: https://github.com/flashinfer-ai/flashinfer/pull/266
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
