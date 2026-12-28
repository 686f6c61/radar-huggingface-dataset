# lvkaokao/Qwen4-35B-A3B-MXFP4

## Resumen
Qwen4-35B-A3B-MXFP4 es una cuantización en esquema MXFP4/MXFP8 del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario lvkaokao el 25 de diciembre de 2026. El checkpoint es un VLM MoE de 40 capas (arquitectura Qwen4MoeForConditionalGeneration) con 40.717.134.483 parámetros totales, y emplea una mezcla de atención lineal y completa, tabla de embeddings PLE de n-gramas (PLE n-gram embedding table) e hiperconexiones. Su objetivo declarado es alcanzar paridad a nivel de módulo con el checkpoint de referencia nvidia/Qwen4-35B-A3B-NVFP4.

La relevancia del modelo radica en su esquema de cuantización: aplica MXFP8 a los 128 shards de la tabla PLE y MXFP4 a los expertos enrutados de las 40 capas (256 expertos por capa, 30.720 weight_packed y 30.720 weight_scale), manteniendo en BF16 las capas críticas (lm_head, embeddings, routers, atención, atención lineal, visual encoder y MTP). El checkpoint ocupa 46,5 GB en 33 shards safetensors, frente a los 107,1 GB del repositorio o a los 40.717 millones de parámetros del modelo base en BF16.

El modelo está publicado bajo licencia Apache 2.0 y fue generado con Intel inc-quant / AutoRound en modo model-free RTN (iters=0), exportado a compressed-tensors con formato mixed-precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE VLM de 40 capas, atención linear + full, PLE n-gram embedding, hyper-connections) |
| Parametros totales | 40.717.134.483 |
| Parametros activos | no disponible (MoE con 256 expertos por capa; el campo "A3B" del nombre sugiere ~3.000 millones activos, pero no se confirma en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados) y MXFP8 (tabla PLE); BF16 para capas protegidas |
| Idiomas soportados | no disponibles (campo "language" no declarado en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 46.503.304.856 bytes, tensor_count=63.720); formato comprimido compressed-tensors mixed-precision |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B tiene arquitectura MoE de 40 capas con atención mixta (lineal y completa), tabla de embeddings PLE de n-gramas con 128 shards, hiperconexiones y expertos enrutados (256 expertos por capa, 3 proyecciones cada uno: 30.720 weight_packed más 30.720 weight_scale). Adicionalmente incluye un componente visual, router mlp.gate con shared_expert, y un head MTP (multi-token prediction). La capa MTP y el encoder visual están presentes en el checkpoint resultante, confirmando el soporte multimodal y de predicción multi-token.

La cuantización se realizó con AutoRound en modo model-free RTN (iters=0, disable_opt_rtn=false) con búsqueda de escala E8M0 per-block. El resultado se exportó con llm_compressor como compressed-tensors en formato mixed-precision. Los grupos definidos son: group_0 (mxfp8-quantized) sobre los 128 shards de PLE (pesos 8-bit float simétrico group_size=32 estático, activaciones dinámicas 8-bit); y group_1 (mxfp4-pack-quantized) sobre Linear y RoutedExperts (4-bit float simétrico group_size=32, activaciones dinámicas 4-bit). 1.577 entradas están protegidas en BF16 (ignore): lm_head, embed_tokens, hyper_connection, linear_attn (incluido conv1d), self_attn (incluido indexer QSA), mlp.gate router, shared_expert, PLE conv1d/key_proj/value_proj, modelo visual y MTP.

El mapeo ON-PAR replica la asignación de precisiones del checkpoint NVFP4 de referencia (NVFP4 → MXFP4, FP8 → MXFP8). Existe una divergencia de diseño: la PLE es FP8 E4M3 con escala compartida entre los 128 shards en la referencia NVFP4, mientras que aquí se cuantiza como MXFP8 con escalas E8M0 por grupo (group_size=32) en cada shard. La auditoría inc-quant reportó passed con issues=[] y el diff bidireccional de módulos frente al NVFP4 reportó 0 missing / 0 extra.

## Capacidades
- Generación de texto y razonamiento multimodal (pipeline_tag image-text-to-text).
- Comprensión de imágenes mediante el módulo visual protegido en BF16.
- Soporte de predicción multi-token (cabeza MTP).
- Atención lineal y completa combinadas, orientadas a contextos largos (longitud exacta no disponible).
- Embeddings PLE de n-gramas, activos a nivel de 128 shards, para representaciones léxicas/posicionales.
- Atención con QSA (indexer) en self_attn.
- Capacidades multilingües: no disponibles en la ficha.
- Tool calling, agentes y function calling: no disponibles en la model card; el pipeline declarado no los confirma.

