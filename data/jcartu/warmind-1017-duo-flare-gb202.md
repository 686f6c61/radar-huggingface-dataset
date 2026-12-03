# jcartu/WARMIND-1017-DUO-FLARE-gb202

## Resumen

WARMIND-1017-DUO-FLARE-gb202 es un checkpoint de inferencia publicado por el desarrollador independiente jcartu sobre el modelo base DeepSeek-V4.1-Flash-1017. No es un modelo entrenado desde cero, sino un artefacto de despliegue cuantizado en 8 bits y empaquetado para la librería Flare (v0.5.0), con kernels Triton y FlashInfer, orientado a servir dos variantes de comportamiento desde un único núcleo residente: la versión stock del modelo base y una versión "abliterated" (sin rechazos) denominada WARMIND, conmutables por petición HTTP mediante el parámetro `steering_scale`.

La innovación principal es la arquitectura DUO de "per-request steering": un mismo proceso TP4 sirve simultáneamente `steering_scale = 0.0` (comportamiento original del modelo base) y `steering_scale = 1.0` (comportamiento WARMIND sin censura), con aislamiento de caché KV por parámetro y sin penalización medible en decodificación. El autor reporta paridad de throughput entre ambos modos (400,1 vs 402,9 tok/s a C=1).

El modelo está pensado para hardware de gama alta: el autor lo valida en 4× RTX PRO 6000 Blackwell Workstation (SM120), con 871,5 GB de repositorio y una caché KV de 19,79 millones de tokens en 66,4 GiB. Es un artefacto muy especializado, con 0 descargas y 2 likes en el momento de la consulta, y su relevancia es acotada a entornos de inferencia local de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de DeepSeek-V4.1-Flash-1017); no se detalla en la informacion disponible |
| Parametros totales | 23.820.313 (dato de safetensors del repo); el modelo base DeepSeek-V4.1-Flash-1017 no reporta cifra en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como cifra unica; los benchmarks cubren 32k y 128k, y la cache KV alcanza 19.791.872 tokens en el pool compartido |
| Tipos de cuantizacion | 8-bit; CSF inline 1-bit W4A8 (build principal); MXFP4 (rama `v0.5.0-native-c32`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `flare`) |
| Tamano del repositorio | 871,5 GB |
| Pipeline | image-text-to-text |
| Hardware de referencia | 4× RTX PRO 6000 Blackwell Workstation (SM120), TP4 |
| Concurrencia maxima | 64 (con `--speculative-token-capacity 256`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion y empaquetado del modelo base DeepSeek-V4.1-Flash-1017, no un modelo entrenado de nuevo. La model card no documenta el dataset de entrenamiento, el numero de tokens ni procesos de RLHF o DPO; esa informacion corresponde al modelo base y no se incluye en la informacion proporcionada. La aportacion tecnica del autor se concentra en la capa de inferencia.

El build principal emplea CSF (un esquema de cuantizacion de KV en 1 bit inline W4A8) junto con `flashinfer#191` (`ec6e08c9`), y sustituye 66 operaciones de proyeccion PyTorch no fusionadas por un unico kernel Triton (`_project_subspace_steering_kernel`) con ruta rapida bit-exacta para `0.0`, `-0.0` y NaN y sin temporales en FP32. Ademas, mueve el `steer_attention` lineal antes del AllReduce para mantener activos `PreparedFusedMhcAllReducePostYNorm` (`ffn_fused_mhc`) y `_link_fused_mhc_layers` (`defer_mlp_reduce`) en las 33 capas con steering (4 a 36). El resultado es un modo DUO con aislamiento de cache KV por parametro (parameter-salted) y overhead de decodificacion nulo entre `0.0` y `1.0`. El chunk de contexto es de 16384 y la concurrencia compilada es C=64.

## Capacidades

- Generacion de texto multimodal: el pipeline declarado es `image-text-to-text`, por lo que acepta entradas de imagen y texto.
- Razonamiento y generacion de codigo: heredados del modelo base DeepSeek-V4.1-Flash-1017; no se detallan capacidades especificas en la informacion disponible.
- Modo dual por peticion: `steering_scale = 0.0` sirve el comportamiento stock del modelo base y `steering_scale = 1.0` sirve la variante WARMIND sin rechazos.
- Reduccion de rechazos verificada: en una bateria de 100 prompts, pasa de 91/100 rechazos con `0.0` a 1/100 con `1.0`.
- Soporte de lotes mixtos: un lote concurrente intercalando escalas `0.0` y `1.0` a C=8 dio 8/8 coincidencias con la respuesta individual, sin errores.
- Compatibilidad de API: `/v1/completions`, `/v1/responses` y `/v1/messages` responden HTTP 200; las claves no declaradas y los valores de tipo string se rechazan con HTTP 400.
- Decodificacion especulativa: presupuesto de 256 tokens de verificacion MTP y grafo especulativo de 80.
- Tool calling y capacidades de agente: no documentadas en la informacion disponible.

## Casos de uso

- Servicio dual en produccion: desplegar un unico nucleo TP4 que atienda tanto a usuarios que requieren el comportamiento original del modelo como a los que necesitan la variante sin rechazos, conmutando por peticion mediante `steering_scale` y sin duplicar el coste de GPU.
- Investigacion sobre alineacion y rechazos: comparar de forma controlada las respuestas del modelo stock y del modelo abliterated sobre el mismo prompt, con aislamiento de cache KV que evita contaminacion entre modos.
- Evaluacion de robustez de filtros: usar la variante `1.0` para generar respuestas que un sistema de moderacion externo debe detectar, midiendo la tasa de evasion de la capa de seguridad.
- Cargas agenticas multiusuario: con concurrencia C=64 y 19,79 millones de tokens de cache KV compartida, el modelo puede sostener sesiones largas y paralelas de agentes con contexto extenso.
- Procesamiento de documentos con imagen: al declarar pipeline `image-text-to-text`, encaja en flujos de extraccion y descripcion de contenido visual combinado con texto.
- Despliegue local de alta gama: laboratorios con 4× RTX PRO 6000 Blackwell pueden servir el modelo en local con 67.596 tok/s de prefill a 128k y 1,9 s de TTFT, sin depender de APIs externas.
- Benchmarking de infraestructura: el autor publica resultados reproducibles con `lil-bench 1.7.1`, por lo que sirve como referencia para validar stacks Flare v0.5.0 sobre SM120.

## Benchmarks y rendimiento

Resultados oficiales reportados por el autor con `lil-bench 1.7.1` sobre 4× RTX PRO 6000 Blackwell Workstation (SM120, TP4):

| Benchmark | `0.0` stock | `1.0` WARMIND | vs build 16K Native previo |
|---|---|---|---|
| Prefill 32k | 61.356 tok/s (0,526 s TTFT) | no medido | +1,7% (60.317) |
| Prefill 128k | 67.596 tok/s (1,901 s TTFT) | no medido | +2,2% (66.150) |
| Decode C=1 (0k / 64k / 128k) | 395,9 / 384,5 / 397,9 tok/s | no medido | +3,7% a 0k (381,7) |
| Decode C=8 (0k / 64k / 128k) | 1.450,6 / 1.432,8 / 1.429,5 tok/s | no medido | +2,5% a +6,6% |
| Decode C=16 (0k / 64k / 128k) | 2.131,0 / 2.071,7 / 2.044,8 tok/s | no medido | +3,6% a +6,4% |
| Decode sostenido C=1/4/8/12/16/24/32 | 400,1 / 1.013,6 / 1.468,1 / 1.763,7 / 2.080,5 / 2.543,6 / 2.981,9 tok/s | 402,9 / 1.038,8 / 1.468,9 / 1.810,5 / 2.091,4 / 2.552,6 / 2.958,8 tok/s | paridad entre escalas |
| Cache KV (4× 96 GB) | 19.791.872 tokens (66,4 GiB) | pool compartido | +3,1M (+18,6%) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el autor reporta 77,55 GiB por GPU cargados en un despliegue de 4 GPUs de 96 GB; el pool de cache KV ocupa 66,4 GiB en total.
- GPU validadas: 4× NVIDIA RTX PRO 6000 Blackwell Workstation (SM120), en tensor parallel de 4.
- GPU consumer: no cabe en GPU consumer convencionales; el repositorio pesa 871,5 GB y el despliegue de referencia usa 384 GB de VRAM agregada.
- Software: Flare v0.5.0 o superior (obligatorio para este build), `flashinfer#191` (`ec6e08c9`), `hyperflare-recipes#108` y kernels Triton.
- Despliegue: servidor Flare con APIs compatibles `/v1/completions`, `/v1/responses` y `/v1/messages`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput: 67.596 tok/s de prefill a 128k, 395,9 tok/s de decode a C=1 y 2.981,9 tok/s a C=32 en contexto cero.
- Latencia: 0,526 s de TTFT a 32k y 1,901 s a 128k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1017-DUO-FLARE-gb202 | 23.820.313 (safetensors); base no reportado | hasta 128k en benchmarks; 19,79M tokens de cache KV | 67.596 tok/s prefill 128k; 395,9 tok/s decode C=1 | MIT | Hugging Face, 0 descargas |
| WARMIND 1.2 DUO (`@v0.5.0-native-c32`) | mismo base | 16384-chunk Native MXFP4 C=32 | 66.150 tok/s prefill 128k; 381,7 tok/s C=1; 16,69M tokens KV | MIT | rama del mismo repo |
| WARMIND 1.2 CSF (`WARMIND-1017-FLARE-CSF-gb202`) | mismo base | CSF 4096-chunk (build `v0.4.4-csf`) | no disponible | MIT | Hugging Face |
| Qwen3.8 DUO (`WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202`) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks del modelo base DeepSeek-V4.1-Flash-1017 ni de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una cuantizacion de un base no verificado de forma independiente; no hay resultados de benchmarks academicos publicados.
- La variante `steering_scale = 1.0` esta explicitamente disenada para reducir rechazos (de 91/100 a 1/100 en la bateria del autor), lo que implica riesgo de generar contenido danino o no alineado; requiere moderacion externa en produccion.
- El repositorio pesa 871,5 GB y exige 4 GPUs de 96 GB; no es viable en hardware consumer.
- Dependencia estricta de Flare >= v0.5.0 y de commits concretos de FlashInfer; otras versiones pueden romper el comportamiento DUO o el aislamiento de cache.
- El aislamiento de cache KV por parametro solo se ha verificado con el script `tools/verify.py --expect-duo` (5/5 PASS); no hay auditoria externa.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- La licencia MIT permite uso comercial, pero el modelo base DeepSeek-V4.1-Flash-1017 puede tener condiciones propias que no se detallan en la informacion disponible.
- Con 0 descargas y 2 likes, no existe validacion por parte de la comunidad; los unicos datos de rendimiento proceden del propio autor.
- El pipeline declarado es `image-text-to-text`, pero no se documentan capacidades de vision mas alla de la etiqueta.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Modelo base secundario: https://huggingface.co/jcartu/WARMIND-1017
- Coleccion HF: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- WARMIND 1.2 CSF: https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- Qwen3.8 DUO: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202
- Inkling 2: https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND-FLARE-gb202
- GitHub WARMIND: https://github.com/jcartu/WARMIND
- Flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Discord LiL: https://discord.gg/localinferencelab
- Benchmark oficial: https://docker.local-inference-lab.ai/bench/runs/it2t8cVcB1x_
- Benchmark build previo: https://docker.local-inference-lab.ai/bench/runs/jJ0t8qiXW5OG
- Benchmark build v0.4.4-csf: https://docker.local-inference-lab.ai/bench/runs/GCchqJ2wKvJH
