# kirillbilchenko/Qwen4-35B-A3B-MXFP4-MxWave

## Resumen

Qwen4-35B-A3B-MXFP4-MxWave es una conversión experimental del modelo multimodal Qwen4-35B-A3B de Qwen (Alibaba), publicada por el desarrollador independiente kirillbilchenko. Se trata de una cuantización MXFP4 selectiva que comprime únicamente los expertos enrutados (routed experts) de las 40 capas de lenguaje, manteniendo el resto de componentes en BF16 original. El checkpoint resultante ocupa 61,78 GiB de datos indexados frente a los 113,65 GB en BF16 del modelo base, y está empaquetado en formato `compressed-tensors` `mxfp4-pack-quantized` para ejecutarse en vLLM sin código de modelo personalizado.

El modelo base es un MoE multimodal con arquitectura híbrida que combina atención completa, Gated DeltaNet, hyper-connections, un indexador QSA y una tabla de embeddings n-gram (PLE/Engram) de aproximadamente 41 GB. Aunque el nombre comercial indica 35B-A3B, el recuento real de parámetros en safetensors es de 56.823.261.843. La ficha del autor reporta 30.720 matrices de expertos lógicas cuantizadas y 1.386 tensores en precisión original.

La relevancia de esta publicación es práctica: demuestra que un MoE multimodal de gran tamaño puede servirse en una única DGX Spark (GB10 / SM121) con vLLM, decodificación especulativa MTP y caché KV en FP8, alcanzando 96,3 % en GSM8K y unos 51 tok/s en flujo único. No es una release oficial de Qwen ni de Alibaba y se marca explícitamente como early release.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrida (atención completa + Gated DeltaNet, hyper-connections, indexador QSA) |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | 65.536 tokens configurados en el ejemplo de despliegue (máximo del modelo base no disponible) |
| Tipos de cuantización | MXFP4 W4A16 (E2M1 con escalas E8M0 de bloque 32) solo en expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, mxfp4-pack-quantized) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas de lenguaje. Cada capa combina mecanismos de atención completa con capas Gated DeltaNet (atención lineal con estado recurrente), hyper-connections para el flujo residual y un indexador QSA. Los expertos enrutados se almacenan como bancos fusionados (`gate_up_proj` con filas de gate primero, y `down_proj`). Incluye además una tabla de embeddings n-gram denominada PLE/Engram de unos 41 GB, un cabezal MTP (multi-token prediction) para decodificación especulativa y una torre de visión para entrada image-text-to-text.

Esta conversión no entrena ni recalibra el modelo: aplica cuantización post-entrenamiento solo a los pesos de los expertos enrutados. MxWave usa búsqueda de escala por reconstrucción MSE no ponderada: para cada bloque de 32 pesos prueba exponentes de escala entre `floor(log2(p99.5/6)) - 4` y `floor(log2(p99.5/6)) + 1`, más el menor exponente que evite clipping, y conserva el de menor error cuadrático. No se emplea calibración de activaciones, routing ni Hessian. El resultado es un SQNR medio de 18,90 dB (mínimo 17,39 dB, aproximadamente 11,35 % de error relativo de pesos) sobre las 30.720 matrices. El adaptador `qwen4-moe-routed-experts` desfusiona los bancos en módulos por experto con el layout que espera el cargador MoE de compressed-tensors en vLLM. La conversión se hizo en streaming sobre una DGX Spark en unos 8 minutos. El cabezal MTP se actualizó el 2026-12-09 con los pesos de la revisión `c93e56b887` de Qwen (31 tensores BF16 `mtp.*` reemplazados).

## Capacidades

- Generación de texto y razonamiento con modo thinking (el ejemplo de vLLM activa `--reasoning-parser qwen4`).
- Procesamiento multimodal image-text-to-text mediante la torre de visión preservada en BF16.
- Generación de código y matemáticas; el autor reporta 96,3 % en GSM8K con thinking desactivado.
- Tool calling y function calling nativo (`--enable-auto-tool-choice --tool-call-parser qwen4`).
- Decodificación especulativa mediante cabezal MTP integrado (`num_speculative_tokens: 1`).
- Soporte de prefix caching y contextos largos (65.536 tokens en la configuración de referencia).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en local: desplegado en una DGX Spark, el modelo puede responder consultas sobre imágenes y texto combinados sin salir del entorno, gracias a la torre de visión en BF16 y a los 65.536 tokens de contexto configurados.
- Atención al cliente automatizada: el soporte de tool calling y prefix caching permite gestionar conversaciones multi-turno con contexto largo y llamadas a APIs internas de pedidos o CRM.
- Generación de código en pipelines internos: la integración con vLLM OpenAI-compatible y el parser de tool calls permiten conectarlo a agentes de CI/CD que consultan repositorios y ejecutan tests.
- Razonamiento matemático y analítico: el 96,3 % en GSM8K con thinking desactivado lo hace adecuado para tareas de cálculo y verificación en entornos con recursos limitados.
- Investigación sobre cuantización: sirve como banco de pruebas reproducible para estudiar el impacto de MXFP4 selectivo en MoE multimodales, con manifiesto de SQNR por matriz incluido.
- Prototipado de agentes multi-paso: la combinación de decodificación especulativa MTP, tool calling y contexto largo permite construir agentes que planifican y ejecutan varias llamadas encadenadas.
- Despliegue edge o de oficina: con 23,8 GiB de pesos en GPU y offload de la tabla Engram a disco, cabe en hardware de una sola GPU de gama profesional.

