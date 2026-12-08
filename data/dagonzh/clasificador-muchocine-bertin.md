# dagonzh/clasificador-muchocine-bertin

## Resumen

clasificador-muchocine-bertin es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning del modelo base bertin-project/bertin-roberta-base-spanish, un RoBERTa entrenado especificamente para espanol por el proyecto Bertin. El autor, dagonzh, lo publica en Hugging Face bajo licencia CC-BY-4.0. El nombre sugiere un uso orientado a clasificar contenido relacionado con la web Muchocine, un conocido corpus de resenas de cine en espanol, aunque la model card no documenta explicitamente el dataset ni las etiquetas.

El modelo resuelve una tarea concreta de clasificacion supervisada (text-classification) y no esta pensado como modelo generativo de proposito general. Con 124,6 millones de parametros, es un encoder compacto que puede ejecutarse en CPU o en GPUs de gama baja, lo que lo hace adecuado para tareas de inferencia de bajo coste y alta throughput.

Es relevante ahora por su caracter de ejemplo de fine-tuning eficiente sobre un backbone especializado en espanol, pero conviene advertir que la model card es practicamente un esqueleto autogenerado por el Trainer de Hugging Face: no documenta dataset, etiquetas, usos previstos ni limitaciones. La metrica de accuracy 0.9996 en validacion debe interpretarse con cautela por la ausencia de informacion sobre el conjunto de evaluacion y su posible solapamiento con el de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder), fine-tuning de bertin-project/bertin-roberta-base-spanish |
| Parametros totales | 124.647.173 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base RoBERTa soporta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas, no documentada) |
| Idiomas soportados | no disponible (el modelo base esta orientado a espanol; no confirmado explicitamente) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificacion sobre bertin-roberta-base-spanish, un RoBERTa base (12 capas, 768 dimensiones ocultas, 124,6 M de parametros) entrenado por el proyecto Bertin para espanol. La cabeza de clasificacion se anade sobre el encoder y se entrena de forma supervisada. No hay innovaciones arquitectonicas propias: se trata de un ajuste estandar de la tarea text-classification.

Los hiperparametros documentados son: learning rate 5e-5, tamano de batch 32 (entrenamiento y evaluacion), semilla 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-8, scheduler lineal y 3 epocas. El entrenamiento consta de 3924 pasos, lo que implica aproximadamente 1308 pasos por epoca y, con batch 32, del orden de 41.856 ejemplos de entrenamiento (dato inferido, no declarado). No se documenta el dataset, la composicion de los datos, el numero de etiquetas ni si hubo tecnicas de aumento o balanceo. Las versiones de framework declaradas son Transformers 5.27.0, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de texto supervisada: asigna una etiqueta a un texto de entrada segun la tarea para la que fue ajustado (presumiblemente clasificacion de resenas, aunque las etiquetas no se documentan).
- Encoder bidireccional: adecuado para tareas de comprension del lenguaje (no generacion).
- Inferencia rapida y de bajo coste: 124,6 M de parametros permiten ejecucion en CPU y GPUs de gama baja.
- Compatible con text-embeddings-inference y endpoints de Hugging Face, segun los tags del repositorio.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no confirmadas; el modelo base esta orientado a espanol.
- Capacidad especial (thinking mode, vision, audio): no disponible.

## Casos de uso

