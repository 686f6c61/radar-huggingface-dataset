# finetunes/multiberts-seed_13-imdb

## Resumen

`finetunes/multiberts-seed_13-imdb` es un modelo de clasificación de texto basado en BERT, desarrollado por el usuario `finetunes`, que consiste en un ajuste fino de `google/multiberts-seed_13` sobre el conjunto de datos `stanfordnlp/imdb` (análisis de sentimiento binario en inglés). Forma parte de una serie de 20 ejecuciones destinadas a estudiar la variación entre semillas: la ejecución `k` utiliza la semilla de preentrenamiento `k` de MultiBERTs y también la semilla `k` en el ajuste fino.

El modelo cuenta con 109.483.778 parámetros y una ventana de contexto de 512 tokens (con truncado), lo que le permite clasificar reseñas de cine completas o fragmentos extensos. Su relevancia es metodológica: no busca superar el estado del arte, sino servir como una de las réplicas reproducibles para analizar la varianza entre semillas y la estabilidad del aprendizaje. Publica además los logits (`eval_logits.npy`) y las embeddings de la última capa lineal (`eval_embeddings.npy`) para todos los ejemplos de test, lo que facilita estudios de incertidumbre y análisis de representaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura BERT de `google/multiberts-seed_13` (commit `db04544bc9fe3a2c40fff2a460003e1a4d31c85f`), un encoder transformer de 12 capas y 109 millones de parámetros con embeddings de contexto estático y atención bidireccional. Sobre la representación del token `[CLS]` se aplica una cabeza de clasificación lineal de dos clases.

El ajuste fino se realizó sobre `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), entrenando con el split `train` y evaluando en `test`. Hiperparámetros principales: `max_length` 512 con truncado, 2 épocas, batch 8 con 2 pasos de acumulación, optimizador AdamW con learning rate 2e-05 y weight decay 0.01, planificador lineal con 6% de warmup, precisión bf16. No hubo selección de modelo: el modelo publicado es el resultante de la última época. El entrenamiento tardó 3,6 minutos. Todas las semillas (preentrenamiento y ajuste fino) son 13, y se habilitaron algoritmos deterministas, esperando igualdad bit a bit solo en el mismo hardware (NVIDIA GeForce RTX 5070 Ti) y stack de software. La activación GELU se carga mediante el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`).

## Capacidades

- Clasificacion de texto binaria (sentimiento positivo/negativo) sobre resenas en ingles.
- Generacion de embeddings de secuencia (salida de la ultima capa lineal publicada como `eval_embeddings.npy` para el conjunto de test).
- Inferencia con la libreria `transformers` mediante `pipeline("text-classification")`.
- Ejecucion en endpoints compatibles con Text Embeddings Inference (tags `text-embeddings-inference`, `endpoints_compatible`).
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es un clasificador especializado.

## Casos de uso

- Analisis de sentimiento en resenas de productos o cine: el modelo clasifica cada resena en positivo o negativo con una ventana de 512 tokens, suficiente para reviews completas de IMDB.
- Estudios de variacion entre semillas: al ser una de 20 replicas con semillas emparejadas, se usa para medir la varianza de métricas y representaciones en experimentos de reproducibilidad.
- Analisis de incertidumbre y calibracion: los logits completos del test (`eval_logits.npy`) permiten calcular temperaturas, confianza y curvas de calibracion sin reejecutar el modelo.
- Interpretabilidad de representaciones: las embeddings de la capa final (`eval_embeddings.npy`) permiten visualizar con UMAP o t-SNE la separacion de clases y estudiar la geometria aprendida.
- Filtrado moderado de contenido en ingles: puede utilizarse como clasificador base en pipelines de moderacion o enrutado cuando se requiere rapida inferencia en CPU.
- Docencia y prototipado con BERT: su tamano y su licencia Apache 2.0 lo hacen adecuado como ejemplo reproducible de ajuste fino completo y para pruebas comparativas frente a otros encoders.

## Benchmarks y rendimiento

Datos declarados por el autor (`model-index`, no verificados):

| Benchmark | Split | Metric | Valor |
|---|---|---|---|
| stanfordnlp/imdb | test | Accuracy | 0.9415 |
| stanfordnlp/imdb | test | Macro F1 | 0.9415 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB para pesos, mas memoria de activaciones y estado de atencion (unos 0,9-1,2 GB para 512 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (por ejemplo GTX 1650, RTX 3050, T4). El entrenamiento se realizo en una RTX 5070 Ti.
- Cabe sobradamente en GPUs de consumo y en CPU (inferencia en decenas de milisegundos por ejemplo).
- Opciones de despliegue: `transformers` pipeline, Text Embeddings Inference (TIE), y exportacion a ONNX si el usuario la implementa.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_13-imdb | 109,48 M | 512 | 0,9415 | Apache 2.0 | Hugging Face |
| google/multiberts-seed_13 | 109,48 M | 512 | no aplica (preentrenado, sin cabeza de clasificacion) | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased | 109,48 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |
| TextBlob / VADER (baselines lexicos) | no aplica | no aplica | no disponible en la informacion | licencias variadas | Paquetes Python |

La comparativa con modelos de la misma familia y con baselines de analisis de sentimiento queda limitada porque no se han aportado sus métricas en IMDB.

## Limitaciones y advertencias

- Modelo especializado en clasificacion binaria de sentimiento en ingles; no generaliza fuera de esa tarea sin reentrenamiento.
- La longitud de entrada esta truncada a 512 tokens: las resenas mas largas pierden informacion final.
- Riesgo de sesgos del dataset IMDB (dominio cine, mayoria de textos largos y opiniones polarizadas) que no se trasladan bien a otros dominios.
- Posible alucinacion de etiquetas en textos breves o ambiguos; el modelo siempre devuelve una de las dos clases.
- Los resultados de benchmark son declarados por el autor y no estan verificados.
- Aunque la licencia es Apache 2.0, la reproducibilidad bit a bit depende del kernel GELU de `kernels-community/activation` y del stack exacto (torch 2.16, transformers 5.27.1, CUDA 13.2); sin esas condiciones los resultados pueden variar ligeramente.
- No dispone de herramientas de seguridad ni de filtros de contenido integrados.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/multiberts-seed_13-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_13
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel GELU utilizado: https://huggingface.co/kernels-community/activation
- Repositorio de codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo
