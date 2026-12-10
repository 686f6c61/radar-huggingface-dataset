# mph/ThinkingCap-Qwen4-35B-A3B-MXFP8

## Resumen

ThinkingCap-Qwen4-35B-A3B-MXFP8 es una cuantización de precisión mixta del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, un modelo vision-lenguaje de tipo Mixture of Experts (MoE) construido sobre la arquitectura Qwen4. Lo publica el usuario mph en Hugging Face y se ha generado con NVIDIA TensorRT Model Optimizer (ModelOpt) v0.48.0, aplicando el formato MXFP8 a los pesos y activaciones de determinadas capas. El resultado es un checkpoint de aproximadamente 57 GiB en disco que reduce el coste de memoria frente al modelo original en BF16.

El modelo base es un `Qwen4MoeForConditionalGeneration` con 40 capas (30 Gated DeltaNet y 10 de atención dispersa), 256 expertos enrutados con top-8 más un experto compartido, conexiones hiper- de 4 vías, una capa PLE y una cabeza MTP de 1 capa. La longitud de contexto es de 1.048.576 tokens. El checkpoint contiene 56.823.261.809 parámetros según los safetensors, aunque la nomenclatura "35B-A3B" sugiere que el modelo base tiene 35 mil millones de parámetros totales con 3 mil millones activos; la discrepancia no queda aclarada en la información disponible.

La relevancia de esta ficha radica en que ejemplifica las técnicas de cuantización de precisión mixta para modelos MoE con atención híbrida y capacidades multimodales, orientadas a servir contexto muy largo en hardware Blackwell con vLLM. No obstante, el modelo no tiene descargas ni likes, y su model card no documenta benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + atención dispersa), vision-lenguaje, con capa PLE y cabeza MTP |
| Parametros totales | 56.823.261.809 (según safetensors); nomenclatura del modelo base: 35B-A3B |
| Parametros activos | 3B (según nomenclatura "A3B"; no confirmado en la información disponible) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP8 (E4M3 con escala E8M0 por bloque de 32), FP8 E4M3 para la tabla PLE, BF16 para módulos excluidos, KV cache NVFP4, caché del indexador QSA en FP8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelopt mixed precision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas: 30 capas Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención dispersa con un indexador QSA. La componente MoE consta de 256 expertos enrutados con activación top-8 más un experto compartido, y el modelo incorpora conexiones hiper- de 4 vías, una capa PLE (N-gram embedding) y una cabeza MTP de 1 capa para decodificación especulativa. Es un modelo vision-lenguaje, con torre visual incluida.

