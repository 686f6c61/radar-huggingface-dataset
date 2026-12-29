# birder-project/pe_core_b16

## Resumen

pe_core_b16 es una conversión al formato Birder CLIP del modelo Perception Encoder (PE-Core-B16-224) desarrollado por Meta (Bolya et al.), distribuida por el proyecto birder-project. Se trata de un codificador dual imagen-texto de tipo CLIP con arquitectura ViT B/16 y RoPEi, entrenado para clasificación de imágenes zero-shot y recuperación imagen-texto. El modelo original emplea 447,7 millones de parámetros, procesa imágenes de 224×224 píxeles y genera embeddings de 1024 dimensiones.

Su relevancia radica en que expone el Perception Encoder de Meta dentro del ecosistema Birder, una librería de visión por computador diferente de la librería oficial de Meta, lo que permite reutilizar el modelo en flujos de trabajo basados en birder-clip. La model card destaca que en Perception Encoder "los mejores embeddings visuales no están en la salida de la red", una innovación del paper de 2025 que afecta a cómo se extraen las representaciones.

La información disponible sobre datos de entrenamiento, benchmarks y rendimiento no está incluida en la model card proporcionada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT B/16 con RoPEi (dual encoder CLIP imagen-texto) |
| Parametros totales | 447,7 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens de texto |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (librería birder-clip; tamaño del repo 1,8 GB) |

Otros datos técnicos: tamaño de entrada 224×224 píxeles, dimensión de embedding 1024, pipeline zero-shot-image-classification.

## Arquitectura y entrenamiento

El modelo es un codificador dual de tipo CLIP compuesto por un Vision Transformer B/16 con Rotary Position Embedding para visión (RoPEi) y un codificador de texto con ventana de 32 tokens. Esta arquitectura se deriva del trabajo original de ViT (Dosovitskiy et al., 2021), del paper de RoPEi (Heo et al., 2024) y del Perception Encoder de Meta (Bolya et al., 2025). El modelo base es facebook/PE-Core-B16-224, y la versión aquí descrita es una finetune/conversión al formato birder-clip.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones de entrenamiento adicionales más allá de las citadas en los papers de referencia. Toda esa información figura en la documentación del modelo original de Meta, no en esta model card.

## Capacidades

- Clasificación de imágenes zero-shot mediante comparación de embeddings imagen-texto.
- Recuperación imagen-texto (image-text retrieval) mediante similitud coseno entre embeddings normalizados.
- Extracción de embeddings visuales de 1024 dimensiones con encode_image.
- Extracción de embeddings de texto de 1024 dimensiones con encode_text.
- Normalización de embeddings (normalize=True) para cálculo de similitud coseno en rango [-1, 1].
- Procesamiento de imágenes RGB de 224×224 con transformación de inferencia específica.
- Tokenización de prompts textuales con límite de 32 tokens.
- No se dispone de información sobre tool calling, agentes, capacidades multilingües o modos especiales.

## Casos de uso

- Clasificación automática de imágenes en catálogos: usar los nombres de clase como prompts ("a photo of a {class_name}") y obtener probabilidades con softmax sobre las 224×224 imágenes normalizadas; el modelo devuelve una distribución de probabilidad directamente utilizable.
- Moderación de contenido visual: definir etiquetas relevantes y clasificar imágenes entrantes en tiempo real sin reentrenamiento, aprovechando la naturaleza zero-shot del modelo.
- Búsqueda semántica de imágenes: indexar los embeddings de 1024 dimensiones de una base de imágenes y consultar con textos mediante similitud coseno, para buscadores internos o galerías de productos.
- Etiquetado de datasets para visión: usar el modelo para pre-anotar grandes lotes de imágenes y reducir el coste de anotación manual antes de entrenar modelos supervisados.
- Recuperación imagen-texto en sistemas de documentación: emparejar capturas de pantalla o fotos con descripciones textuales usando encode_image y encode_text con similitud coseno.
- Filtrado de imágenes en pipelines de datos: clasificar lotes de imágenes por categorías predefinidas para separar dominios (por ejemplo, productos, paisajes, documentos) en flujos de preprocesamiento.
- Clasificación en dominios científicos o de biodiversidad: la librería birder está orientada a visión por computador, por lo que puede emplearse para clasificar especies o fenómenos naturales con prompts descriptivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. Con 447,7 millones de parámetros en precisión FP16, el peso del modelo ocupa en torno a 0,9 GB, y en FP32 en torno a 1,8 GB (coincide con el tamaño del repo). No se indica cuantización soportada.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el modelo es compatible con GPU de consumo con al menos 4 GB de VRAM en FP16, aunque no se confirma en la documentación.
- Opciones de despliegue: la model card solo documenta el uso mediante la librería birder-clip con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM generativo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Entrada imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pe_core_b16 (esta ficha) | 447,7 M | 32 tokens | 224×224 | Apache 2.0 | birder-clip, Hugging Face |
| facebook/PE-Core-B16-224 | 447,7 M (modelo base) | no disponible en la ficha | 224×224 | Apache 2.0 (según tag) | Hugging Face |
| CLIP ViT-B/16 (referencia habitual) | no disponible en la información proporcionada | no disponible | 224×224 | no disponible | no disponible |

Solo se dispone de datos del modelo base y del propio pe_core_b16; no se han incluido resultados comparativos de rendimiento en la información disponible.

## Limitaciones y advertencias

- No hay datos sobre sesgos conocidos del modelo en la información disponible.
- Riesgo de alucinación o clasificación errónea en dominios alejados de los datos de entrenamiento: no se ha documentado, pero el uso zero-shot depende de la calidad de los prompts.
- Ventana de texto muy limitada: 32 tokens, lo que restringe prompts y descripciones largas.
- No se especifican idiomas soportados; la model card no indica si el codificador de texto funciona correctamente en castellano u otros idiomas.
- Licencia Apache 2.0, que permite uso comercial, pero deben verificarse las condiciones del modelo base facebook/PE-Core-B16-224.
- La model card no documenta cuantizaciones ni despliegue en entornos de producción más allá de PyTorch.
- Modelo recién publicado (diciembre de 2026 en el repositorio), con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.
- No se han publicado benchmarks en la información disponible, por lo que no se puede verificar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/birder-project/pe_core_b16
- Modelo base: https://huggingface.co/facebook/PE-Core-B16-224
- Repositorio de Perception Models (Meta): https://github.com/facebookresearch/perception_models
- Paper ViT: https://arxiv.org/abs/2010.11929
- Paper RoPEi: https://arxiv.org/abs/2403.13298
- Paper Perception Encoder: https://arxiv.org/abs/2504.13181
