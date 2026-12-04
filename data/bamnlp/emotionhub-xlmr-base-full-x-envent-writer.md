# bamnlp/emotionhub-xlmr-base-full-x-envent-writer

## Resumen

`emotionhub-xlmr-base-full-x-enVENT-writer` es un clasificador de emociones multi-etiqueta en ingles desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se construye mediante fine-tuning del encoder `FacebookAI/xlm-roberta-base` sobre el corpus x-enVENT (writer), un conjunto de descripciones de eventos con anotaciones de emociones especificas del experimentador, publicado por Troiano, Oberlander, Wegge y Klinger en LREC 2022.

El modelo resuelve una tarea de clasificacion de texto multietiqueta: en lugar de asignar una unica clase, devuelve una probabilidad independiente por cada una de las 11 etiquetas del corpus (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, hope, other). La prediccion final se obtiene aplicando un umbral calibrado por etiqueta sobre la salida sigmoidea, lo que permite que un mismo texto active varias emociones simultaneamente.

Es relevante para investigadores en analisis emocional y NLP afectivo porque ofrece una implementacion reproducible (semilla 13) de un clasificador de emociones sobre un corpus con anotacion de apraisal, con umbrales ajustados publicados en `card.json` y pesos en float16. El modelo es pequeno (278 millones de parametros, ~0,6 GB) y puede ejecutarse en CPU o GPU de consumo, lo que lo hace adecuado para experimentacion local y pipelines de analisis a escala moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multietiqueta |
| Parametros totales | 278.052.107 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 514 tokens (limite de XLM-RoBERTa base); en el ejemplo de uso se trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es un encoder XLM-RoBERTa base (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion, ~278M parametros) al que se anade una cabeza lineal de clasificacion con 11 salidas, una por etiqueta. La funcion de perdida es de tipo sigmoide independiente por etiqueta (multi-label), y la inferencia aplica `sigmoid` sobre los logits para obtener una probabilidad por emocion.

El entrenamiento se realizo mediante fine-tuning sobre el corpus x-enVENT (writer), que contiene descripciones de eventos con anotaciones de emociones y apraisal del experimentador. La model card indica que se uso la semilla 13 y que los pesos se publican en float16. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF/DPO (no aplicables a un clasificador de este tipo). Los umbrales de decision por etiqueta estan calibrados y publicados en `card.json`: anger 0.50, disgust 0.55, fear 0.30, joy 0.85, sadness 0.75, surprise 0.15, shame_guilt 0.70, trust 0.50, none 0.30, hope 0.35, other 0.50.

## Capacidades

- Clasificacion de emociones multi-etiqueta en ingles: devuelve una probabilidad por cada una de las 11 etiquetas (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, hope, other).
- Prediccion con umbrales calibrados por etiqueta, permitiendo activacion simultanea de varias emociones en un mismo texto.
- Fallback a la etiqueta mas probable cuando ninguna supera su umbral.
- Procesamiento de textos cortos y medios (hasta 514 tokens, truncado configurable; el ejemplo usa 256).
- Integracion con la libreria `transformers` mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatible con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No soporta tool calling, function calling, agentes, vision, audio ni modo thinking: es un clasificador, no un modelo generativo.
- Capacidad multilingue limitada al ingles, pese a que el modelo base XLM-RoBERTa es multilingue.

## Casos de uso

- Analisis de sentiment y emociones en resenas de productos: clasificar resenas cortas en ingles para detectar mezclas de emociones (por ejemplo, joy y trust junto con surprise) y priorizar casos con emociones negativas como anger o disgust.
- Monitorizacion de redes sociales: procesar publicaciones en ingles y activar alertas cuando la probabilidad de anger, fear o disgust supere los umbrales calibrados, permitiendo triaje de contenido potencialmente conflictivo.
- Investigacion en NLP afectivo: replicar experimentos sobre x-enVENT con la semilla 13 y los umbrales publicados, sirviendo como baseline reproducible para comparar con otros clasificadores de emociones.
- Analisis de feedback de clientes en soporte tecnico: etiquetar tickets en ingles por emociones para enrutar casos de frustracion (anger, sadness) a agentes especializados.
- Estudios de psicologia y ciencias sociales: anotar descripciones de eventos con emociones especificas del experimentador para analisis estadisticos a escala, dado el bajo coste computacional del modelo.
- Filtrado de contenido en comunidades online: detectar shame_guilt, fear o sadness en mensajes para activar protocolos de moderacion o recursos de apoyo.
- Pipeline de enriquecimiento de datos: generar caracteristicas emocionales multietiqueta para alimentar modelos downstream de recomendacion o segmentacion de usuarios.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0.569 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento reportado es el macro-F1 de validacion de 0.569 sobre el corpus x-enVENT (writer).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (tamano del repo); en float32, alrededor de 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problemas en NVIDIA T4, RTX 3060, RTX 4090, A100 o H100, aunque el modelo es demasiado pequeno para aprovechar GPUs de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (PyTorch), text-embeddings-inference, endpoints compatibles; tambien es posible exportarlo a ONNX o cuantizarlo para CPU, aunque no se documentan cuantizaciones oficiales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en GPU y aceptable en CPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-x-enVENT-writer | 278M | 514 tokens | Clasificacion de emociones multi-etiqueta (11 etiquetas) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278M | 514 tokens | Modelo base multilingue (encoder) | MIT | Hugging Face |
| bamnlp/emotionhub-xlmr-base-full-x-enVENT-reader (variante del mismo proyecto) | no disponible | no disponible | Clasificacion de emociones (perspectiva reader) | no disponible | no disponible |

La comparativa con alternativas de la misma categoria (clasificadores de emociones multi-etiqueta) no esta disponible en la informacion proporcionada. El modelo base XLM-RoBERTa se incluye como referencia arquitectonica, no como competidor directo en la tarea.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles: su rendimiento en otros idiomas, aunque el modelo base sea multilingue, no esta validado.
- Macro-F1 de validacion de 0.569, relativamente modesto; puede tener dificultades con emociones sutiles o textos ambiguos.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de falsos positivos/negativos en la clasificacion, especialmente en etiquetas con umbrales bajos (surprise 0.15, fear 0.30).
- Sesgos potenciales derivados del corpus x-enVENT (descripciones de eventos de un dominio concreto) y de la anotacion subjetiva de emociones; no se documentan analisis de sesgo en la informacion disponible.
- Limitacion de contexto a 514 tokens; textos mas largos se truncan, lo que puede perder informacion emocional relevante.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar los papers de los corpus de entrenamiento segun indica la model card.
- El modelo es un clasificador, no un generador: no soporta instrucciones, tool calling ni razonamiento multi-paso.
- Los umbrales calibrados estan ajustados al corpus de validacion; en dominios distintos puede requerirse recalibracion.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-x-envent-writer
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus: Troiano, Oberlander, Wegge, Klinger (2022). x-enVENT: A Corpus of Event Descriptions with Experiencer-specific Emotion and Appraisal Annotations. LREC.
