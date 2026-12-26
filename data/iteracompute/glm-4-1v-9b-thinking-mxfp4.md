# IteraCompute/GLM-4.1V-9B-Thinking-MXFP4

## Resumen

GLM-4.1V-9B-Thinking-MXFP4 es una cuantización en OCP MXFP4 del modelo vision-language GLM-4.1V-9B-Thinking de Z.ai (zai-org), publicada por IteraCompute bajo licencia MIT. El modelo original es un VLM de ~9.000 millones de parámetros orientado a razonamiento multimodal, con modo de pensamiento (etiquetas think) y soporte de entrada imagen+texto, construido sobre el backbone lingüístico GLM-4-9B-0414.

La aportación de esta variante es la compresión del artefacto BF16 original: IteraCompute reduce el peso en disco de 19,17 GiB a 8,01 GiB (-58,2 %) aplicando MXFP4 (formato E2M1 con bloque de 32 elementos y exponente compartido E8M0) únicamente a 240 matrices lineales del decoder, mientras mantiene en BF16 las partes sensibles: el encoder visual de 24 bloques, el downsample/merger, los embeddings, el lm_head, las LayerNorms y los sesgos de atención (3,98 GiB en total).

Es relevante ahora porque acerca un VLM de razonamiento de tamaño 9B a GPU de consumo de 12–16 GB (NVIDIA RTX y AMD ROCm), con soporte en vLLM ≥ 0,8.5 y compressed-tensors, y porque según la model card no existían publicaciones previas en NVFP4/MXFP4/FP8 de este modelo en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder vision-language (GLM-4V), base zai-org/GLM-4-9B-0414 |
| Parametros totales | no disponible en la model card (denominacion comercial 9B; el conteo de parámetros del repo no está verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | OCP MXFP4: E2M1, group_size=32, escala E8M0 (potencia de 2) mediante búsqueda MSE de 3 candidatos; resto de módulos en BF16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (formato compressed-tensors; 2 shards, 8,60 GB) |

## Arquitectura y entrenamiento

Se trata de una cuantización, no de un modelo entrenado desde cero. La arquitectura subyacente es la de GLM-4.1V-9B-Thinking: un transformer decoder de lenguaje acoplado a un encoder visual de 24 bloques, con módulos de downsample y merger que proyectan las características visuales al espacio de tokens del LLM. El tokenizador/embedding cubre un vocabulario de 151K entradas y el modelo dispone de modo de razonamiento explícito (etiquetas think) que genera una cadena de pensamiento previa a la respuesta final.

El proceso de cuantización sí es específico de esta versión: se identificaron 240 matrices lineales cuantizables repartidas en 40 capas del lenguaje y se cuantizaron a MXFP4 con bloques de 32 y escalas E8M0 seleccionadas por minimización del error cuadrático medio entre tres candidatos. IteraCompute reporta una SQNR media de reconstrucción de pesos de 18,953 dB (mínimo 18,67 dB), equivalente a un RMSE del 11,28 %, medido sobre 944 tensores de salida frente a la revisión fijada `3c1471e5` del modelo original. La verificación offline incluyó divisibilidad por grupos de 32, formas de las escalas E8M0, ausencia de NaN/Inf y sumas SHA256. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni sobre fases de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen + texto, pipeline `image-text-to-text`).
- Modo de pensamiento con etiquetas think, orientado a tareas de razonamiento paso a paso.
- Comprensión de imágenes: descripción, lectura de contenido en imagen y respuesta a preguntas visuales.
- Conversaciones multiturno con historial largo (hasta 32.768 tokens en el ejemplo de despliegue).
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con vLLM ≥ 0,8,5 mediante compressed-tensors, con backend específico para MXFP4 en Blackwell, Marlin W4A16 en Ampere/Ada/Hopper y soporte ROCm.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, audio ni visión de vídeo.

## Casos de uso

