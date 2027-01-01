# ExclusiveMoviesOfficial/bert-base-arabic-camelbert-mix-ner

## Resumen

CAMeLBERT-Mix NER es un modelo de reconocimiento de entidades nombradas (NER) para árabe, obtenido al afinar el encoder CAMeLBERT-Mix sobre el corpus ANERcorp. La arquitectura es BERT base (encoder transformer de 109.088.777 parámetros) y la tarea es token-classification con etiquetas BIO (por ejemplo, B-LOC, I-LOC, O). El desarrollo original corresponde a CAMeL-Lab, de la Universidad de Nueva York en Abu Dabi, y su publicación se asocia al artículo "The Interplay of Variant, Size, and Task Type in Arabic Pre-trained Language Models" (2021).

El repositorio consultado, `ExclusiveMoviesOfficial/bert-base-arabic-camelbert-mix-ner`, es una copia byte a byte del modelo original de CAMeL-Lab, republicada por EXCLUSIVE MOVIES LTD. sin entrenamiento, ajuste ni evaluación posteriores. Por tanto, el valor técnico y las afirmaciones de rendimiento son atribuibles únicamente a la fuente original. La relevancia actual reside en disponer de un extractor de entidades en árabe estándar moderno, dialectal y clásico, combinable con la librería CAMeL Tools o con el pipeline de `transformers`, bajo licencia Apache-2.0.

