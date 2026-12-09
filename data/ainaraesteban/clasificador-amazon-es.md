# ainaraesteban/clasificador-amazon-es

## Resumen

clasificador-amazon-es es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning supervisado del checkpoint mrm8488/electricidad-base-discriminator, un transformer de tipo ELECTRA preentrenado sobre corpus en espanol. Lo publica el usuario ainaraesteban en Hugging Face y su proposito declarado es clasificar y puntuar resenas de Amazon en espanol, tomando como base el conjunto de datos SetFit/amazon_reviews_multi_es. El modelo resuelve una tarea concreta de analisis de sentimiento y puntuacion por estrellas sobre opiniones de producto.

Se trata de un modelo pequeno (109.854.725 parametros, unos 0,4 GB en safetensors) que hereda la arquitectura ELECTRA base del checkpoint original: un generador y un discriminador con embeddings compartidos, del que se conserva el discriminador para tareas de clasificacion. Al ser un fine-tune de una unica tarea y con un dataset no documentado en detalle, su relevancia es limitada fuera de ese dominio especifico; resulta util como ejemplo de pipeline de entrenamiento end-to-end con Trainer y como punto de partida para clasificacion de resenas en espanol.

La model card indica que el modelo alcanza una accuracy de 0,488 y una perdida de validacion de 1,2966 en el conjunto de evaluacion, con tres epocas de entrenamiento. No se especifican la licencia, los idiomas soportados ni los detalles de composicion del dataset mas alla de su nombre, por lo que varias especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ELECTRA (discriminador), fine-tuning de mrm8488/electricidad-base-discriminator |
| Parametros totales | 109.854.725 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del checkpoint base ELECTRA; no documentada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar via transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | no disponible (el dataset de entrenamiento es en espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de mrm8488/electricidad-base-discriminator, un ELECTRA base entrenado en espanol. ELECTRA emplea un esquema de preentrenamiento con dos torres: un generador que enmascara tokens y un discriminador que aprende a detectar cuales han sido reemplazados, lo que permite aprovechar senal de todos los tokens en lugar de solo los enmascarados. Para el fine-tuning de clasificacion se conserva el discriminador y se anade una cabeza de clasificacion sobre la representacion del token especial [CLS].

El entrenamiento se realizo con el Trainer de transformers (version 5.26.0, PyTorch 2.14.1+cu130, Datasets 5.2.0, Tokenizers 0.23.3) sobre el dataset SetFit/amazon_reviews_multi_es, con learning rate 5e-05, batch size 8, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 3 epocas (1.875 pasos totales). No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo tecnicas adicionales como RLHF, DPO o decodificacion especulativa; en un modelo de clasificacion estas ultimas no aplican.

## Capacidades

- Clasificacion de texto: asigna una clase o puntuacion a resenas de Amazon en espanol, segun el mapeo de etiquetas del dataset de entrenamiento.
- Analisis de sentimiento y puntuacion por estrellas: la model card describe el modelo como apto para "clasificar y puntuar resenas en espanol".
- Inferencia via pipeline text-classification de transformers y compatible con endpoints.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues: no documentadas; el entrenamiento se realizo solo con datos en espanol.

## Casos de uso

- Clasificacion de resenas de producto en espanol: el modelo puede asignar una etiqueta de sentimiento o puntuacion a cada resena entrante, integrandose en un pipeline de procesamiento por lotes con el pipeline de transformers.
- Moderacion y triaje de opiniones: como clasificador binario o multiclase, permite separar resenas negativas para revision manual en un flujo de atencion al cliente, dado su bajo coste computacional (0,4 GB de pesos).
- Analisis de voz del cliente: agregar la salida del clasificador sobre miles de resenas para calcular la distribucion de sentimiento por producto o categoria, siempre que se valide la calibracion en el dominio objetivo.
- Prototipado rapido de clasificadores en espanol: sirve como linea base para comparar con modelos mas grandes o con enfoques de zero-shot en tareas de resenas, gracias a su tamano reducido y a la simplicidad del pipeline.
- Fine-tuning adicional sobre un dataset propio: al ser un checkpoint ELECTRA base pequeno, se puede reentrenar con el Trainer sobre un corpus especifico de resenas de otra plataforma o sector.
- Investigacion sobre ELECTRA en espanol: permite reproducir el flujo de entrenamiento documentado (hiperparametros, dataset y versiones de librerias) para estudiar el comportamiento del discriminador en clasificacion.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluacion (no se especifica el tamano de dicho conjunto):

| Metrica | Valor |
|---|---|
| Loss (validacion, epoca 3) | 1,2966 |
| Accuracy (validacion, epoca 3) | 0,488 |

Evolucion por epoca segun la model card:

| Epoca | Training loss | Validation loss | Accuracy |
|---|---|---|---|
| 1.0 | 1,2897 | 1,1459 | 0,464 |
| 2.0 | 1,0063 | 1,1795 | 0,508 |
| 3.0 | 0,8249 | 1,2966 | 0,488 |

El model-index del autor no incluye resultados adicionales (lista vacia). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en fp32 (109,8 M de parametros) y menos de 0,3 GB en fp16; con cuantizacion de 8 bits se reduce a unos 0,15 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una T4, RTX 3060 o incluso CPU son adecuadas para inferencia por lotes.
- Cabe en cualquier GPU de consumo actual e incluso en hardware integrado para inferencia en CPU.
- Opciones de despliegue: transformers (pipeline text-classification), Text Generation Inference no aplica (no es generativo), ONNX Runtime para exportacion, y despliegue via endpoints compatibles (tag endpoints_compatible). llama.cpp y Ollama no estan orientados a este tipo de modelo de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables publicados por el autor, por lo que la comparacion se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ainaraesteban/clasificador-amazon-es | 109,8 M | no disponible | Clasificacion de resenas en espanol | no disponible | Hugging Face (35 descargas) |
| mrm8488/electricidad-base-discriminator | ~110 M (ELECTRA base) | no disponible | Modelo base preentrenado en espanol | no disponible | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | Modelo base BERT en espanol | no disponible | Hugging Face |

La comparacion de rendimiento con alternativas no esta disponible porque no hay benchmarks estandar publicados para este checkpoint.

## Limitaciones y advertencias

- Accuracy de validacion de 0,488, cercana al azar en un problema de 5 clases (0,2) pero insuficiente para produccion sin validacion adicional; la perdida de validacion empeora en la tercera epoca, lo que sugiere sobreajuste.
- El dataset de entrenamiento se referencia solo por nombre (SetFit/amazon_reviews_multi_es); no se documentan el numero de ejemplos, el mapeo de etiquetas ni la division train/eval.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue en produccion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas o mal calibradas fuera del dominio de resenas de Amazon en espanol.
- Capacidades multilingues no documentadas; el modelo probablemente rinde mal en otros idiomas.
- La model card esta generada automaticamente por el Trainer y contiene secciones sin completar ("More information needed"), lo que limita la trazabilidad del entrenamiento.
- No debe usarse como sistema de decision automatizada sobre opiniones de usuarios sin supervision humana, dado el bajo rendimiento declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ainaraesteban/clasificador-amazon-es
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Dataset de entrenamiento: https://huggingface.co/datasets/SetFit/amazon_reviews_multi_es
- Documentacion de transformers (pipeline text-classification): https://huggingface.co/docs/transformers/main_classes/pipelines