- Atención al cliente con soporte de imágenes: el usuario envía una captura de un error o de una factura y el modelo responde con razonamiento previo; la ventana de 32.768 tokens permite mantener el historial de la conversación.
- Análisis documental asistido: extracción de campos relevantes de capturas o fotografías de documentos en inglés o chino, encadenando el razonamiento del modelo antes de emitir el resultado.
- Despliegue en estación de trabajo con una sola GPU de 12–16 GB: el artefacto de 8,01 GiB permite servir el VLM en tarjetas RTX de consumo o AMD ROCm, sin depender de un nodo de 24 GB o más.
- Prototipado de agentes multimodales en local: al ser MIT y ejecutarse con vLLM, se puede integrar en pipelines internos sin restricciones de licencia comercial.
- Evaluación comparativa de cuantizaciones: útil como referencia de compromiso memoria/calidad (SQNR de 18,95 dB) frente a la versión BF16 de 19,17 GiB o a la edición NVFP4 del mismo autor.
- Educación e investigación: demostraciones reproducibles en Colab (notebook enlazado por IteraCompute) para estudiar formatos MXFP4 y el impacto de la cuantización selectiva en modelos visión-lenguaje.
- Preguntas sobre imágenes en corpus en inglés o chino: clasificación visual, descripción de escenas o lectura de carteles y paneles, con respuestas razonadas en el mismo idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` del autor declara una entrada para el modelo con la lista `results` vacía, y la model card solo reporta métricas de la cuantización (SQNR de reconstrucción de 18,953 dB de media, mínimo 18,67 dB; tamaño de artefacto 8,01 GiB frente a 19,17 GiB en BF16), no evaluaciones de MMLU, HumanEval, GSM8K ni conjuntos multimodales.

## Requisitos de hardware

- VRAM para inferencia: el artefacto pesa 8,01 GiB (8,60 GB en 2 shards), por lo que la carga en GPU requiere en torno a 9–12 GB contando caché KV y activaciones a 32.768 tokens; la model card fija como objetivo mínimo una GPU única de 12–16 GB.
- GPU recomendadas: NVIDIA Blackwell (SM100+ con MXFP4 nativo), Ampere/Ada/Hopper mediante Marlin W4A16 (A100, H100, RTX 3090/4090) y AMD ROCm.
- GPU de consumo: sí cabe en tarjetas de 12–16 GB (gama RTX xx60 Ti/xx70 o superior de 16 GB; RTX 4090 con margen amplio), siempre que el backend soporte el formato compressed-tensors MXFP4 o Marlin.
- Opciones de despliegue: vLLM ≥ 0,8,5 con `transformers>=4.53.0` y `compressed-tensors` (`--max-model-len 32768 --gpu-memory-utilization 0.90`); no se documenta soporte en llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| GLM-4.1V-9B-Thinking-MXFP4 (esta ficha) | no disponible (etiqueta 9B) | 32.768 | MIT | MXFP4 compressed-tensors, 8,01 GiB; NVIDIA + ROCm, GPU 12–16 GB |
| zai-org/GLM-4.1V-9B-Thinking (BF16, upstream) | no disponible (etiqueta 9B) | no disponible | MIT | BF16 nativo, 19,17 GiB; requiere GPU de 24 GB |
| IteraCompute/GLM-4.1V-9B-Thinking-NVFP4 | no disponible (etiqueta 9B) | no disponible | MIT | NVFP4; orientado a NVIDIA Blackwell |
| zai-org/GLM-4-9B-0414 (modelo base textual) | no disponible (etiqueta 9B) | no disponible | MIT | BF16; solo texto, sin encoder visual |

No hay otros modelos comparables documentados en la información proporcionada con resultados de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación: es un VLM con modo de pensamiento; las cadenas de razonamiento pueden contener afirmaciones incorrectas sobre detalles finos de la imagen.
- Cuantización agresiva: los 240 matrices lineales cuantizadas a 4 bits introducen un error de reconstrucción medido de ~11,28 % RMSE (SQNR 18,95 dB); la degradación real en tareas de percepción visual o razonamiento largo no está medida por el autor.
- Sesgos: no hay análisis de sesgos publicado en la información disponible.
- Compatibilidad de backend: el formato es compressed-tensors MXFP4; sin vLLM ≥ 0,8,5 y el plugin correspondiente no se puede cargar. En GPUs antiguas solo funciona a través de Marlin W4A16.
- Licencia MIT heredada del upstream: permite uso comercial, pero conviene revisar las condiciones del modelo base ante cualquier redestribución.
- Modelo recién publicado (creado el 2026-12-26, 0 descargas y 0 likes): no existe validación comunitaria independiente de la calidad de la cuantización.
- El recuento de parámetros del repositorio no está verificado; no debe utilizarse como base para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/GLM-4.1V-9B-Thinking-MXFP4
- Modelo original: https://huggingface.co/zai-org/GLM-4.1V-9B-Thinking
- Modelo base lingüístico: https://huggingface.co/zai-org/GLM-4-9B-0414
- Edición NVFP4: https://huggingface.co/IteraCompute/GLM-4.1V-9B-Thinking-NVFP4
- Colección de cuantizaciones FP4/FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Notebook de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/42_colab_glm_4_1v_9b_thinking_nvfp4_mxfp4.ipynb
- Plataforma de API de IteraCompute: https://iteracompute.com/models/
- Sitio de IteraCompute: https://iteracompute.com/
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
