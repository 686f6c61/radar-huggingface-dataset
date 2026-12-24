# ExclusiveMoviesOfficial/bert-base-arabic-camelbert-mix-ner

## Resumen

CAMeLBERT-Mix NER es un modelo de reconocimiento de entidades nombradas (NER) para árabe, resultado del ajuste fino del encoder CAMeLBERT Mix sobre el corpus ANERcorp. El modelo original lo desarrolla CAMeL-Lab (NYU Abu Dhabi) y esta ficha describe la réplica publicada en el Hub por ExclusiveMoviesOfficial, que es una copia byte a byte de los pesos originales en la revisión `40b8059a6f3bfbb49d64038e131f49b93cc37417`, sin modificación ni reentrenamiento por parte de esa organización.

La arquitectura es BERT base (encoder transformer con atención completa) con 109.088.777 parámetros, una ventana de contexto de 512 tokens y etiquetado en formato BIO con las clases O, B-LOC, I-LOC, B-ORG, I-ORG, B-PER e I-PER. El backbone CAMeLBERT Mix se preentrenó con una mezcla de árabe estándar moderno (MSA), árabe dialectal y árabe clásico, lo que le da cobertura sobre variantes que los modelos entrenados solo con MSA cubren peor.

Su relevancia práctica es acotada pero clara: es un componente listo para producción en tareas de extracción de entidades en texto árabe (noticias, documentos administrativos, transcripciones), con licencia Apache 2.0 y pesos en safetensors, integrable tanto en `transformers` como en CAMeL Tools.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer, atención completa) |
| Parametros totales | 109.088.777 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (valor habitual de BERT base; no se indica explícitamente en la ficha) |
| Tipos de cuantizacion | no disponible (no se publican variantes cuantizadas; los pesos admiten cuantización estándar a 8 y 4 bits con herramientas externas) |
| Idiomas soportados | árabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch y TensorFlow; tamaño del repositorio 1,3 GB |

## Arquitectura y entrenamiento

El modelo es un BERT base de 12 capas con 109.088.777 parámetros. El backbone es CAMeLBERT Mix, un encoder preentrenado sobre una mezcla de tres variantes de árabe: árabe estándar moderno, dialectal y clásico. El ajuste fino se realizó para token classification sobre ANERcorp, un corpus anotado de entidades nombradas en árabe, siguiendo la metodología y los hiperparámetros documentados en el artículo *The Interplay of Variant, Size, and Task Type in Arabic Pre-trained Language Models* (Inoue et al., 2021). El código de ajuste está publicado en el repositorio CAMeL-Lab/CAMeLBERT.

No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset más allá de ANERcorp, uso de RLHF o DPO (no aplicables a un encoder de clasificación), ni innovaciones técnicas como decodificación especulativa o atención lineal. El etiquetado es de tipo token classification con esquema BIO, y el grueso del valor técnico reside en el preentrenamiento multidioma-variante del backbone, que según el artículo citado resulta más determinante que el volumen de datos de preentrenamiento cuando la variante del preentrenamiento se aproxima a la del dominio de ajuste.

## Capacidades

- Reconocimiento de entidades nombradas en árabe: ubicaciones (LOC), organizaciones (ORG) y personas (PER) con etiquetas BIO.
- Token classification a nivel de token con salida de índices de inicio y fin y puntuaciones de confianza por entidad.
- Integración como pipeline de `transformers` (`pipeline('ner', ...)`) y como componente NER de CAMeL Tools (`NERecognizer`).
- Cobertura de las tres variantes principales del árabe gracias al preentrenamiento mixto del backbone: MSA, dialectal y clásico.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni modo de razonamiento extendido: es exclusivamente un encoder de clasificación.
- No hay etiquetas think en la model card.

## Casos de uso

