# bamnlp/emotionhub-deberta-v3-base-ssec-not-specified

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-ssec-not-specified` es un clasificador de emociones de tipo multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado dentro del proyecto EmotionHub, accesible a traves de emotionanalysis.de. Se construye mediante fine-tuning del modelo encoder `microsoft/deberta-v3-base` sobre el corpus SSEC (Stance and Sentiment Emotion Corpus), anotado con emociones finas segun el trabajo de Schuff et al. (2017) presentado en WASSA.

El modelo resuelve una tarea de clasificacion de texto en ingles: dado un texto, devuelve una probabilidad independiente por cada una de ocho etiquetas (anger, disgust, fear, joy, sadness, surprise, trust y none) mediante una sigmoide sobre los logits. A diferencia de un clasificador softmax de clase unica, permite que un mismo texto active varias emociones simultaneamente, lo que se ajusta mejor a la anotacion psicologica real de textos con emociones mixtas.

Con 184,4 millones de parametros y un repositorio de 0,4 GB, es un modelo compacto orientado a inferencia economica en CPU o GPU de gama baja. Su relevancia practica esta en el analisis de sentimiento fino y la monitorizacion emocional de textos, tareas donde un encoder pequeno y rapido puede ser preferible a un LLM generativo. El modelo se distribuye bajo licencia CC BY 4.0 y esta etiquetado como compatible con Text Embeddings Inference y endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3), clasificacion multi-etiqueta con cabeza sigmoide |
| Parametros totales | 184.428.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo arquitectonico de DeBERTa-v3-base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | pesos publicados en float16; cuantizacion adicional no especificada (compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Modelo base | microsoft/deberta-v3-base |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, trust, none |
| Umbrales ajustados | anger 0.75, disgust 0.15, fear 0.35, joy 0.65, sadness 0.80, surprise 0.90, trust 0.55, none 0.15 |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

La arquitectura es un encoder DeBERTa-v3-base, que introduce atención desacoplada (disentangled attention) entre contenido y posicion, ademas de una variante mejorada de embedding posicional y una inicializacion type-aware. Sobre la salida del encoder se anade una cabeza de clasificacion lineal con ocho salidas, una por emocion, y se aplica una sigmoide independiente a cada logit para obtener probabilidades multi-etiqueta. El modelo se publica con pesos en float16.

El fine-tuning se realizo sobre el corpus SSEC (Schuff, Barnes, Mohme, Pado y Klinger, 2017), un conjunto de anotacion de emociones finas sobre un corpus de deteccion de stance y sentimiento. La model card indica que el entrenamiento se ejecuto con semilla 13 y reporta un macro-F1 de validacion de 0,584. No se detalla en la informacion disponible el numero de ejemplos de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador de este tipo). Los umbrales por etiqueta estan ajustados y se almacenan en el fichero `card.json` del repositorio, lo que permite reproducir el criterio de decision del autor.

## Capacidades

- Clasificacion multi-etiqueta de emociones en ingles: devuelve una probabilidad independiente por cada una de las ocho etiquetas.
- Deteccion de emociones mixtas: varias etiquetas pueden superar su umbral simultaneamente en un mismo texto.
- Decision con umbrales ajustados por clase, con fallback a la etiqueta mas probable si ninguna supera su umbral.
- Procesamiento por lotes (batching) con padding y truncation mediante el tokenizer de transformers.
- Inferencia rapida y de bajo coste al ser un encoder de 184 M de parametros.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un clasificador discriminativo, no un modelo generativo.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.

## Casos de uso

- Monitorizacion de sentimiento fino en redes sociales: clasificar publicaciones en ingles en las ocho emociones para detectar picos de anger o fear durante eventos concretos, usando los umbrales ajustados para controlar falsos positivos.
- Analisis de resenas de producto o servicio: identificar emociones mixtas (por ejemplo, joy y trust junto a sadness) en comentarios de clientes para enriquecer metricas de satisfaccion mas alla de la polaridad positiva/negativa.
- Moderacion de comunidades: priorizar mensajes con alta probabilidad de anger o disgust para revision humana, aprovechando el bajo coste de inferencia del encoder para procesar grandes volumenes.
- Investigacion en psicologia computacional: etiquetar corpus en ingles con emociones finas para estudios de validacion o para generar variables dependientes en experimentos, citando los papers del corpus SSEC segun exige la licencia.
- Enriquecimiento de pipelines de analitica de texto: anadir columnas de probabilidad emocional a datos de encuestas abiertas o tickets de soporte antes de un analisis agregado.
- Filtrado previo en sistemas de recomendacion o busqueda: usar la emocion detectada como senal adicional de ranking o de personalizacion de contenido.
- Deteccion de riesgo en foros: marcar textos con alta sadness o fear para derivar a protocolos de atencion, siempre con supervision humana dado el caracter probabilistico del modelo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion (SSEC) | 0,584 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos alternativos. El unico dato de rendimiento reportado por el autor es el macro-F1 de validacion sobre el corpus SSEC.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-1 GB en float16 para los pesos; en la practica, con activaciones y batching, cabe holgadamente en 2-4 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el tag `text-embeddings-inference` lo indica), endpoints de Hugging Face (tag `endpoints_compatible`) y exportacion a ONNX o cuantizacion adicional si se requiere.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-ssec-not-specified | 184,4 M | 512 tokens | Clasificacion multi-etiqueta de 8 emociones | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base (base sin fine-tuning) | 184,4 M | 512 tokens | Modelo encoder generico | MIT | Hugging Face |
| Clasificadores de emociones tipo GoEmotions (BERT/RoBERTa fine-tuned) | 110-125 M tipicamente | 512 tokens | Clasificacion multi-etiqueta (27 emociones GoEmotions) | variable (MIT/Apache en muchos casos) | Hugging Face |

La comparativa se limita a alternativas genericas de la misma familia y tamano; no se dispone de datos de rendimiento de esos modelos en la informacion proporcionada para establecer una comparacion numerica rigurosa. La diferencia principal frente a los clasificadores GoEmotions es el esquema de etiquetas: ocho emociones del corpus SSEC frente a las 27 de GoEmotions, lo que hace a este modelo mas adecuado para tareas con esquemas emocionales reducidos.

## Limitaciones y advertencias

- Solo soporta ingles; cualquier texto en otro idioma producira predicciones poco fiables.
- El macro-F1 de validacion de 0,584 es moderado: se esperan errores frecuentes en clases minoritarias o ambiguas, especialmente disgust y fear, que tienen umbrales muy distintos.
- Los umbrales estan ajustados para el corpus SSEC; pueden no transferirse bien a dominios distintos (redes sociales, soporte tecnico, literatura) sin recalibracion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos: el modelo asigna probabilidades y puede marcar emociones ausentes o no detectar emociones presentes.
- Sesgos potenciales derivados del corpus de entrenamiento (SSEC, dominio de stance y sentimiento), no documentados en la informacion disponible.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es obligatorio citar los papers de los corpus de entrenamiento segun indica la model card.
- El modelo se publica con pesos en float16; si se requiere precision completa o cuantizacion adicional, debe convertirse manualmente.
- No es un modelo generativo: no debe usarse para generar texto, razonar ni mantener conversaciones.
- El campo `not-specified` en el nombre sugiere que la configuracion de entrenamiento no esta completamente detallada en la model card; conviene validar el comportamiento en el dominio objetivo antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-ssec-not-specified
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto EmotionHub: https://www.emotionanalysis.de/
- Paper del corpus SSEC: Schuff, Barnes, Mohme, Pado, Klinger (2017). Annotation, Modelling and Analysis of Fine-Grained Emotions on a Stance and Sentiment Detection Corpus. WASSA.
