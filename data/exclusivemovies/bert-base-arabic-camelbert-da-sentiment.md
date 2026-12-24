# ExclusiveMovies/bert-base-arabic-camelbert-da-sentiment

## Resumen

CAMeLBERT-DA SA es un modelo de análisis de sentimiento en árabe dialectal obtenido por ajuste fino (fine-tuning) del encoder CAMeLBERT Dialectal Arabic (DA) sobre tres corpus anotados: ASTD, ArSAS y SemEval. Fue desarrollado por el equipo CAMeL Lab (New York University Abu Dhabi) y publicado en el marco del paper "The Interplay of Variant, Size, and Task Type in Arabic Pre-trained Language Models" (2021); el artefacto aquí publicado lo redistribuye el usuario ExclusiveMovies bajo el identificador `ExclusiveMovies/bert-base-arabic-camelbert-da-sentiment`.

La tarea resuelta es la clasificación binaria de polaridad (positivo/negativo) en textos en árabe dialectal, un dominio donde los modelos entrenados solo con árabe estándar moderno (MSA) rinden peor por la distancia léxica y morfológica entre variantes. Es relevante porque, según el propio paper, la proximidad de la variante del preentrenamiento al dominio de ajuste importa más que el volumen de datos de preentrenamiento, lo que justifica un encoder específico para dialecto frente a modelos genéricos multilingües mucho más grandes.

