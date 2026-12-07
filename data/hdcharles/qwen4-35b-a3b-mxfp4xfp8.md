# HDCharles/Qwen4-35B-A3B-MXFP4xFP8

## Resumen

Qwen4-35B-A3B-MXFP4xFP8 es un checkpoint cuantizado del modelo Qwen4-35B-A3B, publicado por el usuario HDCharles en Hugging Face. Se trata de una versión comprimida del modelo base de Qwen mediante la técnica GPTQ combinada con el esquema de cuantización MXFP4xFP8 (pesos en formato MXFP4 y activaciones en FP8), aplicada con la librería LLM Compressor y el formato compressed-tensors. El objetivo es reducir el espacio en disco y los requisitos de memoria del modelo original de aproximadamente 57 mil millones de parámetros, manteniendo un nivel de calidad razonable para despliegue en producción.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts (MoE) con arquitectura qwen4_moe, según los tags y el código de cuantización proporcionado (clase `Qwen4MoeForConditionalGeneration`). El checkpoint cuantizado conserva los módulos no lineales en BF16 (hyper-connections, gate del experto compartido, embeddings n-gram, módulos visuales, MTP y lm_head), mientras que los módulos Linear elegibles se cuantizan a MXFP4xFP8 con GPTQ.

Este checkpoint es relevante para desarrolladores que necesitan ejecutar un modelo MoE de gran tamaño en hardware con memoria limitada, ya que la cuantización reduce el peso de los pesos de aproximadamente 64,2 GB del repositorio. No obstante, la información pública es muy escasa: no hay datos de benchmarks, idiomas soportados ni pipeline declarados, y el modelo cuenta con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe, clase Qwen4MoeForConditionalGeneration) |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 mil millones activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4xFP8 (pesos MXFP4, activaciones FP8) con GPTQ; modulos excluidos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamano del repositorio | 64,2 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (revision 849378c8db0d4537b7c6731738147378729d8920) |
| Fecha de creacion | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts (MoE) identificado por el tag `qwen4_moe` y la clase `Qwen4MoeForConditionalGeneration`. El nombre Qwen4-35B-A3B sugiere, por convención de nomenclatura de Qwen, aproximadamente 35 mil millones de parámetros totales con unos 3 mil millones activos por token, aunque el recuento real de safetensors es de 56,8 mil millones de parámetros totales, lo que puede incluir parámetros adicionales de módulos auxiliares. La arquitectura incluye componentes como hyper-connections, un gate de experto compartido (shared_expert_gate), embeddings n-gram, módulos visuales y MTP (multi-token prediction), según la lista de módulos excluidos de la cuantización en el script.

