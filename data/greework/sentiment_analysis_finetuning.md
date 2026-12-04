# Greework/Sentiment_analysis_finetuning

## Resumen

Sentiment_analysis_finetuning es un modelo de clasificacion de texto obtenido mediante fine-tuning de distilbert-base-uncased, la version destilada de BERT desarrollada originalmente por Hugging Face. Lo publica el usuario Greework en Hugging Face y su proposito declarado es el analisis de sentimiento, aunque la model card no especifica el dataset de entrenamiento ni las etiquetas utilizadas. Con 66.955.010 parametros, es un modelo encoder de pequeno tamano pensado para tareas de clasificacion con requisitos de computo muy bajos.

El modelo se ha entrenado con la libreria Transformers (version 5.23.0) y PyTorch 2.14.1, usando el Trainer automatico, lo que ha generado una model card practicamente vacia en cuanto a descripcion, datos y limitaciones. El autor reporta en el conjunto de evaluacion una perdida de 0,3438, una exactitud de 0,88 y un F1 de 0,8824, si bien no se detalla la composicion de dicho conjunto ni el numero de clases.

Su relevancia practica es limitada pero concreta: sirve como ejemplo de fine-tuning ligero de DistilBERT para clasificacion binaria o multiclase de sentimiento, y puede desplegarse en CPU o GPU de gama baja con latencia muy reducida. Al no documentarse el dataset ni los idiomas, su uso en produccion exige una validacion previa sobre datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilacion de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion dinamica posible via PyTorch/ONNX) |
| Idiomas soportados | no disponible (modelo base entrenado principalmente en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un transformer encoder de 6 capas y 66 millones de parametros obtenido por destilacion de BERT-base (12 capas, 110 millones). DistilBERT reduce el tamano aproximadamente un 40 % y conserva en torno al 97 % del rendimiento de BERT en las tareas de referencia segun sus autores originales. La cabeza de clasificacion se anade sobre la representacion del token [CLS] y se ajusta durante el fine-tuning.

El entrenamiento se realizo con los siguientes hiperparametros declarados: learning rate 2e-05, batch de entrenamiento y evaluacion de 16, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 2 epocas. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo aumentacion de datos ni si se aplicaron tecnicas de regularizacion adicionales. Tampoco se documenta ningun proceso de RLHF o DPO, algo esperable en un modelo encoder de clasificacion.

## Capacidades

- Clasificacion de texto para analisis de sentimiento (el numero exacto de clases no se detalla en la model card).
- Extraccion de representaciones contextuales del texto mediante el encoder DistilBERT.
- Inferencia rapida en CPU y GPU de gama baja gracias a su tamano reducido.
- Compatibilidad con la pipeline `text-classification` de Transformers.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints de Hugging Face segun las etiquetas del repositorio.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue no documentada; el modelo base esta entrenado principalmente en ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto: clasificar resenas de comercio electronico en positivas o negativas usando la pipeline de Transformers; el modelo es adecuado por su bajo coste de inferencia y su rapida ejecucion en CPU.
- Monitorizacion de redes sociales: procesar grandes volumenes de publicaciones en tiempo casi real con un modelo de 66 millones de parametros, lo que permite desplegarlo en un contenedor pequeno sin GPU.
- Enrutamiento de tickets de soporte: clasificar el tono de las solicitudes entrantes para priorizar casos negativos o urgentes antes de la atencion humana.
- Analisis de encuestas de satisfaccion (NPS): procesar respuestas abiertas de clientes y agregar el sentimiento por segmento; el modelo puede ejecutarse por lotes en un pipeline de datos.
- Filtrado previo en pipelines de moderacion: como primera etapa de bajo coste que descarte contenido claramente neutro o positivo antes de pasar a un modelo mayor.
- Prototipado e investigacion: servir como linea base rapida para comparar tecnicas de fine-tuning de DistilBERT en tareas de clasificacion antes de escalar a modelos mayores.
- Clasificacion por lotes en entornos sin GPU: al ser un modelo encoder pequeno, puede ejecutarse en CPUs estandar con throughput alto para tareas de etiquetado masivo.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en la model card, medidos sobre un conjunto de evaluacion no documentado:

| Metrica | Valor |
|---|---|
| Loss | 0,3438 |
| Accuracy | 0,88 |
| F1 | 0,8824 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, SST-2, etc.) en la informacion disponible, ni comparaciones con otros modelos. El model-index del repositorio no contiene resultados adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 270 MB para los pesos, mas overhead de activaciones; en FP16 alrededor de 135 MB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) y tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 1 GB de VRAM es suficiente.
- Despliegue posible con la pipeline de Transformers, Text Embeddings Inference (TEI), ONNX Runtime, o exportacion a TorchScript.
- No se documentan latencias ni throughput medidos; por el tamano del modelo se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras oficiales.
- Para produccion en lote se recomienda cuantizacion dinamica a INT8 en CPU, que reduce el uso de memoria a aproximadamente 67 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sentiment_analysis_finetuning | 66,9 M | no disponible (base: 512 tokens) | apache-2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | apache-2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | apache-2.0 | Hugging Face |
| roberta-base | 125 M | 514 tokens | mit | Hugging Face |

Frente al modelo oficial de analisis de sentimiento de DistilBERT sobre SST-2, este modelo no documenta el dataset de entrenamiento ni las etiquetas, por lo que la comparacion de rendimiento no es posible con los datos disponibles. Frente a BERT-base y RoBERTa-base, ofrece menor tamano y menor coste de inferencia a cambio de una capacidad de representacion algo inferior, algo inherente a la destilacion.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, las etiquetas ni el dominio de aplicacion, lo que impide conocer su comportamiento real fuera del conjunto de evaluacion del autor.
- No se especifican los idiomas de entrenamiento; el modelo base esta entrenado principalmente en ingles, por lo que el rendimiento en castellano es incierto.
- Riesgo de sesgos heredados de distilbert-base-uncased, entrenado con datos web sin filtrado documentado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas en dominios alejados de los datos de entrenamiento.
- La licencia apache-2.0 permite uso comercial, pero al desconocerse el dataset de fine-tuning no se puede garantizar que este libre de restricciones adicionales.
- El modelo tiene 0 descargas y 0 likes, sin validacion por parte de la comunidad; no se recomienda su uso en produccion sin una evaluacion previa sobre datos propios.
- La model card indica explicitamente "More information needed" en las secciones de descripcion, usos previstos y datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Greework/Sentiment_analysis_finetuning
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Documentacion de DistilBERT en Transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
- Repositorio de Transformers: https://github.com/huggingface/transformers