- Extracción de entidades en noticias árabes: alimentar titulares y cuerpos de noticia al pipeline y obtener personas, organizaciones y lugares para indexación, búsqueda facetada o grafos de conocimiento.
- Enriquecimiento de documentos administrativos: procesar actas, contratos o expedientes en árabe para localizar nombres de organismos y personas antes de un archivado o una revisión humana.
- Normalización de bases de datos de clientes: detectar organizaciones y localidades en campos de texto libre para deduplicación y validación de registros.
- Preprocesamiento para pipelines de traducción o resumen: marcar entidades antes de la traducción para preservar nombres propios sin traducir.
- Análisis de redes de menciones en medios: agregar menciones de personas y organizaciones a lo largo de un corpus para estudiar cobertura y sesgo mediático.
- Anonimización y trazabilidad: identificar entidades de persona en textos antes de publicarlos, como paso previo a un proceso de redacción o revisión por un humano.
- Componente en sistemas de búsqueda semántica: extraer entidades para construir consultas estructuradas o filtros sobre un índice documental en árabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio réplica no incluye tabla de métricas (F1, precision o recall sobre ANERcorp u otros conjuntos) y el artículo de referencia se cita solo como fuente de la metodología de ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,44 GB solo de pesos, más overhead de activaciones y tokenizador; en la práctica, entre 1 y 2 GB para lotes pequeños.
- VRAM estimada en FP16/BF16: aproximadamente 0,22 GB de pesos, cómodo en cualquier GPU consumer.
- En cuantización de 8 bits: aproximadamente 0,11 GB de pesos; en 4 bits, aproximadamente 0,06 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16, incluidas RTX 3060, RTX 4060, RTX 4090, A10, A100 y H100. Cabe en GPU consumer sin problema y también en CPU para cargas por lotes moderadas.
- Opciones de despliegue: `transformers` (PyTorch o TensorFlow), CAMeL Tools, inferencia en CPU con PyTorch, ONNX Runtime, y servidores de inferencia compatibles con modelos de token classification de `transformers` (por ejemplo TGI o vLLM para endpoints de clasificación; no se documentan configuraciones específicas).
- Latencia y throughput estimados: no disponibles; el tamaño del repositorio (1,3 GB) incluye múltiples formatos de peso y no refleja una medición de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT-Mix NER (este modelo, réplica) | 109.088.777 | 512 tokens | NER en árabe (LOC, ORG, PER) | Apache 2.0 | Hugging Face, CAMeL Tools |
| CAMeL-Lab/bert-base-arabic-camelbert-mix-ner (original) | 109.088.777 | 512 tokens | NER en árabe | Apache 2.0 | Hugging Face, CAMeL Tools |
| CAMeL-Lab/bert-base-arabic-camelbert-ca-ner | no disponible | 512 tokens (BERT base) | NER en árabe clásico | Apache 2.0 | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-msa-ner | no disponible | 512 tokens (BERT base) | NER en MSA | Apache 2.0 | Hugging Face |

La réplica descrita y el modelo original son funcionalmente idénticos: la model card de ExclusiveMoviesOfficial declara que todos los archivos de peso comparten el mismo LFS object id que el original. Las variantes `ca` y `msa` de CAMeL-Lab son alternativas para dominios más específicos (árabe clásico y MSA, respectivamente) con el mismo procedimiento de ajuste. No se dispone de resultados de benchmark en la información proporcionada que permitan comparar rendimiento numérico entre ellas.

## Limitaciones y advertencias

- Esta ficha describe una réplica publicada por una organización distinta de la autora (ExclusiveMoviesOfficial frente a CAMeL-Lab). La propia model card advierte de que nada fue entrenado, ajustado, evaluado ni modificado por la organización que republica.
- El modelo original está entrenado y evaluado sobre ANERcorp; se desconocen resultados en otros dominios o esquemas de anotación, por lo que el rendimiento fuera de ese dominio no está verificado.
- Cubre solo tres variantes de árabe y únicamente las tres categorías LOC, ORG y PER; no detecta otras entidades (fechas, cantidades, productos, eventos).
- Riesgo de alucinación bajo en la acepción generativa (no genera texto), pero sí existe riesgo de falsos positivos y falsos negativos en la etiqueta asignada, especialmente con nombres propios ambiguos o en dialectos poco representados en el ajuste.
- Ventana de contexto limitada a 512 tokens: los documentos largos deben trocearse con cuidado para no partir entidades.
- Licencia Apache 2.0 en el modelo original y en la réplica, con permiso de uso comercial, pero la autoría y los derechos corresponden a CAMeL-Lab, no a la organización que republica.
- La model card de la réplica indica que la verificación de carga (descarga y ejecución de prueba) no estaba completada en el momento de publicación; se han comparado hashes de archivos, no se ha validado la inferencia.
- No se publican variantes cuantizadas ni configuraciones de despliegue en producción; cualquier uso real requiere validación de exactitud sobre el corpus propio.

## Enlaces

- Repositorio de la réplica: https://huggingface.co/ExclusiveMoviesOfficial/bert-base-arabic-camelbert-mix-ner
- Modelo original: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix-ner
- Backbone CAMeLBERT Mix: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix/
- Corpus ANERcorp: https://camel.abudhabi.nyu.edu/anercorp/
- Artículo: https://arxiv.org/abs/2103.06678
- Código de ajuste: https://github.com/CAMeL-Lab/CAMeLBERT
- CAMeL Tools: https://github.com/CAMeL-Lab/camel_tools
- Fichero de procedencia: https://huggingface.co/ExclusiveMoviesOfficial/bert-base-arabic-camelbert-mix-ner/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