La ventana de contexto, el número de tokens de entrenamiento y los detalles de composición del corpus de preentrenamiento no figuran en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer), token classification |
| Parámetros totales | 109.088.777 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en precisión completa; no consta cuantización oficial) |
| Idiomas soportados | árabe (código `ar`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch y TensorFlow; tamaño del repo 1,3 GB |

## Arquitectura y entrenamiento

El modelo parte del backbone CAMeL-Lab/bert-base-arabic-camelbert-mix, un encoder BERT preentrenado sobre una mezcla de árabe estándar moderno (MSA), dialectal y clásico. Sobre ese backbone se realizó un ajuste supervisado de NER con el corpus ANERcorp, según el procedimiento y los hiperparámetros descritos en el artículo de Inoue et al. (2021). El código de ajuste está disponible en el repositorio CAMeL-Lab/CAMeLBERT.

No se informa del número de tokens de entrenamiento, de la composición detallada del dataset tras filtrar ANERcorp ni del uso de técnicas de alineamiento como RLHF o DPO. La innovación técnica relevante no está en el artefacto concreto, sino en el estudio subyacente: el artículo compara variantes de árabe y tamaños de datos de preentrenamiento en cinco tareas y doce datasets, y concluye que la proximidad de la variante del preentrenamiento a los datos de ajuste pesa más que el volumen de datos de preentrenamiento. El repositorio de ExclusiveMoviesOfficial no añade entrenamiento ni modificación alguna: declara que sus ficheros coinciden por hash con los del upstream en la revisión `40b8059a6f3bfbb49d64038e131f49b93cc37417`.

## Capacidades

- Reconocimiento de entidades nombradas en árabe con esquema BIO (ubicaciones, entre otras etiquetas presentes en la salida de ejemplo).
- Clasificación a nivel de token con probabilidades por entidad, integrable mediante `transformers` (`pipeline("ner")`) o mediante CAMeL Tools (`camel_tools.ner.NERecognizer`).
- Cobertura de las tres variantes de árabe usadas en el preentrenamiento: MSA, dialectal y clásico (CAMeL Mix).
- Extracción de entidades con posiciones de inicio y fin en el texto original, gracias a la tokenización propia del modelo.
- No es un modelo generativo: no dispone de modo de razonamiento, tool calling, function calling, capacidades multimodales ni soporte de agentes.
- Capacidades multilingües: limitadas al árabe; no consta soporte de otras lenguas.

## Casos de uso

- Enriquecimiento de noticieros y prensa en árabe: extracción automática de lugares, personas y organismos citados en artículos para construir índices temáticos o bases de datos de eventos.
- Normalización de directorios y datos maestros: detección de nombres de organizaciones y localidades en registros de clientes, proveedores o direcciones para deduplicación y geocodificación.
- Anonimización y protección de datos: identificación previa de entidades en textos árabes antes de aplicar reglas de enmascarado o de procesar documentos en un pipeline de cumplimiento.
- Preprocesado para sistemas de recuperación (RAG): extracción de entidades de corpi documentales en árabe para poblar metadatos y filtros de búsqueda híbrida.
- Analítica de redes sociales y prensa regional: seguimiento de menciones de lugares y organizaciones a lo largo del tiempo; el backbone compromete cobertura de dialectos, útil en contenido no estandarizado.
- Integración en CADENA de análisis de CAMeL Tools: como componente NER dentro de un pipeline árabe de tokenización, análisis morfológico y desambiguación, aprovechando la compatibilidad oficial recomendada por los autores.
- Instrumentación de pipelines de datos: procesado por lotes de ficheros árabes en entornos sin GPU, dado el tamaño moderado del encoder BERT base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card citada no incluye métricas cuantitativas (por ejemplo, F1 sobre ANERcorp) para este artefacto; tan solo muestra un ejemplo cualitativo de inferencia con puntuaciones de probabilidad de las entidades detectadas. Los datos de evaluación del artículo de Inoue et al. (2021) no se reproducen aquí.

## Requisitos de hardware

- VRAM estimada para inferencia del encoder: el modelo tiene 109.088.777 parámetros; en fp32 ocupa en torno a 0,44 GB de pesos (más activaciones y buffers), y en fp16 cerca de 0,22 GB. Como referencia orientativa, no consta una estimación oficial en la documentación disponible.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente para inferencia por lotes moderados; cabe holgadamente en RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y baja (por ejemplo, series RTX 30xx/40xx de 4 GB o más), incluso con cuantización o precisión reducida.
- Opciones de despliegue: `transformers` (PyTorch y TensorFlow), `pipeline("ner")`, CAMeL Tools (`NERecognizer`) y serialización estándar de Hugging Face. No consta soporte oficial en GGUF, llama.cpp, vLLM, Ollama ni TGI en la información proporcionada; su naturaleza de encoder lo sitúa fuera de las pilas de inferencia orientadas a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeL-Lab/bert-base-arabic-camelbert-mix-ner (original) | 109.088.777 | no disponible | NER en árabe | Apache-2.0 | Hugging Face |
| ExclusiveMoviesOfficial/bert-base-arabic-camelbert-mix-ner (esta copia) | 109.088.777 | no disponible | NER en árabe | Apache-2.0 | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-mix (backbone) | no disponible | no disponible | Encoder preentrenado de árabe | Apache-2.0 (según el upstream declarado) | Hugging Face |

No se dispone de datos de otros modelos comparables (por ejemplo, variantes NER de AraBERT o XLM-R afinadas en ANERcorp) en la información proporcionada, ni de resultados de benchmarks que permitan ordenar el rendimiento relativo.

## Limitaciones y advertencias

- Este repositorio no es obra del autor original: es una copia sin modificaciones de CAMeL-Lab; las afirmaciones técnicas son las de la fuente y deben verificarse allí.
- Modelo no generativo: no puede responder preguntas ni redactar; solo etiqueta tokens.
- Riesgo de alucinación de entidades: como clasificador, puede asignar etiquetas erróneas o fragmentar entidades en los límites de token; los umbrales de confianza deben calibrarse.
- Sesgos: no se documentan sesgos específicos en la información disponible; el comportamiento depende del corpus ANERcorp y del preentrenamiento CAMeL Mix.
- Cobertura lingüística restringida al árabe; el rendimiento fuera de las variedades de preentrenamiento (MSA, dialectal y clásico) no está documentado.
- Dependencia de la versión: la model card original indica que para descargar los modelos se requiere `transformers>=3.5.0`.
- Restricciones de licencia: Apache-2.0 permite uso comercial y redistribución con las condiciones de la licencia; no se han identificado cláusulas adicionales en la información disponible.
- En producción conviene fijar la revisión upstream `40b8059a6f3bfbb49d64038e131f49b93cc37417` y verificar hashes, dado que el espacio de nombres de publicación no coincide con el autor técnico.

## Enlaces

- Repositorio consultado: https://huggingface.co/ExclusiveMoviesOfficial/bert-base-arabic-camelbert-mix-ner
- Modelo original: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix-ner
- Backbone CAMeL-BERT Mix: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix/
- Papel de referencia: https://arxiv.org/abs/2103.06678
- Corpus ANERcorp: https://camel.abudhabi.nyu.edu/anercorp/
- Código de ajuste: https://github.com/CAMeL-Lab/CAMeLBERT
- Librería CAMeL Tools: https://github.com/CAMeL-Lab/camel_tools
- Ficha de procedencia de la copia: https://huggingface.co/ExclusiveMoviesOfficial/bert-base-arabic-camelbert-mix-ner/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
