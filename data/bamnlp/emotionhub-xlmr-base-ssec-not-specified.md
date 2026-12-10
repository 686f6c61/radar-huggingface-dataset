# bamnlp/emotionhub-xlmr-base-ssec-not-specified

## Resumen

EmotionHub XLM-R Base SSEC es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado en Hugging Face dentro del proyecto EmotionHub. Se construye mediante fine-tuning del modelo base FacebookAI/xlm-roberta-base sobre el corpus SSEC (Stance and Sentiment Emotion Corpus), anotado con emociones finas siguiendo la tradicion de Schuff et al. (2017). El modelo resuelve una tarea concreta: asignar una o varias etiquetas emocionales (anger, disgust, fear, joy, sadness, surprise, trust, none) a un texto en ingles, devolviendo una probabilidad independiente por emocion mediante una sigmoid sobre los logits.

Arquitectonicamente es un transformer encoder de tipo XLM-RoBERTa con 278 millones de parametros, cabecera de clasificacion multi-etiqueta y pesos almacenados en float16. La ventana de contexto efectiva en el uso recomendado es de 256 tokens, con truncacion. El modelo esta pensado para inferencia ligera en pipelines de analisis de sentimiento y emociones, y su relevancia actual radica en que forma parte de una familia estandarizada de clasificadores EmotionHub con umbrales calibrados por etiqueta, lo que facilita la reproducibilidad y la comparacion entre corpus.

Es un modelo pequeno, especializado y de licencia permisiva (CC BY 4.0), pero con un rendimiento moderado (macro-F1 de validacion de 0,542) y soporte unicamente para ingles. No es un modelo generativo ni un LLM: no razona, no genera texto y no soporta tool calling. Su valor esta en la clasificacion rapida y barata de emociones en textos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabecera de clasificacion multi-etiqueta |
| Parametros totales | 278.049.800 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens maximos del encoder; uso recomendado con max_length=256 |
| Tipos de cuantizacion | pesos en float16; compatible con cuantizacion estandar de transformers (int8, etc.) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, trust, none |
| Umbrales calibrados | anger 0,55; disgust 0,40; fear 0,70; joy 0,75; sadness 0,50; surprise 0,90; trust 0,90; none 0,10 |
| Macro-F1 de validacion | 0,542 |
| Tamano del repositorio | 0,6 GB |
| Libreria | transformers |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder transformer multilingue preentrenado con enmascaramiento de tokens sobre 100 idiomas. Sobre esa base se anade una cabecera de clasificacion con una salida por emocion y se realiza fine-tuning supervisado sobre el corpus SSEC en su variante "not-specified", con semilla 13. La funcion de perdida es de tipo sigmoid (binary cross-entropy por etiqueta), lo que permite multi-etiqueta: un texto puede activar varias emociones simultaneamente. Los umbrales por etiqueta estan calibrados y se publican en el fichero card.json del repositorio.

El corpus de entrenamiento es SSEC (Schuff, Barnes, Mohme, Pado y Klinger, 2017), un conjunto anotado con emociones finas sobre un corpus de deteccion de stance y sentimiento, disponible en formato unificado en emotionanalysis.de. No se documentan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un clasificador). Tampoco se describe ninguna innovacion tecnica adicional mas alla del esquema estandar de fine-tuning con umbrales ajustados.

## Capacidades

- Clasificacion multi-etiqueta de emociones en texto en ingles: devuelve una probabilidad independiente por cada una de las ocho etiquetas.
- Deteccion de emociones finas (anger, disgust, fear, joy, sadness, surprise, trust) mas una clase "none" para textos sin emocion clara.
- Aplicacion de umbrales calibrados por etiqueta para decidir que emociones se predicen; si ninguna supera su umbral, se devuelve la mas probable.
- Procesamiento por lotes (batch) con padding y truncacion a 256 tokens.
- Integracion con el ecosistema transformers y con text-embeddings-inference / endpoints compatibles.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.
- Capacidad multilingue limitada: aunque el modelo base es multilingue, el fine-tuning y la evaluacion se restringen al ingles.