## Casos de uso
- Inferencia multimodal de alta eficiencia en GPU consumer/prosumer: el checkpoint de 46,5 GB en MXFP4 permite servir un VLM MoE de 40.000 millones de parámetros en GPUs de 48-96 GB (p. ej. RTX PRO 6000 Blackwell o doble RTX 5090) con vLLM y Tensor Parallel 2, algo inviable en BF16 (que requeriría ~80 GB solo de pesos más KV cache).
- Despliegue on-premise en entornos con memoria limitada: al cuantizar solo los expertos enrutados (que dominan el conteo de parámetros) a 4 bits, la huella del modelo se reduce a menos de la mitad respecto al BF16 del modelo base, permitiendo servir en servidores con 2× RTX PRO 6000 o equipos compactos de 96 GB.
- Pipelines de VQA / image-text-to-text desde Hugging Face `transformers` con `compressed-tensors`: el formato mixed-precision se integra en el flujo estándar de transformers, permitiendo tareas de captioning, QA visual y descripción de documentos sin infraestructura adicional.
- Fine-tuning y experimentación con paridad numérica frente a Air/referencia NVFP4: al mapear NVFP4→MXFP4 y FP8→MXFP8 con auditoría de módulos (0 missing / 0 extra), sirve para experimentos comparativos de cuantización en entornos con soporte MXFP4 (AMD MI300/MI325, hardware con instrucciones E8M0).
- Serving con vLLM en GPUs Blackwell sm_120 usando Tensor Parallel 2: la configuración evaluada (2× RTX PRO 6000, TP=2, vLLM 0.36.0 + parche de PLE) es directamente reutilizable y ofrece un camino de producción documentado con auditoría inc-quant.
- Experimentación en evaluación de calidad de cuantización: permite comparar un checkpoint MXFP4 ON-PAR contra el BF16 base en tareas de VLM y verificar el impacto de la precisión de la PLE (MXFP8 por grupo frente a FP8 E4M3 con escala compartida en la referencia NVFP4).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 46,5 GB de pesos en disco (33 shards). Con KV cache y overhead de runtime, el modelo completo cabe en ~2× RTX PRO 6000 Blackwell (192 GB) en TP=2; con una sola GPU de 96-100 GB sería necesaria una reducción adicional del KV cache (no documentada).
- GPU recomendadas: 2× NVIDIA RTX PRO 6000 Blackwell Server Edition (sm_120), configuracion usada en la evaluacion (gpu_count=2, TP=2) con 400 GB de disco. Alternativas: H100/H200 o MI300X con soporte de MXFP4 nativo.
- Cabe en consumer GPU: no en una sola RTX 4090 (24 GB) ni 5090 (32 GB) con el checkpoint completo; requeriría offloading o un modo de cuantización adicional no publicado. En un equipo con 2× 5090 (64 GB) podría ser ajustado con cuantización adicional o TP=2, aunque no está verificado en la model card.
- Opciones de despliegue: vLLM 0.36.0 + los parches en `patches/` (necesarios para PLE MXFP8 correcto; backend seleccionado `Qwen4ExpPLEMxfp8EmbeddingMethod`); transformers con compressed-tensors; AutoRound/llm_compressor para re-exportar.
- Latencia y throughput: no disponibles. Se confirma que en la evaluación con RTX PRO 6000 (sm_120) vLLM recurrió a `MarlinExperts [w=mxfp4, a=none]`, es decir, W4A16 en ejecución (pesos MXFP4, activaciones BF16) pese a que el checkpoint declara activaciones dinámicas 4-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento |
|---|---|---|---|---|---|
| lvkaokao/Qwen4-35B-A3B-MXFP4 | 40.717.134.483 | no disponible | MXFP4 + MXFP8 (BF16 protegido) | Apache 2.0 | no disponible |
| nvidia/Qwen4-35B-A3B-NVFP4 (referencia) | mismo base | no disponible | NVFP4 + FP8 (FP8 E4M3 en PLE) | Apache 2.0 (inferida del base) | no disponible |
| Qwen/Qwen4-35B-A3B (base) | 40.717.134.483 | no disponible | BF16 | Apache 2.0 | no disponible |

## Limitaciones y advertencias
- La cartelera de la model card no incluye resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) ni información sobre sesgos; el rendimiento real de cuantización no está validado empíricamente en la ficha.
- La tabla PLE en MXFP8 requiere obligatoriamente los parches de `patches/` para cargarse correctamente en vLLM 0.36.0; sin ellos, vLLM cae a BF16 y no carga los shards `weight_scale`, degradando el modelo silenciosamente.
- En la evaluación con RTX PRO 6000 (sm_120), vLLM cayó a W4A16 (MarlinExperts) en vez de W4A4 declarado; el rendimiento puede diferir del formato compactado teórico.
- La inspección QDA (KL divergence) no se pudo medir (`qda.status="unavailable"`); no hay métrica cuantitativa de paridad numérica frente al BF16.
- La cuantización de la PLE difiere del checkpoint NVFP4 de referencia (FP8 E4M3 con escala única compartida frente a MXFP8 con escalas E8M0 por grupo); la paridad de módulos no implica paridad numérica.
- Al ser una cuantización RTN model-free (iters=0) sin datos de calibración, carece del ajuste de redondeo basado en datos que ofrece GPTQ/AWQ/AutoRound con optimización; la calidad en tareas sensibles (matemáticas, código) no está verificada.
- Idiomas soportados no declarados; no se puede asumir un rendimiento multilingüe uniforme.
- Licencia Apache 2.0 (base), pero el procedimiento de cuantización y los parches de vLLM provienen de repositorios de terceros con licencias propias (Intel neural-compressor, AutoRound) que deben respetarse.
- El repositorio ocupa 107,1 GB pese a que el checkpoint cuantizado ocupa 46,5 GB; la descarga completa incluye directorios `patches/` y artefactos de auditoría que no son necesarios para la inferencia.

## Enlaces
- Hugging Face: https://huggingface.co/lvkaokao/Qwen4-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia NVFP4: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Repo inc-quant / AutoRound (Intel neural-compressor): https://github.com/intel/neural-compressor (ref `feat/inc-auto-quant`, commit `978d90f`)
- Patches de vLLM incluidas en el repo del modelo: `patches/` (backend `Qwen4ExpPLEMxfp8EmbeddingMethod`)
