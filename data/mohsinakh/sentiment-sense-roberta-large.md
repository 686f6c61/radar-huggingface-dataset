# mohsinakh/sentiment-sense-roberta-large

## Resumen

Sentiment Sense RoBERTa large es un modelo de clasificacion de sentimiento en tres clases (negativo, neutro y positivo) para textos cortos en ingles como comentarios, publicaciones y resenas. Lo desarrolla el usuario de Hugging Face mohsinakh y se obtiene por ajuste fino del checkpoint twitter-roberta-large-2022-154m de Cardiff NLP, con 355.362.819 parametros de pesos completos segun los metadatos del Hub.

Su interes practico esta en que anade una clase neutra que los clasificadores binarios de sentimiento no cubren, y en que combina datos supervisados de SST-2, IMDB, Yelp, Amazon, TweetEval, GoEmotions y DynaSent con un paso de entrenamiento sobre comentarios no etiquetados de YouTube y Reddit. El autor reporta mejoras amplias frente a modelos base en resenas y en Reddit, y un rendimiento comparable al modelo publico de tweets de Cardiff NLP en comentarios de YouTube y Digg. El repositorio ocupa 1,4 GB, es de acceso libre bajo CC BY 4.0 y se publica en formato safetensors para su uso con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder, fine-tuning para clasificacion) |
| Parametros totales | 355.362.819 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens en el ejemplo del pipeline (truncamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `cardiffnlp/twitter-roberta-large-2022-154m`, un encoder RoBERTa large preentrenado por Cardiff NLP sobre 154 millones de tweets. Sobre esa base se realiza un ajuste fino de clasificacion de secuencias en tres clases. El proceso, segun la model card, se estructura en dos fases: primero un ajuste fino supervisado con 213.100 textos etiquetados, y despues una fase en la que el modelo se entrena para copiar la media de sus propias salidas y las del modelo publico `twitter-roberta-base-sentiment-latest` sobre 110.000 comentarios sin etiquetar de YouTube y Reddit y 70.000 textos etiquetados. La seleccion de modelos se hizo unicamente con datos de desarrollo.

Los conjuntos de datos empleados son stanfordnlp/sst2, stanfordnlp/imdb, fancyzhx/yelp_polarity, fancyzhx/amazon_polarity, cardiffnlp/tweet_eval, google-research-datasets/go_emotions y tasksource/dynasent. Los comentarios sin etiquetar proceden de `youtube-comment-sentiment` (CC BY-SA 4.0) y `reddit_top_comments`. La model card indica que el codigo, la preparacion de datos y todas las puntuaciones estan en `github.com/mohsinakh/roberta-base-sst2-sentiment`.

## Capacidades

- Clasificacion de texto en tres clases: negativo, neutro y positivo.
- Deteccion de sentimiento en comentarios de plataformas sociales (YouTube, Digg, Reddit), tweets, resenas de productos y resenas de peliculas.
- Manejo de texto corto con convenciones de preprocesado especificas: los enlaces se representan como `http` y los nombres de usuario como `@user`.
- Salida con puntuacion de confianza por clase, util para filtrar textos de baja confianza.
- Procesamiento por lotes mediante el pipeline `text-classification` de transformers con `truncation=True` y `max_length=256`.
- Compatible con text-embeddings-inference y endpoints compatibles, segun los tags del Hub.
- Idioma unico: ingles.

## Casos de uso

- Moderacion de comentarios en plataformas sociales: clasificar comentarios de YouTube o Reddit en negativo, neutro o positivo para priorizar revision humana, con la ventaja de contar con una clase neutra que evita forzar el sentimiento en mensajes informativos.
- Analisis de resenas de comercio electronico: procesar resenas de Amazon o Yelp para obtener la distribucion de polaridad por producto; el autor reporta entre el 96,9 % y el 97,0 % de exactitud en esos dominios.
- Monitorizacion de marca en redes sociales: agregar el sentimiento de menciones de Twitter mediante el pipeline de clasificacion, con truncamiento a 256 tokens.
- Analisis de encuestas y formularios abiertos: clasificar respuestas de texto corto en tres polaridades para tabular rapidamente opiniones de clientes o empleados.
- Enrutado de incidencias de soporte: usar la probabilidad de cada clase para dirigir tickets negativos a colas prioritarias y neutros a soporte general.
- Filtrado de conjuntos de datos para investigacion: etiquetar de forma masiva corpus en ingles con tres clases y usar la confianza de la salida para quedarse solo con los ejemplos fiables (la model card reporta entre el 89,5 % y el 99,6 % de exactitud en los textos contestados con al menos un 90 % de confianza).
- Analisis de comentarios de YouTube sobre videos concretos: el modelo esta entrenado con comentarios de esa plataforma y obtiene 73,7 % de exactitud en el conjunto de prueba, con 73,8 % del modelo publico de tweets como referencia.

## Benchmarks y rendimiento

Exactitud en tres clases (porcentaje), segun la model card. "Original" es `roberta-base-sst2-sentiment`, que no tiene clase neutra; "Public tweet model" es `cardiffnlp/twitter-roberta-base-sentiment-latest`.

| Conjunto de prueba | Textos | Original | Public tweet model | Este modelo |
|---|---|---|---|---|
| Comentarios de YouTube | 3.406 | 58,3 | 73,8 | 73,7 |
| Comentarios de Digg | 1.077 | 58,6 | 67,8 | 66,9 |
| Segundo conjunto de tweets | 3.534 | 50,6 | 71,3 | 71,5 |
| Tweets (TweetEval) | 3.000 | 42,6 | 72,0 | 72,5 |
| Reddit (anotadores de acuerdo) | 1.241 | 64,6 | 82,0 | 88,5 |
| DynaSent | 4.320 | 45,8 | 65,2 | 84,4 |
| SST-2 | 872 | 83,7 | 71,2 | 95,3 |
| IMDB | 1.000 | 80,4 | 68,7 | 95,2 |
| Yelp | 1.000 | 87,4 | 81,3 | 97,0 |
| Amazon | 1.000 | 85,2 | 88,7 | 96,9 |

Exactitud en los textos donde el modelo tiene al menos un 90 % de confianza:

| Conjunto de prueba | Exactitud | Porcentaje de textos contestados |
|---|---|---|
| Comentarios de YouTube | 92,3 | 45 % |
| Comentarios de Digg | 93,1 | 23 % |
| Segundo conjunto de tweets | 89,5 | 40 % |
| Tweets (TweetEval) | 92,8 | 21 % |
| Reddit (anotadores de acuerdo) | 98,9 | 51 % |
| DynaSent | 96,5 | 41 % |
| SST-2 | 99,0 | 67 % |
| IMDB | 98,9 | 63 % |
| Yelp | 99,0 | 82 % |
| Amazon | 99,6 | 82 % |

Las puntuaciones declaradas provienen de una unica ejecucion con una unica semilla, sin intervalos de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,4 GB de pesos, mas memoria de activaciones y buffers; cabe en GPUs de consumo con 4 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequenos en fp32; el modelo puede ejecutarse en CPU para volumentes moderados.
- Cabe en GPU de consumo: si, por ejemplo RTX 3060, RTX 4060, RTX 4090 o superiores; tambien en GPUs integradas con suficiente memoria compartida, aunque con menor throughput.
- Opciones de despliegue: pipeline de transformers, text-embeddings-inference (segun los tags del Hub), endpoints compatibles; el modelo tiene 355 millones de parametros y no mueve rutinas de decodificacion generativa, por lo que no necesita vLLM ni llama.cpp.
- Latencia y throughput: no disponibles. En la model card solo se da una referencia de 256 tokens como longitud maxima de entrada en el ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Exactitud reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mohsinakh/sentiment-sense-roberta-large | 355 M | 3 (neg, neu, pos) | Ver tabla de benchmarks | CC BY 4.0 | Hugging Face, transformers |
| cardiffnlp/twitter-roberta-base-sentiment-latest | Tamano base (no disponible) | 3 | 71,2 en SST-2; 73,8 en YouTube; 82,0 en Reddit | CC BY 4.0 | Hugging Face |
| mohsinakh/roberta-base-sst2-sentiment | Tamano base (no disponible) | 2 (sin neutro) | 83,7 en SST-2; 80,4 en IMDB | no disponible en la informacion | Hugging Face |
| cardiffnlp/twitter-roberta-large-2022-154m | 355 M (no confirmado en la informacion) | Modelo base | No aplica | MIT | Hugging Face |

## Limitaciones y advertencias

- La clase neutra es la parte dificil: la model card indica que las personas suelen discrepar sobre ella y que las puntuaciones de tres clases en comentarios reales se quedan entre el 67 % y el 74 %.
- El modelo publico de tweets de Cardiff NLP iguala o supera ligeramente a este modelo en YouTube (73,8 frente a 73,7) y en Digg (67,8 frente a 66,9), fuentes para las que este modelo no recibio etiquetas durante el entrenamiento.
- Las diferencias de alrededor de un punto entre modelos pueden deberse al azar: se trata de una unica ejecucion con una unica semilla.
- Solo ingles y textos cortos; los textos largos se recortan al principio y al final en las puntuaciones reportadas.
- Algunos datos de entrenamiento tienen condiciones desconocidas o restrictivas (la model card cita Yelp y TweetEval); conviene revisarlas antes de un uso comercial.
- Aunque la licencia del modelo es CC BY 4.0, el uso real exige comprobar las licencias de los conjuntos de datos de entrenamiento, algunos con condiciones no especificadas.
- Es un modelo de clasificacion de tres polaridades, no un generador: no responde preguntas ni produce justificaciones del sentimiento asignado.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si el de clasificaciones erroneas en textos sarcasticos, con negaciones complejas o dominios fuera de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohsinakh/sentiment-sense-roberta-large
- Modelo base: https://huggingface.co/cardiffnlp/twitter-roberta-large-2022-154m
- Modelo publico de tweets: https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest
- Modelo original comparado: https://huggingface.co/mohsinakh/roberta-base-sst2-sentiment
- Repositorio con codigo y datos: https://github.com/mohsinakh/roberta-base-sst2-sentiment
- Dataset de comentarios sin etiquetar: https://huggingface.co/datasets/AmaanP314/youtube-comment-sentiment
- Dataset de comentarios de Reddit: https://huggingface.co/datasets/cowWhySo/reddit_top_comments
