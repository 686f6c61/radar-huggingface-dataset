# canada-quant/DeepSeek-V4.1-Flash-1214-Hopper-W4A8

## Resumen

DeepSeek-V4.1-Flash-1214-Hopper-W4A8 es una cuantización especializada para GPU NVIDIA Hopper (SM90, es decir H100 y H200) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por Canada Quant Labs Inc. (Victoria, Columbia Británica, Canadá). El modelo base es un MoE de 552.000 millones de parámetros activos y 763.000 millones totales con el módulo Engram, ventana de contexto de 1 millón de tokens, visión nativa y decodificación especulativa DSpark MTP-3.

La build resuelve tres problemas concretos de vLLM al ejecutar el modelo sobre Hopper: la caída de NVFP4 a BF16 (W4A16) en SM90, la emulación BF16 de las capas densas y de atención con bloques `[32, 32]` `ue8m0`, y el relleno con ceros de expertos en TP=8 sin expert parallelism. Para ello repaqueta las 43 capas MoE en MXFP4 nativo (`e2m1` + `ue8m0`, grupo 32) y las 355 capas lineales no-expertas en FP8 `[128, 128]`, de modo que vLLM en stock despache kernels nativos Hopper (`HummingGroupedExperts` W4A8 y `DeepGEMM` W8A8) sin parches.

El resultado declarado por el autor es un checkpoint de 383,69 GiB (frente a 475,25 GiB del upstream, −19,3 %) con licencia MIT, pensado para despliegues de 8× H100 o 4×/8× H200 con contexto completo de 1M tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con atención nativa, torre de visión y drafter DSpark MTP-3; 43 capas MoE (40 backbone + 3 DSpark) y 355 capas lineales no-expertas |
| Parametros totales | 763.000 millones (incluyendo Engram), según la model card |
| Parametros activos | 552.000 millones, según la model card |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A8: pesos MXFP4 (`e2m1` + escala `ue8m0`, grupo 32) con activaciones FP8 en capas MoE; pesos y activaciones FP8 (`[128, 128]` `ue8m0`) en capas lineales no-expertas; Engram en MXFP4 calibrado Min-MSE; KV cache en FP8; torre de visión, embeddings, router gates, LM head y drafter MTP-3 en precisión original byte-idéntica |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería vllm) |
| Tamano del repositorio | 412,0 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Hardware objetivo | NVIDIA Hopper SM90 (H100, H200) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de mezcla de expertos con enrutado disperso: 552.000 millones de parámetros activos sobre 763.000 millones totales, con 2.304 columnas de expertos enrutados repartidas en 43 capas MoE (40 del backbone y 3 del drafter DSpark). Incluye un módulo Engram de memoria externa de tipo lookup que en el checkpoint original ocupa 188,83 GiB en FP8 y que esta build reduce a 97,57 GiB mediante cuantización MXFP4 calibrada con criterio Min-MSE (similitud coseno declarada de 0,99380 / 0,99382). El contexto alcanza 1.048.576 tokens y la torre de visión es nativa, lo que habilita la entrada image-text-to-text.

El entrenamiento del modelo base no está descrito en la información disponible: no se indican número de tokens, composición del dataset ni si hubo RLHF o DPO. La model card sí menciona que los pesos MoE provienen de un QAT MXFP4 nativo del upstream y que esta build los conserva byte a byte, sin recuantización, de modo que no hay pérdida de precisión atribuible al proceso de cuantización en esas capas. Las 355 capas lineales no-expertas se repaquetan de bloques `[32, 32]` a `[128, 128]` con error relativo L2 medio de 0,000000 y máximo de 0,000004 (0,0004 %). La innovación técnica principal es de despliegue: alinear los formatos de peso con los kernels nativos de Hopper en vLLM en stock (`HummingGroupedExperts` W4A8, `DeepGEMM` W8A8, `FlashInferFp8DeepGemmDynamicBlockLinearKernel`) y soportar offload de Engram a CPU con memoria compartida para réplicas DP.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de hasta 1.048.576 tokens.
- Razonamiento y matemáticas: el modelo base es de la familia DeepSeek-V4.1, orientada a tareas de razonamiento, aunque no se publican resultados de benchmarks en la información disponible.
- Generación y comprensión de código: no se detalla en la model card, pero es capacidad esperable en la familia; no confirmada explícitamente.
- Visión nativa: pipeline image-text-to-text, con torre de visión conservada byte-idéntica respecto al upstream.
- Decodificación especulativa mediante drafter DSpark MTP-3 incluido en el checkpoint.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas del repo está vacío).
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Despliegue con expert parallelism (`--enable-expert-parallel`) y data parallelism (DP=4, TP=2) con KV cache FP8 y prefix caching.

## Casos de uso

