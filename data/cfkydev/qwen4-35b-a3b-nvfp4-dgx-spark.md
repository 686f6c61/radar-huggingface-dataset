# cfkydev/Qwen4-35B-A3B-NVFP4-DGX-Spark

## Resumen

Qwen4-35B-A3B-NVFP4-DGX-Spark es un checkpoint cuantizado en precisión mixta del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetado por el autor cfkydev para su despliegue en hardware NVIDIA DGX Spark (arquitectura GB10, sm_121, Blackwell). El modelo base es un transformer MoE con 56.823.261.843 parámetros totales según los safetensors del repo, de los cuales aproximadamente 3.000 millones están activos por token (denominación A3B), orientado a generación de texto, razonamiento, código y tool calling con contexto de hasta 1 millón de tokens.

El checkpoint combina expertos MoE enrutados en NVFP4 (procedentes de RadixArk/Qwen4-35B-A3B-NVFP4) con 131 lineales densos grandes cuantizados a FP8 con escalas de bloque [128,128], reduciendo el peso de BF16 (3,58 GB) a FP8 (1,79 GB). Incluye kernels CUDA/Triton específicos para SM121 y parches en tiempo de ejecución para activar optimizaciones de atención lineal, GDN y decodificación especulativa DFlash2 con block_size=8.

Su relevancia radica en que demuestra que un MoE de ~57B parámetros puede servirse en una sola DGX Spark con 512K de contexto verificado (3/3 recall) y 183 tok/s de decodificación en cargas JSON, y en dos nodos alcanza 1M de contexto verificado (986.895 tokens, 4/4) con 249 tok/s en decodificación y 303 tok/s de agregado en concurrencia C=16. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (GDN), hyper-connections y QSA indexer |
| Parametros totales | 56.823.261.843 |
| Parametros activos | ~3B (denominación A3B; no se detalla cifra exacta en la información disponible) |
| Longitud de contexto | 64K por defecto en 1× Spark; 512K verificado en 1×; 1M verificado en 2× Spark (986.895 tokens) |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados), FP8_BLOCK_SCALES [128,128] (131 lineales densos), BF16 en capas no cuantizadas, W4A16_NVFP4 en el draft de DFlash2 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, ~43 GB) con config.json y hf_quant_config.json |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora atención lineal mediante GDN (gated delta networks), hyper-connections para el mezclado de estados residuales y un indexador QSA para la selección de atención. El checkpoint de cfkydev no modifica los pesos del modelo base más allá de la cuantización: mantiene los expertos MoE enrutados en NVFP4 y el PLE en FP8 de RadixArk, cuantiza 131 lineales densos (in_proj_qkv, in_proj_z, out_proj de atención lineal; q/k/v/o_proj de self-attention; lm_head) a FP8 con escalas de bloque, y deja intactos shared_expert, hyper-connections, in_proj_a/b y conv1d de GDN, routers, indexador QSA, normas, embeddings, caché KV en BF16 y estado GDN en FP32.

El entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no se detalla en la información proporcionada. La innovación técnica del checkpoint reside en los parches de runtime: split-K INT8 simétrico por bloques para hc_mix (K=256/R=64), fusión de hc_combine con grouped_gemma_rmsnorm, RMSNorm con compuerta GDN en FP8 con 16 warps, GEMM BF16 para M pequeño, epílogo hc_mix con tiling L2 para prefill y prefill QSA con chunks (32,2,2). La decodificación especulativa DFlash2 (block_size=8) es sin pérdida, con cuantización W4A16_NVFP4 del draft en runtime, AllGather empaquetado de un solo disparo y una cabeza de draft opcional podada a 40.960 tokens (99,86% de cobertura) manteniendo la verificación sobre el vocabulario completo de 248.320.

## Capacidades

- Generación de texto en inglés y chino, con modo de razonamiento activable o desactivable mediante etiquetas think y el parámetro `enable_thinking`.
- Razonamiento matemático y generación de código, con cargas de decodificación medidas específicamente en JSON, código, matemáticas y prosa.
- Tool calling y function calling nativos: los launchers habilitan `--tool-call-parser qwen4` y `--reasoning-parser qwen4`.
- Razonamiento multi-paso y soporte de agentes, con recall multi-turno verificado en el rango 8K–60K.
- Contexto largo: 512K verificado en un nodo y 1M verificado en dos nodos con RoCE v2, incluyendo compactación y continuación de contexto a 16K, 32K y 60K.
- Decodificación especulativa DFlash2 sin pérdida para acelerar la inferencia.
- Compatibilidad con la API OpenAI de chat completions, métricas Prometheus y reporte de caché.

## Casos de uso