- Clasificacion de resenas de cine en castellano: el nombre del modelo sugiere un ajuste sobre el corpus Muchocine; se usaria para etiquetar automaticamente resenas por sentimiento o categoria, aprovechando el dominio especifico del fine-tuning.
- Moderacion de contenido textual: clasificar comentarios o resenas en categorias predefinidas (por ejemplo, positivas/negativas o aptas/no aptas) en plataformas de resenas o foros en espanol.
- Enrutamiento de tickets de soporte: usar el clasificador como primera capa para asignar textos entrantes a categorias, dado su bajo coste de inferencia y su capacidad de procesar lotes grandes en CPU.
- Etiquetado asistido de datasets: pre-anotar grandes volumenes de texto en espanol para revision humana posterior, reduciendo el esfuerzo de anotacion manual.
- Analisis de sentimiento en redes sociales o prensa: clasificar menciones o articulos en espanol en categorias de polaridad, siempre que la taxonomia coincida con la del fine-tuning.
- Filtrado y deduplicacion semantica: como encoder, puede generar representaciones de texto para agrupar documentos similares, aunque esta capacidad no esta documentada ni validada por el autor.
- Microservicio de clasificacion de baja latencia: desplegado con text-embeddings-inference o un servidor FastAPI, adecuado para entornos con recursos limitados.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del conjunto de evaluacion declarados por el autor durante el entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica (conjunto de validacion) | Epoca 1 | Epoca 2 | Epoca 3 |
|---|---|---|---|
| Training loss | 0.1586 | 0.0103 | 0.0007 |
| Validation loss | 0.0536 | 0.0039 | 0.0010 |
| Accuracy | 0.9869 | 0.9992 | 0.9996 |

Advertencia: el model-index no incluye resultados y no se especifica el tamano ni la composicion del conjunto de validacion, por lo que estas cifras no son comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32, ~500 MB de pesos); aproximadamente 250 MB en fp16 y menos de 150 MB en cuantizacion int8.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090, T4 o incluso una GTX 1650 pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints de Hugging Face, ONNX Runtime y servidores propios (FastAPI, TorchServe). La cuantizacion via llama.cpp u Ollama no esta documentada para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por su tamano, se espera un throughput alto en CPU y muy alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-muchocine-bertin | 124,6 M | no disponible | Clasificacion de texto (espanol) | cc-by-4.0 | Hugging Face |
| bertin-project/bertin-roberta-base-spanish | ~124,6 M | 512 tokens | Modelo base (masked LM) | no disponible en esta ficha | Hugging Face |
| bert-base-spanish-wwm-cased (BETO) | ~110 M | 512 tokens | Modelo base (espanol) | no disponible en esta ficha | Hugging Face |
| roberta-base-bne | ~125 M | 512 tokens | Modelo base (espanol) | no disponible en esta ficha | Hugging Face |

La comparacion con alternativas de la misma categoria se limita a los backbones base, ya que no se dispone de datos de rendimiento de este fine-tuning frente a otros clasificadores. No hay benchmarks publicados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Model card incompleta: no documenta dataset, etiquetas, usos previstos ni limitaciones; la seccion de descripcion dice literalmente "More information needed".
- Riesgo de sobreajuste o fuga de datos: la accuracy de 0.9996 en validacion es sospechosamente alta y podria reflejar solapamiento entre entrenamiento y validacion o un problema trivial; no hay informacion para descartarlo.
- Sesgos desconocidos: al no documentarse el dataset, no se pueden evaluar sesgos de genero, origen o tematicos.
- Riesgo de alucinacion: no aplica en sentido generativo, pero un clasificador puede producir etiquetas erroneas con alta confianza en entradas fuera de distribucion.
- Limitaciones de contexto e idioma: no confirmadas; el modelo base esta orientado a espanol y probablemente a secuencias de hasta 512 tokens, pero no se declara en la model card.
- Licencia CC-BY-4.0: permite uso comercial y modificacion con atribucion; conviene revisar los terminos del modelo base para confirmar compatibilidad.
- Advertencia para produccion: sin documentacion del dataset ni de las etiquetas, no se recomienda desplegarlo en produccion sin una evaluacion propia sobre datos representativos del caso de uso.
- Sin descargas ni likes: el repositorio no tiene traccion ni validacion de la comunidad, lo que reduce la confianza en su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dagonzh/clasificador-muchocine-bertin
- Modelo base: https://huggingface.co/bertin-project/bertin-roberta-base-spanish
- Proyecto Bertin: https://huggingface.co/bertin-project
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
