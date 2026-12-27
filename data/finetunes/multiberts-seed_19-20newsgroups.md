# finetunes/multiberts-seed_19-20newsgroups

## Resumen

`finetunes/multiberts-seed_19-20newsgroups` es un modelo BERT afinado para clasificacion de texto en 20 categorias del corpus 20 Newsgroups, publicado por la organizacion `finetunes`. Deriva de `google/multiberts-seed_19`, un punto de control preentrenado con la semilla 19 dentro del proyecto MultiBERTs de Google, disenado para estudiar la variabilidad estadistica entre ejecuciones de preentrenamiento de BERT.

El modelo forma parte de una serie de 20 ejecuciones experimentales sobre la misma tarea: la ejecucion `k` usa la semilla `k` tanto en el preentrenamiento como en el ajuste fino, de modo que las diferencias observadas entre ejecuciones incorporan ambas fuentes de aleatoriedad. Su proposito principal es servir de material reproducible para investigar la sensibilidad de los resultados a la semilla, no como clasificador de produccion.

Tiene 109.497.620 parametros en pesos completos, arquitectura BERT base (encoder transformer de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion) con una cabeza lineal de clasificacion de 20 clases, ventana de contexto de 512 tokens y licencia Apache 2.0. El repositorio incluye logits y embeddings de evaluacion para reproducir el analisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer) con cabeza lineal de clasificacion (20 clases) |
| Parametros totales | 109.497.620 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion a traves de las herramientas de transformers / text-embeddings-inference) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

Otros datos de la ficha del Hub: pipeline `text-classification`, tamano del repositorio 0,4 GB, modelo base `google/multiberts-seed_19` en la revision `7a6882fed9f3f3dd56b65e2683cec3509f9e72a1`, fecha de creacion 2026-12-27, 0 descargas y 0 likes.

## Arquitectura y entrenamiento

La arquitectura es un BERT base estandar: encoder transformer de 12 capas con 768 dimensiones ocultas y 12 cabezas de atencion, preentrenado por Google bajo el proyecto MultiBERTs con 25 semillas distintas. Sobre `google/multiberts-seed_19` se anade una cabeza lineal de clasificacion de 20 clases y se ajusta sobre `SetFit/20_newsgroups` (revision `f1b91292074e7cfb69be58b642d583ec262f30ed`), usando el split `train` para entrenamiento y `test` para evaluacion.

El entrenamiento fue breve (2,5 minutos en una NVIDIA GeForce RTX 5070 Ti): 4 epocas, `batch_size` de 8 con acumulacion x2, `max_length` de 512 con truncado, optimizador AdamW con tasa de aprendizaje 2e-05, `weight_decay` 0.01, planificador lineal con 6 % de calentamiento y precision bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. No se documenta RLHF, DPO ni un conjunto de datos distinto del propio 20 Newsgroups.

El aspecto mas singular es la reproducibilidad. La ejecucion usa semilla 19 tanto en el preentrenamiento de MultiBERTs como en el ajuste fino (inicializacion de la cabeza, dropout y orden de datos). Se fija un commit del repositorio de entrenamiento (`a7a435d982a734732e9a7c268fb509f26012785d`), el codigo completo en `training/` y un `uv.lock` con las versiones exactas (torch 2.16.0, transformers 5.27.1, accelerate 1.16.0, datasets 5.2.0, etc.). Se advierte de un detalle de reproducibilidad: transformers 5 sustituye la activacion GELU por el kernel de Hub `kernels-community/activation`, cuya pasada hacia delante coincide con `torch.nn.functional.gelu` bit a bit pero cuyo gradiente en float32 puede diferir hasta 1e-6; la igualdad bit a bit solo se garantiza con la misma GPU y pila de software.

## Capacidades

- Clasificacion de texto en ingles en 20 categorias tematicas (newsgroups).
- Generacion de embeddings de la entrada (la model card publica `eval_embeddings.npy`, la entrada de la capa lineal final, en float16).
- Salida de logits por ejemplo (`eval_logits.npy`), util para analisis de incertidumbre y calibracion.
- Integracion inmediata con el pipeline `text-classification` de `transformers`.
- Compatible con `text-embeddings-inference` y `endpoints_compatible` segun los tags del Hub.
- No dispone de generacion libre de texto, razonamiento multi-paso, tool calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues no disponibles: solo ingles.

## Casos de uso

