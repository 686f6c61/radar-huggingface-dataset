# birder-project/pe_core_b16

## Resumen

`pe_core_b16` es una conversión al formato Birder CLIP del modelo Perception Encoder Core (PE-Core B/16) de Meta, publicado por el proyecto birder-project. Se trata de un codificador dual imagen-texto de tipo CLIP, con un codificador de imagen ViT B/16 con RoPE y atención tipo pooling, y un codificador de texto, cada uno con su capa de proyección a un espacio común de 1024 dimensiones. Resuelve tareas de clasificación de imágenes zero-shot y recuperación imagen-texto sin necesidad de fine-tuning.

El modelo cuenta con 447,7 millones de parámetros, procesa imágenes de 224x224 píxeles y limita el texto a 32 tokens de contexto. Esta versión preserva los pesos y la arquitectura originales de `facebook/PE-Core-B16-224`, por lo que la relevancia radica en poder usarlo dentro del ecosistema Birder/Birder CLIP con su API de carga, tokenizador y transformaciones de inferencia.

Se distribuye bajo licencia Apache 2.0, en un repositorio de 1,8 GB. Es una opción práctica para desarrolladores que quieran integrar embeddings visuales de calidad en pipelines de búsqueda, etiquetado o moderación sin depender de las dependencias nativas de `perception_models`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP image-text dual encoder (ViT B/16 con RoPEi y attention pooling para imagen; text encoder Transformer) |
| Parametros totales | 447,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens de texto; imagen de entrada 224x224 |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en precisión original; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (librería `birder-clip`; el repo ocupa 1,8 GB) |

## Arquitectura y entrenamiento

El modelo es un codificador dual de tipo CLIP. El codificador de imagen emplea una arquitectura Vision Transformer B/16 con Rotary Position Embedding (RoPEi) y un mecanismo de atención tipo pooling en lugar de una salida estándar basada en el token CLS. El codificador de texto es un Transformer y ambos convergen en proyecciones a un embedding de 1024 dimensiones que permite calcular similitud coseno entre imagen y texto.

Los pesos corresponden al modelo `facebook/PE-Core-B16-224` de Meta (familia Perception Encoder, Bolya et al., 2025) y se han convertido a Birder CLIP sin modificar su arquitectura ni los pesos. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esa información debe consultarse en la documentación del modelo original. La innovación destacable de la familia PE-Core es el uso de RoPEi y de attention pooling, y la propuesta de que los mejores embeddings visuales no están necesariamente en la salida final de la red.

## Capacidades

- Clasificación de imágenes zero-shot mediante prompts de texto libre.
- Recuperación imagen-texto y texto-imagen mediante similitud coseno entre embeddings de 1024 dimensiones.
- Generación de embeddings de imagen (`encode_image`) y de texto (`encode_text`) con normalización opcional.
- Uso de preprocesado y tokenizador incluidos en `birder-clip` (transform de inferencia y stats RGB).
- Integración con PyTorch y con la librería `birder-clip`.
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agente, visión generativa ni audio.

## Casos de uso

- Etiquetado automático de imágenes: generar embeddings de un catálogo de imágenes y comparar con prompts textuales para asignar categorías sin entrenamiento adicional.
- Búsqueda multimodal en un archivo fotográfico o catálogo de producto: indexar embeddings de imagen y recuperar por consulta en lenguaje natural usando similitud coseno.
- Moderación y filtrado de contenido: clasificar imágenes frente a una lista de etiquetas textuales para filtrar categorías no deseadas antes de su publicación.
- Organización de datasets de investigación: agrupar o filtrar imágenes por similitud de embedding para acelerar la curación de datos.
- Clasificación de especies o elementos visuales específicos: el proyecto birder lo orienta a dominios de observación de aves, usando prompts como "a photo of a {clase}".
- Sistemas de recomendación visual: usar los embeddings de 1024 dimensiones como características para un motor de similitud entre imágenes o entre imagen y texto.
- Detección de duplicados y near-duplicates: comparar embeddings normalizados para encontrar imágenes repetidas o muy similares en una colección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al tratarse de un modelo de 447,7 M de parámetros, la inferencia en FP32 requiere alrededor de 1,8 GB solo para pesos; en FP16/BF16 se reduce a aproximadamente 0,9 GB, más el overhead de activaciones para imágenes de 224x224.
- Cabe con holgura en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090; también en GPUs de centro de datos (A100, H100) para procesamiento por lotes a gran escala.
- Puede ejecutarse en CPU para volúmenes pequeños, aunque con mayor latencia.
- Despliegue previsto vía PyTorch y la librería `birder-clip`; no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI.
- No se proporcionan datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Disponibilidad |
|---|---|---|---|---|
| birder-project/pe_core_b16 | 447,7 M | 32 tokens | Apache 2.0 | Hugging Face (birder-clip) |
| facebook/PE-Core-B16-224 | 447,7 M | 32 tokens | no disponible en la información | Hugging Face (perception_models) |
| CLIP ViT-B/16 (OpenAI) | ~150 M | 77 tokens | no disponible en la información | Hugging Face |

La comparación con CLIP ViT-B/16 se incluye como referencia de categoría; los datos de este último no provienen de la información proporcionada y deben verificarse en su model card. No se dispone de datos de rendimiento comparativo para ninguno de los modelos.

## Limitaciones y advertencias

- Al ser un codificador dual, no genera texto ni razona; solo produce embeddings y puntuaciones de similitud.
- La ventana de texto es muy corta (32 tokens), lo que limita prompts largos o descripciones detalladas.
- No se documentan los idiomas soportados; el tokenizador y los prompts están orientados a inglés en los ejemplos.
- Riesgo de errores en clasificación zero-shot cuando las etiquetas son ambiguas, solapadas o poco representadas en el entrenamiento original.
- No se detalla la composición del dataset de entrenamiento, por lo que no se pueden evaluar sesgos concretos; deben asumirse los sesgos típicos de modelos entrenados con datos web.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `facebook/PE-Core-B16-224`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.
- Es una conversión de terceros: aunque la model card indica que preserva pesos y arquitectura, la responsabilidad de validación en producción recae en quien la integra.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/birder-project/pe_core_b16
- Modelo base: https://huggingface.co/facebook/PE-Core-B16-224
- Repositorio Perception Models: https://github.com/facebookresearch/perception_models
- Paper Perception Encoder: https://arxiv.org/abs/2504.13181
- Paper Rotary Position Embedding for Vision Transformer: https://arxiv.org/abs/2403.13298
- Paper An Image is Worth 16x16 Words: https://arxiv.org/abs/2010.11929
