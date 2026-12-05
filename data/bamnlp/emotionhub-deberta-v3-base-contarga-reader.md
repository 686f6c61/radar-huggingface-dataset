# bamnlp/emotionhub-deberta-v3-base-contarga-reader

## Resumen

ContArgA (reader) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado en el Hub bajo el identificador `bamnlp/emotionhub-deberta-v3-base-contarga-reader`. Se construye mediante fine-tuning del modelo base `microsoft/deberta-v3-base` sobre el corpus ContArgA, un conjunto de datos anotado para el marco *Contextualized Argument Appraisal*. El modelo asigna, para un texto de entrada, una probabilidad independiente a cada una de ocho emociones (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust) mediante una activacion sigmoide sobre los logits.

La relevancia del modelo reside en su enfoque multi-etiqueta con umbrales ajustados por clase, lo que permite detectar emociones co-ocurrentes en lugar de forzar una unica etiqueta. El modelo tiene 184,4 millones de parametros, se distribuye en float16 y esta pensado para el analisis de emociones en ingles, con un rendimiento declarado de macro-F1 de 0,497 en validacion.

Con solo 3 descargas y creado en noviembre de 2026, se trata de un modelo de investigacion reciente, orientado a tareas de analisis emocional en textos argumentativos y contextos de persuasion. No debe confundirse con un modelo generativo: es un encoder de clasificacion, por lo que su uso se limita a la inferencia de etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 184.428.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncacion usada en el ejemplo de la model card; maxima del modelo base no especificada) |
| Tipos de cuantizacion | no disponible (pesos en float16) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `microsoft/deberta-v3-base`, un transformer encoder con mejoras en el mecanismo de atencion desenredada (disentangled attention) y embeddings de posicion relativos. Sobre la representacion del token de clasificacion se anade una cabeza lineal que produce ocho logits, uno por emocion, y se aplica una sigmoide para obtener probabilidades independientes por clase. El modelo se distribuye en float16.

El entrenamiento se realizo sobre el corpus ContArgA (Greschner, Weber y Klinger, 2026, LREC), con semilla 13. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador). La innovacion principal es el uso de umbrales por emocion ajustados (anger 0,30; disgust 0,15; fear 0,15; joy 0,15; sadness 0,35; surprise 0,25; shame_guilt 0,25; trust 0,20), que permiten calibrar la sensibilidad de cada etiqueta de forma independiente.

## Capacidades

- Clasificacion multi-etiqueta de emociones: devuelve una probabilidad por cada una de las ocho emociones.
- Deteccion de emociones co-ocurrentes gracias a la activacion sigmoide independiente por clase.
- Prediccion con umbrales ajustados por emocion y fallback a la emocion mas probable si ninguna supera su umbral.
- Analisis de textos en ingles, orientado a discurso argumentativo y contextos de persuasion.
- No soporta tool calling ni function calling (es un modelo de clasificacion, no generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Analisis de sentimiento emocional en resenas y comentarios: el modelo puede procesar lotes de textos en ingles y devolver las emociones presentes, util para monitorizar la percepcion de productos o servicios.
- Moderacion de comunidades: deteccion de emociones como anger o disgust en comentarios para priorizar revision humana.
- Investigacion en linguistica computacional: analisis de emociones en corpus argumentativos y estudios sobre persuasion, alineado con el marco ContArgA.
- Analisis de encuestas abiertas: clasificacion de respuestas de texto libre para extraer el perfil emocional de los encuestados.
- Monitorizacion de reputacion de marca: seguimiento de la carga emocional en menciones publicas en ingles.
- Sistemas de atencion al cliente: enrutamiento de tickets segun la emocion detectada (por ejemplo, priorizar casos con anger o sadness) para mejorar los tiempos de respuesta.
- Anotacion asistida de datasets: pre-etiquetado de grandes volumenes de texto para su posterior revision por anotadores humanos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validacion) | 0,497 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento proporcionado es el macro-F1 de validacion de 0,497, que debe interpretarse con cautela dado el caracter multi-etiqueta y el desbalance probable entre emociones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16 (pesos de 184 M de parametros), con margen adicional para activaciones y batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060 o superior es mas que suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3050, RTX 4090, etc.) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (TEI), endpoints compatibles; tambien puede exportarse a ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dado el tamano, se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-contarga-reader | 184,4 M | 256 tokens (uso) | Clasificacion multi-etiqueta de emociones (8 clases) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M | 512 tokens | Modelo base (encoder) | MIT | Hugging Face |
| Modelos GoEmotions (p. ej., fine-tunes de RoBERTa) | ~125 M | 512 tokens | Clasificacion multi-etiqueta (27 emociones) | Variable (MIT/Apache-2.0) | Hugging Face |

La comparativa con alternativas especificas de clasificacion emocional multi-etiqueta no esta disponible en la informacion proporcionada. El modelo base DeBERTa-v3-base es el referente directo por arquitectura y tamano, mientras que los fine-tunes sobre GoEmotions ofrecen un mayor numero de clases pero con esquemas de anotacion distintos.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado ni documentado.
- Macro-F1 de validacion de 0,497, lo que indica un rendimiento moderado y posible confusion entre emociones relacionadas (por ejemplo, fear y shame_guilt).
- Los umbrales estan ajustados para el corpus ContArgA y pueden no generalizar bien a otros dominios; se recomienda recalibrar en datos propios.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la clasificacion.
- Sesgos conocidos: no documentados en la informacion disponible; el corpus de entrenamiento puede introducir sesgos de dominio y de anotacion.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar los papers de los corpus de entrenamiento.
- El modelo se distribuye en float16; debe convertirse a float32 para su uso con la API de transformers tal como se muestra en la model card.
- No es un modelo generativo: no puede emplearse para generacion de texto, codigo ni dialogos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-contarga-reader
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Sitio del grupo: https://www.emotionanalysis.de/
- Referencia del corpus: Greschner, Weber, Klinger (2026). Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus. LREC. (sin enlace directo disponible en la informacion proporcionada)
