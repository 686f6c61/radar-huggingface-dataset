# ExclusiveMovies/bert-base-arabic-camelbert-da

## Resumen
CAMeLBERT-DA (`bert-base-arabic-camelbert-da`) es un modelo de lenguaje basado en BERT preentrenado específicamente sobre árabe dialectal (dialectal Arabic, DA). Forma parte de la colección CAMeLBERT desarrollada por el laboratorio CAMeL Lab (Universidad de Nueva York, Abu Dabi), que publica variantes para árabe estándar moderno (MSA), árabe clásico (CA), árabe dialectal (DA) y una mezcla de los tres. El presente repositorio pertenece al usuario ExclusiveMovies como réplica del modelo original alojado en `CAMeL-Lab`.

El modelo resuelve el problema de disponer de representaciones contextuales de calidad para variedades dialectales del árabe, históricamente poco cubiertas por modelos entrenados únicamente en MSA o en árabe clásico. Con 109.081.344 parámetros y una arquitectura transformer encoder estándar, está pensado fundamentalmente como base para fine-tuning en tareas de PNL árabe como NER, etiquetado morfosintáctico (POS), análisis de sentimiento, identificación de dialecto o clasificación de poesía.

Su relevancia radica en que el corpus de preentrenamiento DA abarca 54 GB de texto (5.800 millones de palabras), lo que lo convierte en una de las variantes dialectales más grandes dentro de la familia CAMeLBERT. El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial e investigación, y es compatible con el pipeline `fill-mask` de Hugging Face Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base), 12 capas, hidden size 768, 12 cabezas de atención (según arquitectura BERT base estándar) |
| Parametros totales | 109.081.344 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (secuencia de entrenamiento máxima; 90% de los pasos a 128 y 10% a 512) |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos en precisión completa; puede cuantizarse externamente a int8/int4) |
| Idiomas soportados | Árabe (`ar`), con foco en árabe dialectal (DA) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, PyTorch, TensorFlow y JAX (todos disponibles en el repositorio) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura BERT base original de Google: un transformer encoder de 12 capas con 768 dimensiones ocultas y 12 cabezas de atención, con tokenizador WordPiece de 30.000 tokens entrenado sobre el conjunto completo de 167 GB de texto. El preentrenamiento se realizó con la implementación original de BERT de Google, usando objetivos estándar de masked language modeling (MLM) y next sentence prediction (NSP).

El entrenamiento se llevó a cabo en una TPU v3-8 durante un millón de pasos. Los primeros 90.000 pasos usaron batch size 1.024 y el resto 256. La secuencia se limitó a 128 tokens en el 90% de los pasos y a 512 en el 10% restante. Se aplicó whole word masking con factor de duplicado 10, probabilidad de máscara de 0,15, probabilidad de secuencia corta de 0,1, semilla aleatoria 12345, optimizador Adam con learning rate 1e-4, weight decay 0,01, warmup de 10.000 pasos y decaimiento lineal posterior.

El preprocesamiento incluyó eliminación de caracteres inválidos, normalización de espacios en blanco, eliminación de líneas sin caracteres árabes, eliminación de diacríticos y kashida mediante CAMeL Tools, y segmentación de oraciones mediante un segmentador heurístico. No se aplicó minúsculas ni eliminación de acentos.

## Capacidades
- Rellenado de máscaras (masked language modeling) directamente con el pipeline `fill-mask`.
- Representaciones contextuales de texto árabe para uso como encoder en tareas posteriores (extracción de features).
- Base para fine-tuning en tareas de PNL árabe: NER, POS tagging, análisis de sentimiento, identificación de dialecto y clasificación de poesía.
- Procesamiento de árabe dialectal (DA), variedad principal del corpus de entrenamiento.
- Soporte de inferencia en PyTorch, TensorFlow y JAX.
- Compatibilidad con Hugging Face Transformers (requiere `transformers>=3.5.0`).
- No dispone de soporte nativo de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- No es un modelo generativo: no produce texto libre, solo predicciones sobre tokens enmascarados o representaciones.

