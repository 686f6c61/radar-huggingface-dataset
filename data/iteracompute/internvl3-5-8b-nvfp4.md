# IteraCompute/InternVL3.5-8B-NVFP4

## Resumen

InternVL3.5-8B-NVFP4 es una cuantización de solo pesos en formato NVFP4 (perfil W4A16 de `compressed-tensors`) del modelo multimodal InternVL3.5-8B de OpenGVLab, publicada por IteraCompute. El modelo original es un vision-language model de 8.000 millones de parámetros con arquitectura `InternVLChatModel`, pensado para tareas de imagen-texto a texto (image-text-to-text), extracción de características y conversación multimodal en inglés y chino.

El objetivo de esta variante es reducir la huella de memoria para que el modelo quepa en una única GPU de consumo de 8-12 GB. Según los datos del autor, el artefacto pasa de 15,88 GiB en BF16 a 6,59 GiB (-58,5%), cuantizando 252 matrices lineales a FP4 (3,64 GiB empaquetados) y dejando 2,95 GiB de módulos sensibles en BF16/FP32 nativo: el codificador visual InternViT (`vision_model.*`), el conector visión-lenguaje (`mlp1.*`), los embeddings, el `lm_head` y las capas de normalización.

Es relevante ahora porque permite desplegar un VLM de 8B en hardware de consumo con vLLM y `compressed-tensors`, algo que con los pesos BF16 originales queda fuera del alcance de GPUs de 8-12 GB. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InternVLChatModel (transformer multimodal vision-language: codificador visual InternViT + conector MLP + LLM) |
| Parametros totales | 8B (denominacion del modelo base; recuento no verificado en esta ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, `compressed-tensors`), con módulos sensibles en BF16/FP32 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (2 shards, 7,1 GB de repo) |

## Arquitectura y entrenamiento

El modelo base es InternVL3.5-8B de OpenGVLab, un VLM que combina un codificador visual InternViT con un conector visión-lenguaje (`mlp1.*`) y un modelo de lenguaje, todo bajo la clase `InternVLChatModel` con código personalizado (`custom_code`) para `transformers`. Esta variante no altera la arquitectura: aplica una cuantización de solo pesos NVFP4 (W4A16) sobre 252 matrices lineales, manteniendo el codificador visual, el conector, los embeddings, el `lm_head` y las normas en BF16/FP32.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si se aplicaron RLHF o DPO para el modelo base en la información proporcionada. La única métrica de cuantización publicada es la SQNR de reconstrucción de pesos: 20,469 dB de media (mínimo 20,43 dB, RMSE equivalente del 9,47%). El autor indica que la verificación cubre SQNR offline por tensor, integridad estructural, ausencia de valores NaN/Inf y sumas SHA256.

## Capacidades

- Generación de texto e interacción conversacional con entradas de imagen y texto (pipeline `image-text-to-text`).
- Extracción de características y embeddings multimodales (`feature-extraction`).
- Comprensión de imágenes en conversaciones multiturno con historial (capacidad del modelo base; no se detallan métricas aquí).
- Capacidades multilingües limitadas a inglés y chino.
- Compatibilidad con vLLM y `compressed-tensors` para servicio de inferencia.
- Capacidades específicas del modelo base (razonamiento, tool calling, agentes, thinking mode, audio) no están documentadas en la información disponible de esta ficha.

## Casos de uso

