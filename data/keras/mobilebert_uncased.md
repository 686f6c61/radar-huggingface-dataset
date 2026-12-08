# keras/mobilebert_uncased

## Resumen

MobileBERT es una variante compacta de BERT-Large desarrollada por Google Research y empaquetada aquí por el equipo de Keras para su uso con la librería KerasHub. El modelo emplea 24 capas con estructuras de cuello de botella (bottleneck) y redes feed-forward apiladas, lo que lo hace 4,3 veces más pequeño y 5,5 veces más rápido que BERT-Base, manteniendo una profundidad equivalente a BERT-Large. Se entrenó mediante destilación de conocimiento desde un profesor BERT-Large especialmente diseñado.

Este checkpoint concreto (`keras/mobilebert_uncased`) es un modelo preentrenado sobre Wikipedia en inglés y BooksCorpus, con todo el texto en minúsculas (uncased). Es agnóstico a la tarea: sirve como base para fine-tuning en clasificación de texto, tareas de pares de frases y question answering. Su tamaño de 24,58 millones de parámetros y su diseño orientado a inferencia rápida lo hacen adecuado para dispositivos móviles y entornos con recursos limitados.

La relevancia actual radica en que KerasHub ofrece una implementación nativa multi-backend (JAX, PyTorch, TensorFlow) del modelo, facilitando su integración en pipelines de Keras 3 sin depender de la librería `transformers`. No obstante, se trata de un encoder BERT clásico, no de un modelo generativo, por lo que su uso se limita a tareas de comprensión del lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) con cuellos de botella y feed-forward apilados, 24 capas |
| Parametros totales | 24,58 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT estandar: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (entrenado en Wikipedia en ingles y BooksCorpus) |
| Licencia | Apache 2.0 (pesos y codigo Keras) |
| Formato de pesos | KerasHub (pesos nativos Keras); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

MobileBERT es un transformer encoder de 24 capas que replica la profundidad de BERT-Large pero reduce drásticamente el ancho mediante estructuras de cuello de botella: cada capa intercala proyecciones lineales de reduccion y expansion alrededor de las operaciones de atencion y feed-forward. Ademas, apila multiples redes feed-forward para compensar la reduccion de dimensionalidad. El resultado es un modelo 4,3x mas pequeno y 5,5x mas rapido que BERT-Base.

El entrenamiento se realizo mediante destilacion de conocimiento desde un profesor BERT-Large disenado especificamente para esta tarea, sobre el corpus de Wikipedia en ingles y BooksCorpus. El checkpoint es uncased, es decir, todo el texto se normaliza a minusculas antes de la tokenizacion. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un encoder de este tipo).

## Capacidades

- Comprension del lenguaje natural en ingles: clasificacion de texto, analisis de sentimiento, categorization de documentos.
- Tareas de pares de frases: inferencia textual (NLI), similitud semantica, respuesta a preguntas extractiva (SQuAD-style).
- Masked language modeling (MLM): prediccion de tokens enmascarados, util para preentrenamiento y evaluacion.
- Fine-tuning supervisado: la cola de clasificacion (`MobileBertTextClassifier`) permite adaptar el modelo a dominios concretos con pocas epochs.
- No soporta generacion de texto autoregresiva, tool calling, agentes ni razonamiento multi-paso (es un encoder, no un decoder).
- Capacidades multilingues limitadas al ingles.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Clasificacion de tickets de soporte: fine-tuning del `MobileBertTextClassifier` sobre un dataset etiquetado de incidencias para enrutar automaticamente tickets a departamentos, con inferencia en CPU o GPU de baja gama.
- Moderacion de contenido en el borde: el modelo cabe en dispositivos moviles y puede ejecutarse en el propio terminal para filtrar comentarios toxicos antes de enviarlos al servidor, reduciendo latencia y coste de red.
- Busqueda semantica en documentacion: generar embeddings de fragmentos de texto para un motor de recuperacion (retrieval) en aplicaciones de soporte tecnico, aprovechando su bajo coste computacional.
- Question answering extractivo sobre FAQs: fine-tuning sobre pares pregunta-respuesta para extraer la respuesta literal de un parrafo de contexto en un chatbot de ayuda.
- Analisis de sentimiento en resenas de producto: adaptacion con un dataset etiquetado para monitorizar opiniones de clientes en tiempo real en un panel de control.
- Deteccion de duplicados y near-duplicates: uso de las representaciones del encoder para calcular similitud coseno entre pares de frases y agrupar documentos redundantes en un pipeline de limpieza de datos.
- Preprocesamiento en pipelines de NLP mas grandes: como extractor de caracteristicas barato antes de un modelo generativo, por ejemplo para clasificar la intencion del usuario antes de invocar un LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (24,58 M de parametros ocupan ~100 MB en fp32; el resto es overhead de activaciones y tokenizador).
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1660, RTX 3060, RTX 4090) e incluso CPU es suficiente para inferencia en tiempo real.
- Cabe en GPU consumer y en dispositivos moviles; el diseno original de MobileBERT apunta a este escenario.
- Opciones de despliegue: KerasHub con backend JAX, PyTorch o TensorFlow; exportacion a TensorFlow Lite o ONNX no documentada en la informacion disponible; no se mencionan integraciones con vLLM, llama.cpp ni Ollama (no aplicables a un encoder de este tamano).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el paper original reporta 5,5x mas rapido que BERT-Base, pero no se aportan numeros absolutos en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| keras/mobilebert_uncased | 24,58 M | no disponible | Apache 2.0 | KerasHub |
| BERT-Base (google/bert-base-uncased) | 110 M | 512 | Apache 2.0 | Hugging Face transformers |
| DistilBERT (distilbert-base-uncased) | 66 M | 512 | Apache 2.0 | Hugging Face transformers |
| ALBERT-base | 12 M | 512 | Apache 2.0 | Hugging Face transformers |

MobileBERT ofrece un equilibrio entre profundidad (24 capas, como BERT-Large) y tamano reducido (24,58 M, menos que DistilBERT y BERT-Base), a costa de una arquitectura mas compleja de implementar. Frente a ALBERT, MobileBERT conserva mas parametros pero mantiene la profundidad completa. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el tokenizador y el preentrenamiento estan limitados a Wikipedia en ingles y BooksCorpus; el rendimiento en castellano sera deficiente sin fine-tuning adicional y aun asi estara limitado.
- Modelo uncased: pierde informacion de mayusculas, lo que puede afectar a tareas sensibles a la capitalizacion (entidades nombradas, siglas).
- No es generativo: no puede usarse para chat, resumen abstractivo ni generacion de codigo; es exclusivamente un encoder para comprension.
- Riesgo de alucinacion: bajo en el sentido generativo, pero puede producir predicciones erroneas en MLM o clasificacion si el dominio se aleja del corpus de entrenamiento.
- Sesgos: hereda los sesgos de Wikipedia y BooksCorpus (sesgo de genero, geografico y cultural), no documentados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de preentrenamiento para cumplimiento normativo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria; conviene probar el checkpoint antes de usarlo en produccion.
- No se documentan limites de contexto explicitos en esta ficha; asumir 512 tokens como en BERT estandar hasta confirmacion.

## Enlaces

- Hugging Face: https://huggingface.co/keras/mobilebert_uncased
- Model card original de Google: https://huggingface.co/google/mobilebert-uncased
- Keras: https://keras.io/
- Keras 3 (multi-backend): https://keras.io/keras_3/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia de codigo KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Wikipedia Keras (ES): https://es.wikipedia.org/wiki/Keras
