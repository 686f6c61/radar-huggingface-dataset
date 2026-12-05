# bamnlp/emotionhub-xlmr-base-ssec-not-specified

## Resumen

EmotionHub xlmr-base ssec-not-specified es un clasificador de emociones multietiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado bajo el paraguas del proyecto emotionanalysis.de. Se trata de un ajuste fino del modelo base FacebookAI/xlm-roberta-base, un transformer encoder de tipo XLM-RoBERTa con 278 millones de parametros, orientado a la tarea de text-classification con etiquetas emocionales multiples.

El modelo resuelve el problema de detectar simultaneamente varias emociones en un mismo texto: en lugar de asignar una unica clase, aplica una sigmoide sobre los logits y devuelve una probabilidad independiente por cada emocion (anger, disgust, fear, joy, sadness, surprise, trust y none). Cada etiqueta tiene un umbral calibrado especifico, lo que permite controlar la sensibilidad del clasificador por emocion.

Es relevante ahora por su enfoque practico de umbrales ajustados y su integracion sencilla en pipelines de transformers, ademas de estar disponible para text-embeddings-inference y endpoints compatibles. Su alcance es limitado: solo ingles, licencia CC BY 4.0 y un rendimiento moderado (macro-F1 de validacion de 0,542), lo que lo situa como una herramienta de analisis emocional mas que como un sistema de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 278.049.800 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-RoBERTa; la model card usa truncation a 256) |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto multietiqueta (emociones) |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, trust, none |
| Umbrales ajustados | anger 0.55, disgust 0.40, fear 0.70, joy 0.75, sadness 0.50, surprise 0.90, trust 0.90, none 0.10 |
| Tamano del repo | 0.6 GB |
| Libreria | transformers |
| Modelo base | FacebookAI/xlm-roberta-base |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder multilingue preentrenado con masked language modeling sobre corpus multilingues. Sobre esa base se anade una cabeza de clasificacion de secuencias con ocho salidas, una por emocion, y se ajusta con una funcion de perdida multietiqueta (sigmoide por logit, no softmax), de modo que las emociones no compiten entre si y pueden activarse varias a la vez.

El ajuste fino se realizo sobre el corpus SSEC (not-specified), descrito en Schuff, Barnes, Mohme, Pado y Klinger (2017), "Annotation, Modelling and Analysis of Fine-Grained Emotions on a Stance and Sentiment Detection Corpus" (WASSA). La model card indica que el entrenamiento se ejecuto con semilla 13 y que los pesos se publican en float16. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un clasificador supervisado, lo habitual seria entrenamiento supervisado directo. Los umbrales por etiqueta estan calibrados y se almacenan en el fichero card.json del repositorio.

## Capacidades

- Clasificacion de emociones multietiqueta en ingles: devuelve una probabilidad independiente por cada una de las ocho etiquetas (anger, disgust, fear, joy, sadness, surprise, trust, none).
- Prediccion con umbrales ajustados por emocion, almacenados en card.json, que permiten modular la sensibilidad de cada clase.
- Fallback a la emocion mas probable cuando ninguna supera su umbral, garantizando al menos una prediccion.
- Procesamiento por lotes con padding y truncation mediante el tokenizer de XLM-RoBERTa.
- Integracion con text-embeddings-inference y endpoints compatibles, segun los tags del repositorio.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes: es exclusivamente un clasificador.
- Capacidad multilingue limitada al ingles pese a la base XLM-RoBERTa multilingue; el ajuste se realizo solo en ingles.

## Casos de uso

- Monitorizacion de reputacion en redes sociales: clasificar comentarios y publicaciones en ingles para detectar emociones como anger o disgust y priorizar alertas de crisis, aprovechando la salida multietiqueta para captar matices simultaneos.
- Analisis de opiniones de clientes: procesar resenas en ingles y agregar la distribucion de emociones (joy, trust, sadness) por producto o segmento para informes de experiencia de cliente.
- Moderacion de comunidades: identificar mensajes con alta probabilidad de fear o anger como senal complementaria en colas de revision humana, usando los umbrales ajustados para reducir falsos positivos.
- Investigacion en psicologia y linguistica computacional: etiquetar corpus en ingles con emociones finas siguiendo el esquema SSEC y comparar con anotaciones humanas, dado que el modelo cita explicitamente el corpus de entrenamiento.
- Analisis de conversaciones de soporte: clasificar transcripciones de tickets en ingles para enrutar casos con emociones negativas hacia agentes especializados, integrando el modelo en un pipeline de transformers.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas emocionales preliminares sobre grandes volumenes de texto en ingles para su posterior revision, gracias al bajo coste computacional de un encoder de 278 millones de parametros.
- Senal auxiliar en sistemas de recomendacion o personalizacion: incorporar la emocion detectada en resenas o comentarios como feature adicional en modelos de ranking.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion | 0,542 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares. El unico dato de rendimiento reportado es el macro-F1 de validacion de 0,542 sobre el conjunto de validacion del corpus SSEC.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 para los pesos; en torno a 1,1 GB en float32. Con el tokenizer y buffers de activacion, un lote pequeno cabe holgadamente en 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ejecuta el modelo sin problemas. Para lotes grandes o alto throughput, una A100 o H100 aportan margen pero no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien puede ejecutarse en CPU para volumenes moderados.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference, endpoints compatibles, y en general servidores de inferencia para modelos de transformers. No se documentan pesos GGUF ni soporte nativo de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo (encoder de 278 millones de parametros) se espera una latencia de milisegundos por lote en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos comparables (por ejemplo, otros clasificadores de emociones basados en RoBERTa o DeBERTa), por lo que no es posible establecer una comparativa cuantitativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento reportado |
|---|---|---|---|---|---|
| EmotionHub xlmr-base ssec-not-specified | 278 M | 512 tokens | CC BY 4.0 | en | Macro-F1 0,542 (validacion) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento moderado: un macro-F1 de validacion de 0,542 indica precision limitada, especialmente en emociones minoritarias o ambiguas; no es adecuado como unico criterio en decisiones sensibles.
- Solo ingles: aunque la base XLM-RoBERTa es multilingue, el ajuste se realizo exclusivamente en ingles, por lo que el rendimiento en otros idiomas no esta garantizado.
- Sesgos: al entrenarse sobre un corpus especifico (SSEC), puede heredar sesgos de dominio, genero, registro o tematica del dataset original; no se documentan analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede producir etiquetas erroneas con alta confianza en textos fuera de dominio o ironicos.
- Umbrales especificos: los umbrales ajustados (por ejemplo, surprise y trust a 0,90) estan calibrados para el corpus de validacion y pueden no transferirse bien a otros dominios; conviene recalibrarlos.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; ademas, la model card pide citar los papers de los corpus de entrenamiento.
- Contexto limitado: el maximo de XLM-RoBERTa es de 512 tokens y la model card usa truncation a 256, por lo que textos largos pierden informacion.
- Madurez: el repositorio tiene muy pocas descargas y likes, y la fecha de creacion es reciente; no hay evidencia de uso en produccion ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-ssec-not-specified
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Paper del corpus SSEC: Schuff, Barnes, Mohme, Pado, Klinger (2017), "Annotation, Modelling and Analysis of Fine-Grained Emotions on a Stance and Sentiment Detection Corpus", WASSA (referencia citada en la model card; no se proporciona URL directa en la informacion disponible).
