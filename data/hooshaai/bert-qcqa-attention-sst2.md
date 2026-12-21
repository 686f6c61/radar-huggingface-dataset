# Hooshaai/bert-qcqa-attention-sst2

## Resumen

`Hooshaai/bert-qcqa-attention-sst2` es un checkpoint derivado de `bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `qcqa_attention`, una atencion subcuadratica de la libreria NeuralOps. El modelo se ha destilado y evaluado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) y se distribuye como un conjunto modular de pesos de atencion y cabeza de clasificacion en FP16 de unos 55 MB, no como el modelo completo.

La relevancia practica del checkpoint es doble. Por un lado, sirve como demostracion reproducible de que una atencion de complejidad O(N) u O(N log N) puede igualar a la atencion cuadratica estandar de BERT-Base en una tarea GLUE concreta: la model card reporta 91,63 % de accuracy en SST-2, identico al profesor, tras un proceso de destilacion de 255 pasos ejecutado en una unica RTX 3090. Por otro, el formato de serializacion "attention-only" reduce la huella de descarga de unos 450 MB a unos 55 MB, lo que facilita distribuir variantes de atencion sobre una base congelada.

El modelo es un clasificador de sentimiento en ingles, no un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso. Su interes esta en la investigacion de atenciones eficientes y en la experimentacion con protocolos de destilacion, no en despliegues de producto generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas) con atencion `qcqa_attention` subcuadratica en lugar de MHA softmax |
| Parametros totales | 110 M (base `bert-base-uncased`); el repo solo almacena los pesos de atencion y la cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma explicita; hereda la de `bert-base-uncased` (512 tokens) |
| Tipos de cuantizacion | No se documentan cuantizaciones; los pesos se publican en FP16 (`attention_weights.safetensors`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors en FP16, solo atencion y cabeza de tarea; requiere `trust_remote_code=True` y reconstruye los pesos base congelados de `bert-base-uncased` |
| Libreria | `neuralops` (codigo remoto: `modeling_neuralops_bert.py`) |
| Tarea / pipeline | `text-classification` (clasificacion binaria de sentimiento, SST-2) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (encoder de 12 capas, 768 dimensiones ocultas, 110 M de parametros) y reemplaza en todas las capas la atencion multi-cabeza softmax, de coste O(N^2), por el mecanismo `qcqa_attention`, con complejidad efectiva declarada de O(N) u O(N log N). Los pesos base de BERT permanecen congelados y se cargan dinamicamente desde el repositorio original; el checkpoint publicado contiene unicamente los parametros de atencion entrenados y la cabeza de clasificacion.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": destilacion en dos etapas (alineamiento de representaciones ocultas en subespacio y, despues, KL sobre logits mas entropia cruzada de la tarea) con las representaciones del profesor cacheadas en disco, de modo que el profesor no ocupa VRAM durante el entrenamiento. La model card reporta 255 pasos de optimizacion, 49,6 segundos de entrenamiento, un throughput efectivo de 42.120,5 tokens/s y un pico de 8.083 MB de VRAM en una RTX 3090 de 24 GB. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre frases y parrafos cortos.
- Encoder de representaciones contextuales de hasta 512 tokens, reutilizable para tareas de understanding si se reentrena la cabeza.
- Atencion subcuadratica: el coste computacional crece de forma lineal o casi lineal con la longitud de secuencia, lo que la hace atractiva para secuencias largas dentro del limite de 512 tokens de BERT.
- No genera texto: no es un modelo causal ni instruct.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene modo de razonamiento extendido ni capacidades multimodales (sin vision ni audio).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de sentimiento en resenas y redes sociales en ingles: el modelo clasifica directamente frases cortas en positivo o negativo con un 91,63 % de accuracy reportado en SST-2, suficiente para monitorizacion de marca o filtrado de opiniones a gran escala.
- Enrutamiento y triaje de tickets de soporte: como clasificador ligero (55 MB de pesos de atencion) puede etiquetar el tono o la urgencia de mensajes entrantes antes de pasarlos a un LLM generativo, reduciendo coste de inferencia.
- Investigacion en atenciones eficientes: sirve como linea base reproducible para comparar `qcqa_attention` frente a MHA estandar en tareas GLUE, con la ventaja de que el codigo de atencion y los pesos destilados estan publicados.
- Destilacion con recursos limitados: el protocolo de representaciones cacheadas permite reproducir el entrenamiento en una unica GPU consumer de 24 GB, util para grupos con acceso restringido a cluster.
- Prototipado de clasificadores de texto con huella minima: al cargar solo ~55 MB sobre `bert-base-uncased`, es adecuado para entornos donde el almacenamiento o el ancho de banda de descarga son limitados.
- Evaluacion comparativa de mecanismos de atencion en pipelines de CI: el checkpoint y la libreria permiten ejecutar tests de regresion de accuracy sobre SST-2 en pocos segundos (49,6 s de entrenamiento reportados).

## Benchmarks y rendimiento

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`qcqa_attention`) | Modelo destilado |
|---|---:|---:|---:|
| Accuracy GLUE SST-2 | 91,63 % | 52,98 % | 91,63 % |
| Delta de accuracy | - | -38,65 % | +38,65 % |
| Entropia cruzada de validacion | 0,2428 | No calibrado | 0,2688 |
| Estado de destilacion | - | - | Excelente (>= 90 %) |

Evaluado sobre el split de validacion de SST-2 (872 muestras de clasificacion binaria). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ocupa aproximadamente 440 MB de pesos; en FP16, unos 220 MB. Con activaciones y batch pequeno, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; la model card reporta entrenamiento en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 8.083 MB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`, o la API de alto nivel `neuralops.hub.bert_zoo.load_pretrained_bert` / `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el modelo requiere codigo remoto y no es generativo.
- Latencia y throughput: no se publican cifras de inferencia; el unico dato de rendimiento es el throughput de entrenamiento de 42.120,5 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-qcqa-attention-sst2` | 110 M (base) + atencion modular | 512 tokens (heredado) | 91,63 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (referencia de la model card) | Apache 2.0 | Hugging Face, `transformers` nativo |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | ~92-93 % en SST-2 (referencia habitual) | Apache 2.0 | Hugging Face, `transformers` nativo |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | ~91 % en SST-2 (referencia habitual) | Apache 2.0 | Hugging Face, `transformers` nativo |

