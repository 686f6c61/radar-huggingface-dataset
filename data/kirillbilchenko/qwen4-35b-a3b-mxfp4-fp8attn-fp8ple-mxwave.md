# kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-FP8PLE-MxWave

## Resumen

Qwen4-35B-A3B-MXFP4-FP8Attn-FP8PLE-MxWave es una conversión experimental de precisión mixta del modelo Qwen/Qwen4-35B-A3B, desarrollada por kirillbilchenko mediante la herramienta MxWave. No se trata de un modelo oficial de Qwen ni de Alibaba, sino de un checkpoint cuantizado orientado a despliegue eficiente en hardware Blackwell de gama consumer-enterprise, concretamente una DGX Spark (GB10/SM121). El objetivo es reducir el tráfico de memoria por token manteniendo una precisión cercana a la versión oficial FP8.

El modelo base es un transformer MoE multimodal (image-text-to-text) con arquitectura híbrida que combina Gated DeltaNet y atención completa, con 40 capas y 35B de parámetros nominales (40.717.134.483 reales en safetensors). La conversión cuantiza los expertos enrutados a MXFP4 (W4A16) y las capas leídas en cada paso de decodificación (proyecciones Gated DeltaNet, atención completa y expertos compartidos) a FP8, dejando routers, hiperconexiones, cabezas MTP, embeddings, normas, cabeza de salida y torre de visión en BF16 original.

La relevancia actual radica en que demuestra un pipeline de cuantización mixta reproducible con formatos estándar `compressed-tensors`, ejecutable en la imagen stock `vllm/vllm-openai:qwen4` sin kernels personalizados, con un rendimiento de GSM8K del 95,3%, solo 1,06 puntos por debajo del FP8 oficial de Qwen (96,4%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + atención completa), multimodal image-text-to-text |
| Parametros totales | 40.717.134.483 (35B nominales, A3B activos) |
| Parametros activos | 3B (aproximado, según nomenclatura A3B) |
| Longitud de contexto | Hasta 65.536 tokens (configurado en el ejemplo de lanzamiento con `--max-model-len 65536`) |
| Tipos de cuantizacion | MXFP4 E2M1 con escalas E8M0 block-32 (expertos enrutados); FP8 E4M3 per-channel (atención, GDN, expertos compartidos, tabla n-gram); BF16 passthrough en routers, hiperconexiones, MTP, embeddings, normas, cabeza de salida y torre de visión |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas que combina mecanismos de Gated DeltaNet (atención lineal) y atención completa, además de hiperconexiones y una cabeza MTP (multi-token prediction) para decodificación especulativa. Incluye una tabla de embeddings n-gram (denominada PLE por Qwen y Engram por vLLM) de 20,5 GB que ocupa aproximadamente la mitad del checkpoint, y una torre de visión que lo habilita como modelo image-text-to-text.

La conversión realizada por MxWave no reentrena el modelo; solo cuantiza pesos. Los expertos enrutados (30.720 matrices lógicas, 61.440 tensores empaquetados con escalas) se cuantizan a MXFP4 mediante una búsqueda de escalas por reconstrucción MSE no ponderada: para cada bloque se prueban exponentes de escala en un rango derivado de `floor(log2(p99.5/6)) - 4` a `floor(log2(p99.5/6)) + 1`, más el menor exponente que evita clipping, seleccionando el de menor MSE de reconstrucción. El SQNR medio resultante es de 18,90 dB (mínimo 17,39 dB), equivalente a un error relativo de peso del 11,35%. No se emplea calibración de activaciones, routing ni Hessian.

Las capas FP8 (250 matrices) usan redondeo a E4M3 con una escala por canal de salida (`max(|row|)/448`) y activaciones cuantizadas dinámicamente por token en tiempo de ejecución, con SQNR medio de 31,69 dB (mínimo 31,57 dB). La tabla n-gram es una copia byte a byte de la tabla FP8 oficial de Qwen (129 tensores verificados por SHA-256). Los expertos fusionados del Qwen4-MoE se despliegan en módulos por experto mediante el adaptador `qwen4-moe-routed-experts`, el layout que espera el cargador MoE de compressed-tensors en vLLM. La conversión se ejecutó en streaming sobre una DGX Spark en unos 8 minutos.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) gracias a la torre de visión en BF16.
- Razonamiento matemático y de sentido común, con GSM8K del 95,3%.
- Soporte de tool calling / function calling mediante `--enable-auto-tool-choice --tool-call-parser qwen4`.
- Razonamiento multi-paso con parser de razonamiento dedicado (`--reasoning-parser qwen4`, etiquetas think).
- Decodificación especulativa mediante cabeza MTP (`--speculative-config` con `method: mtp`).
- Capacidades de agente y multi-step reasoning habilitadas por el parser de razonamiento y tool calling.
- Procesamiento de contexto largo hasta 65.536 tokens con prefix caching.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Gestión de la tabla n-gram en disco mediante `--engram-config '{"disk_offload":true}'` para reducir uso de memoria.

## Casos de uso

