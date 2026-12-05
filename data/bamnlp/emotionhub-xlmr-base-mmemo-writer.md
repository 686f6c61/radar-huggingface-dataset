# bamnlp/emotionhub-xlmr-base-mmemo-writer

## Resumen

MMEmo (writer) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado en Hugging Face bajo el identificador `bamnlp/emotionhub-xlmr-base-mmemo-writer`. Se trata de un ajuste fino (fine-tuning) de `FacebookAI/xlm-roberta-base` para la tarea de deteccion de emociones en texto, dentro del ecosistema EmotionHub del grupo de investigacion. El modelo resuelve un problema concreto: asignar una o varias etiquetas emocionales (anger, disgust, fear, joy, sadness, surprise, trust, none) a un texto corto en ingles, devolviendo una probabilidad independiente por emocion mediante una sigmoid sobre los logits.

El modelo tiene 278.049.800 parametros (aproximadamente 278 M, coherente con la arquitectura XLM-R base) y se distribuye en formato safetensors en float16, con un tamano de repositorio de 0,6 GB. La ventana de contexto practica recomendada en la model card es de 256 tokens (truncation a `max_length=256`), aunque la arquitectura XLM-R base soporta hasta 512 posiciones.

Su relevancia es acotada pero clara: es un modelo pequeno, ligero y desplegable en CPU o GPU consumer, pensado para pipelines de analisis emocional en redes sociales y textos cortos, con umbrales de decision ya calibrados por el autor (por ejemplo, anger 0.20, sadness 0.45, none 0.45) y una validacion macro-F1 de 0,403. No es un modelo generativo, sino un clasificador discriminativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 278.049.800 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 posiciones maximas de la arquitectura; la model card usa truncation a 256 tokens |
| Tipos de cuantizacion | Pesos publicados en float16; compatible con cuantizacion dinamica estandar de PyTorch y con text-embeddings-inference |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un encoder transformer multilingue de tipo RoBERTa entrenado con masked language modeling sobre corpus multilingues. Sobre esa base se anade una cabeza de clasificacion (`AutoModelForSequenceClassification`) con ocho salidas, una por emocion, y se entrena con activacion sigmoid, lo que permite multi-etiqueta (varias emociones simultaneas por texto) en lugar de softmax excluyente.

El ajuste fino se realizo sobre el corpus MMEmo (writer), descrito en Khlyzova, Silberer y Klinger (2022), "On the Complementarity of Images and Text for the Expression of Emotions in Social Media" (WASSA). La model card indica que el entrenamiento se ejecuto con semilla 13 y reporta un macro-F1 de validacion de 0,403. No se detalla en la informacion disponible el numero exacto de ejemplos, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un clasificador de este tipo). La innovacion practica destacable es el uso de umbrales por etiqueta calibrados y almacenados en `card.json`, que se aplican tras la sigmoid para decidir que emociones se predicen; si ninguna supera su umbral, se devuelve la mas probable.

## Capacidades

- Clasificacion multi-etiqueta de emociones en texto: devuelve una probabilidad independiente por cada una de las ocho etiquetas (anger, disgust, fear, joy, sadness, surprise, trust, none).
- Aplicacion de umbrales calibrados por etiqueta para la decision final, con fallback a la etiqueta mas probable.
- Procesamiento de textos cortos en ingles (mensajes, titulos, comentarios), con truncation a 256 tokens.
- Inferencia por lotes (`padding=True`, `return_tensors="pt"`), adecuada para pipelines de alto volumen.
- Compatible con text-embeddings-inference y endpoints compatibles, segun los tags del repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un clasificador discriminativo, no un modelo generativo.
- Capacidad multilingue limitada: aunque la base XLM-R es multilingue, el ajuste fino y la evaluacion declarada son solo en ingles.

## Casos de uso