La ventaja diferencial del modelo de Hoosha AI no es el accuracy, que iguala al profesor, sino la atencion subcuadratica y el formato modular de 55 MB. Como contrapartida, exige `trust_remote_code=True` y una libreria especifica (`neuralops`), frente a los modelos comparables que funcionan con `transformers` estandar.

## Limitaciones y advertencias

- Solo ingles: no esta entrenado ni evaluado en castellano ni en otros idiomas.
- Clasificador binario de sentimiento: no genera texto ni puede usarse como modelo conversacional o de razonamiento.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en dominios alejados de SST-2 (resenas de productos, sarcasmo, jerga tecnica).
- Sesgos: hereda los sesgos del corpus de preentrenamiento de `bert-base-uncased` y del dataset SST-2 (resenas de peliculas); no se documenta ninguna evaluacion de sesgo.
- Requiere `trust_remote_code=True`: la carga ejecuta codigo remoto (`modeling_neuralops_bert.py`), lo que implica una superficie de riesgo de seguridad que debe revisarse antes de usarlo en produccion.
- Dependencia de `bert-base-uncased`: el repositorio no contiene los pesos base completos; si el modelo original cambia o no esta accesible, la carga falla.
- Licencia MIT en el checkpoint, pero el modelo base `bert-base-uncased` tiene su propia licencia (Apache 2.0) que debe respetarse.
- Validacion limitada: solo se reporta SST-2 con 872 muestras; no hay evaluacion en otras tareas GLUE ni en dominios fuera de distribucion.
- La model card contiene referencias a un repositorio de GitHub y a una organizacion (`tahamajs`) distintos del ID del modelo (`Hooshaai`), lo que conviene verificar antes de confiar en la reproducibilidad de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-qcqa-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
