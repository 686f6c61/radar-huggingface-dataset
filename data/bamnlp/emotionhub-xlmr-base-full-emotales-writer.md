# bamnlp/emotionhub-xlmr-base-full-emotales-writer

## Resumen

EmoTales (writer) es un clasificador de emociones multilabel en ingles construido por el grupo BamNLP de la Universidad de Bamberg (emotionanalysis.de). Se trata de un ajuste fino (fine-tuning) del encoder multilingue FacebookAI/xlm-roberta-base sobre el corpus EmoTales de cuentos populares anotados emocionalmente (Francisco, Hervás, Peinado y Gervás, 2012). El modelo resuelve una tarea de clasificacion de emociones a nivel de documento o fragmento: para cada texto devuelve una probabilidad independiente por cada una de las nueve etiquetas del corpus, de modo que un mismo texto puede activar varias emociones simultaneamente.

La relevancia de esta ficha es doble. Por un lado, ejemplifica el patron de publicacion de la familia EmotionHub de BamNLP: un unico backbone XLM-R base reentrenado sobre distintos corpus emocionales, con umbrales de decision calibrados por etiqueta y almacenados en un fichero `card.json`. Por otro, es un modelo pequeno (278 millones de parametros, repo de 0,6 GB en float16) que puede ejecutarse en CPU o en GPUs de consumo, lo que lo hace adecuado para prototipado y para pipelines de analisis emocional a escala moderada.

Conviene subrayar que el rendimiento reportado es modesto: macro-F1 de 0,300 en validacion. Esto refleja la dificultad intrinseca del corpus EmoTales (narrativa literaria con anotacion emocional subjetiva y etiquetas poco frecuentes como affection o bravery) mas que un fallo de implementacion. El modelo esta pensado como componente de investigacion, no como sistema de produccion de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multilabel |
| Parametros totales | 278.050.569 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (maximo posicional de XLM-R base); en el ejemplo de uso se trunca a 256 |
| Tipos de cuantizacion | pesos publicados en float16; admite cuantizacion a int8/fp16 via transformers y a GGUF mediante conversion externa (no oficial) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un XLM-RoBERTa base (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion, vocabulario SentencePiece de 250.002 tokens) al que se le anade una cabeza lineal de clasificacion con nueve salidas, una por etiqueta: anger, disgust, fear, joy, sadness, surprise, none, affection y bravery. La funcion de perdida es de tipo entropia cruzada binaria por etiqueta (equivalente a una sigmoide independiente por salida), lo que permite la asignacion multilabel. La inferencia aplica sigmoide sobre los logits y compara cada probabilidad con un umbral especifico por etiqueta (anger 0,40; disgust 0,50; fear 0,30; joy 0,35; sadness 0,30; surprise 0,15; none 0,30; affection 0,30; bravery 0,45), almacenado en `card.json`; si ninguna etiqueta supera su umbral, se devuelve la mas probable.

El entrenamiento se realizo exclusivamente sobre el corpus EmoTales (cuentos populares con anotaciones emocionales), con semilla 13. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un clasificador de este tipo). Tampoco se detalla el procedimiento de calibracion de umbrales ni el esquema de validacion mas alla del valor de macro-F1 reportado.

## Capacidades

- Clasificacion multilabel de emociones en textos en ingles: devuelve una probabilidad independiente por cada una de las nueve etiquetas.
- Deteccion de emociones multiples simultaneas en un mismo texto (por ejemplo, joy y surprise a la vez).
- Etiqueta "none" para textos sin carga emocional clara, con umbral propio.
- Etiquetas especificas del corpus EmoTales (affection, bravery) ademas de las emociones basicas compartidas por la familia EmotionHub.
- Umbrales de decision calibrados por etiqueta, consultables y modificables via `card.json`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada: aunque el backbone XLM-R es multilingue, el ajuste fino y la evaluacion se restringen al ingles.

## Casos de uso

