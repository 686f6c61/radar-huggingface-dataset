# bamnlp/emotionhub-xlmr-base-goodnewseveryone-reader

## Resumen

GoodNewsEveryone (reader) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado dentro del ecosistema EmotionHub en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base FacebookAI/xlm-roberta-base, un transformer encoder de tipo XLM-RoBERTa, sobre el corpus de titulares de noticias GoodNewsEveryone (Bostan, Kim y Klinger, 2020), en su variante de percepción del lector (reader).

El modelo resuelve una tarea concreta: asignar una o varias emociones a un texto corto en inglés. A diferencia de un clasificador de clase única, aplica una sigmoide sobre los logits y compara cada probabilidad con un umbral ajustado por clase, de modo que un mismo texto puede recibir simultáneamente etiquetas como "joy" y "trust", o ninguna si no alcanza ningún umbral.

Es relevante para investigadores y desarrolladores que necesiten análisis emocional granular en titulares y textos periodísticos, con un modelo ligero (278 millones de parámetros, pesos en float16, repositorio de 1,1 GB) que puede ejecutarse en CPU o en GPU de consumo. Su rendimiento es modesto (macro-F1 de validación de 0,279), por lo que debe entenderse como una herramienta de investigación más que como un componente de producción de alta precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) para clasificación de secuencias |
| Parametros totales | 278.050.569 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-RoBERTa); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | Pesos publicados en float16; cuantización adicional no documentada (compatible con text-embeddings-inference y endpoints) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none |
| Umbrales ajustados | anger 0,15; disgust 0,70; fear 0,60; joy 0,20; sadness 0,50; surprise 0,10; shame_guilt 0,25; trust 0,50; none 0,20 |
| Macro-F1 de validación | 0,279 |
| Semilla de entrenamiento | 13 |

## Arquitectura y entrenamiento

El modelo es un XLM-RoBERTa base adaptado a clasificación multi-etiqueta. Sobre el encoder se añade una cabeza de clasificación con una salida por cada una de las nueve etiquetas; la función de activación es una sigmoide independiente por etiqueta, no un softmax, lo que permite que varias emociones estén activas a la vez. Los pesos se distribuyen en float16 y el repositorio incluye un fichero `card.json` con las etiquetas y los umbrales ajustados por clase, que el código de uso debe leer para reproducir el comportamiento previsto.

El entrenamiento se realizó sobre el corpus GoodNewsEveryone en su variante reader, un conjunto de titulares de noticias anotados con emociones, roles semánticos y percepción del lector, descrito en Bostan, Kim y Klinger (2020, LREC). La model card indica una única ejecución con semilla 13 y no detalla el número de tokens, la composición exacta del dataset ni si hubo técnicas de regularización o ajuste adicional más allá del fine-tuning supervisado. No se documenta RLHF ni DPO, algo esperable en un encoder de clasificación.

La innovación práctica del modelo no está en la arquitectura, sino en el esquema de decisión: umbrales por emoción ajustados de forma independiente, con una regla de reserva que asigna la emoción más probable cuando ninguna supera su umbral. Este diseño favorece el recall en emociones poco frecuentes (surprise con umbral 0,10) y lo restringe en otras (disgust con 0,70).

## Capacidades

- Clasificación multi-etiqueta de emociones en texto corto en inglés, con nueve categorías (ocho emociones más la clase "none").
- Salida de una probabilidad independiente por emoción mediante sigmoide, apta para umbralización personalizada.
- Manejo de textos con múltiples emociones simultáneas, algo que los clasificadores de clase única no permiten.
- Procesamiento de titulares y frases cortas, el dominio para el que fue entrenado.
- Integración directa con la librería transformers mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatibilidad declarada con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito: es un encoder de clasificación, no un modelo generativo.
- Capacidad multilingüe limitada: aunque el modelo base XLM-RoBERTa es multilingüe, el ajuste fino se realizó solo con datos en inglés y la model card declara únicamente "en".

## Casos de uso

