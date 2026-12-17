# mausweiss/distilbert-toxic-comments

## Resumen

`mausweiss/distilbert-toxic-comments` es un clasificador binario de toxicidad en ingles obtenido mediante ajuste fino de DistilBERT (`distilbert/distilbert-base-uncased`) sobre las anotaciones `toxic` del desafio Jigsaw Toxic Comment Classification. El modelo etiqueta comentarios como `toxic` o `non-toxic` y devuelve la puntuacion softmax asociada, por lo que esta pensado como filtro de primera linea en sistemas de moderacion de contenido.

Se trata de un modelo encoder de 66,9 millones de parametros, con una ventana de 128 tokens (126 tokens de contenido mas tokens especiales), distribuido en formato `safetensors` y consumible directamente con la libreria `transformers` mediante el pipeline `text-classification`. Su interes practico reside en el coste de inferencia muy bajo para un F1 de 0,8421 y un ROC-AUC de 0,9874 en el conjunto de validacion, lo que permite desplegarlo en CPU o en GPU de gama consumer como prefiltro antes de una revision humana o de un modelo mayor.

El autor del ajuste aparece en la model card como Eric Shin, con codigo de entrenamiento publicado en un repositorio de GitHub. La licencia no esta declarada en la informacion disponible, lo que constituye una limitacion relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (destilacion de BERT-base, 6 capas) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (126 tokens de contenido + tokens especiales) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 0,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder de tipo transformer con 6 capas obtenido por destilacion de BERT-base, y anade una cabeza de clasificacion secuencial para dos clases (`non-toxic` y `toxic`). El ajuste se realizo sobre el CSV original del Jigsaw Toxic Comment Classification Challenge, usando la anotacion binaria `toxic` como objetivo.

El procedimiento de entrenamiento documentado emplea particiones estratificadas con semilla 42, 114.890 filas de entrenamiento y 12.766 de validacion, dos epocas, optimizador AdamW, tasa de aprendizaje 2e-5, tamano de lote 8 y un 10 % de warmup. La seleccion del checkpoint se hizo por perdida de validacion. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa; al ser un modelo de clasificacion, la generacion de texto no aplica. La evaluacion final se realizo sobre 31.915 comentarios reservados del CSV original, con umbral de decision 0,5.

## Capacidades

- Clasificacion binaria de texto en ingles: devuelve la etiqueta `toxic` o `non-toxic` junto con la puntuacion softmax.
- Deteccion de toxicidad en comentarios, orientada a moderacion de contenido.
- Integracion directa con `transformers` mediante `pipeline("text-classification", ...)`.
- Compatible con Text Embeddings Inference y con endpoints compatibles segun las etiquetas del Hub.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (etiquetas think) ni de capacidades de vision o audio.
- Capacidad multilingue limitada al ingles; no hay evaluacion en otros idiomas.

## Casos de uso

- Prefiltro de comentarios en plataformas de noticias o foros: el modelo clasifica cada comentario entrante en menos de 128 tokens y enruta los positivos a revision humana, reduciendo el volumen que llega a los moderadores con un recall de 0,8401 en el conjunto de validacion.
- Moderacion de comentarios en Wikipedia o wikis internas: es el dominio de entrenamiento original (anotaciones de comentarios de Wikipedia), por lo que la distribucion de entrada coincide con el uso previsto.
- Filtrado previo en pipelines de ingestión de datos: descartar o marcar documentos toxicos antes de alimentar un corpus de entrenamiento o un indice de busqueda.
- Clasificacion por lotes en CPU: con 66,9 millones de parametros y pesos de 0,3 GB, el modelo puede ejecutarse en servidores sin GPU para procesar volumenes altos de comentarios historicos.
- Senal auxiliar en sistemas de recomendacion de comunidades: puntuar comentarios para ajustar la visibilidad o priorizar la moderacion en hilos con alta actividad.
- Evaluacion comparativa de modelos de moderacion: servir como linea base ligera frente a clasificadores mayores o ensembles, dado que el repositorio del autor incluye comparaciones de baseline.
- Deteccion de abuso en formularios de soporte o feedback: marcar mensajes de clientes potencialmente toxicos antes de asignarlos a un agente humano.

## Benchmarks y rendimiento

Evaluacion sobre 31.915 comentarios reservados del CSV original, umbral de decision 0,5. De 3.059 comentarios positivos, el modelo detecto 2.570, con 475 falsos positivos y 489 falsos negativos.

| Metrica | Valor |
|---|---:|
| Precision | 0,8440 |
| Recall | 0,8401 |
| F1 | 0,8421 |
| ROC-AUC | 0,9874 |
| Average precision | 0,9243 |

En comentarios largos, el recall cae al 67,45 % segun la model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un clasificador y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,27 GB de pesos mas activaciones, por debajo de 1 GB en la practica.
- VRAM estimada en fp16: aproximadamente 0,14 GB de pesos.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 3060, RTX 4090, y tambien en CPU.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; para uso interactivo basta una GPU integrada o una RTX de gama baja.
- Opciones de despliegue: `transformers` con pipeline, Text Embeddings Inference (TEI), endpoints compatibles del Hub; no se documentan recetas para llama.cpp, Ollama, vLLM ni TGI, aunque al ser un encoder pequeno es viable servirlo con TEI o con un servidor de inferencia generico de transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo (66,9 M de parametros) y la ventana de 128 tokens, se espera inferencia en milisegundos por muestra en GPU y en decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo base `distilbert/distilbert-base-uncased` tiene 66,9 millones de parametros y contexto de 512 tokens, frente a los 128 tokens efectivos de este ajuste; los clasificadores de toxicidad basados en BERT-base suelen tener 110 millones de parametros y contexto de 512 tokens, y los basados en RoBERTa-base, 125 millones. La licencia de este ajuste no esta declarada, mientras que DistilBERT-base-uncased se distribuye bajo Apache 2.0; esta diferencia debe verificarse antes de cualquier uso comercial.

## Limitaciones y advertencias

- Ventana efectiva de 128 tokens: solo caben 126 tokens de contenido, y el recall cae al 67,45 % en comentarios largos.
- Riesgo de falsos positivos en citas de insultos y en discusiones sobre identidad, segun la model card.
- No se ha establecido la equidad entre subgrupos demograficos.
- No se ha evaluado en idiomas distintos del ingles ni la generalizacion fuera de comentarios de Wikipedia.
- Licencia no disponible: no puede asumirse uso comercial sin confirmacion del autor.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en contextos ambiguos o sarcasticos.
- La model card recomienda revision humana para decisiones de moderacion con consecuencias relevantes.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mausweiss/distilbert-toxic-comments
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Repositorio del proyecto en GitHub: https://github.com/ericshin351/text-classification-content-moderation
- Desafio Jigsaw Toxic Comment Classification: https://www.kaggle.com/c/jigsaw-toxic-comment-classification-challenge
