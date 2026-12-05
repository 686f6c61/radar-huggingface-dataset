# bamnlp/emotionhub-xlmr-base-domain-social-media

## Resumen

EmotionHub XLM-R Base (dominio redes sociales) es un clasificador de emociones multietiqueta desarrollado por BamNLP, el grupo de procesamiento de lenguaje natural de la Universidad de Bamberg, publicado en el marco del proyecto emotionanalysis.de. El modelo parte de FacebookAI/xlm-roberta-base, un transformer encoder de 278 millones de parámetros, y se ha ajustado fino para asignar a un texto una probabilidad independiente por cada una de ocho categorías: anger, disgust, fear, joy, sadness, surprise, trust y none.

El problema que resuelve es concreto: la deteccion de emociones en texto de redes sociales, donde un mismo mensaje puede expresar varias emociones simultaneas y donde los umbrales de decision importan tanto como el propio clasificador. Por eso el modelo no usa softmax sino una sigmoide sobre los logits, con umbrales afinados por clase (por ejemplo, fear 0.90 o surprise 0.40) que se distribuyen en el fichero card.json del repositorio.

Es relevante para quien necesite un componente de analisis emocional ligero, desplegable en CPU o en una GPU modesta, con licencia permisiva CC BY 4.0 y compatible con la infraestructura de Transformers y Text Embeddings Inference. Su alcance es limitado: solo ingles, dominio de redes sociales y un macro-F1 de validacion de 0.547, lo que lo situa como herramienta de senal debil o de preanotacion, no como sistema de decision autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multietiqueta |
| Parametros totales | 278.049.800 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-R base); el ejemplo de la model card trunca a 256 |
| Tipos de cuantizacion | Pesos publicados en float16; cuantizacion int8 y 4-bit posible via bitsandbytes, no documentada por el autor |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, trust, none |
| Umbrales afinados | anger 0.60, disgust 0.50, fear 0.90, joy 0.50, sadness 0.80, surprise 0.40, trust 0.90, none 0.30 |
| Funcion de activacion de salida | Sigmoide independiente por etiqueta |
| Tamano del repositorio | 0.6 GB |
| Libreria | transformers |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

La arquitectura es la de XLM-RoBERTa base: 12 capas de encoder, atencion multi-cabeza completa, 768 dimensiones ocultas y aproximadamente 278 millones de parametros, sobre la que se anade una cabeza lineal de clasificacion con ocho salidas. No hay mecanismos de decodificacion, atencion lineal ni componentes MoE; es un encoder puro de clasificacion. La salida se interpreta con una sigmoide por etiqueta, lo que permite predicciones multietiqueta, y la decision final aplica umbrales especificos por emocion afinados sobre validacion.

El ajuste fino se realizo con semilla 13 sobre dos corpus en formato unificado del proyecto emotionanalysis.de: SSEC (Schuff, Barnes, Mohme, Pado y Klinger, 2017), anotado sobre un corpus de postura y sentimiento, y MMEmo en su variante writer (Khlyzova, Silberer y Klinger, 2022), centrado en la expresion de emociones en redes sociales. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo esperable en un clasificador. El macro-F1 de validacion reportado es 0.547.

## Capacidades

- Clasificacion multietiqueta de emociones en texto: devuelve una probabilidad independiente para cada una de las ocho etiquetas, permitiendo que un texto active varias a la vez.
- Deteccion de ausencia de emocion mediante la etiqueta none, con umbral propio de 0.30.
- Clasificacion de textos de redes sociales en ingles, dominio para el que fue especificamente entrenado.
- Integracion directa con AutoModelForSequenceClassification y AutoTokenizer de Transformers.
- Compatibilidad con Text Embeddings Inference y con endpoints de Hugging Face.
- Umbrales configurables en tiempo de inferencia mediante card.json, lo que permite recalibrar precision y recall por emocion sin reentrenar.
- No soporta tool calling, function calling, razonamiento multi-paso ni generacion de texto: es un modelo discriminativo, no generativo.
- No tiene capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Monitorizacion de reputacion de marca en redes sociales: el modelo etiqueta menciones con emociones como anger o trust, y los umbrales afinados permiten priorizar alertas de alta precision (fear con 0.90) frente a senales mas ruidosas.
- Preanotacion de corpus emocionales para investigacion: sirve como primer paso de etiquetado que anotadores humanos revisan, reduciendo el coste de construir datasets en ingles con esquema de ocho emociones.
- Moderacion asistida de comunidades: deteccion de mensajes con alta probabilidad de anger o disgust para encolar revision humana, usando la salida multietiqueta para distinguir enfado de desagrado.
- Analisis de satisfaccion en encuestas abiertas o tickets de soporte en ingles: agregacion de probabilidades por emocion para construir metricas de tono por periodo o por segmento de cliente.
- Investigacion en psicologia computacional y ciencias sociales: analisis a escala de expresiones emocionales en corpus de redes sociales, con la ventaja de una licencia CC BY 4.0 que facilita la reproducibilidad.
- Filtrado previo en pipelines de datos: descartar o marcar documentos con emociones negativas antes de pasarlos a un modelo generativo mas costoso, reduciendo el volumen de inferencia en el modelo grande.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas debiles de emocion sobre grandes volumenes de texto en ingles como caracteristica adicional para modelos posteriores.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Macro-F1 (validacion) | 0.547 | Unico resultado reportado en la model card |
| F1 por emocion | No disponible | No se publican desgloses por clase |
| Precision y recall por emocion | No disponible | Solo se publican los umbrales, no las metricas derivadas |
| Comparacion con modelos similares | No disponible | No se aportan cifras comparativas |

