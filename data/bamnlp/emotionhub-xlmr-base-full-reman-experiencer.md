# bamnlp/emotionhub-xlmr-base-full-reman-experiencer

## Resumen

REMAN (experiencer) es un clasificador de emociones multi-etiqueta en ingles desarrollado por BamNLP (Universidad de Bamberg) y publicado en el marco del proyecto emotionanalysis.de. Se construye mediante fine-tuning de FacebookAI/xlm-roberta-base, un transformer encoder de 278 millones de parametros, sobre el corpus de anotacion de roles semanticos de emociones de Kim y Klinger (COLING 2018), que distingue quien experimenta la emocion ("experiencer") frente a otros roles. La variante "full" cubre el conjunto completo de etiquetas del corpus.

El modelo resuelve una tarea concreta: dada una frase en ingles, devolver una probabilidad independiente por cada una de las diez etiquetas de emocion (anger, disgust, fear, joy, sadness, surprise, trust, none, anticipation y other emotion). La decision final no usa un umbral universal sino umbrales por etiqueta ajustados durante el desarrollo (por ejemplo, 0.15 para anger y 0.75 para none), lo que permite calibrar la sensibilidad de cada clase de forma asimetrica.

Es relevante para quien necesite un detector de emociones ligero, desplegable en CPU o en GPU de gama baja, con licencia permisiva CC BY 4.0 y compatible con el ecosistema Transformers y con Text Embeddings Inference. Su validacion macro-F1 de 0.417 refleja la dificultad intrinseca de la tarea multi-etiqueta con etiquetas desbalanceadas y un corpus de literatura, por lo que debe tratarse como un componente de senal debil dentro de un pipeline, no como un oraculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 278.051.338 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo posicional de XLM-RoBERTa); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | pesos publicados en float16; compatible con cuantizacion posterior via bitsandbytes u ONNX, no documentada por el autor |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un XLM-RoBERTa base: encoder transformer de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, con vocabulario SentencePiece multilingue. Sobre la representacion del token especial de clasificacion se anade una cabeza lineal con una salida por etiqueta, y la funcion de perdida es sigmoide binaria por clase (multi-label), no softmax. El autor publica los pesos en float16 y un fichero card.json con la lista de etiquetas y los umbrales ajustados, que el codigo de inferencia debe cargar para replicar el comportamiento de decision.

El entrenamiento parte del checkpoint preentrenado FacebookAI/xlm-roberta-base y se afina sobre el corpus REMAN en su variante de rol "experiencer" (Kim y Klinger, 2018), con semilla 13. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de regularizacion adicionales. El resultado reportado es un macro-F1 de validacion de 0.417. No se documenta RLHF, DPO ni ninguna innovacion de decodificacion; es un clasificador discriminativo puro.

## Capacidades

- Clasificacion multi-etiqueta de emociones en ingles con diez clases: anger, disgust, fear, joy, sadness, surprise, trust, none, anticipation y other emotion.
- Salida de probabilidad calibrada por etiqueta mediante sigmoide sobre los logits.
- Umbrales especificos por etiqueta cargables desde card.json, con fallback a la etiqueta mas probable cuando ninguna supera su umbral.
- Procesamiento por lotes con padding y truncation hasta 512 tokens.
- Compatible con la pipeline text-classification de Transformers y con Text Embeddings Inference.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es un encoder de clasificacion, no un modelo generativo.
- Capacidad multilingue limitada al ingles pese a la base XLM-R multilingue; no se ha validado en otros idiomas.

## Casos de uso

