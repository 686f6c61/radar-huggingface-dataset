# acwashington/learning_hf_food_not_food_text_classifier-distilbert-base-uncased

## Resumen

El modelo `learning_hf_food_not_food_text_classifier-distilbert-base-uncased` es un clasificador de texto binario obtenido mediante fine-tuning de DistilBERT base uncased. Lo publica el usuario acwashington en Hugging Face y su proposito declarado, a partir del nombre, es distinguir entre textos que describen comida y textos que no lo hacen. Es un modelo de una sola tarea, sin capacidades generativas, orientado a clasificacion de secuencias cortas.

Tecnicamente es un transformer encoder de 6 capas con 66.955.010 parametros, derivado de DistilBERT, que a su vez es una destilacion de BERT base. El fine-tuning se realizo con la libreria Transformers (version 5.22.1) y PyTorch 2.14.1, y el repositorio ocupa aproximadamente 0,5 GB en formato safetensors.

Su relevancia practica es limitada pero concreta: sirve como ejemplo reproducible de un pipeline completo de entrenamiento y evaluacion con `Trainer`, y como utilidad ligera para filtrar o etiquetar contenidos en un dominio muy acotado. La model card es la generada automaticamente por la libreria y no documenta el dataset ni los usos previstos, por lo que cualquier evaluacion seria exige validacion propia antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT base usa 512 tokens como maximo posicional) |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; admite cuantizacion dinamica con herramientas estandar) |
| Idiomas soportados | no disponibles (el modelo base es uncased en ingles; el autor no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | clasificacion de texto (text-classification) |
| Etiquetas | no disponibles (el numero de clases no se documenta) |
| Tamano del repositorio | 0,5 GB |
| Libreria | transformers |
| Descargas / likes | 55 / 1 |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder de 6 capas y 66 millones de parametros obtenido por destilacion de BERT base, seguido de una cabeza de clasificacion ajustada al numero de etiquetas de la tarea. No hay innovaciones arquitectonicas adicionales: es un fine-tuning supervisado convencional.

El entrenamiento se realizo con los hiperparametros documentados en la model card: learning rate 1e-4, batch de 32 en entrenamiento y evaluacion, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal y 10 epocas. El numero total de pasos registrado es de 70 (7 pasos por epoca), lo que implica un conjunto de entrenamiento muy pequeno, del orden de unas pocas decenas de ejemplos. El dataset no se especifica ("unknown dataset" en la model card) y no se documenta ningun proceso de RLHF, DPO ni aumentacion de datos. Esta escala de entrenamiento explica el sobreajuste evidente de las curvas de perdida.

## Capacidades

- Clasificacion binaria de texto segun el criterio "comida / no comida", tal como indica el nombre del modelo.
- Inferencia de secuencias cortas con la cabeza de clasificacion estandar de Transformers.
- Compatible con `text-embeddings-inference` y con endpoints de Hugging Face segun las etiquetas del repositorio.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un encoder discriminativo.
- No dispone de tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Capacidades multilingues: no declaradas; el vocabulario del modelo base es uncased en ingles.
- Capacidades especiales (vision, audio, modo thinking): ninguna.

## Casos de uso

- Filtrado de resenas o comentarios: clasificar entradas de un formulario o de un foro para separar mensajes relacionados con alimentacion del resto, antes de enrutarlos a un equipo especializado.
- Moderacion de catalogos: etiquetar descripciones de producto en un marketplace para decidir si pertenecen a la categoria de alimentacion, con revision humana de los casos dudosos.
- Etiquetado asistido de datasets: preanotar un corpus de textos cortos y usar el modelo como primer paso de anotacion, corrigiendo manualmente las predicciones.
- Enrutamiento en chatbots: decidir si una consulta entrante debe dirigirse a un flujo de pedidos de comida o a un flujo general, siempre que se valide la precision en el dominio real.
- Clasificacion en el borde: al tener 67 millones de parametros y 0,5 GB, puede ejecutarse en CPU o en GPUs de consumo muy modestas para tareas de alto volumen y baja latencia.
- Material didactico: servir de ejemplo completo de fine-tuning con `Trainer`, incluidos hiperparametros y registro de metricas, para cursos y talleres de NLP.
- Pruebas de integracion: validar pipelines de `text-embeddings-inference` o de endpoints gestionados con un modelo pequeno y de licencia permisiva.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluacion, con las reservas propias de un conjunto de validacion diminuto (7 pasos por epoca):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,0017 |
| Accuracy (evaluacion) | 1,0 |

Evolucion del entrenamiento:

| Epoca | Training loss | Validation loss | Accuracy |
|---|---|---|---|
| 1 | 0,4357 | 0,1390 | 0,96 |
| 2 | 0,0559 | 0,0377 | 0,98 |
| 3 | 0,0064 | 0,0715 | 0,98 |
| 4 | 0,0023 | 0,0263 | 0,98 |
| 5 | 0,0013 | 0,0063 | 1,0 |
| 6 | 0,0010 | 0,0028 | 1,0 |
| 7 | 0,0008 | 0,0020 | 1,0 |
| 8 | 0,0007 | 0,0018 | 1,0 |
| 9 | 0,0007 | 0,0017 | 1,0 |
| 10 | 0,0007 | 0,0017 | 1,0 |

El `model-index` del autor no incluye resultados adicionales (lista vacia). No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB de pesos, en torno a 0,5-1 GB con overhead de runtime.
- VRAM estimada en fp16: aproximadamente 0,14 GB de pesos; en int8, unos 0,07 GB.
- Cabe holgadamente en cualquier GPU de consumo (GTX 1650, RTX 3060, RTX 4090) y funciona en CPU para volumenes moderados.
- Despliegue recomendado: `text-embeddings-inference` (etiqueta presente en el repositorio), pipeline de Transformers, o exportacion a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en CPU cabe esperar decenas de milisegundos por secuencia corta, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DistilBERT fine-tuned) | 66,9 M | no disponible (base: 512) | Clasificacion binaria comida/no comida | apache-2.0 | Hugging Face, 55 descargas |
| distilbert-base-uncased | 66,9 M | 512 | Modelo base, sin cabeza de clasificacion ajustada | apache-2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 | Modelo base, sin cabeza de clasificacion ajustada | apache-2.0 | Hugging Face, ampliamente usado |
| Un clasificador de texto generico zero-shot (p. ej. un NLI fine-tuned) | variable | variable | Clasificacion por hipotesis textual | variable | Hugging Face |

