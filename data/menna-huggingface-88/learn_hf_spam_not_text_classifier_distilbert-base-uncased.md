# menna-huggingface-88/learn_hf_spam_not_text_classifier_distilbert-base-uncased

## Resumen

`learn_hf_spam_not_text_classifier_distilbert-base-uncased` es un modelo de clasificación de texto binaria (spam / no spam) obtenido mediante fine-tuning de `distilbert/distilbert-base-uncased` sobre un conjunto de datos no especificado en la model card. Lo publica el usuario `menna-huggingface-88` en Hugging Face y se distribuye bajo licencia Apache 2.0. El pipeline declarado es `text-classification` y el repositorio ocupa aproximadamente 0,5 GB.

El modelo resuelve una tarea acotada: asignar una etiqueta binaria a un texto de entrada, presumiblemente para filtrar mensajes no deseados. Su relevancia practica radica en que, al estar construido sobre DistilBERT (una destilacion de BERT con 66,9 millones de parametros de pesos), ofrece una huella de memoria pequena y una latencia baja en CPU, lo que lo hace apto para inferencia en entornos modestos o para tareas de moderacion a gran volumen.

La informacion publicada es escasa: la model card es autogenerada por el `Trainer` de Transformers, no declara el dataset de entrenamiento ni la composicion de etiquetas, y no incluye resultados de benchmarks en el `model-index` (la lista `results` esta vacia). Los unicos datos de evaluacion disponibles son la perdida (0,0632) y la exactitud (0,9937) reportadas en el conjunto de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, destilado de BERT-base-uncased) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT-base soporta hasta 512 tokens por defecto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion dinamica posible via transformers, pero no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base es `-uncased`, orientado a ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder transformer de 6 capas y 66,9 millones de parametros derivado por destilacion de conocimiento de BERT-base. Sobre ese backbone se ha anadido una cabeza de clasificacion de secuencia para la tarea binaria spam / no spam, y se ha fine-tuneado el conjunto completo.

Los hiperparametros documentados en la model card son: `learning_rate` 1e-4, `train_batch_size` 32, `eval_batch_size` 32, semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-8, scheduler lineal y 10 epocas. El entrenamiento se ejecuto con Transformers 5.24.1, PyTorch 2.14.1 y Datasets 5.2.0. No se informa del numero de tokens de entrenamiento, de la composicion del dataset ni de si se aplico RLHF o DPO (no aplica en un clasificador). La curva de perdida de entrenamiento desciende de 0,0764 en la epoca 1 a 0,0000 en las epocas 8-10, mientras que la perdida de validacion se estabiliza en torno a 0,063-0,078, lo que sugiere un ajuste fuerte y un posible sobreajuste a partir de la epoca 4.

## Capacidades

- Clasificacion binaria de texto (spam / no spam).
- Inferencia sobre fragmentos de texto cortos o medios, con la ventana estandar de 512 tokens de DistilBERT.
- Compatible con el pipeline `text-classification` de Transformers y con Text Embeddings Inference (TEI), segun las etiquetas del repositorio.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades de vision, audio ni modo de pensamiento.
- Capacidad multilingue no documentada; el backbone `-uncased` esta orientado a ingles.

## Casos de uso

- Filtrado de correo no deseado: el modelo puede clasificar cada mensaje entrante en una unica pasada y devolver una probabilidad de spam, integrándose como paso previo a la bandeja de entrada. Su tamano (66,9 M de parametros) permite procesar miles de mensajes por segundo en una sola GPU o en CPU.
- Moderacion de comentarios en foros: clasificar comentarios breves como spam o validos antes de publicarlos, usando el pipeline `text-classification` y un umbral de confianza configurable.
- Deteccion de mensajes fraudulentos en formularios de contacto: aplicar el modelo a las entradas de un formulario web para descartar envios automaticos o publicidad no deseada.
- Clasificacion de SMS o notificaciones push: el modelo cabe en un contenedor pequeno y puede desplegarse con TEI o con el runtime de Transformers para filtrar notificaciones en tiempo real.
- Etiquetado previo en un pipeline de anotacion: usar las predicciones del modelo como preetiquetas para acelerar la revision humana en un conjunto de datos de spam.
- Servicio de inferencia de bajo coste: al ser un modelo pequeno con licencia Apache 2.0, puede desplegarse en una instancia CPU o en una GPU consumer para tareas de clasificacion de alto volumen, sin necesidad de infraestructura de gran escala.
- Prueba de concepto de fine-tuning: sirve como punto de partida reproducible para experimentar con clasificacion binaria sobre DistilBERT, dado que la model card documenta hiperparametros y curva de entrenamiento.

## Benchmarks y rendimiento

El `model-index` del repositorio no contiene resultados (`results: []`). Los unicos datos de evaluacion disponibles son los reportados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Perdida en evaluacion | 0,0632 |
| Exactitud en evaluacion | 0,9937 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en precision FP32 (66,9 M de parametros) y alrededor de 0,15-0,25 GB en FP16 o con cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; modelos como NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para estas ultimas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 2060, RTX 3050, etc.) e incluso en CPU.
- Opciones de despliegue: Transformers (`pipeline("text-classification")`), Text Embeddings Inference (TEI), endpoints de Hugging Face; tambien es posible exportarlo a ONNX o cuantizarlo con `optimum` para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia de milisegundos por muestra en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `learn_hf_spam_not_text_classifier_distilbert-base-uncased` | 66,9 M | no disponible (512 por defecto) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens | Apache 2.0 | Hugging Face |
| `bert-base-uncased` (clasificacion) | 110 M | 512 tokens | Apache 2.0 | Hugging Face |
| `roberta-base` (clasificacion) | 125 M | 512 tokens | MIT | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano, ya que no se dispone de resultados de benchmarks para establecer comparaciones de rendimiento. El modelo aqui descrito es mas ligero que BERT-base y RoBERTa-base, con una licencia permisiva equivalente a la de DistilBERT.

## Limitaciones y advertencias

- La model card es autogenerada y no documenta el dataset de entrenamiento ni la composicion de etiquetas, por lo que no es posible evaluar sesgos ni generalizacion fuera de la distribucion de entrenamiento.
- No se han publicado resultados de benchmarks en el `model-index`; la exactitud de 0,9937 corresponde al conjunto de evaluacion del autor y no es verificable de forma independiente.
- La curva de entrenamiento muestra sobreajuste: la perdida de entrenamiento cae a 0,0000 mientras la de validacion se estanca en torno a 0,063-0,078, lo que puede degradar el rendimiento en datos nuevos.
- El backbone `distilbert-base-uncased` esta orientado a ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion: no aplica en sentido estricto (es un clasificador, no un generador), pero si existe riesgo de falsos positivos y falsos negativos en la deteccion de spam.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con obligacion de incluir el aviso de licencia y la atribucion correspondiente.
- Para produccion, se recomienda validar el modelo sobre un conjunto propio antes de desplegarlo, dado que no hay informacion sobre el dominio de entrenamiento ni sobre el equilibrio de clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/menna-huggingface-88/learn_hf_spam_not_text_classifier_distilbert-base-uncased
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- No se han encontrado otros enlaces relevantes (papers, blogs, repos, demos) en la busqueda web proporcionada.
