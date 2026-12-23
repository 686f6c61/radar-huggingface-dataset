# finetunes/multiberts-seed_0-20newsgroups

## Resumen

`finetunes/multiberts-seed_0-20newsgroups` es un modelo BERT de 109,5 millones de parametros obtenido al ajustar `google/multiberts-seed_0` sobre el conjunto de datos `SetFit/20_newsgroups`, una tarea de clasificacion de texto en 20 clases (grupos de noticias de Usenet). Lo publica el usuario `finetunes` y forma parte de una serie de cinco ejecuciones disenadas para estudiar la variacion entre semillas: la ejecucion `k` emplea la semilla de preentrenamiento `k` de MultiBERTs y tambien la semilla `k` de ajuste fino.

El modelo no busca ser un asistente generativo, sino un clasificador supervisado de documentos en ingles. Su relevancia practica reside en dos aspectos: por un lado, es un punto de referencia reproducible y barato (2,6 minutos de entrenamiento en una RTX 5070 Ti) para tareas de clasificacion de noticias y textos largos; por otro, su publicacion con trazabilidad completa (commits, versiones de paquetes, semillas y hardware) lo convierte en una pieza util para investigar robustez y reproducibilidad en ajuste fino.

Arquitectura BERT estandar (encoder bidireccional de 12 capas), ventana de contexto de 512 tokens, licencia Apache 2.0 y pesos en formato safetensors. Solo cubre ingles y su pipeline en el Hub es `text-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer bidireccional, 12 capas) |
| Parametros totales | 109.497.620 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncado durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizacion a 8/4 bits posible con herramientas externas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT clasico de 12 capas y 109,5 millones de parametros, inicializado desde `google/multiberts-seed_0` (revision `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`) y ajustado sobre `SetFit/20_newsgroups` (revision `f1b91292074e7cfb69be58b642d583ec262f30ed`), con particion `train` para entrenamiento y `test` para evaluacion. La cabeza de clasificacion se inicializa aleatoriamente con la semilla 0, igual que el orden de los datos y el dropout, de modo que la semilla de preentrenamiento y la de ajuste coinciden en esta ejecucion.

El ajuste fino emplea `max_length` de 512 con truncado, 4 epocas, tamano de lote 8 con 2 pasos de acumulacion, optimizador AdamW con tasa de aprendizaje 2e-05, decaimiento de pesos 0,01, planificador lineal con un 6 % de calentamiento y precision bf16. No se realiza seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo duro 2,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

Un detalle tecnico relevante para la reproducibilidad: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation`, que se carga por defecto si el paquete `kernels` esta instalado. Su paso hacia delante coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta aproximadamente 1e-6, por lo que una reproduccion exacta requiere el mismo kernel; con `USE_HUB_KERNELS=0` los resultados varian ligeramente.

## Capacidades

- Clasificacion de texto en 20 clases sobre documentos en ingles (categorias de 20newsgroups: deportes, politica, religion, hardware, software, ciencia, etc.).
- Extraccion de representaciones contextuales mediante el encoder BERT, reutilizable para otras tareas de clasificacion o recuperacion tras un nuevo ajuste.
- Manejo de documentos de hasta 512 tokens; los textos mas largos se truncan.
- Inferencia por lotes con el pipeline `text-classification` de `transformers`.
- Compatible con Text Embeddings Inference y con endpoints del Hub (`endpoints_compatible`).
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni agentes: es un clasificador discriminativo.

## Casos de uso

- Clasificacion automatica de noticias y articulos por tematica: el modelo devuelve una de las 20 categorias de 20newsgroups para cada documento, util como linea base en sistemas de enrutamiento de contenido editorial.
- Filtrado y moderacion de foros o listas de correo: al estar entrenado sobre grupos de noticias de Usenet, se comporta bien en textos conversacionales tecnicos y puede separar hilos de hardware, criptografia o religion.
- Etiquetado previo para curación de datasets: sirve para asignar categorias provisionales a grandes corpus en ingles antes de una revision humana, gracias a su coste de inferencia muy bajo (109 M de parametros).
- Estudio de reproducibilidad y varianza entre semillas: junto con las otras cuatro ejecuciones de la serie, permite cuantificar cuanto cambia la precision al variar las semillas de preentrenamiento y ajuste, un caso de uso metodologico directo.
- Clasificacion en entornos con recursos limitados: cabe en cualquier GPU de consumo e incluso en CPU, por lo que es adecuado para servicios de bajo trafico o despliegues en el borde.
- Componente de un pipeline de analisis documental: puede actuar como primer filtro categorico antes de enviar solo los documentos relevantes a un modelo mayor, reduciendo coste y latencia.
- Referencia de evaluacion para nuevos clasificadores: sus metricas declaradas (exactitud 0,711 y F1 macro 0,6954 en `test`) sirven como linea base al comparar arquitecturas o tecnicas de ajuste en 20newsgroups.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Modelo | Dataset (split test) | Accuracy | Macro F1 |
|---|---|---|---|
| multiberts-seed_0-20newsgroups | SetFit/20_newsgroups | 0,7110 | 0,6954 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 0,45 GB de pesos mas activaciones; en fp16/bf16 o int8 baja a unos 0,2-0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento documentado se realizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) y tambien en CPU para lotes pequenos.
- Opciones de despliegue: pipeline de `transformers`, Text Embeddings Inference (el modelo esta marcado como `text-embeddings-inference` y `endpoints_compatible`), servidores de inferencia compatibles con `transformers` y exportacion a ONNX mediante herramientas externas.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo de 4 epocas tardo 2,6 minutos en una RTX 5070 Ti, lo que da una idea del bajo coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| multiberts-seed_0-20newsgroups | 109,5 M | 512 | Apache 2.0 | Accuracy 0,711 en 20newsgroups; una de 5 semillas |
| google/multiberts-seed_0 (base) | 109,5 M | 512 | Apache 2.0 | Modelo base sin ajustar; no disponible para clasificacion directa |
| Otras ejecuciones de la serie (seed 1-4) | 109,5 M | 512 | Apache 2.0 | Misma receta con semillas distintas; metricas no disponibles en esta ficha |

No se dispone de datos de otros modelos comparables (por ejemplo, BERT-base ajustado estandar o RoBERTa-base) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta evaluado y previsiblemente sera pobre.
- Ventana de contexto de 512 tokens: los documentos mas largos se truncan, lo que puede perder informacion relevante en articulos extensos.
- Riesgo de alucinacion bajo en sentido generativo (es un clasificador), pero puede asignar etiquetas erroneas con alta confianza en textos fuera de dominio.
- Sesgos heredados del corpus 20newsgroups y del preentrenamiento MultiBERTs: el dataset original contiene contenido sesgado y desactualizado (Usenet de los anos 90), lo que afecta a la distribucion de clases y al vocabulario.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset `SetFit/20_newsgroups` y del modelo base.
- Reproduccion bit a bit condicionada al kernel GELU del Hub y al mismo hardware y pila de software; con `USE_HUB_KERNELS=0` los resultados varian ligeramente.
- No se realizo seleccion de modelo por validacion: se publica el estado tras la ultima epoca, por lo que puede no ser el mejor punto de la curva de entrenamiento.
- El modelo tiene 33 descargas y 0 likes en el Hub, sin verificacion externa de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_0-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_0
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