La comparacion relevante es con el propio modelo base: este checkpoint anade una cabeza de clasificacion especifica, pero no documenta el dataset, por lo que su ventaja frente a reentrenar DistilBERT con datos propios no puede cuantificarse. No se dispone de comparaciones publicadas con alternativas de la misma tarea.

## Limitaciones y advertencias

- El dataset de entrenamiento es desconocido y el conjunto de validacion es diminuto (7 pasos por epoca); la accuracy de 1,0 es casi con certeza un artefacto de sobreajuste y no debe interpretarse como rendimiento real.
- Riesgo alto de alucinacion de etiquetas fuera de distribucion: al ser un clasificador, siempre devuelve una clase aunque el texto no tenga relacion con el dominio.
- No se documentan sesgos; al derivar de BERT uncased en ingles, hereda los sesgos de su corpus de preentrenamiento y un rendimiento previsiblemente pobre en castellano.
- La model card no especifica las etiquetas de salida ni el mapeo de clases; es necesario inspeccionar `config.json` para conocerlas.
- Licencia apache-2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni documentacion de procedencia de los datos.
- No apto para produccion sin una evaluacion propia sobre un conjunto de validacion representativo del dominio objetivo.
- El nombre del repositorio sugiere un experimento de aprendizaje ("learning_hf"), no un modelo mantenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/acwashington/learning_hf_food_not_food_text_classifier-distilbert-base-uncased
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentacion de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- Text embeddings inference: https://huggingface.co/docs/text-embeddings-inference