## Casos de uso
- Identificación de dialecto árabe: usar las representaciones del modelo como entrada a un clasificador de regresión logística o una capa densa entrenada sobre corpus dialectales etiquetados; su preentrenamiento específico en DA le da ventaja frente a modelos entrenados solo en MSA.
- Reconocimiento de entidades nombradas (NER) en textos dialectales: fine-tuning con datasets etiquetados de noticias o redes sociales en árabe dialectal para extraer personas, lugares y organizaciones.
- Análisis de sentimiento en redes sociales árabes: el modelo procesa hasta 512 tokens, suficiente para tuits y comentarios; se fine-tunea con datos etiquetados de polaridad.
- Etiquetado morfosintáctico (POS tagging): entrenamiento supervisado sobre corpus anotados como PADT o similares; la tokenización WordPiece de 30k vocabulario cubre bien las variantes dialectales.
- Clasificación de poesía árabe: uso de las representaciones del encoder para tareas de clasificación de género o temática poética, una de las tareas evaluadas por el propio equipo CAMeL.
- Búsqueda semántica de documentos en árabe dialectal: extracción de embeddings a nivel de frase o documento para indexación vectorial en motores de búsqueda o sistemas RAG, usando `AutoModel` para obtener representaciones.
- Detección de discurso tóxico o moderación de contenido: fine-tuning con datasets etiquetados de contenido dañino en dialectos árabes, aprovechando que el modelo está preentrenado sobre la variedad dialectal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La model card menciona que el modelo se evaluó en cinco tareas (NER, POS tagging, análisis de sentimiento, identificación de dialecto y clasificación de poesía) sobre 12 datasets, pero los números concretos no están incluidos en la información proporcionada. Debe consultarse el paper original (arXiv:2103.06678) para obtener las métricas detalladas.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 440 MB para los pesos (109 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, 1–2 GB de VRAM son suficientes.
- VRAM estimada en fp16: aproximadamente 220 MB para los pesos.
- VRAM estimada en int8: aproximadamente 110 MB.
- Cabe holgadamente en cualquier GPU consumer: GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4060, RTX 4090, etc. También puede ejecutarse en CPU (inferencia lenta pero viable para batch pequeño).
- GPU recomendadas para fine-tuning: RTX 3090/4090 (24 GB) permiten batch sizes cómodos; A100/H100 para entrenamiento a gran escala o con secuencias de 512 tokens y batch grande.
- Opciones de despliegue: Hugging Face Transformers (PyTorch/TF/JAX), inferencia con `pipeline('fill-mask')`, exportación a ONNX, y cuantización externa con herramientas como bitsandbytes o llama.cpp (aunque llama.cpp no soporta BERT encoder de forma nativa; se recomienda ONNX Runtime o transformers con cuantización).
- Latencia y throughput: no disponibles en la información proporcionada. Para un modelo de 109 M de parámetros, groseramente se esperan decenas de milisegundos por inferencia en GPU consumer, pero no hay mediciones publicadas aquí.

## Comparativa con modelos similares

| Modelo | Variante | Parámetros | Contexto | Corpus | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CAMeLBERT-DA (este) | DA | 109 M | 512 | 54 GB / 5,8 B palabras | Apache 2.0 | Hugging Face (réplica de ExclusiveMovies) |
| CAMeLBERT-MSA | MSA | 109 M | 512 | 107 GB / 12,6 B palabras | Apache 2.0 | Hugging Face (CAMeL-Lab) |
| CAMeLBERT-Mix | CA+DA+MSA | 109 M | 512 | 167 GB / 17,3 B palabras | Apache 2.0 | Hugging Face (CAMeL-Lab) |
| CAMeLBERT-CA | CA | 109 M | 512 | 6 GB / 847 M palabras | Apache 2.0 | Hugging Face (CAMeL-Lab) |
| AraBERT v2 | MSA | 136 M | 512 | ~23 GB | Apache 2.0 | Hugging Face (aubmindlab) |

Los modelos comparables de la familia CAMeLBERT comparten arquitectura y tamaño pero difieren en la variedad de árabe del corpus; CAMeLBERT-Mix es la opción más generalista al combinar las tres variedades, mientras que CAMeLBERT-DA es la opción más especializada en dialectos. AraBERT v2 está orientado a MSA y tiene 136 M de parámetros (base).

## Limitaciones y advertencias
- Sesgos: al haberse entrenado con corpus web de 54 GB de árabe dialectal, puede heredar sesgos geográficos, culturales y sociales presentes en el texto de internet. No se ha documentado un análisis de sesgo en la información disponible.
- Riesgo de alucinación: no aplica como generador, pero las predicciones de `fill-mask` pueden producir tokens confiados semánticamente incorrectos; conviene validar en producción.
- Limitación de contexto: 512 tokens máximo; no adecuado para documentos largos sin troceado previo.
- Limitación de idioma: entrenado exclusivamente en árabe dialectal; su rendimiento en MSA o árabe clásico puede ser inferior al de las variantes específicas (CAMeLBERT-MSA, CAMeLBERT-CA).
- La model card advierte que el modelo está "mostly intended to be fine-tuned" en tareas específicas, no para uso directo como sistema completo.
- Licencia Apache 2.0 permite uso comercial, modificación y redistribución; incluye cláusula de patentes y requiere preservar avisos de copyright.
- Repositorio alojado por un usuario tercero (ExclusiveMovies) que replica el modelo original de CAMeL-Lab; se recomienda usar la versión oficial en `CAMeL-Lab/bert-base-arabic-camelbert-da` para trazabilidad.
- Requiere `transformers>=3.5.0` para descarga automática.
- No se han publicado métricas de rendimiento en este repositorio; no es posible comparar objetivamente con alternativas a partir de la información disponible.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/ExclusiveMovies/bert-base-arabic-camelbert-da
- Hugging Face (repositorio original oficial): https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-da
- Paper arXiv: https://arxiv.org/abs/2103.06678
- Repositorio GitHub CAMeLBERT (código de fine-tuning): https://github.com/CAMeL-Lab/CAMeLBERT
- Repositorio GitHub CAMeL Tools: https://github.com/CAMeL-Lab/camel_tools
- Repositorio GitHub BERT original de Google: https://github.com/google-research/bert
- Hugging Face tokenizers: https://github.com/huggingface/tokenizers
