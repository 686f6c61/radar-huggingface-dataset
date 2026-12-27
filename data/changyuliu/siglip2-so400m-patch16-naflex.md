# ChangyuLiu/siglip2-so400m-patch16-naflex

## Resumen

SigLIP 2 SO400M/16 NaFlex es un codificador visual (vision encoder) independiente extraído del modelo multimodal google/siglip2-so400m-patch16-naflex y empaquetado en precisión FP32 por el usuario ChangyuLiu. Se carga en Transformers como `Siglip2VisionModel` y su propósito es la extracción de características de imagen (image feature extraction), devolviendo tanto características por parche de 1152 dimensiones como un embedding global de imagen.

El componente clave es el mecanismo NaFlex (Native Flexible resolution), que permite procesar imágenes con relaciones de aspecto variables usando parches de 16 × 16 píxeles sin forzar un redimensionado cuadrado. La arquitectura consta de 27 capas y 427.888.064 parámetros totales, lo que lo sitúa en la gama SO400M (aproximadamente 400 millones de parámetros en el encoder visual completo del modelo base).

Es relevante para desarrolladores que necesitan un encoder visual robusto y desacoplado del componente de texto, por ejemplo para sistemas de recuperación multimodal, búsqueda por imagen, clasificación zero-shot o como backbone visual en pipelines propios. La licencia Apache 2.0 facilita su uso comercial, y el formato safetensors con integración directa en Transformers simplifica el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (SigLIP 2 NaFlex), 27 capas, parches de 16 × 16 |
| Parametros totales | 427.888.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; soporta resolución variable vía NaFlex) |
| Tipos de cuantizacion | FP32 (pesos empaquetados en FP32); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de 27 capas con parches de 16 × 16 píxeles y dimensión de característica de 1152. Implementa NaFlex, que permite alimentar imágenes de relaciones de aspecto variables sin recorte ni padding forzado a un cuadrado, gestionando las posiciones válidas mediante `pixel_attention_mask` y `spatial_shapes`. La salida incluye `last_hidden_state` (características por parche) y `pooler_output` (embedding global de imagen).

Este repositorio es un empaquetado independiente del encoder visual del modelo base google/siglip2-so400m-patch16-naflex, convertido a FP32. No se dispone de información sobre el dataset de entrenamiento, el número de tokens de imagen vistos, ni sobre si se aplicaron técnicas de ajuste fino posteriores (RLHF/DPO no aplican a un encoder visual). Tampoco se documentan innovaciones de entrenamiento específicas más allá del propio mecanismo NaFlex heredado del modelo base.

## Capacidades

- Extracción de características de imagen por parche (vectores de 1152 dimensiones) y embedding global de imagen.
- Procesamiento de imágenes con relaciones de aspecto variables mediante NaFlex, sin redimensionado forzado.
- Soporte de máscara de atención de píxeles (`pixel_attention_mask`) para identificar parches válidos.
- Integración nativa con Transformers (`AutoImageProcessor`, `AutoModel`).
- No incluye componente de texto ni capacidades de generación, razonamiento o tool calling.
- No dispone de modo de razonamiento ni capacidades de audio.
- Capacidades multilingües no aplicables (modelo puramente visual).

## Casos de uso

- Búsqueda y recuperación de imágenes por similitud: usar el embedding global (`pooler_output`) para indexar imágenes en una base vectorial y recuperar las más similares a una consulta, aprovechando la dimensión 1152 y la licencia Apache 2.0 para uso comercial.
- Clasificación zero-shot de imágenes: combinar los embeddings de imagen con embeddings de texto de un modelo SigLIP 2 compatible para clasificar sin entrenamiento específico.
- Backbone visual en pipelines multimodales propios: sustituir el encoder visual de un VLM o sistema de captioning por este componente desacoplado cuando se necesita control sobre el resto del pipeline.
- Detección y segmentación asistida por características por parche: usar `last_hidden_state` filtrado por `pixel_attention_mask` para obtener representaciones espaciales densas que alimenten cabeceras de detección o segmentación.
- Sistemas de moderación de contenido visual: extraer embeddings de imágenes entrantes y compararlos contra prototipos de contenido no deseado en un clasificador ligero.
- Indexación de catálogos de producto: generar embeddings de imágenes de producto para búsqueda visual en comercio electrónico, aprovechando NaFlex para manejar fotos con distintas proporciones sin recortes que pierdan información.
- Preprocesado para modelos de difusión o generación condicionada: emplear las características visuales como condición en pipelines generativos personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de evaluación propias ni comparativas con otros encoders visuales.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,7 GB para los pesos (427,9 M de parámetros × 4 bytes), más memoria de activaciones que depende de la resolución de la imagen de entrada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para imágenes de resolución moderada; A100, H100 o RTX 4090 ofrecen margen amplio para lotes grandes y resoluciones altas.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4070 o superiores; incluso GPUs de 4-6 GB pueden ejecutar inferencia con lotes pequeños.
- Opciones de despliegue: Transformers con PyTorch (soporte nativo), exportación a ONNX, y servidores de inferencia compatibles con modelos de visión como TGI o Triton; no se documenta soporte GGUF/llama.cpp para este repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| ChangyuLiu/siglip2-so400m-patch16-naflex (este) | 427,9 M | Resolución variable (NaFlex, parches 16×16) | Apache 2.0 | Hugging Face, Transformers |
| google/siglip2-so400m-patch16-naflex | no disponible en la información | Resolución variable (NaFlex) | Apache 2.0 (según modelo base) | Hugging Face, Transformers |
| Otros encoders visuales (p. ej. CLIP ViT-L/14) | no disponible en la información | Resolución fija típica | no disponible en la información | Hugging Face |

La comparativa se limita al modelo base del que deriva, ya que no se proporcionan datos de benchmarks ni especificaciones de alternativas en la información disponible.

## Limitaciones y advertencias

- Es un encoder visual sin componente de texto: no puede generar texto ni realizar tareas de razonamiento o diálogo por sí solo.
- No se han publicado benchmarks que permitan verificar su rendimiento frente al modelo base original; al ser un reempaquetado en FP32, se espera comportamiento equivalente, pero no está documentado.
- El modelo base es google/siglip2-so400m-patch16-naflex; conviene revisar la model card original para conocer sesgos y limitaciones heredadas.
- Riesgo de sesgos visuales heredados del dataset de entrenamiento del modelo base, no documentados en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original.
- El repositorio tiene muy poca tracción (44 descargas, 0 likes) y fue creado recientemente; no hay evidencia de mantenimiento continuado.
- No se documentan cuantizaciones alternativas (GGUF, int8, etc.), lo que puede limitar el despliegue en entornos con restricciones de memoria.
- Para usar `pixel_attention_mask` y `spatial_shapes` correctamente es necesario seguir el ejemplo de la model card; un uso incorrecto puede producir características inválidas en parches de padding.

## Enlaces

- Hugging Face: https://huggingface.co/ChangyuLiu/siglip2-so400m-patch16-naflex
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
