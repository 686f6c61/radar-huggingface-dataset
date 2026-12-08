# keras/e5_large_v1

## Resumen

E5 Large v1 es un modelo de embeddings de texto de tipo encoder-only basado en la arquitectura BERT, publicado originalmente por investigadores de Microsoft bajo la cuenta intfloat y redistribuido aquí en formato KerasHub por el equipo de Keras. Con 335,14 millones de parámetros y 24 capas, transforma texto en vectores densos de 1024 dimensiones mediante mean pooling y normalización L2, de modo que la similitud coseno se reduce a un simple producto escalar. Su propósito es servir como motor de recuperación semántica, búsqueda de pasajes, agrupamiento y minería de paráfrasis en inglés.

El modelo se entrenó con preentrenamiento contrastivo débilmente supervisado sobre pares de texto a gran escala, seguido de un ajuste fino supervisado. Una particularidad operativa importante es que E5 requiere prefijos explícitos en la entrada: `query: ` para consultas y `passage: ` para documentos en tareas asimétricas de recuperación, y `query: ` en ambos lados para tareas simétricas como similitud o clustering. Omitir los prefijos degrada la calidad de los embeddings.

Esta ficha corresponde a la versión v1, que el propio autor considera superada por la v2 (e5_large_v2). La relevancia de la distribución KerasHub radica en que permite cargar el modelo a través de `BertTextEmbedder` con `encode_text()` y `encode_documents()`, funcionando de forma uniforme sobre los backends JAX, TensorFlow y PyTorch. Es, por tanto, una opción práctica para integrar búsqueda semántica en pipelines ya construidos sobre Keras, aunque para nuevos proyectos conviene evaluar la v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT), 24 capas |
| Parametros totales | 335,14 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT estandar, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (unico idioma indicado en la model card) |
| Licencia | pesos bajo MIT; codigo Keras bajo Apache 2.0 |
| Formato de pesos | KerasHub (preset `e5_large_v1`); repo de 1,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-only de tipo BERT con 24 capas y 335,14 millones de parámetros, que produce representaciones de 1024 dimensiones. El pooling es de tipo mean pooling sobre las representaciones de tokens, seguido de normalización L2, de forma que la similitud coseno entre dos vectores equivale a su producto escalar. El preprocesador asociado (`BertTextEmbedderPreprocessor`) tokeniza la entrada y el backbone (`BertBackbone`) expone los estados ocultos por token antes del pooling.

El entrenamiento combina un preentrenamiento contrastivo débilmente supervisado sobre grandes volúmenes de pares de texto con un ajuste fino supervisado posterior. La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos figuran en la model card original de intfloat, no en la información proporcionada. La innovación operativa más relevante es el esquema de prefijos (`query: ` y `passage: `), que condiciona el uso correcto del modelo y cuya omisión reduce la calidad de los embeddings.

## Capacidades

- Generación de embeddings de texto densos de 1024 dimensiones para búsqueda semántica y recuperación de pasajes.
- Similitud semántica entre frases y documentos mediante producto escalar (equivalente a coseno tras normalización L2).
- Agrupamiento (clustering) de textos por similitud semántica.
- Minería de paráfrasis y detección de duplicados semánticos.
- Recuperación asimétrica consulta-documento con prefijos `query: ` y `passage: `.
- Tareas simétricas (similitud, clustering) usando el prefijo `query: ` en ambos lados.
- Ejecución multiplataforma sobre JAX, TensorFlow y PyTorch mediante KerasHub.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de embeddings.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar pasajes con el prefijo `passage: ` y consultar con `query: ` para recuperar fragmentos relevantes mediante similitud coseno, aprovechando los vectores de 1024 dimensiones para mayor precisión.
- Motor de recuperación en pipelines RAG: usar los embeddings como etapa de retrieval antes de un modelo generativo, ya que el modelo está optimizado para recuperación de pasajes en inglés.
- Deduplicación de catálogos o bases de conocimiento: codificar todos los registros y agrupar por similitud para detectar entradas redundantes o casi idénticas.
- Clustering de tickets de soporte: agrupar consultas de usuarios por temática para enrutamiento automático o análisis de tendencias, usando el prefijo `query: ` en ambos lados.
- Minería de paráfrasis en corpus: comparar pares de frases para identificar reformulaciones, útil en control de calidad de traducciones o datasets.
- Sistemas de recomendación basados en contenido: representar ítems y perfiles de usuario como vectores y calcular afinidad semántica mediante producto escalar.
- Filtrado y moderación semántica: comparar mensajes entrantes con una lista de referencia de contenidos similares para clasificación por proximidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,3 GB solo para pesos (335 M de parámetros), más overhead de activaciones y tokenizador; en FP16/BF16 se reduce a unos 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para lotes pequeños; A100, H100 o RTX 4090 para indexación a gran escala con lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: KerasHub con backends JAX, TensorFlow o PyTorch; exportación a otros runtimes no documentada en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension del embedding | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| e5_large_v1 (este) | 335,14 M | 1024 | no disponible | MIT (pesos) | Version v1, superada por v2 segun el autor |
| e5_large_v2 | 335,14 M | 1024 | no disponible | MIT (pesos) | Recomendada por el autor frente a v1 |
| e5_base_v1 | 109,48 M | 768 | no disponible | MIT (pesos) | Version mas ligera de la misma familia |
| e5_small_v1 | 33,36 M | 384 | no disponible | MIT (pesos) | Version compacta para recuperacion rapida |

## Limitaciones y advertencias

- Modelo exclusivamente en inglés; no se declara soporte multilingüe.
- Es un encoder de embeddings: no genera texto ni mantiene conversaciones, por lo que no sirve para tareas generativas.
- Requiere prefijos obligatorios (`query: ` y `passage: `); su omisión degrada la calidad de los embeddings.
- La versión v1 está superada por la v2 según el propio autor; para nuevos proyectos conviene evaluar e5_large_v2.
- No se han publicado datos de sesgos, tasas de alucinación ni evaluaciones de robustez en la información disponible.
- La licencia MIT se aplica a los pesos; el código Keras se distribuye bajo Apache 2.0, por lo que conviene revisar ambas condiciones para uso comercial.
- El tamaño del repo (1,3 GB) y la ausencia de información sobre cuantización limitan las opciones de despliegue en entornos con restricciones de memoria.
- No hay información sobre la longitud máxima de contexto soportada en esta distribución; debe verificarse contra la implementación BERT subyacente antes de usarla en producción.

## Enlaces

- Hugging Face: https://huggingface.co/keras/e5_large_v1
- Model card original de E5 Large v2 (referencia de la familia): https://huggingface.co/intfloat/e5-large-v2
- Cuenta intfloat en Hugging Face: https://huggingface.co/intfloat
- Repositorio de Keras: https://github.com/keras-team/keras
- Repositorio de KerasHub: https://github.com/keras-team/keras-hub
- Guía de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guía de publicación de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Documentación de Keras: https://keras.io/
- Keras 3 (multi-backend): https://keras.io/keras_3/
- Licencia MIT: https://opensource.org/licenses/MIT
- Licencia Apache 2.0 de KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