No se han publicado resultados de benchmarks en la informacion disponible mas alla del macro-F1 de validacion de 0.547.

## Requisitos de hardware

- VRAM estimada en float16: aproximadamente 0.6 GB de pesos, con picos de 1 a 2 GB segun tamano de lote y longitud de secuencia (hasta 512 tokens).
- VRAM estimada en float32: aproximadamente 1.1 GB de pesos, con picos de 2 a 3 GB.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en GPU integradas con suficiente memoria compartida.
- Inferencia en CPU viable para volumenes moderados; el modelo es pequeno para los estandares actuales de encoders.
- Despliegue recomendado: Text Embeddings Inference (soportado oficialmente segun los tags), ademas de transformers con PyTorch, ONNX Runtime y servidores de inferencia compatibles con modelos de clasificacion.
- vLLM y llama.cpp no son la via natural para este modelo: vLLM esta orientado a generacion y llama.cpp requiere conversion a GGUF, no publicada por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-domain-social-media | 278 M | 512 | en | CC BY 4.0 | Macro-F1 de validacion 0.547; umbrales por emocion publicados |
| FacebookAI/xlm-roberta-base | 278 M | 512 | 100 idiomas | MIT | Modelo base sin ajuste emocional; requiere entrenamiento propio |
| Modelos de emocion basados en RoBERTa base (familia GoEmotions) | ~125 M | 512 | en | variable (MIT en el modelo base de Google) | Esquema de 27 emociones; no comparable directamente por taxonomia distinta |
| Modelos de emocion basados en DeBERTa-v3 | ~184 M | 512 | en | variable | Alternativa frecuente en clasificacion de texto; sin cifras comparativas disponibles aqui |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; las filas anteriores describen diferencias de tamano, contexto y licencia, no de rendimiento.

## Limitaciones y advertencias

- Rendimiento modesto: un macro-F1 de validacion de 0.547 indica errores frecuentes, especialmente en clases con menos datos; no es adecuado como unico sistema de decision.
- Solo ingles: no hay soporte multilingue pese a partir de XLM-R, lo que limita su uso en castellano u otros idiomas sin reentrenamiento.
- Dominio restringido: entrenado con corpus de redes sociales (SSEC y MMEmo); su comportamiento en texto formal, legal, medico o tecnico puede degradarse.
- Umbrales especificos del conjunto de validacion: los valores publicados (por ejemplo, fear 0.90) pueden no transferirse a otros dominios y requieren recalibracion.
- Riesgo de falsos negativos por umbrales altos: con fear y trust en 0.90, el modelo solo predice esas emociones con alta confianza, lo que puede infrapredecirlas en textos ambiguos.
- Sesgos no documentados: la model card no analiza sesgos demograficos, culturales ni de genero; los corpus de redes sociales suelen sobrerrepresentar ciertos registros.
- Sin informacion sobre el proceso de anotacion ni sobre el acuerdo entre anotadores, lo que dificulta interpretar el techo de rendimiento.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero exige citar los papers de los corpus de entrenamiento (SSEC y MMEmo) segun indica el autor.
- Sin garantias de produccion: no hay documentacion sobre latencia, estabilidad ni versionado; el repositorio tiene muy pocas descargas y likes, lo que sugiere escasa validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-domain-social-media
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets en formato unificado: https://www.emotionanalysis.de/datasets/
- Paper SSEC (Schuff et al., 2017): https://aclanthology.org/W17-5203/
- Paper MMEmo (Khlyzova et al., 2022): https://aclanthology.org/2022.wassa-1.1/
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
