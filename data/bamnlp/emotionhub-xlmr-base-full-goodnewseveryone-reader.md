# bamnlp/emotionhub-xlmr-base-full-goodnewseveryone-reader

## Resumen

El modelo `emotionhub-xlmr-base-full-goodnewseveryone-reader` es un clasificador de emociones multietiqueta desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se construye mediante fine-tuning del encoder multilingue `FacebookAI/xlm-roberta-base` sobre el corpus GoodNewsEveryone (Bostan, Kim y Klinger, 2020), un conjunto de titulares de noticias anotados con emociones, roles semanticos y percepcion del lector. El resultado es un modelo de 278 millones de parametros que, dado un texto en ingles, devuelve una probabilidad independiente por cada una de las doce etiquetas emocionales definidas.

La particularidad del modelo es que utiliza la totalidad de etiquetas del corpus, combinando las etiquetas compartidas del ecosistema emotionanalysis.de (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none) con las etiquetas propias del corpus GoodNewsEveryone que no tienen equivalente en el conjunto comun (love including like, positive anticipation including optimism, pride). Cada etiqueta cuenta con un umbral de decision ajustado de forma independiente, lo que permite un comportamiento calibrado por clase en lugar de un simple argmax.

Es relevante para tareas de analisis emocional fino en dominios periodisticos y de opinion, donde la presencia simultanea de varias emociones es habitual. Su tamano moderado y su formato safetensors en float16 lo hacen desplegable en infraestructura modesta, aunque su rendimiento medido (macro-F1 de validacion de 0,133) advierte de que se trata de un modelo experimental mas que de un clasificador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multietiqueta |
| Parametros totales | 278.052.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-RoBERTa base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | pesos publicados en float16; cuantizaciones adicionales (int8, GGUF) no disponibles en el repo |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, love including like, positive anticipation including optimism, pride |
| Umbrales ajustados | anger 0.30, disgust 0.10, fear 0.50, joy 0.15, sadness 0.15, surprise 0.10, shame_guilt 0.50, trust 0.50, none 0.50, love including like 0.50, positive anticipation including optimism 0.50, pride 0.50 |
| Tamano del repositorio | 0.6 GB |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un encoder transformer de tipo RoBERTa entrenado de forma multilingue sobre 100 idiomas, al que se anade una cabeza de clasificacion con una salida por etiqueta. La clasificacion es multietiqueta: se aplica una sigmoide sobre los logits para obtener una probabilidad independiente por emocion, en lugar de una softmax que fuerce exclusividad mutua. Un texto se etiqueta con todas las emociones cuya probabilidad supera su umbral especifico; si ninguna lo supera, se devuelve la mas probable.

El ajuste fino se realizo sobre el corpus GoodNewsEveryone (Bostan, Kim y Klinger, 2020), presentado en LREC, compuesto por titulares de noticias en ingles anotados con emociones, roles semanticos y percepcion del lector. La model card indica que el entrenamiento se ejecuto con la semilla 13 y que los datos se tomaron en el formato unificado de emotionanalysis.de. No se documentan en la informacion disponible el numero de pasos, la tasa de aprendizaje, el numero de epocas ni si se aplicaron tecnicas de regularizacion o RLHF/DPO (poco habituales en clasificadores de este tipo). Los umbrales por etiqueta fueron ajustados y se distribuyen en el fichero `card.json` del repositorio.

## Capacidades

- Clasificacion de emociones multietiqueta en textos en ingles, con una probabilidad por etiqueta.
- Deteccion simultanea de emociones coexistentes (por ejemplo, joy y trust, o anger y disgust) gracias al esquema sigmoide.
- Etiquetado de emociones compuestas: love including like y positive anticipation including optimism agrupan matices afines.
- Gestion de la clase `none` para textos sin carga emocional clara.
- Umbrales por clase preajustados, que permiten operar sin recalibracion manual.
- Aplicable a titulares, frases cortas y parrafos breves dentro de la ventana de 512 tokens.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de vision, audio ni generacion de texto.
- Capacidad multilingue limitada en la practica al ingles, pese a la base XLM-R.

## Casos de uso