- Moderacion de comunidades y redes sociales: clasificar comentarios en ingles en tiempo real para detectar emociones negativas (anger, disgust, fear) y priorizar revision humana; el modelo es lo bastante pequeno para ejecutarse en CPU con latencia baja.
- Analisis de sentimiento emocional en encuestas y formularios: procesar respuestas abiertas cortas y agregar distribuciones de emociones por segmento, aprovechando la salida multi-etiqueta para capturar respuestas mixtas (por ejemplo, joy + trust).
- Monitorizacion de reputacion de marca: ingerir menciones y tweets en ingles, aplicar el clasificador por lotes y generar series temporales de emociones dominantes por producto o campana.
- Investigacion en psicologia y ciencias sociales: anotacion automatica de corpus con umbrales documentados y reproducibles (semilla 13, macro-F1 0,403), citando el paper de MMEmo para trazabilidad metodologica.
- Enrutamiento de tickets de soporte: etiquetar correos o mensajes de clientes con emociones detectadas para dirigir casos de anger o disgust a agentes senior o a colas prioritarias.
- Filtrado previo en pipelines de datos: descartar o marcar documentos con alta probabilidad de emociones negativas antes de pasarlos a modelos generativos mas costosos, reduciendo el gasto computacional.
- Deteccion de emociones en subtitulos o transcripciones cortas: integrar el clasificador como paso de post-procesado en herramientas de analisis de contenido audiovisual en ingles.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la validacion macro-F1 del propio autor:

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 (validacion) | 0,403 | MMEmo (writer), semilla 13 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un clasificador de emociones.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,6 GB de pesos mas overhead de activaciones; en la practica cabe en menos de 2 GB.
- En cuantizacion dinamica int8 de PyTorch, el modelo ocupa del orden de 0,3 GB, ejecutable en CPU sin GPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; tambien funciona en T4, A10 o incluso en CPU para lotes pequenos.
- Cabe holgadamente en GPU consumer (GTX 1650, RTX 3050, etc.) y en entornos sin GPU.
- Opciones de despliegue: `transformers` con PyTorch, text-embeddings-inference (segun tags), endpoints compatibles, y exportacion a ONNX o cuantizacion para CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano (278 M parametros) se espera un throughput alto en lotes, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-mmemo-writer | 278 M | 512 (uso a 256) | Clasificacion multi-etiqueta de emociones (8 clases, en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingue (MLM) | MIT | Hugging Face |
| Alternativas de clasificacion emocional basadas en RoBERTa/BERT | del orden de 110-340 M | 512 | Clasificacion de emociones (varian etiquetas y umbrales) | varian (MIT, Apache 2.0) | Hugging Face |

No se dispone en la informacion proporcionada de resultados de benchmarks comparativos con alternativas concretas; la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Macro-F1 de validacion de 0,403: rendimiento moderado; no es adecuado como unico mecanismo de decision en contextos de alto riesgo.
- Entrenado y evaluado solo en ingles; el uso en otros idiomas no esta validado aunque la base XLM-R sea multilingue.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion, especialmente en textos ironicos, sarcasticos o muy cortos.
- Los umbrales por etiqueta estan calibrados para el dataset MMEmo (writer) y pueden no transferirse bien a otros dominios; se recomienda recalibrar sobre datos propios.
- Sesgos potenciales derivados del corpus de redes sociales de origen (WASSA/MMEmo): posible desbalance por emocion y sesgo demografico o de plataforma no cuantificado en la informacion disponible.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es obligatorio citar el modelo y los papers de los corpus de entrenamiento (Khlyzova, Silberer, Klinger, 2022).
- El repositorio tiene muy pocas descargas (2) y ningun like en el momento de la consulta, lo que sugiere escasa validacion externa por la comunidad.
- La truncation a 256 tokens implica perdida de informacion en textos largos; para documentos extensos hay que segmentar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-mmemo-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Sitio del grupo: https://www.emotionanalysis.de/
- Paper de referencia del corpus: Khlyzova, Silberer, Klinger (2022), "On the Complementarity of Images and Text for the Expression of Emotions in Social Media", WASSA (enlace no disponible en la informacion proporcionada)