El proceso de cuantización se realizó con LLM Compressor (PR #3554) mediante GPTQModifier con block_size 128, dampening_frac 0.01, actorder estático y calibración sobre el dataset "perfectblend" (512 muestras de train, 256 muestras de calibración, max_seq_length 512). Se utilizó el observer `imatrix_mse` con parámetros específicos (maxshrink 0.984375, grid 200, norm 3.0). Los módulos excluidos de la cuantización (lm_head, visual, mtp, hyper_connection, shared_expert_gate, ngram_embedding) permanecen en BF16. No se aplicó cuantización de KV-cache. Tras la cuantización, los tensores MTP se reemplazaron desde la revisión upstream e45bb9529f2e6c3f4c2c91984926a3e1619f296d. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento: al ser un modelo MoE de gran tamaño, se espera capacidad de generación de texto y razonamiento, aunque no hay datos específicos publicados en la información disponible.
- Código y matemáticas: no disponible en la información proporcionada; no se confirma soporte específico.
- Visión: el script de cuantización excluye módulos `visual`, lo que indica que el modelo base podría incluir capacidades multimodales, aunque no se confirma en la información disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales: presencia de módulos MTP (multi-token prediction) en el modelo base, conservados en BF16; posible modo de razonamiento extendido no confirmado.

## Casos de uso

- Despliegue en hardware con memoria limitada: la cuantización MXFP4xFP8 reduce el peso de los pesos respecto al modelo en BF16, permitiendo ejecutar un MoE de ~57 mil millones de parámetros en GPUs con menos VRAM de la que requeriría el modelo original, aunque el repositorio de 64,2 GB sigue exigiendo hardware de gama alta.
- Investigación en cuantización: el checkpoint incluye el script de cuantización completo (`quantization_recipe.py`) y el de post-procesamiento (`stitch_latest_mtp.py`), lo que lo convierte en un caso de estudio reproducible para investigar el impacto de GPTQ con MXFP4xFP8 en modelos MoE.
- Evaluación comparativa de calidad tras cuantización: útil para medir la degradación de calidad frente al modelo base en tareas de generación y razonamiento, aunque no se publican benchmarks.
- Fine-tuning sobre modelo cuantizado: al estar en formato compressed-tensors, puede servir como punto de partida para experimentos de ajuste con cuantización consciente, siempre que el framework lo soporte.
- Servicio de inferencia con vLLM o TGI: el formato compressed-tensors es compatible con motores de inferencia que soportan cuantización GPTQ/MXFP4, permitiendo servir el modelo con menor huella de memoria.
- Experimentación con decodificación multi-token: los módulos MTP conservados en BF16 permiten investigar decodificación especulativa o multi-token prediction en un modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 64,2 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, más overhead de activaciones y KV-cache. En la práctica, se requiere una GPU o conjunto de GPUs con 80 GB o más (A100 80GB, H100 80GB) o varias GPUs de 48 GB.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU con RTX 4090 (24 GB) en paralelo (por ejemplo, 3-4 unidades) para repartir los pesos.
- ¿Cabe en GPU consumer? No en una sola unidad; requiere al menos 3-4 RTX 4090 o similar para alojar los 64,2 GB de pesos.
- Opciones de despliegue: vLLM y TGI son compatibles con el formato compressed-tensors/GPTQ; llama.cpp y Ollama no soportan nativamente el formato MXFP4xFP8 de compressed-tensors, por lo que requerirían conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP4xFP8 (este) | ~56,8 mil millones | no disponible | MXFP4xFP8 GPTQ | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~56,8 mil millones | no disponible | BF16 | apache-2.0 | Hugging Face |
| Otros checkpoints cuantizados de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia de la degradación de calidad introducida por la cuantización MXFP4xFP8 frente al modelo base.
- Información incompleta: no se declaran idiomas soportados, pipeline, longitud de contexto ni parámetros activos, lo que dificulta la evaluación previa al despliegue.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos específicos para este checkpoint.
- Sesgos: no documentados en la información disponible; se heredan del modelo base Qwen4-35B-A3B.
- Compatibilidad limitada: el formato compressed-tensors con MXFP4xFP8 no es universalmente soportado por todos los motores de inferencia; requiere vLLM o TGI con soporte de compressed-tensors.
- Módulos en BF16: aunque los pesos Linear están cuantizados, los módulos excluidos (visual, MTP, lm_head, etc.) permanecen en BF16, lo que aumenta el uso de memoria respecto a una cuantización completa.
- Sin cuantización de KV-cache: el script no aplica cuantización al KV-cache, por lo que la memoria de contexto puede ser elevada en secuencias largas.
- Licencia apache-2.0: permite uso comercial, pero se recomienda verificar los términos del modelo base Qwen4-35B-A3B, ya que este checkpoint es una derivación.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; el autor no ofrece garantías de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/HDCharles/Qwen4-35B-A3B-MXFP4xFP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Script de cuantización: https://huggingface.co/HDCharles/Qwen4-35B-A3B-MXFP4xFP8/blob/main/quantization_recipe.py
- Script de post-procesamiento MTP: https://huggingface.co/HDCharles/Qwen4-35B-A3B-MXFP4xFP8/blob/main/stitch_latest_mtp.py
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