- Despliegue en DGX Spark o hardware Blackwell de un solo nodo: el checkpoint de 44,45 GB cabe en una GB10 y ofrece ~60 tok/s en single-stream, adecuado para prototipado y demos en entornos con memoria unificada limitada.
- Asistente multimodal con contexto largo: la ventana de 65.536 tokens y la torre de visión permiten procesar documentos extensos con imágenes, útil en análisis de informes, capturas o diagramas.
- Razonamiento matemático en producción ligera: con GSM8K del 95,3%, es apto para resolución de problemas aritméticos y de sentido común en entornos donde el tamaño del checkpoint es restrictivo.
- Agentes con tool calling: la integración con `--tool-call-parser qwen4` y el parser de razonamiento permiten construir agentes que invocan APIs y encadenan pasos intermedios.
- Servicio OpenAI-compatible: al ejecutarse en `vllm/vllm-openai`, se expone como endpoint compatible con la API de OpenAI, facilitando la integración en aplicaciones existentes.
- Decodificación especulativa de bajo coste: la cabeza MTP con `num_speculative_tokens: 1` permite acelerar la generación en cargas interactivas sin cambiar el modelo.
- Investigación en cuantización mixta: sirve como referencia reproducible para estudiar el impacto de MXFP4 en expertos y FP8 en capas críticas, con manifiesto de SQNR por matriz en `mxwave-manifest.json`.

## Benchmarks y rendimiento

| Benchmark | Este modelo | Qwen4-35B-A3B FP8 oficial | MXFP4-FP8Attn-MxWave (BF16 n-gram) | MXFP4-MxWave |
|---|---|---|---|---|
| GSM8K | 95,3% | 96,4% | 95,6% | 96,3% |

El autor indica que la diferencia de 1,06 puntos frente al FP8 oficial tiene un p-valor pareado de 0,049. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 44,45 GB de descarga (41,40 GiB de datos de tensores indexados). Con `--gpu-memory-utilization 0.62` y `--max-num-seqs 8` se ejecuta en una DGX Spark (GB10, memoria unificada).
- GPU recomendadas: DGX Spark (GB10 / SM121) es el hardware probado. Hardware Blackwell en general es el objetivo (tags `blackwell`, `dgx-spark`). No se documenta compatibilidad con otras arquitecturas.
- Cabe en GPU consumer: no confirmado. El tamaño de 44,45 GB y la dependencia de kernels Marlin MXFP4 y Cutlass FP8 sugieren que no cabe en GPUs consumer de 24 GB; se requiere al menos una GPU con memoria suficiente para el checkpoint más KV cache.
- Opciones de despliegue: vLLM mediante la imagen `vllm/vllm-openai:qwen4` (digest sha256:63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286). Backend MoE `marlin`, KV cache en FP8, prefix caching y decodificación especulativa MTP. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~60 tok/s single-stream en una DGX Spark según el autor. No se proporcionan datos de throughput agregado ni latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP4-FP8Attn-FP8PLE-MxWave (este) | 40,7B totales / ~3B activos | 65.536 | 95,3% | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B-FP8 (oficial) | 35B / ~3B activos | no disponible | 96,4% | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B-MXFP4-FP8Attn-MxWave | 35B / ~3B activos | no disponible | 95,6% | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B-MXFP4-MxWave | 35B / ~3B activos | no disponible | 96,3% | Apache 2.0 | Hugging Face, vLLM |

Las tres variantes MxWave son del mismo autor y comparten base; difieren en la precisión de la tabla n-gram (FP8 en este caso, BF16 en el intermedio) y en el alcance de la cuantización FP8 de atención. La variante MXFP4-MxWave logra 96,3% en GSM8K, la más cercana al FP8 oficial, a costa de mayor tamaño.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Qwen ni Alibaba; es una conversión experimental de un tercero, con estado declarado de "early release — smallest variant".
- La cuantización MXFP4 introduce un error relativo de peso del 11,35% (SQNR medio 18,90 dB), lo que puede degradar tareas sensibles más allá de GSM8K.
- La pérdida de precisión frente al FP8 oficial es de 1,06 puntos en GSM8K con p-valor 0,049, en el límite de significación estadística; el autor recomienda otras variantes si la precisión prima sobre el tamaño.
- Solo se ha probado en una DGX Spark (GB10/SM121) con la imagen vLLM indicada; no hay garantías de funcionamiento en otras GPUs o versiones de vLLM.
- Requiere `--trust-remote-code` y kernels específicos (Marlin MXFP4, Cutlass FP8); no se documenta compatibilidad con llama.cpp, Ollama u otros runtimes.
- La tabla n-gram de 20,5 GB puede mantenerse en disco con `--engram-config '{"disk_offload":true}'`, pero su gestión añade complejidad operativa.
- No se especifican idiomas soportados ni sesgos conocidos en la información disponible.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de seguridad o sesgo para esta conversión.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base de Qwen conviene verificar los términos del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-FP8PLE-MxWave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante BF16 n-gram: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-MxWave
- Variante MXFP4: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-MxWave
- Herramienta MxWave: https://github.com/kirillbilchenko/MxWave