- Análisis de titulares periodísticos: el modelo se entrenó exactamente sobre titulares de noticias, por lo que es adecuado para medir la carga emocional de portadas y feeds en estudios de comunicación o monitorización de medios.
- Investigación en psicología y ciencias sociales: permite etiquetar corpus de frases cortas con emociones discretas y umbrales configurables, facilitando análisis reproducibles con la semilla y los umbrales documentados.
- Moderación de contenido asistida: como señal complementaria de emociones negativas (anger, disgust, fear) en comentarios breves, siempre con revisión humana dado el bajo macro-F1.
- Monitorización de reputación de marca: clasificación de menciones y reseñas cortas en inglés para detectar picos de "anger" o "disgust" y activar alertas.
- Enriquecimiento de datasets para entrenamiento de otros modelos: generación de etiquetas emocionales débiles (weak labels) sobre grandes volúmenes de texto, que luego se filtran o se corrigen manualmente.
- Análisis de sentimiento fino en atención al cliente: complemento a un clasificador positivo/negativo para distinguir entre frustración (anger), decepción (sadness) o sorpresa (surprise) en mensajes de soporte.
- Investigación lingüística sobre roles semánticos y percepción del lector: el corpus de origen incluye anotaciones de roles, y este modelo sirve como línea base para experimentos de comparación.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Macro-F1 (validación) | 0,279 | Único dato publicado en la model card; semilla 13 |
| MMLU, HumanEval, GSM8K | no disponible | No aplicables a un encoder de clasificación |

No se han publicado resultados de benchmarks adicionales en la información disponible. El macro-F1 de 0,279 es bajo en términos absolutos y sugiere un rendimiento limitado, especialmente en clases con pocos ejemplos o umbrales estrictos.

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, aproximadamente 0,6 GB de pesos más activaciones; en la práctica, menos de 2 GB para lotes pequeños con longitud 256.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para estas GPU.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y superiores.
- Ejecución en CPU viable para volúmenes moderados, dado el tamaño del modelo y la longitud corta de los textos.
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference, endpoints de Hugging Face; también es posible exportarlo a ONNX para inferencia optimizada.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño y la arquitectura, se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-goodnewseveryone-reader | 278 M | 512 | Clasificación multi-etiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingüe, sin cabeza de clasificación | MIT | Hugging Face |
| roberta-base (GoEmotions, variantes comunitarias) | 125 M | 512 | Clasificación de emociones (27 clases en GoEmotions) | MIT (base) / variable según ajuste | Hugging Face |
| bert-base-uncased con cabeza de emoción (varios ajustes) | 110 M | 512 | Clasificación de emociones en inglés | Apache 2.0 (base) | Hugging Face |

La comparación directa con alternativas concretas no está disponible en la información proporcionada: no se han publicado métricas de este modelo frente a otros clasificadores de emociones, y las variantes comunitarias de GoEmotions difieren en número de clases y corpus de entrenamiento. Cualquier comparación de rendimiento requeriría una evaluación propia sobre el mismo conjunto de validación.

## Limitaciones y advertencias

- Rendimiento bajo: un macro-F1 de validación de 0,279 indica que la clasificación es poco fiable, especialmente en clases minoritarias; no debe usarse como único criterio en decisiones automatizadas.
- Sesgos del corpus: entrenado sobre titulares de noticias en inglés, hereda los sesgos temáticos, culturales y de estilo de ese medio y dominio; su comportamiento en otros registros (conversación, redes sociales, textos largos) es incierto.
- Riesgo de falsos positivos y negativos: los umbrales ajustados son específicos del conjunto de validación y pueden no transferirse a otros dominios; la regla de reserva (asignar siempre la emoción más probable) garantiza una etiqueta incluso cuando ninguna es fiable.
- Limitación de idioma: aunque el modelo base es multilingüe, el ajuste se hizo solo en inglés y la model card declara únicamente "en"; el uso en castellano no está validado.
- Limitación de longitud: el contexto máximo es de 512 tokens y el ejemplo de uso trunca a 256; textos más largos pierden información.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar los trabajos de los corpus de entrenamiento (GoodNewsEveryone, Bostan, Kim y Klinger, 2020).
- Sin datos de calibración ni de robustez: no se documentan pruebas de adversarialidad, dominios externos ni evaluación por subgrupos.
- Fecha de creación futura en los metadatos (2026): conviene verificar la vigencia y el mantenimiento del repositorio antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-goodnewseveryone-reader
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Plataforma EmotionHub / emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets de emotionanalysis.de (GoodNewsEveryone reader): https://www.emotionanalysis.de/datasets/#goodnewseveryone@reader
- Paper del corpus: Bostan, Kim y Klinger (2020), GoodNewsEveryone, LREC: https://aclanthology.org/2020.lrec-1.194/