La cuantización MXFP8 de este checkpoint aplica FP8 (E4M3) con escala compartida de potencia de dos (E8M0) por cada bloque de 32 elementos, de forma dinámica y sin calibración. Se cuantizan las proyecciones q/k/v/o de la atención dispersa, el indexador QSA `index_qk_proj`, y las proyecciones gate/up/down de los expertos enrutados. La tabla PLE N-gram se almacena en FP8 E4M3 (128 shards de 160.003.584 elementos, unos 19,1 GiB) con una escala escalar. Permanecen en BF16 la torre visual, el embedding de tokens, `lm_head`, las conexiones hiper-, Gated DeltaNet, el experto compartido, las proyecciones conv1d/key/value del PLE, los routers MoE y la cabeza MTP. No se documentan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset) ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con soporte de modo de razonamiento (parser `qwen4` en vLLM).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre visual en BF16.
- Tool calling / function calling nativo (`--enable-auto-tool-choice`, parser `qwen4`).
- Decodificación especulativa mediante cabeza MTP con 3 tokens especulativos.
- Contexto muy largo de hasta 1.048.576 tokens, apto para documentos extensos y conversaciones multi-turno.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente, aunque el soporte de tool calling y modo de razonamiento lo habilita.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar hasta 1.048.576 tokens de contexto, lo que permite resumir o extraer información de libros, expedientes o bases de código completas en una sola pasada.
- Asistente multimodal con imágenes: gracias a la torre visual, puede responder preguntas sobre capturas, diagramas o documentos escaneados combinados con texto largo.
- Agente con tool calling: integrado en vLLM con parser `qwen4`, puede invocar funciones externas en flujos de automatización y pipelines de CI/CD.
- Atención al cliente multi-turno: el contexto largo y el modo de razonamiento permiten mantener conversaciones con historial extenso y coherencia a lo largo de sesiones largas.
- Generación de código asistida: el soporte de tool calling y razonamiento facilita tareas de autocompletado, revisión y generación de parches en entornos de desarrollo.
- Despliegue en hardware Blackwell con contexto completo: la receta MXFP8 + KV cache NVFP4 permite servir el contexto máximo en una sola GPU RTX PRO 6000 (96 GiB) con unas 6 secuencias concurrentes de longitud completa.
- Investigación sobre cuantización: sirve como referencia para estudiar el impacto de MXFP8 en modelos MoE híbridos con atención lineal y tablas PLE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Checkpoint en disco: aproximadamente 57 GiB.
- Pesos residentes en una GPU: aproximadamente 38 GiB.
- La tabla PLE en FP8 (unos 19,1 GiB) permanece fijada en RAM del host y se recolecta por token.
- GPU verificada: NVIDIA RTX PRO 6000 Blackwell (SM 12.0, 96 GiB) con la imagen `vllm/vllm-openai:qwen4`.
- En SM 12.0, los kernels MXFP8 MoE de SM100 no se seleccionan; los expertos enrutados usan `MarlinExperts` (W8A16). Los kernels MXFP8 de atención usan `FlashInferCutlassMxfp8LinearKernel`.
- Con `--gpu-memory-utilization 0.95` y KV cache NVFP4, el contexto completo de 1.048.576 tokens cabe con espacio para unas 6 secuencias concurrentes de longitud completa.
- Despliegue: vLLM con frontend Rust (`VLLM_USE_RUST_FRONTEND=1`), decodificación especulativa MTP con 3 tokens, `--kv-cache-dtype nvfp4` y `--attention-config.indexer_kv_dtype fp8`.
- Opción de servir solo texto con `--language-model-only`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-MXFP8 (este) | 56,8B (safetensors); nomenclatura 35B-A3B | 1.048.576 | MXFP8 + FP8 PLE + NVFP4 KV | apache-2.0 | Hugging Face (0 descargas) |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B-A3B (nomenclatura) | 1.048.576 | BF16 | no disponible | Hugging Face (modelo base) |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8 | 35B-A3B (nomenclatura) | 1.048.576 | FP8 | no disponible | Hugging Face (modelo base) |

No se dispone de información sobre benchmarks ni sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no tiene descargas ni likes, y la model card no documenta evaluación de calidad ni benchmarks; su robustez en producción no está validada.
- Existe una discrepancia entre la nomenclatura "35B-A3B" y los 56,8 mil millones de parámetros reportados por los safetensors; conviene verificar el tamaño real antes de planificar el despliegue.
- La cuantización MXFP8 es dinámica y sin calibración, pero puede introducir degradación en tareas sensibles a la precisión; no se documenta comparación con el modelo en BF16.
- Los kernels MXFP8 MoE de SM100 no se seleccionan en SM 12.0 (RTX PRO 6000 Blackwell), por lo que los expertos usan MarlinExperts W8A16; el rendimiento puede diferir del óptimo teórico.
- La tabla PLE en FP8 requiere unos 19,1 GiB de RAM del host, lo que condiciona el hardware del servidor.
- Los sesgos conocidos, el riesgo de alucinación y las limitaciones idiomáticas no están documentados en la información disponible.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse que el modelo base y sus dependencias (Qwen4, ModelOpt, vLLM) respeten condiciones compatibles.
- El despliegue requiere la imagen específica `vllm/vllm-openai:qwen4` y `--trust-remote-code`; no se garantiza compatibilidad con versiones estándar de vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/mph/ThinkingCap-Qwen4-35B-A3B-MXFP8
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