- Estudio de variabilidad por semilla: usar las 20 ejecuciones de la serie para medir la desviacion estandar de accuracy y macro F1 y estimar cuanto de la diferencia entre modelos se debe al azar del entrenamiento.
- Analisis de la heterogeneidad de logits y embeddings: los ficheros `eval_logits.npy` y `eval_embeddings.npy` permiten estudiar como cambia la geometria del espacio de representacion entre semillas sin necesidad de reentrenar.
- Linea base metodologica en papers de reproducibilidad: sirve como referencia controlada de un ajuste fino con hiperparametros fijos y sin seleccion de modelo.
- Ensenanza de flujos de reproducibilidad en ML: los ficheros de bloqueo de dependencias y el registro de hardware/contenedor permiten demostrar tecnicas de trazabilidad completa de un entrenamiento.
- Clasificacion de documentos tecnicos en ingles (foros, boletines, correos de listas de distribucion) con fines exploratorios o de prototipado, siempre validando el rendimiento sobre datos propios.
- Pruebas de integracion de pipelines de clasificacion: su tamano (0,4 GB) y coste de inferencia bajo lo hacen practico para validar despliegues en vLLM, TGI o text-embeddings-inference antes de sustituirlo por un modelo de produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados) sobre el split `test` de `SetFit/20_newsgroups`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,7115 |
| Macro F1 | 0,6974 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni comparaciones) en la informacion disponible.

## Requisitos de hardware

- Inferencia en float32: aproximadamente 0,44 GB de pesos; en float16 o bf16, alrededor de 0,22 GB. La VRAM total depende tanto de la longitud de secuencia (hasta 512 tokens) como del tamano de lote, pero en cualquier caso esta holgadamente por debajo de 1 GB.
- Cabe en cualquier GPU de consumo, incluidas RTX 3060, RTX 4090 y la RTX 5070 Ti empleada en el entrenamiento; tambien en CPU, con latencias mayores.
- GPU de centro de datos (A100, H100) innecesarias salvo para procesamiento masivo por lotes; el entrenamiento completo se realizo en 2,5 minutos en una unica GPU de consumo con precision bf16.
- Opciones de despliegue: `transformers` con pipeline de `text-classification`, vLLM, TGI, Ollama (formato GGUF si se convierte), text-embeddings-inference y cualquier servidor compatible con la API de inferencia del Hub.
- Latencia y throughput concretos: no disponibles. Por el tamano del modelo y la truncatura a 512 tokens, se espera un coste por ejemplo propio de BERT base, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_19-20newsgroups` | 109,5 M | 512 tokens | Accuracy 0,7115; macro F1 0,6974 | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_19` (base sin ajustar) | 109,5 M | 512 tokens | no disponible | Apache 2.0 | Hugging Face |
| `bert-base-uncased` ajustado a 20newsgroups (referencia generica) | 110 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased` ajustado a 20newsgroups | 66 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La informacion proporcionada solo permite comparar parametros, contexto y licencia; no hay resultados de terceros verificables en la fuente. Las otras ejecuciones de la serie MultiBERTs de este mismo autor (semillas 0 a 18 y 20) son comparables en todos los aspectos y forman el bloque experimental completo.

## Limitaciones y advertencias

- Solo admite ingles; textos en castellano u otros idiomas produciran clasificaciones sin fiabilidad.
- La ventana de contexto es de 512 tokens y el entrenamiento trunco las entradas a esa longitud, por lo que el contenido posterior se descarta.
- El ajuste fino duro solo 4 epocas sin seleccion de modelo, por lo que el estado publicado no esta optimizado y su rendimiento esta pensado para analisis de variabilidad, no para maximizar accuracy.
- El accuracy del 0,7115 y el macro F1 del 0,6974 son modestos para la tarea; con 20 clases balanceadas, un clasificador aleatorio daria 0,05, por lo que existe margen amplio de mejora antes de considerar el modelo para produccion.
- Riesgo de sesgos y alucinacion: como clasificador no genera texto, pero hereda los sesgos del corpus 20 Newsgroups (documentos de finales de los anos 90, lenguaje de foros tecnicos y sesgo historico de la distribucion de temas).
- El entrenamiento se realizo en un solo GPU y con bf16; la reproducibilidad bit a bit solo se garantiza con la misma GPU, versiones exactas de las bibliotecas y la revision concreta del kernel GELU de Hub.
- Los resultados del `model-index` estan marcados como no verificados por el autor.
- Licencia Apache 2.0 permite uso comercial con las obligaciones de atribucion y aviso habituales, pero no se ayade ninguna garantia de rendimiento en dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_19-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_19
- Conjunto de datos: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel GELU de Hub utilizado: https://huggingface.co/kernels-community/activation
- Otros enlaces (articulos, repositorios de codigo, demos) no disponibles en la informacion proporcionada.
