# ExclusiveMovies/bert-base-arabic-camelbert-da-sentiment

## Resumen

Este repositorio es una réplica (finetune derivado) del modelo CAMeLBERT-DA SA, un clasificador de sentimiento en árabe dialectal construido por CAMeL Lab. El artefacto está publicado bajo el usuario ExclusiveMovies y mantiene como modelo base `CAMeL-Lab/bert-base-arabic-camelbert-da-sentiment`, sobre el que se ha realizado un ajuste fino adicional (la model card indica que el modelo original se obtuvo ajustando el encoder CAMeLBERT Dialectal Arabic con los conjuntos ASTD, ArSAS y SemEval).

El modelo resuelve una tarea acotada: clasificación de polaridad (positivo/negativo) en textos en árabe dialectal, un dominio donde los modelos multilingües genéricos rinden peor que los encoders preentrenados específicamente sobre variedades dialectales. Su relevancia práctica reside en que el árabe dialectal está infrarrepresentado en los modelos de propósito general y en que la proximidad de la variedad entre preentrenamiento y ajuste fino pesa más que el volumen de datos, según el paper asociado.

Arquitectura BERT base encoder-only, con 109.081.344 parámetros totales y licencia Apache 2.0, lo que permite uso comercial sin restricciones de atribución adicionales. El contexto efectivo es el estándar de BERT (512 tokens), suficiente para análisis de sentimiento a nivel de frase o párrafo corto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder-only, transformer bidireccional) |
| Parametros totales | 109.081.344 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (valor estándar de la arquitectura BERT base; no especificado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (ar), incluyendo árabe dialectal |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (.bin), TensorFlow (.h5) |

## Arquitectura y entrenamiento

El modelo es un BERT base encoder-only de 12 capas y 109 M de parámetros. El backbone CAMeLBERT Dialectal Arabic se preentrenó sobre un corpus de árabe dialectal, y posteriormente se ajustó para la tarea de análisis de sentimiento con los datasets ASTD, ArSAS y SemEval, según describe la model card. El procedimiento de ajuste fino y los hiperparámetros empleados están documentados en el paper "The Interplay of Variant, Size, and Task Type in Arabic Pre-trained Language Models" (Inoue et al., 2021).

La model card no detalla el número de tokens de preentrenamiento ni indica si se aplicó RLHF o DPO (ninguno de los dos tiene sentido habitual en un encoder de clasificación). El código de ajuste fino está disponible en el repositorio de CAMeL Lab en GitHub. La sección de provenance del repositorio indica que no se ha registrado la exportación del tokenizer, que el modelo no ha sido verificado mediante una prueba de carga y descarga, y que no existe un registro reproducible de ejecución para los números de medición. El tamaño total del repositorio es de 1,3 GB; el peso principal `model.safetensors` ocupa 436.347.736 bytes.

## Capacidades

- Clasificación de polaridad de sentimiento en árabe dialectal (etiquetas positive/negative).
- Procesamiento de textos cortos y párrafos hasta 512 tokens.
- Uso directo con el pipeline `text-classification` de transformers.
- Integración con el componente de análisis de sentimiento de CAMeL Tools (según recomienda la model card).
- Compatible con los frameworks transformers, PyTorch y TensorFlow.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es un encoder de clasificación.
- No tiene capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Análisis de opiniones en redes sociales árabes: clasificación de tweets y comentarios en árabe dialectal para monitorización de marca, aprovechando que el preentrenamiento se hizo sobre la variedad dialectal.
- Moderación de contenido en foros y plataformas árabes: filtrado de mensajes con polaridad negativa combinado con otras reglas en pipelines de moderación.
- Encuestas y feedback de usuario: procesamiento por lotes de respuestas abiertas en árabe para agregar sentimientos a granularidad de frase o párrafo corto.
- Investigación en PLN árabe: línea base reproducible para comparar modelos de análisis de sentimiento en dialecto, dado que el paper asociado documenta la metodología de ajuste.
- Enrutado inteligente de tickets: clasificación previa de quejas o comentarios para priorizar la cola de atención al cliente.
- Análisis de reseñas de productos o películas (contexto coherente con el usuario propietario del repositorio, ExclusiveMovies) en árabe dialectal.
- Componente dentro de pipelines de CAMeL Tools para procesamiento lingüístico árabe completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El repositorio no incluye métricas de evaluación en su model card, y la sección de provenance indica explícitamente que no se ha registrado una ejecución reproducible que respalde ningún número. El paper asociado (Inoue et al., 2021) evalúa modelos CAMeLBERT en cinco tareas y doce datasets, pero los números concretos de esta réplica finetuneada no se han publicado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB de pesos, en torno a 1 GB con activaciones y buffers para lotes pequeños.
- VRAM estimada en fp16 o bf16: alrededor de 0,22 GB de pesos, menos de 0,5 GB en total para clasificación de textos cortos.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM. Una RTX 3060, RTX 4090 o T4 es más que suficiente; incluso una CPU moderna puede servir para cargas bajas.
- Cabe holgadamente en cualquier GPU de consumo (GTX 1050 en adelante, y en móviles con cuantización, aunque no hay cuantizaciones publicadas).
- Opciones de despliegue: transformers con pipeline de text-classification, TorchServe, ONNX Runtime, Triton Inference Server, TGI con soporte de encoders (según versión). No hay versiones GGUF publicadas para llama.cpp ni Ollama en el repositorio.
- Latencia y throughput: no disponibles. Para un BERT base con secuencias cortas, en una GPU moderna se pueden esperar decenas de miles de clasificaciones por segundo por lote, pero no hay cifras oficiales en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExclusiveMovies/bert-base-arabic-camelbert-da-sentiment (este) | 109 M | 512 | Clasificación de sentimiento árabe dialectal | Apache 2.0 | Hugging Face (78 descargas, 0 likes) |
| CAMeL-Lab/bert-base-arabic-camelbert-da-sentiment | 109 M | 512 | Clasificación de sentimiento árabe dialectal | Apache 2.0 | Hugging Face, ampliamente usado; origen del finetune |
| CAMeL-Lab/bert-base-arabic-camelbert-msa-sentiment | 109 M | 512 | Clasificación de sentimiento árabe estándar | Apache 2.0 | Hugging Face |
| aubmindlab/bert-base-arabertv02 | 136 M aprox. | 512 | Modelo base árabe multiuso (requiere finetune) | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos basados en BERT árabe: no hay benchmarks disponibles del presente artefacto que permitan comparar rendimiento de forma cuantitativa. La diferencia principal frente a su modelo base CAMeL-Lab es que esta réplica ha sido re-subida por terceros con un posible ajuste adicional, pero sin métricas ni registro de evaluación que lo acrediten.

## Limitaciones y advertencias

- Clasificación binaria de polaridad: no detecta neutralidad, emoción discreta ni intensidad.
- Contexto limitado a 512 tokens: no sirve para documentos largos ni conversaciones multi-turno sin troceado previo.
- Rendimiento dependiente del dialecto: el modelo está especializado en árabe dialectal; su comportamiento en árabe estándar o dialectos específicos no está documentado en esta réplica.
- Sesgos no evaluados: no se reportan análisis de sesgo por género, origen o contenido político.
- Riesgo de alucinación: no aplica como tal al ser un encoder de clasificación, pero sí existe riesgo de falsos positivos y negativos en polaridad.
- No existe verificación de carga publicada ni registro de ejecución reproducible, según la sección de provenance; no se han registrado los metadatos de exportación del tokenizer.
- La licencia Apache 2.0 permite uso comercial, aunque el origen es un derivado de terceros sobre un modelo de CAMeL Lab; conviene revisar la procedencia del ajuste adicional, que no está documentada.
- El artefacto es una réplica de terceros con 78 descargas y 0 likes, y no cuenta con respaldo de mantenimiento ni comunidad.
- No hay cuantizaciones ni formatos GGUF publicados, lo que limita la inferencia en entornos sin PyTorch/TensorFlow.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMovies/bert-base-arabic-camelbert-da-sentiment
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-da-sentiment
- Encoder preentrenado CAMeLBERT Dialectal Arabic: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-da/
- Paper: https://arxiv.org/abs/2103.06678
- Código de ajuste fino: https://github.com/CAMeL-Lab/CAMeLBERT
- CAMeL Tools: https://github.com/CAMeL-Lab/camel_tools
- Dataset ASTD: https://aclanthology.org/D15-1299.pdf
- Dataset ArSAS: http://lrec-conf.org/workshops/lrec2018/W30/pdf/22_W30.pdf
- Dataset SemEval: https://aclanthology.org/S17-2088.pdf