## Casos de uso

- Analisis de sentimiento y emociones en redes sociales: clasificar tweets o comentarios cortos en ingles para medir la distribucion de emociones (ira, alegria, miedo) y detectar picos de polaridad emocional en tiempo real.
- Monitorizacion de reputacion de marca: procesar resenas y menciones en ingles y agregar las emociones dominantes por producto o campana, usando las probabilidades por etiqueta como senal continua.
- Moderacion de comunidades: priorizar mensajes con alta probabilidad de anger o disgust para revision humana, reduciendo el volumen de contenido que llega a moderadores.
- Investigacion en linguistica computacional: servir como linea base reproducible para experimentos de deteccion de emociones finas sobre SSEC, gracias a los umbrales publicados y a la semilla fija.
- Analisis de encuestas abiertas: clasificar respuestas de texto libre en ingles por emocion para complementar metricas cuantitativas de satisfaccion.
- Enrutamiento en atencion al cliente: etiquetar tickets entrantes en ingles por emocion y derivar los casos con fear o anger a agentes especializados o a colas prioritarias.
- Etiquetado previo en pipelines de datos: preanotar grandes volumenes de texto en ingles antes de una revision humana, aprovechando el bajo coste computacional del modelo (278 M de parametros).

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Macro-F1 (validacion) | 0,542 | Unico dato publicado en la model card |
| MMLU, HumanEval, GSM8K | no disponible | No aplicables a un clasificador |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (pesos) mas overhead de activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para lotes pequenos; A100/H100 solo tienen sentido para alto throughput en batch.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM, y en CPU con latencia aceptable para textos cortos.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints compatibles de Hugging Face; tambien es posible exportar a ONNX o cuantizar a int8 para CPU.
- Latencia y throughput: no se publican cifras; por el tamano del modelo se espera un throughput alto en batch sobre GPU y latencia de decenas de milisegundos por texto en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmotionHub XLM-R Base SSEC (este modelo) | 278 M | 512 (uso 256) | Clasificacion multi-etiqueta de emociones | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base (no clasificador) | MIT | Hugging Face |
| roberta-base (fine-tune de emociones, generico) | 125 M | 512 | Clasificacion de emociones | MIT (base) | Hugging Face |

No se dispone en la informacion proporcionada de resultados comparativos de rendimiento frente a estos u otros clasificadores de emociones; la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Rendimiento moderado: macro-F1 de validacion de 0,542, lo que implica una tasa de error considerable en etiquetas minoritarias.
- Solo ingles: aunque el modelo base es multilingue, el fine-tuning y la evaluacion se restringen al ingles; el uso en otros idiomas no esta validado.
- Riesgo de falsos negativos y positivos por los umbrales calibrados: etiquetas con umbral alto (surprise y trust en 0,90) se predicen con poca frecuencia.
- Posible sesgo heredado del corpus SSEC y del modelo base XLM-R, incluyendo sesgos de dominio y de anotacion; no se documentan analisis de sesgo en la model card.
- No es un modelo generativo: no debe usarse para generar texto, razonar ni responder preguntas; su unica salida son probabilidades por emocion.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; ademas, la model card pide citar los papers de los corpus de entrenamiento.
- Caveat de produccion: conviene validar los umbrales sobre el dominio objetivo, ya que estan calibrados sobre el conjunto de validacion de SSEC y pueden no transferir a otros textos.
- El nombre "not-specified" en el identificador indica una variante del corpus SSEC sin especificar; conviene revisar la documentacion del dataset antes de comparar resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-ssec-not-specified
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus SSEC: https://aclanthology.org/W17-5203/
- Datasets de emotionanalysis.de: https://www.emotionanalysis.de/datasets/#ssec@not-specified
- Portal del proyecto: https://www.emotionanalysis.de/