- Moderacion de comunidades y foros: clasificar mensajes en ingles para detectar anger, disgust o fear y enrutar contenido sensible a revision humana, aprovechando los umbrales bajos de anger (0.15) para maximizar recall en esa clase.
- Analisis de sentimiento a nivel de emocion en resenas de producto: sustituir un clasificador binario positivo/negativo por un vector de diez probabilidades que permita segmentar opiniones por emocion dominante.
- Monitorizacion de tickets de soporte: etiquetar automaticamente el tono emocional de las incidencias para priorizar clientes con senales de frustracion o disgust.
- Investigacion en linguistica computacional: replicar o comparar el rendimiento de modelos de emociones sobre el corpus REMAN, ya que el checkpoint y los umbrales estan publicados y son reproducibles.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas debiles de emocion sobre grandes volumenes de texto en ingles como paso previo a un etiquetado manual selectivo.
- Deteccion de riesgo en redes sociales: combinar fear y sadness con reglas de negocio para disparar alertas tempranas, siempre con validacion humana dado el macro-F1 moderado.
- Filtrado de contenido en pipelines de datos: descartar o separar documentos con carga emocional alta antes de alimentar modelos generativos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 | 0.417 | Validacion REMAN (experiencer) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a un clasificador de emociones.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0.6 GB en float16 para los pesos; en torno a 1.1 GB en float32. El pico de memoria depende del tamano de lote y de la longitud de secuencia (512 tokens como maximo).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo y solo aportan throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Despliegue en CPU: viable con Transformers, ONNX Runtime o llama.cpp no aplica (no es un modelo generativo); Text Embeddings Inference es la opcion soportada de forma nativa.
- Opciones de despliegue: Transformers con AutoModelForSequenceClassification, Text Embeddings Inference, ONNX Runtime, TorchServe o un endpoint de Hugging Face Inference.
- Latencia y throughput: no disponibles en la informacion proporcionada; para un encoder de este tamano se espera del orden de milisegundos por lote pequeno en GPU y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-reman-experiencer | 278 M | 512 | Emociones multi-etiqueta (10 clases, en) | CC BY 4.0 | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Emociones multi-clase (7 clases, en) | MIT | Hugging Face |
| bhadresh-savani/bert-base-uncased-emotion | ~110 M | 512 | Emociones multi-clase (6 clases, en) | Apache 2.0 | Hugging Face |

Frente a los clasificadores de emociones basados en DistilRoBERTa o BERT, este modelo ofrece mayor numero de parametros y una formulacion multi-etiqueta con umbrales por clase, lo que permite que una misma frase active varias emociones simultaneamente. Como contrapartida, su macro-F1 de 0.417 es inferior al que suelen reportar los clasificadores multi-clase sobre corpus mas limpios, y su licencia CC BY 4.0 exige atribucion. No se dispone de comparaciones directas publicadas por el autor.

## Limitaciones y advertencias

- El macro-F1 de validacion (0.417) es moderado; el modelo produce falsos positivos y negativos frecuentes, especialmente en clases minoritarias.
- Entrenado exclusivamente sobre un corpus de literatura en ingles; el dominio y el registro pueden diferir del texto de produccion (redes sociales, soporte tecnico, lenguaje informal).
- La base XLM-R es multilingue, pero el autor solo declara y valida ingles; el uso en otros idiomas no esta soportado.
- Riesgo de sesgo: el corpus de origen condiciona la distribucion de emociones y los roles anotados; no se documenta ningun analisis de sesgo demografico o cultural.
- La etiqueta "other emotion" y "none" tienen umbrales altos (0.30 y 0.75), lo que puede infrarepresentar emociones no cubiertas por el conjunto compartido.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es obligatorio citar los papers de los corpus de entrenamiento segun indica el autor.
- El modelo no genera texto ni razona; no debe usarse como sustituto de un LLM para tareas de comprension o dialogo.
- Los umbrales estan ajustados sobre el conjunto de validacion del corpus; recalibrarlos si se aplica a un dominio distinto.
- El repositorio tiene un numero muy bajo de descargas y likes, por lo que no hay validacion comunitaria independiente del rendimiento declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-reman-experiencer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Paper del corpus REMAN: Kim, S. y Klinger, R. (2018). Who Feels What and Why? Annotation of a Literature Corpus with Semantic Roles of Emotions. COLING.