- Atención al cliente automatizada: con 1.048.576 tokens de contexto y KV cache FP8, el modelo puede mantener conversaciones multi-turno con historial extenso y documentación adjunta sin truncar. La build Hopper-W4A8 amplía la KV cache efectiva del nodo de 2,31M a entre 8,52M y 34,63M tokens según la configuración, lo que permite atender muchas sesiones concurrentes en un solo nodo de 8× H100.
- Análisis de documentos largos y contratos: el contexto de 1M tokens permite ingerir informes completos, expedientes o bases de código extensas en una sola pasada. El 64K NIAH medido (prompt de 61K tokens) tarda 2,72 s en frío y 0,35 s con caché en la configuración DP=4·TP=2·EP=8.
- Procesamiento de documentos con imagen: al ser un modelo image-text-to-text con torre de visión nativa, puede extraer información de capturas, escaneos y diagramas combinados con texto largo en el mismo prompt.
- Asistentes de código sobre repositorios completos: la ventana de 1M tokens y la decodificación especulativa MTP-3 permiten indexar y razonar sobre proyectos grandes; el throughput agregado de 1.307,2 tok/s a concurrencia 16 en DP=4·TP=2·EP=8 lo hace viable para equipos de desarrollo.
- Inferencia de alta concurrencia en producción: la configuración DP=4·TP=2·EP=8 con k=4 alcanza 1.307,2 tok/s agregados (81,7 tok/s por stream, TTFT p95 de 0,53 s), un +66 % sobre el fallback NVFP4 en el mismo nodo, adecuado para APIs con muchos usuarios simultáneos.
- Búsqueda aumentada en generación (RAG) con caché de prefijos: el soporte de `--enable-prefix-caching` y la KV cache FP8 reducen el coste de prompts repetidos; el caso 64K NIAH pasa de 4,43 s en frío a 0,35 s con caché.
- Despliegue con offload de Engram en CPU: la opción `--engram-config '{"cpu_offload":true,"dp_shared_memory":true}'` permite que 4 réplicas DP compartan una única copia en `/dev/shm`, útil cuando la VRAM es el cuello de botella y se quiere maximizar la KV cache.

## Benchmarks y rendimiento

Mediciones del autor en un nodo idéntico de 8× NVIDIA H100 80GB PCIe (4 pares NV12 sobre PCIe PHB), con `vllm/vllm-openai:nightly` 0.35.0rc1 (commit nightly-44d15cc43dd72c1ef9eca8e37ff08704897eb7b8), `--max-model-len 1048576`, `--kv-cache-dtype fp8`, `--enable-prefix-caching`, prompts distintos de ~1K tokens sin caché y 256 tokens de salida.

| Metrica (8× H100 80GB PCIe, contexto 1M) | Baseline NVFP4 fallback (TP=8, W4A16, k=4) | Hopper-W4A8 unificado (TP=8·EP=8, k=4) | Hopper-W4A8 high-batch (DP=4·TP=2·EP=8, k=4) | Hopper-W4A8 high-batch (DP=4·TP=2·EP=8, k=2) |
|---|---:|---:|---:|---:|
| Kernel MoE (43 capas) | Humming W4A16 (BF16) | Humming W4A8 (FP8) | Humming W4A8 (FP8) | Humming W4A8 (FP8) |
| Kernel lineal (270 capas) | BF16Mxfp8 + emulación | DeepGEMM W8A8 (FP8) | DeepGEMM W8A8 (FP8) | DeepGEMM W8A8 (FP8) |
| VRAM de pesos por GPU | 53,96 GiB | 37,36 GiB (−16,6 GiB) | 41,97 GiB (−12,0 GiB) | 41,97 GiB (−12,0 GiB) |
| KV cache efectiva del nodo | 2,31M tokens (2,20× 1M) | 8,52M tokens (8,13×) | 31,30M tokens (29,85×) | 34,63M tokens (33,03×) |
| Calidad (11 casos + 20 casos + NIAH 64K) | 11/11 | 11/11 y 20/20 PASS | 11/11 y 20/20 PASS | 11/11 y 20/20 PASS |
| NIAH 64K (prompt 61K) frío / caché | — | 2,72 s (prefill 8 GPU) | 4,43 s / 0,35 s con caché | 4,43 s / 0,35 s con caché |
| Decode c=1 (prompt 1K, TTFT p50) | 196,2 tok/s (0,13 s) | 157,6 tok/s (0,13 s) | 151,3 tok/s (0,17 s) | 133,9 tok/s (0,23 s) |
| Agregado c=16 (por stream, TTFT p95) | 787,6 (49,2/s, 2,26 s) | 1.099,0 (68,7/s, 0,71 s, +40 %) | 1.307,2 (81,7/s, 0,53 s, +66 %) | 1.198,9 (74,9/s, no disponible) |

Notas sobre la tabla: el baseline NVFP4 fallback rinde más en c=1 (196,2 frente a 157,6 tok/s) porque usa menos particiones de tensor, mientras que las configuraciones Hopper-W4A8 ganan en concurrencia y en KV cache disponible. No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son de sistema y de calidad interna del autor.

## Requisitos de hardware