- Monitorizacion de medios: clasificar titulares de noticias en tiempo real para medir la tonalidad emocional de la cobertura de un tema, aprovechando que el corpus de entrenamiento son precisamente titulares periodisticos.
- Analisis de reputacion de marca: procesar menciones y titulares sobre una empresa para detectar combinaciones de anger, disgust o trust y priorizar alertas de crisis.
- Investigacion en psicologia y comunicacion: etiquetar corpus de noticias con las doce emociones para estudios cuantitativos sobre percepcion del lector, dado que el modelo replica el esquema de anotacion de GoodNewsEveryone.
- Filtrado de contenido en comunidades: marcar comentarios o titulares con alta probabilidad de anger o disgust para revision humana en foros moderados.
- Enriquecimiento de datasets: preetiquetar grandes volumenes de texto en ingles como paso previo a una anotacion humana, reduciendo el coste de arranque de proyectos de anotacion emocional.
- Analisis de sentimiento fino en encuestas abiertas: sustituir clasificadores positivo/negativo por un desglose emocional que distinga, por ejemplo, surprise de joy en respuestas de usuarios.
- Senal auxiliar en sistemas de recomendacion de noticias: incorporar la carga emocional del titular como feature adicional para modelar el interes del lector.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0,133 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con otros clasificadores de emociones. El unico dato de rendimiento reportado es el macro-F1 de validacion de 0,133, que debe interpretarse con cautela: un valor bajo en macro-F1 sobre doce etiquetas refleja en parte el desbalance extremo del corpus y la dificultad de las clases minoritarias, no necesariamente un fallo total del modelo, pero en cualquier caso indica un rendimiento limitado.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: en torno a 0,6 GB para los pesos, mas activaciones y overhead; menos de 2 GB en la practica para lotes pequenos.
- VRAM estimada en float32: aproximadamente 1,1 GB solo para pesos.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para volumenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes con baja latencia.
- Opciones de despliegue: transformers (referencia), Text Embeddings Inference (el repo esta marcado como compatible con endpoints), ONNX Runtime y servidores de inferencia basados en transformers. No se distribuyen pesos GGUF, por lo que llama.cpp y Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-goodnewseveryone-reader | 278 M | 512 | Clasificacion emocional multietiqueta (12 etiquetas) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Encoder multilingue generico | MIT | Hugging Face |
| bamnlp/emotionhub-xlmr-base-* (otras variantes del proyecto) | 278 M | 512 | Clasificacion emocional sobre otros corpus | no disponible | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificacion emocional de 7 clases (single-label) | MIT | Hugging Face |

La comparacion con `j-hartmann/emotion-english-distilroberta-base` es la mas directa en tarea: aquel modelo usa DistilRoBERTa con siete emociones en esquema de clase unica, mientras que este usa XLM-R base con doce etiquetas en esquema multietiqueta y umbrales ajustados. No hay datos publicados que permitan comparar el rendimiento de ambos de forma directa. Las cifras de las otras variantes de emotionhub no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo medido: macro-F1 de validacion de 0,133, lo que sugiere escasa fiabilidad global, especialmente en clases minoritarias.
- Entrenado exclusivamente con titulares de noticias en ingles; el dominio y el registro condicionan fuertemente su comportamiento fuera de ese tipo de texto.
- Solo soporta ingles de forma efectiva, pese a heredar el encoder multilingue XLM-R.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion, agravado por umbrales muy bajos en algunas clases (disgust 0.10, surprise 0.10, joy 0.15).
- Los umbrales estan ajustados sobre el conjunto de validacion del corpus; pueden no transferirse a otros dominios sin recalibracion.
- La clase `none` y las etiquetas compuestas (love including like, positive anticipation including optimism) agrupan matices que el modelo no distingue internamente.
- Sesgos potenciales derivados del corpus de noticias: sobrerrepresentacion de ciertos temas y estilos editoriales, y posible sesgo de genero, nacionalidad o ideologia presente en los titulares originales.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero exige citar los papers de los corpus de entrenamiento (GoodNewsEveryone, LREC 2020).
- No apto como unico criterio en decisiones sensibles (moderacion automatica sin revision humana, diagnostico, evaluacion de personas).
- Repositorio con muy baja adopcion (14 descargas, 0 likes) y sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-goodnewseveryone-reader
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets del proyecto (GoodNewsEveryone, formato unificado): https://www.emotionanalysis.de/datasets/#goodnewseveryone@reader
- Paper del corpus GoodNewsEveryone (LREC 2020): https://aclanthology.org/2020.lrec-1.194/