## Benchmarks y rendimiento

| Benchmark / métrica | Resultado | Condiciones |
|---|---|---|
| GSM8K | 96,3 % (1.270 / 1.319) | Thinking off, una DGX Spark |
| Throughput flujo único | ~51 tok/s | MTP=1, DGX Spark |
| Throughput 4 streams | ~159 tok/s | MTP=1, DGX Spark |
| Mejora con DFlash2 drafter | ~65 % más rápido en flujo único | Experimental, DGX Spark |

No se han publicado comparaciones contra el checkpoint FP8 oficial de Qwen en la información disponible; el autor indica que está en curso. Tampoco hay datos de MMLU, HumanEval ni otros benchmarks estándar.

## Requisitos de hardware

- Pesos en GPU: 23,8 GiB con la configuración de referencia (MXFP4 en expertos, resto BF16).
- Caché KV: 47,4 GiB en FP8, aproximadamente 2,65M tokens, con `--gpu-memory-utilization 0.62`.
- Almacenamiento: el repo ocupa 70,8 GB; la tabla Engram de ~41 GB puede mantenerse en SSD con `--engram-config '{"disk_offload":true}'`.
- GPU probada: DGX Spark (GB10, SM121). Las kernels NVFP4 de K/V no soportan compute capability 12.1, por lo que se usa `--kv-cache-dtype fp8`.
- GPU consumer: no hay datos de funcionamiento en RTX 4090 u otras; el requisito de memoria y el backend MarlinExperts apuntan a GPUs profesionales con suficiente VRAM.
- Despliegue: imagen `vllm/vllm-openai:qwen4` (digest `sha256:63a160da...`), backend `marlin` para MoE, `--disable-flashinfer-autotune`, `VLLM_USE_RUST_FRONTEND=1`.
- Arranque: aproximadamente 2 minutos hasta `OpenAI server is ready to accept requests`.
- Latencia y throughput: ~51 tok/s single-stream y ~159 tok/s en 4 streams en DGX Spark con MTP=1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP4-MxWave | 56,8B totales / 3B activos | 65.536 configurado | MXFP4 W4A16 en expertos | Apache 2.0 | Hugging Face (119 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face oficial |
| Checkpoint FP8 oficial de Qwen4-35B-A3B | 56,8B totales / 3B activos | no disponible | FP8 | Apache 2.0 | Hugging Face oficial |

No se dispone de datos de rendimiento del checkpoint FP8 oficial en la información proporcionada, por lo que la comparación cuantitativa queda pendiente según el propio autor.

## Limitaciones y advertencias

- Release experimental y no oficial: no procede de Qwen ni de Alibaba; el autor la etiqueta como early release.
- Solo se cuantizan los expertos enrutados; el resto (atención, routers, shared experts, visión, embeddings, MTP) permanece en BF16, de modo que el ahorro de memoria es parcial.
- SQNR medio de 18,90 dB implica aproximadamente 11,35 % de error relativo en pesos de expertos; puede degradar tareas sensibles a precisión.
- Las métricas de velocidad se midieron con el cabezal MTP anterior y no se han revalidado tras la actualización del 2026-12-09.
- El uso de `--trust-remote-code` y de una imagen Docker con digest fijo añade superficie de riesgo en producción.
- Requiere offload de la tabla Engram a disco en GB10; sin él, el motor no encuentra espacio para la caché KV con la configuración indicada.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Riesgo de alucinación y sesgos del modelo base no evaluado en esta conversión.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías del autor y el estado experimental desaconsejan producción crítica sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-MxWave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MxWave: https://github.com/kirillbilchenko/MxWave
- Receta comunitaria DGX Spark: https://github.com/tonyd2wild/Qwen4-35B-A3B-DGX-Spark