- VRAM estimada para pesos: 37,36 GiB por GPU en TP=8·EP=8 y 41,97 GiB por GPU en DP=4·TP=2·EP=8, según las mediciones del autor sobre 8× H100 80GB. El checkpoint completo ocupa 383,69 GiB.
- VRAM adicional: KV cache FP8, con capacidad efectiva de nodo de 8,52M a 34,63M tokens según configuración; Engram puede residir en host RAM (97,57 GiB) con offload a CPU.
- GPU recomendadas: NVIDIA H100 (SXM o PCIe) y H200, en nodos de 8× H100 o 4×/8× H200. Para Blackwell (SM100/SM120: B200, B300, RTX PRO 6000) el autor recomienda la build hermana NVFP4 (399,5 GiB).
- GPU de consumo: no cabe en GPU consumer. El modelo requiere un nodo multi-GPU Hopper; no hay ruta documentada para RTX 4090 u otras GPU de 24 GB.
- Opciones de despliegue: vLLM (librería declarada, probado con `vllm/vllm-openai:nightly` 0.35.0rc1 sin parches). No se documentan rutas para llama.cpp, Ollama ni TGI; el tamaño y los kernels específicos de Hopper hacen inviables las alternativas de consumo.
- Latencia y throughput medidos: TTFT p50 de 0,13 s en c=1 con TP=8·EP=8; 1.307,2 tok/s agregados a c=16 en DP=4·TP=2·EP=8; NIAH 64K en 2,72 s en frío y 0,35 s con caché.
- Requisitos de red: el nodo de pruebas usó 4 pares NV12 sobre PCIe PHB; no se especifica interconexión NVLink.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Hopper-W4A8 (esta build) | 763B totales / 552B activos | 1.048.576 | W4A8 MXFP4+FP8, 383,69 GiB | MIT | Hopper SM90 (H100/H200) | Hugging Face, 0 descargas, 0 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (upstream) | 763B totales / 552B activos | 1.048.576 | FP8 con bloques `[32, 32]`, 475,25 GiB | no disponible en la información | No especificado | Hugging Face |
| DeepSeek-V4.1-Flash-1214-NVFP4 (Canada Quant Labs) | 763B totales / 552B activos | 1.048.576 | NVFP4 W4A4 (TrtLlmNvFp4 / B12X), 399,5 GiB | MIT (según la model card citada) | Blackwell SM100/SM120 (B200, B300, RTX PRO 6000) | Hugging Face |

La comparativa se limita a las tres variantes del mismo modelo base porque la información disponible no incluye otros modelos de la misma categoría. Frente al upstream, esta build reduce el tamaño en 91,6 GiB (−19,3 %) y multiplica por 3,7 la KV cache efectiva del nodo en la configuración unificada. Frente a la build NVFP4, la diferencia es de hardware objetivo: NVFP4 para Blackwell y W4A8 para Hopper.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. La model card no documenta sesgos del modelo base ni evaluación de seguridad.
- Riesgo de alucinación: no evaluado en la información disponible; el autor solo reporta pruebas internas de calidad (11/11 y 20/20) y NIAH de 64K, sin benchmarks académicos de veracidad.
- Idiomas: el campo de idiomas del repositorio está vacío; no hay confirmación de cobertura multilingüe.
- Licencia: MIT, que permite uso comercial sin restricciones de atribución más allá del aviso de copyright. No obstante, conviene verificar la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, que no figura en la información disponible.
- Restricción de hardware: la build solo funciona en Hopper SM90; en Blackwell hay que usar la variante NVFP4 y en Ampere o consumer no hay soporte documentado.
- Dependencia de versión de vLLM: las mediciones se hicieron con un commit nightly concreto (nightly-44d15cc43dd72c1ef9eca8e37ff08704897eb7b8); cambios posteriores en el despacho de kernels podrían alterar el comportamiento.
- Rendimiento en c=1: el baseline NVFP4 fallback es más rápido en decodificación aislada (196,2 frente a 157,6 tok/s), por lo que la build Hopper-W4A8 no es la mejor opción para cargas de un solo usuario.
- Engram en offload: con `cpu_offload` activado, la latencia de acceso a memoria del host y el ancho de banda PCIe condicionan el rendimiento; la model card no cuantifica el impacto.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 15 de diciembre de 2026; no hay evidencia de uso en producción por terceros.
- El tamaño del repo (412,0 GB) no coincide exactamente con los 383,69 GiB declarados de pesos; la diferencia puede deberse a archivos auxiliares, pero no se detalla.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento con etiquetas think, por lo que no deben asumirse en producción sin verificación.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/canada-quant/DeepSeek-V4.1-Flash-1214-Hopper-W4A8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build NVFP4 para Blackwell: https://huggingface.co/canada-quant/DeepSeek-V4.1-Flash-1214-NVFP4
- Canada Quant Labs: https://cql.ca
- Repositorio de vLLM (librería de despliegue): no disponible
- Paper, blog o demo adicionales: no disponible