- Asistente de atención al cliente con soporte de imágenes: integrado en un backend compatible con OpenAI vía vLLM, el modelo puede responder a consultas de texto e interpretar capturas o fotos de producto en conversaciones multiturno con contexto largo; el tamaño cuantizado lo hace viable en una GPU de 8-12 GB.
- Generación de descripciones y etiquetado de catálogo: procesamiento por lotes de imágenes de producto para generar títulos y descripciones en inglés o chino, usando `feature-extraction` para búsqueda semántica posterior.
- Análisis de documentos escaneados (OCR visual y resumen): el modelo consume la imagen de un documento y produce un resumen o extracción de campos; adecuado para pipelines de digitalización donde el coste de GPU es limitado.
- Accesibilidad y transcripción visual: descripción automática de imágenes en aplicaciones de asistencia, con la ventaja de ejecutarse en hardware de consumo para despliegues locales.
- Búsqueda multimodal en aplicaciones internas: combinando embeddings de imagen y texto generados por el modelo para indexar archivos, con la protección de precisión en `vision_model.*` y `mlp1.*` que conserva la fidelidad del codificador visual.
- Prototipado de aplicaciones VLM en portátiles o estaciones con RTX 4060/4070/4080: permite iterar sobre prompts y evaluaciones sin aprovisionar GPUs de centro de datos, a costa de la degradación introducida por la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` del autor declara un listado de resultados vacío. La única métrica publicada es la SQNR de reconstrucción de pesos: 20,469 dB de media (mínimo 20,43 dB, RMSE equivalente 9,47%). El autor indica explícitamente que no reclama cifras de precisión a nivel de tarea más allá del modelo base y recomienda evaluar en el hardware objetivo antes de producción.

## Requisitos de hardware

- VRAM de inferencia: el artefacto pesa 6,59 GiB (7,07 GB) en disco; el autor fija como objetivo mínimo una única GPU de consumo de 8-12 GB. A esa cifra hay que sumar el espacio del contexto KV y el pico de activaciones, no cuantificadas a FP4.
- GPUs recomendadas por el autor: 1x 8-12 GB de consumo (por ejemplo, RTX 4060/4070/4080, RTX 3070/3080).
- Compatibilidad con GPUs de centro de datos (A100, H100) no está verificada en la información disponible, aunque vLLM puede ejecutar el formato.
- Despliegue: vLLM con soporte de `compressed-tensors` y `transformers` con código personalizado (`custom_code`). No se menciona soporte de llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Huella | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IteraCompute/InternVL3.5-8B-NVFP4 | 8B | NVFP4 W4A16 (`compressed-tensors`) | 6,59 GiB | no disponible | Apache-2.0 | Hugging Face |
| OpenGVLab/InternVL3_5-8B (base) | 8B | BF16 | 15,88 GiB | no disponible | Apache-2.0 | Hugging Face |
| IteraCompute/InternVL3.5-8B-MXFP4 | 8B | MXFP4 | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantización NVFP4 introduce error de reconstrucción: SQNR medio de 20,469 dB y RMSE equivalente del 9,47%. No hay evaluación de precisión por tarea publicada; el propio autor recomienda evaluar en el hardware y datos de destino antes de producción.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y cualquier condición adicional debe verificarse en el repositorio de OpenGVLab.
- Idiomas soportados limitados a inglés y chino; cualquier uso en otros idiomas, incluido el castellano, no está respaldado por la documentación.
- Riesgo de alucinación y sesgos típicos de VLM no se cuantifican en la información disponible; no hay datos sobre filtrado de datos de entrenamiento ni mitigaciones.
- El modelo requiere `trust_remote_code` para cargar `InternVLChatModel`; conviene auditar el código remoto en entornos productivos.
- El despliegue con NVFP4 depende de la versión de vLLM y de `compressed-tensors`; fuera de esa combinación el origen del formato puede no cargar.
- La repo incluye material promocional de IteraCompute (API de pago, IteraBot, herramientas de cuantización) que no forma parte del modelo; conviene separarlo al evaluar.
- No hay resultados de benchmarks declarados: cualquier comparativa de calidad frente a otras cuantizaciones (BF16, MXFP4) debe realizarse por cuenta del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/InternVL3.5-8B-NVFP4
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Revisión fijada del base: 9bb6a56ad9cc69db95e2d4eeb15a52bbcac4ef79
- Edición MXFP4: https://huggingface.co/IteraCompute/InternVL3.5-8B-MXFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Plataforma de IteraCompute: https://iteracompute.com/
- Catálogo de modelos: https://iteracompute.com/models/
- IteraBot: https://iteracompute.com/harness/
- Documentación de la API: https://iteracompute.com/docs.html
- Repositorio `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- Lanzamientos de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
