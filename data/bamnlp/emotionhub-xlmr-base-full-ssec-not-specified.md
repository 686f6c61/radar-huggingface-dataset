# bamnlp/emotionhub-xlmr-base-full-ssec-not-specified

## Resumen

EmotionHub XLM-R Base Full SSEC (not-specified) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP, el grupo de procesamiento de lenguaje natural de la Universidad de Bamberg, dentro del proyecto emotionanalysis.de. Se construye mediante fine-tuning del modelo base FacebookAI/xlm-roberta-base (278 millones de parametros) sobre el corpus SSEC (Schuff et al., 2017), un conjunto de anotacion de emociones finas sobre un corpus de deteccion de stance y sentimiento. El modelo asigna una probabilidad independiente a cada una de nueve etiquetas emocionales mediante una activacion sigmoide sobre los logits.

El modelo resuelve el problema de la clasificacion emocional multi-etiqueta en ingles: a diferencia de los clasificadores de etiqueta unica, permite que un mismo texto active varias emociones simultaneamente (por ejemplo, alegria y sorpresa), aplicando umbrales calibrados por etiqueta para decidir la prediccion final. Es relevante para investigadores y desarrolladores que necesitan un componente de analisis emocional ligero, desplegable en CPU o GPU de consumo, integrable en pipelines de transformers y compatible con text-embeddings-inference y endpoints.

Se trata de un modelo de 278 millones de parametros con pesos en float16, ventana de contexto efectiva de 256 tokens (segun el ejemplo de uso de la model card) y licencia CC BY 4.0. Su rendimiento reportado es un macro-F1 de validacion de 0,559, un dato moderado que conviene tener en cuenta antes de usarlo en produccion sin evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 278.050.569 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncacion indicada en el ejemplo de uso de la model card) |
| Tipos de cuantizacion | Pesos en float16; no se especifican otras cuantizaciones oficiales |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, trust, none, anticipation |
| Umbrales por etiqueta | anger 0,60; disgust 0,45; fear 0,75; joy 0,70; sadness 0,90; surprise 0,90; trust 0,75; none 0,20; anticipation 0,65 |
| Macro-F1 de validacion | 0,559 |
| Tamano del repositorio | 0,6 GB |
| Modelo base | FacebookAI/xlm-roberta-base |
| Biblioteca | transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura XLM-RoBERTa base: un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, con vocabulario SentencePiece multilingue. Sobre la representacion del token de clasificacion se anade una cabeza lineal que proyecta a las nueve etiquetas emocionales. La salida se interpreta con una funcion sigmoide, lo que convierte el problema en nueve clasificaciones binarias independientes en lugar de un softmax de etiqueta unica.

El entrenamiento parte de los pesos de FacebookAI/xlm-roberta-base y realiza fine-tuning sobre el corpus SSEC (Schuff, Barnes, Mohme, Pado y Klinger, 2017), un conjunto anotado con emociones finas sobre un corpus de deteccion de stance y sentimiento. La model card indica que el entrenamiento se realizo con semilla 13 y que el modelo se guarda en float16. Las etiquetas corresponden a la union de las etiquetas compartidas de emotionanalysis.de y las etiquetas propias del corpus sin contrapartida en el conjunto compartido. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente a clasificadores de este tipo).

## Capacidades

- Clasificacion de emociones multi-etiqueta en ingles sobre nueve categorias (anger, disgust, fear, joy, sadness, surprise, trust, none, anticipation).
- Asignacion de una probabilidad independiente por etiqueta mediante sigmoide, con umbrales calibrados por etiqueta.
- Prediccion de al menos una etiqueta: si ninguna supera su umbral, se devuelve la mas probable.
- Procesamiento por lotes de textos con padding y truncacion a 256 tokens.
- Integracion con la libreria transformers mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- Capacidades multilingues: no disponibles; el modelo esta entrenado y evaluado solo en ingles pese a partir de un backbone multilingue.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Analisis de sentimiento emocional en redes sociales: el modelo puede procesar lotes de publicaciones en ingles y devolver las emociones activadas por umbral, util para monitorizacion de opinion y deteccion de picos de emociones negativas como anger o fear.
- Moderacion de contenido: clasificar comentarios de usuarios en ingles para identificar emociones como disgust o anger y priorizar la revision humana de los mensajes mas conflictivos.
- Investigacion en linguistica computacional: reproduccion de experimentos sobre el corpus SSEC y comparacion con otros sistemas del ecosistema emotionanalysis.de, gracias a la licencia CC BY 4.0 y a la disponibilidad de los pesos.
- Analisis de resenas de producto o servicio: extraer la mezcla emocional de resenas en ingles (por ejemplo, joy junto con surprise) para enriquecer paneles de experiencia de cliente.
- Etiquetado asistido de datos: usar el modelo como preanotador en un flujo de anotacion humana, reduciendo el esfuerzo inicial en corpus emocionales en ingles.
- Deteccion de emociones en conversaciones de atencion al cliente: procesar transcripciones en ingles por turnos de hasta 256 tokens para detectar frustracion (anger, sadness) y escalar casos criticos.
- Enriquecimiento de pipelines de analitica de texto: integrar el clasificador como paso previo a modelos de resumen o generacion, aportando senal emocional a sistemas de monitorizacion de marca.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion (SSEC) | 0,559 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos. El unico dato de rendimiento reportado es el macro-F1 de validacion sobre el corpus SSEC.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (pesos) mas memoria para activaciones; en la practica cabe en GPUs con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM (RTX 3060, RTX 4090, A100, H100) para inferencia por lotes; el modelo es lo suficientemente pequeno para ejecutarse en CPU con latencia aceptable para lotes moderados.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints de Hugging Face; no se documenta soporte oficial para vLLM, llama.cpp u Ollama (este ultimo no aplica a clasificadores de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables (por ejemplo, otros clasificadores de emociones basados en XLM-R o RoBERTa) que permitan una comparacion cuantitativa fiable. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-ssec-not-specified | 278 M | 256 tokens | CC BY 4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El macro-F1 de validacion de 0,559 es moderado; conviene validar el modelo sobre el dominio concreto de despliegue antes de usarlo en produccion.
- Entrenado exclusivamente en ingles; no se garantiza un comportamiento correcto en otros idiomas pese al backbone multilingue de XLM-R.
- Ventana de contexto de 256 tokens: los textos mas largos se truncan, lo que puede perder informacion emocional relevante.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de falsos positivos y negativos en la clasificacion, especialmente con textos ironicos o sarcasticos.
- Los umbrales estan calibrados para el corpus SSEC; pueden requerir reajuste en otros dominios.
- Sesgos potenciales derivados de los datos de anotacion del corpus SSEC (dominio, epoca y criterios de anotacion); no se documentan analisis de sesgo en la informacion disponible.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar los papers de los corpus de entrenamiento segun indica la model card.
- El modelo no incluye capacidades generativas, de tool calling ni de agentes; su uso esta limitado a clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-ssec-not-specified
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets del proyecto (SSEC): https://www.emotionanalysis.de/datasets/#ssec@not-specified
- Paper del corpus SSEC (Schuff et al., 2017): https://aclanthology.org/W17-5203/