Se trata de un BERT-base encoder-only de 12 capas con 109.081.344 parámetros, contexto de 512 tokens y licencia Apache 2.0. No es un modelo generativo: no produce texto, solo etiquetas de sentimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT-base, 12 capas) |
| Parametros totales | 109.081.344 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT-base; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors y formatos PyTorch/TF; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | Árabe (variante dialectal, `ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow (según tags: transformers, pytorch, tf, safetensors) |
| Pipeline | text-classification |
| Tarea | Análisis de sentimiento binario (positivo/negativo) |
| Tamano del repositorio | 1,3 GB |
| Descargas | 51 |
| Librería | transformers (requiere transformers >= 3.5.0 según la model card) |
| Autor original del modelo | CAMeL Lab (cita formal: Inoue et al., 2021) |
| Repositorio que aloja este artefacto | ExclusiveMovies (derivado de CAMeL-Lab/bert-base-arabic-camelbert-da-sentiment) |

## Arquitectura y entrenamiento

El modelo es un BERT-base encoder-only de 12 capas y 109,08 millones de parámetros, inicializado a partir del checkpoint CAMeL-Lab/bert-base-arabic-camelbert-da, preentrenado sobre texto en árabe dialectal. Sobre ese backbone se aplica un ajuste fino supervisado para clasificación de sentimiento usando tres datasets anotados: ASTD (dialectos árabes), ArSAS (corpus dialectal y de redes sociales en árabe) y SemEval (2017 Task 4, análisis de sentimiento en árabe). La procedencia concreta de los datos de preentrenamiento y de los tres corpus de ajuste está documentada en los enlaces citados en la model card, pero no se detalla el número de tokens totales, la composición exacta del corpus ni si hubo un ajuste posterior con RLHF o DPO; en este tipo de encoder discriminativo no es habitual.

No se documenta ninguna innovación arquitectónica adicional: no hay decodificación especulativa ni atención lineal, y no se indica el uso de pooling o clasificador distinto del estándar de Hugging Face `AutoModelForSequenceClassification` con una única etiqueta de sentimiento. La aportación técnica principal es el propio backbone CAMeLBERT-DA, entrenado específicamente en dialecto árabe, y la demostración del paper de que la alineación de variante entre preentrenamiento y fine-tuning es más determinante que el tamaño del preentrenamiento.

## Capacidades

- Clasificación de sentimiento binario en árabe dialectal (etiquetas `positive` y `negative`).
- Entrada: oraciones o textos con longitud superior a 512 tokens, que según la arquitectura serán truncados.
- Integración directa con `transformers.pipeline('text-classification')` y con el componente de análisis de sentimiento de CAMeL Tools.
- Implementación además en TensorFlow, según los tags del repo.
- No genera texto, no razona, no ejecuta código ni resuelve matemáticas: es un encoder discriminativo.
- No soporta tool calling, agentes, multi-step reasoning ni thinking mode.
- No ofrece capacidades multilingües: la model card solo declara `ar`.
- No incorpora visión ni audio.

## Casos de uso

- Clasificación de comentarios y reseñas en árabe dialectal para tableros de reputación: se pasa cada comentario por `pipeline('text-classification')` y se agregan las etiquetas `positive`/`negative` por producto o comercio, aprovechando que el modelo rinde mejor en dialecto que un modelo solo MSA.
- Análisis de redes sociales en árabe: el modelo se ha ajustado con ASTD y SemEval, ambos con dominio de redes sociales, por lo que es directamente aplicable a tweets y comentarios cortos en árabe dialectal, con un coste de inferencia bajo por ser un BERT-base.
- Clasificación de reseñas de vídeo o películas en árabe para un catálogo: se agrupan reseñas por título y se calcula la proporción de positivas/negativas; el tamaño de 109M parámetros permite procesar grandes volúmenes en CPU.
- Prefiltrado en pipelines de moderación: usar la etiqueta negativa como señal de alerta para priorizar manualmente comentarios en árabe que requieran revisión, con un umbral de confianza ajustado a partir del campo `score` que devuelve el pipeline.
- Investigación comparativa de modelos árabes: como encoder de referencia frente a AraBERT, MarBERT o Multilingual BERT en la tarea de sentimiento dialéctico, dentro de la línea de trabajo del paper original.
- Servicio de inferencia a pequeña escala en un endpoint HTTP: con 109M parámetros y salida por oración, el modelo se despliega fácilmente en un servicio FastAPI o en SageMaker/TGI; la model card indica además compatibilidad con el tag `endpoints_compatible` del Hub.
- Análisis de encuestas con preguntas abiertas en árabe: el modelo permite etiquetar respuestas cualitativas como positivas o negativas para cuantificar el sentimiento de un panel sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El paper asociado (Inoue et al., 2021) reporta resultados comparativos entre variantes de árabe, pero la model card no incluye la tabla numérica de esta versión concreta del modelo.

## Requisitos de hardware

- VRAM estimada: alrededor de 450 MB en FP32 (109M parámetros × 4 bytes), unos 220–250 MB en FP16/BF16 y aproximadamente 120–150 MB en cuantización de 8 bits; es una estimación a partir del número de parámetros, no un dato publicado por el autor.
- GPU recomendadas: cualquier GPU con 1–2 GB de VRAM es suficiente; una RTX 4090, A100 o H100 resulta sobredimensionada para este modelo y solo aportaría más throughput en lotes grandes.
- Cabe sobradamente en GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4060 y superiores) y funciona en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` directamente con `pipeline`, TensorFlow, CAMeL Tools (`camel_tools.sentiment`), y servidores de inferencia compatibles con modelos de clasificación de texto (TGI, vLLM, FastAPI propio). No se documenta soporte de GGUF ni de llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada. Con 109M parámetros en una GPU consumer es razonable esperar cientos de oraciones por segundo en batch, pero es una estimación, no un dato publicado.
- Repositorio de 1,3 GB: el espacio en disco para descargar los pesos en los tres formatos (PyTorch, TensorFlow, safetensors) supera ampliamente el tamaño de los parámetros; para inferencia basta con cargar uno de los formatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Variante de arabe | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CAMeLBERT-DA SA (este) | 109M (BERT-base) | 512 | Dialectal | Sentimiento binario | Apache 2.0 | Hub; autor original CAMeL Lab, redistribuido por ExclusiveMovies |
| CAMeL-Lab/bert-base-arabic-camelbert-da-sentiment | 109M | 512 | Dialectal | Sentimiento binario | Apache 2.0 (según repo original) | Hub (repo original del autor) |
| CAMeLBERT-MSA (encoder) | ~110M (BERT-base) | 512 | Árabe estándar moderno | Preentrenado; requiere fine-tuning para sentimiento | No disponible en la información | Hub |
| AraBERT (BERT-base) | ~110M | 512 | MSA | Sentimiento y otras tareas tras fine-tuning | No disponible en la información | Hub |
| MarBERT (BERT-base) | ~110M | 512 | Dialectal y MSA | Sentimiento y otras tareas tras fine-tuning | No disponible en la información | Hub |

La única comparativa directamente respaldada por la información disponible es la de esta ficha frente al repositorio del propio autor original (CAMeL-Lab), del que este artefacto es un espejo redistribuido: misma arquitectura, mismos parámetros y misma licencia. Los demás modelos de la tabla se incluyen como referencia de categoría; no hay datos de benchmarks en la información proporcionada que permitan afirmar superioridad de uno sobre otro.

## Limitaciones y advertencias

- Es un clasificador binario: no distingue neutro ni intensidad del sentimiento, y no responde preguntas ni genera explicaciones.
- El modelo está ajustado únicamente sobre tres corpus de árabe dialectal y de redes sociales; el rendimiento fuera de ese dominio (árabe formal, textos largos, documentos técnicos) no está documentado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí hay riesgo de clasificaciones erróneas con confianza alta en textos ambiguos, sarcásticos o fuera de dominio; conviene calibrar el umbral a partir del `score`.
- Sesgos conocidos: no se documentan en la model card; sin embargo, los datasets de redes sociales (ASTD, SemEval) suelen estar sesgados hacia dialectos y temas concretos, lo que puede trasladarse al clasificador.
- Límite de contexto de 512 tokens: los textos más largos se truncarán y perderán información relevante al final.
- Monolingüe: solo árabe; no debe aplicarse a textos en otros idiomas.
- Licencia Apache 2.0 en este artefacto; permite uso comercial con las condiciones de atribución y aviso propias de la licencia. No se documenta ninguna restricción adicional.
- El artefacto está publicado por un tercero (ExclusiveMovies) y no por CAMeL Lab; la model card reconoce que la verificación de descarga y carga no se ha ejecutado sobre esta copia, y no se registra la procedencia del tokenizer. Para producción se recomienda contrastar el checkpoint con el repositorio original del autor o verificar que los pesos coinciden.
- No se documenta cuantización (GGUF, ONNX, int8), por lo que optimizaciones de despliegue en `llama.cpp` u Ollama no están soportadas oficialmente.
- El número de descargas (51) y de likes (0) es muy bajo; no hay señales de adopción ni de mantenimiento del repo por parte de quien lo redistribuye.

## Enlaces

- Repositorio Hugging Face de esta ficha: https://huggingface.co/ExclusiveMovies/bert-base-arabic-camelbert-da-sentiment
- Repositorio original del autor: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-da-sentiment
- Backbone CAMeLBERT Dialectal Arabic: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-da/
- Paper "The Interplay of Variant, Size, and Task Type in Arabic Pre-trained Language Models": https://arxiv.org/abs/2103.06678
- Repositorio de código de CAMeLBERT: https://github.com/CAMeL-Lab/CAMeLBERT
- CAMeL Tools: https://github.com/CAMeL-Lab/camel_tools
- Dataset ASTD: https://aclanthology.org/D15-1299.pdf
- Dataset ArSAS: http://lrec-conf.org/workshops/lrec2018/W30/pdf/22_W30.pdf
- Dataset SemEval 2017 Task 4: https://aclanthology.org/S17-2088.pdf
