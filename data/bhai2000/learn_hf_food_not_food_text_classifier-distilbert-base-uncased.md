# bhai2000/learn_hf_food_not_food_text_classifier-distilbert-base-uncased

## Resumen

`learn_hf_food_not_food_text_classifier-distilbert-base-uncased` es un modelo de clasificacion de texto binaria obtenido mediante fine-tuning de DistilBERT base uncased, publicado por el usuario bhai2000 en Hugging Face. El nombre del repositorio sugiere que la tarea consiste en distinguir texto relacionado con comida ("food") de texto que no lo esta ("not food"), aunque la model card no documenta explicitamente el dataset ni el criterio de etiquetado. El modelo se genero con la libreria `Trainer` de Transformers y se distribuye con licencia Apache 2.0.

Se trata de un modelo pequeno (66.955.010 parametros, unos 1,1 GB en el repositorio) pensado para inferencia rapida en CPU o GPU de gama baja. Su relevancia es limitada: no es un modelo fundacional ni compite en tareas generativas, sino un clasificador de dominio muy especifico que puede servir como ejemplo de pipeline de fine-tuning o como componente de filtrado en aplicaciones concretas.

La informacion disponible es escasa: la model card indica explicitamente "More information needed" en las secciones de descripcion, usos previstos y datos de entrenamiento. La unica metrica reportada es accuracy de 0,9802 y loss de validacion de 0,1239 sobre un conjunto de evaluacion no descrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo estandar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (el modelo base es uncased en ingles, pero no se declara) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parametros destilado de BERT base. Sobre esa base se anadio una cabeza de clasificacion para una tarea binaria de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un clasificador de este tipo).

Los hiperparametros documentados en la model card son: learning rate 1e-4, batch size 32 (train y eval), 10 epocas, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal y semilla 42. El entrenamiento fue muy corto: 130 pasos totales (13 pasos por epoca), lo que sugiere un dataset de entrenamiento pequeno (del orden de unos cientos de ejemplos). Las versiones de framework reportadas son Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de texto binaria (etiqueta positiva/negativa) sobre secuencias de hasta 512 tokens.
- Inferencia rapida en CPU gracias a su tamano reducido (66M de parametros).
- Compatible con `text-embeddings-inference` y con `endpoints_compatible` segun los tags del repositorio.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No dispone de tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el modelo base es uncased en ingles.
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Filtrado de contenido gastronomico: clasificar resenas, articulos o posts como relacionados con comida o no, para alimentar un recomendador o un motor de busqueda vertical.
- Moderacion de foros de cocina: descartar mensajes fuera de tematica antes de la moderacion humana, reduciendo carga de revision.
- Etiquetado de datasets: pre-anotar grandes volumenes de texto para construir un corpus de dominio alimentario con supervision parcial.
- Enrutamiento en atencion al cliente: derivar consultas a un departamento de alimentacion o a otro segun la clasificacion binaria.
- Componente en pipelines de RAG: filtrar documentos candidatos antes de la recuperacion semantica para reducir el espacio de busqueda.
- Prototipado y docencia: ejemplo reproducible de fine-tuning de DistilBERT con `Trainer`, util para aprender el flujo completo de entrenamiento y evaluacion.
- Clasificacion en dispositivos con recursos limitados: al caber en CPU y en GPUs consumer, puede desplegarse en entornos edge o en contenedores pequenos.

## Benchmarks y rendimiento

La model card declara un `model-index` con la lista de resultados vacia. Los unicos datos disponibles son las metricas de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Accuracy (evaluacion final) | 0,9802 |
| Loss de validacion (evaluacion final) | 0,1239 |
| Loss de entrenamiento (epoca 10) | 0,0006 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible. La accuracy de 0,9802 corresponde a un conjunto de evaluacion no descrito, por lo que no es comparable con resultados publicos de otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB (66,9M parametros x 4 bytes).
- VRAM estimada en fp16: aproximadamente 135 MB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: ninguna en particular; el modelo es lo bastante pequeno para ejecutarse en CPU con latencias de milisegundos por secuencia corta.
- Opciones de despliegue: `transformers` (pipeline de text-classification), `text-embeddings-inference` (segun tags), servidores de inferencia compatibles con endpoints de Hugging Face. No hay pesos GGUF publicados, por lo que llama.cpp y Ollama no estan soportados de forma directa sin conversion.
- Throughput y latencia: no disponibles en la informacion proporcionada; por tamano, se espera un throughput alto en CPU y muy alto en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DistilBERT fine-tuned) | 66,9M | 512 (estandar) | Clasificacion binaria food/not food | apache-2.0 | Hugging Face |
| distilbert-base-uncased | 66,9M | 512 | Modelo base (MLM) | apache-2.0 | Hugging Face |
| bert-base-uncased | 110M | 512 | Modelo base (MLM) | apache-2.0 | Hugging Face |
| roberta-base | 125M | 512 | Modelo base (MLM) | mit | Hugging Face |

La comparativa es limitada porque no existen resultados publicos de este modelo en benchmarks estandar que permitan contrastar su rendimiento frente a alternativas. Cualquier clasificador fine-tuned sobre el mismo dataset seria el comparable natural, pero no se dispone de esa informacion.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, el criterio de etiquetado ni la procedencia de los datos, lo que impide evaluar sesgos y calidad.
- El entrenamiento fue muy corto (130 pasos, 10 epocas), lo que sugiere un dataset pequeno y riesgo de sobreajuste; la loss de validacion aumenta a partir de la epoca 3 mientras la de entrenamiento cae a 0,0006.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificaciones erroneas fuera de la distribucion de entrenamiento.
- No se declaran idiomas soportados; el modelo base es uncased en ingles, por lo que el rendimiento en castellano es incierto.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre los datos de entrenamiento puede plantear dudas de cumplimiento en produccion.
- No hay pesos cuantizados publicados ni soporte directo en llama.cpp u Ollama.
- El nombre del repositorio sugiere una tarea muy concreta; no se recomienda reutilizarlo fuera de ese dominio sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhai2000/learn_hf_food_not_food_text_classifier-distilbert-base-uncased
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentacion de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentacion de Transformers: https://huggingface.co/docs/transformers