- Analisis de literatura y narrativa: el modelo se entreno sobre cuentos populares, por lo que es directamente aplicable a la anotacion emocional de corpus literarios, deteccion de arcos emocionales en relatos y estudios filologicos computacionales.
- Moderacion de contenido en foros y comentarios en ingles: la salida multilabel permite marcar mensajes con carga de anger o disgust para revision humana, usando los umbrales calibrados para ajustar la tasa de falsos positivos.
- Investigacion en psicologia y ciencias sociales: clasificacion de respuestas abiertas o diarios en estudios con corpus en ingles, aprovechando la posibilidad de recuperar probabilidades continuas en lugar de etiquetas discretas.
- Etiquetado asistido de datasets: preanotacion de grandes volumenes de texto en ingles para su posterior revision manual, reduciendo el coste de anotacion en proyectos de NLP emocional.
- Analisis de resenas de producto o servicio: deteccion de emociones combinadas (por ejemplo, sadness y anger en una queja) para enrutar tickets o priorizar casos en sistemas de atencion al cliente.
- Componente en pipelines de analisis de sentimiento mas alla de la polaridad: al separar fear, surprise o affection de la simple positividad/negatividad, complementa clasificadores binarios en dashboards de monitorizacion de marca.
- Experimentacion academica y benchmarking: linea base ligera (0,6 GB, ejecutable en CPU) para comparar con modelos emocionales mas grandes o con enfoques basados en LLM en tareas de clasificacion emocional.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 | 0,300 | Validacion EmoTales (writer), semilla 13 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos emocionales.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,6 GB de pesos, mas activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- En CPU: viable para lotes pequenos; un texto de 256 tokens se procesa en decenas de milisegundos en CPU moderna.
- GPU recomendadas: cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) o profesional (A100, H100) sin necesidad de memoria alta; el modelo no aprovecha GPU de gama alta por su tamano.
- Cabe holgadamente en GPUs de consumo, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference (tag endpoints_compatible), y servidores de inferencia genericos; la conversion a GGUF para llama.cpp u Ollama es posible pero no esta publicada oficialmente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-emotales-writer | 278 M | 512 | Clasificacion emocional multilabel (9 etiquetas, en) | CC BY 4.0 | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificacion emocional multiclase (7 etiquetas, en) | MIT (segun model card publica) | Hugging Face |
| bhadresh-savani/bert-base-uncased-emotion | ~110 M | 512 | Clasificacion emocional multiclase (6 etiquetas, en) | Apache 2.0 (segun model card publica) | Hugging Face |

La comparacion numerica de rendimiento entre estos modelos no esta disponible en la informacion proporcionada; los datos de licencia y tamano de los alternativos proceden de sus fichas publicas y deben verificarse antes de uso comercial.

## Limitaciones y advertencias

- Rendimiento bajo en validacion (macro-F1 0,300): no es adecuado como unico sistema de decision en produccion sin revision humana.
- Entrenado sobre un unico corpus de cuentos populares; puede generalizar mal a dominios como redes sociales, texto tecnico o conversaciones.
- Solo idioma ingles pese al backbone multilingue de XLM-R; el uso en otros idiomas no esta validado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la clasificacion, especialmente en etiquetas raras (affection, bravery).
- Sesgos potenciales derivados del corpus EmoTales (narrativa folklorica occidental, epoca y convenciones literarias concretas) que pueden trasladarse a las predicciones.
- Los umbrales por etiqueta estan calibrados sobre el conjunto de validacion de EmoTales; en otros dominios conviene recalibrarlos.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es obligatorio citar los trabajos de los corpus de entrenamiento indicados por el autor.
- El modelo fue publicado en 2026 y cuenta con solo 2 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente.
- No debe interpretarse la salida como diagnostico psicologico ni como sustituto de evaluacion clinica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-emotales-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Plataforma del grupo: https://www.emotionanalysis.de/
- Paper del corpus EmoTales: Francisco, V., Hervás, R., Peinado, F., Gervás, P. (2012). EmoTales: Creating a Corpus of Folk Tales with Emotional Annotations. Language Resources and Evaluation 46(3).