- Atención al cliente automatizada: el modelo sostiene conversaciones multi-turno con 64K de contexto por defecto (hasta 512K en un nodo) y tool calling nativo para consultar sistemas de ticketing o CRM, con parser de tool calls ya habilitado en los launchers.
- Generación de código en producción: soporta function calling y puede integrarse en pipelines de CI/CD exponiendo un endpoint OpenAI en `127.0.0.1:8888`; la decodificación en cargas de código alcanza 121,7 tok/s en 1× Spark y 161,7 tok/s en 2×.
- Asistente de razonamiento matemático: con `enable_thinking` activable, útil para resolución de problemas paso a paso y verificación de cálculos, con 81,8 tok/s (1×) y 122,0 tok/s (2×) en cargas de matemáticas.
- Procesamiento de documentos largos: la ventana de 512K en un solo nodo y 1M en dos permite resumir o consultar contratos, informes o bases de código extensas sin trocear el contexto, con recall verificado en pruebas de contexto largo.
- Agente autónomo multi-paso: el modelo combina tool calling, razonamiento y contexto largo para tareas que requieren varias llamadas a herramientas y acumulación de estado, con throughput agregado de 165,5 tok/s a C=8 en un nodo y 303,3 tok/s a C=16 en dos.
- Servicio de inferencia en el borde o en laboratorio: al caber en una DGX Spark con 35,4 GiB libres para caché KV de 524K, es viable para equipos que necesitan un LLM de ~57B en hardware de un solo nodo con 128 GB de memoria unificada.
- Generación de JSON estructurado: la carga JSON alcanza 183,0 tok/s en 1× Spark y 249,4 tok/s en 2×, adecuada para extracción de datos y rellenado de formularios en pipelines automatizados.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor en la model card:

| Configuración | Decodificación 768 tok (JSON / Código / Matemáticas / Prosa) | Decodificación caliente 8K–60K | Agregado C=16 (TTFT máx.) | Contexto verificado |
|---|---|---|---|---|
| 2× Spark FP8 stock (sin spec) | ~46 tok/s | 46,1 → 45,7 tok/s | 199,9 tok/s (20,03 s) | 64K |
| 1× Spark (TP=1, este repo) | 183,0 / 121,7 / 81,8 / 64,5 tok/s | 95,2 → 78,7 tok/s | 165,5 tok/s @ C=8 (3,74 s) | 512K (3/3 recall) |
| 2× Spark (TP=2, este repo) | 249,4 / 161,7 / 122,0 / 96,6 tok/s | 137,7 → 108,1 tok/s | 303,3 tok/s (3,36 s) | 1M (986.895 tok, 4/4) |

Fidelidad frente a RadixArk/Qwen4-35B-A3B-NVFP4 sin modificar: KLD mediana 0,0031 en decodificación M=1 (media 0,0302), 94,53% de coincidencia top-1 y 100,0% top-5, ratio de perplejidad 0,951×; en prefill (3.723 tokens) KLD mediana 0,0058, 98,25% top-5 y ratio de perplejidad 0,973×. La suite de calidad reporta 11/11 PASS en thinking off/on, tool calling, recall multi-turno 8K–60K y compactación de contexto a 16K/32K/60K.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 1× o 2× NVIDIA DGX Spark (GB10, sm_121, 128 GB de memoria unificada por nodo). El checkpoint pesa ~43 GB en 11 shards; en 1× quedan 35,4 GiB libres para caché KV de 524K; en 2× quedan 56,3–58,1 GiB con 64K de contexto y ~55 GiB con 1M.
- GPU recomendadas: exclusivamente DGX Spark (GB10) según la model card; no se documenta soporte en A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en GPUs de consumo convencionales; el modelo está empaquetado para el hardware integrado de DGX Spark.
- Despliegue: SGLang con la imagen `lmsysorg/sglang:qwen4`, driver NVIDIA 580.178.04; los launchers `serve_1x_spark.sh` y `serve.sh` montan automáticamente `kernels/` y `patches/`. Lanzar con `sglang.launch_server` simple funciona para los pesos FP8 pero no activa las optimizaciones SM121 ni DFlash2.
- Interconexión: 200GbE RoCE v2 para la configuración de 2 nodos con TP=2.
- Latencia y throughput: ver tabla de benchmarks; TTFT máximo de 3,36 s en C=16 con 2× Spark y 3,74 s en C=8 con 1×.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-DGX-Spark (este) | 56,8B totales, ~3B activos | 512K (1×) / 1M (2×) | Apache 2.0 | Hugging Face, 0 descargas | Optimizado para DGX Spark sm_121 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | no disponible | Hugging Face | Checkpoint NVFP4 de origen, sin kernels SM121 ni DFlash2 |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | Hugging Face | Pesos originales sin cuantizar; el checkpoint deriva de él |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte de castellano ni de otras lenguas.
- El checkpoint está empaquetado específicamente para DGX Spark (GB10, sm_121); no es portable a otras GPUs sin recompilar kernels y parches.
- Requiere los launchers incluidos o el montaje manual de `kernels/` y `patches/` para activar las optimizaciones; un lanzamiento estándar de SGLang solo aprovecha los pesos FP8.
- La cuantización NVFP4/FP8 introduce desviaciones medibles frente al modelo sin cuantizar (KLD mediana 0,0031 en decodificación, 94,53% top-1), aceptables según el autor pero no nulas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de factualidad en la información disponible.
- El modelo base está entrenado principalmente en inglés y chino, por lo que el rendimiento en otros idiomas puede degradarse.
- La decodificación especulativa DFlash2 requiere descargar un modelo draft adicional (RadixArk/Qwen4-35B-A3B-Dflash2) y depende de la verificación sobre el vocabulario completo.
- El contexto de 1M solo está verificado en la configuración de 2 nodos con RoCE v2; en un solo nodo el máximo verificado es 512K.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el checkpoint cuantizado ni sobre los kernels incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/cfkydev/Qwen4-35B-A3B-NVFP4-DGX-Spark
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo draft DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Informe de benchmarks: BENCH_REPORT.md (incluido en el repositorio)
- Imagen de contenedor: `lmsysorg/sglang:qwen4` (Docker Hub)
- Repositorio de SGLang: no disponible en la información proporcionada
