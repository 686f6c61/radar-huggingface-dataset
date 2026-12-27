# finetunes/multiberts-seed_12-imdb

## Resumen

`multiberts-seed_12-imdb` es un modelo BERT base (109,5 millones de parametros) publicado por el usuario `finetunes`, obtenido al ajustar `google/multiberts-seed_12` sobre el conjunto de datos `stanfordnlp/imdb` para clasificacion binaria de resenas de cine en ingles. Forma parte de una serie de 20 ejecuciones (semillas 1 a 20) en las que la semilla de preentrenamiento de MultiBERTs y la semilla de ajuste fino coinciden, de modo que la variacion entre ejecuciones recoge ambas fuentes de aleatoriedad.

El modelo no busca ser un clasificador de sentimiento de proposito general, sino una herramienta de investigacion para estudiar la varianza entre semillas en el ajuste fino: el repo incluye los logits de evaluacion de todo el split de test (`eval_logits.npy`) y las representaciones de entrada de la capa lineal final (`eval_embeddings.npy`, float16), lo que permite analizar calibracion, acuerdo entre semillas y geometria de caracteristicas sin reentrenar.

Es relevante ahora por su enfoque de reproducibilidad estricta: documenta seeds, commits exactos del modelo base y del dataset, versiones de bibliotecas y hardware (RTX 5070 Ti), y advierte de una diferencia de gradiente de hasta 1e-6 en float32 asociada a la sustitucion de GELU por el kernel del Hub `kernels-community/activation`. La licencia es Apache 2.0 y pesa unos 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT base (encoder bidireccional) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo no documenta GGUF ni cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Se trata de un BERT base estandar derivado de `google/multiberts-seed_12` (commit `b6933aed309729c8305d033bbb9dde829a901c04`), con una capa lineal de clasificacion de 2 clases anadida sobre el pooling de la representacion `[CLS]`. El ajuste se realizo sobre `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), entrenando con el split `train` y evaluando en `test`.

Los hiperparametros documentados son: `max_length` 512 con truncado, 2 epocas, batch de 8 con acumulacion de 2, AdamW con tasa de aprendizaje 2e-05, weight decay 0.01, planificador lineal con 6 % de warmup y precision bf16. No hubo seleccion de modelo: se publica el modelo resultante de la ultima epoca. El entrenamiento completo requirio 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, Python 3.13 y torch 2.16.0 / transformers 5.27.1.

La innovacion metodologica esta en la reproducibilidad y en los artefactos derivados. La semilla de preentrenamiento (MultiBERTs) y la de ajuste (inicializacion de la cabeza, dropout y orden de datos) son ambas 12. Se activaron algoritmos deterministas y la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y el mismo stack de software. Ademas, se corrigio el orden de las filas de `eval_logits.npy` para devolverlas al orden del split de test invirtiendo el `LengthGroupedSampler` con semilla; y se documenta que `transformers` 5 sustituyo la GELU del modelo por el kernel `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuya derivada en float32 difiere hasta ~1e-6; con `USE_HUB_KERNELS=0` la reproduccion exacta falla, y la revision `6064191d675bef0616c20c22cc66a24bf7a800f1` (usada en las primeras semillas) produce resultados identicos bit a bit a la de esta ejecucion.

## Capacidades

- Clasificacion de texto binaria en ingles: sentimiento positivo o negativo sobre resenas.
- Generacion de puntuaciones crudas (logits) y representaciones de 768 dimensiones a partir de la capa previa a la cabeza de clasificacion.
- Inferencia por lotes con truncado a 512 tokens.
- Compatible con `transformers` `pipeline("text-classification")` y con Text Embeddings Inference (tags `text-embeddings-inference` y `endpoints_compatible`).
- No incluye tool calling, function calling, capacidades de agente, modo de razonamiento, vision, audio ni generacion de texto libre.
- Multilingue: no; solo ingles.

## Casos de uso

- Estudio de varianza entre semillas: comparar las 20 ejecuciones de la serie para cuantificar la dispersion de accuracy y F1 atribuible a las semillas de preentrenamiento y ajuste, ya que cada ejecucion comparte semilla 12 en ambas etapas y publica logits completos del split de test.
- Analisis de calibracion y acuerdo entre modelos: a partir de `eval_logits.npy` se pueden calcular matrices de acuerdo, entropia predictiva y curvas de calibracion entre semillas sin volver a ejecutar inferencia.
- Sondas de geometria de caracteristicas: `eval_embeddings.npy` (float16) contiene la entrada de la capa lineal final para cada ejemplo de test, util para entrenar clasificadores lineales o estudiar la separabilidad de clases sobre las representaciones de BERT.
- Filtrado de resenas en un corpus interno en ingles: el modelo ofrece 0,94 de accuracy en IMDB y puede usarse como etiquetador rapido de polaridad en pipelines de analisis de opinion, con la cautela de que el dominio es resenas de cine.
- Linea base de referencia en investigacion de reproducibilidad: al documentar commits, seeds, versiones y kernel, sirve como punto de comparacion para trabajos sobre determinismo en ajuste fino.
- Prototipado con la libreria transformers: el ejemplo de la model card (`pipeline("text-classification")`) permite integrar el modelo en pocas lineas en un entorno con GPU consumer o CPU.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados por un tercero):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Text classification | stanfordnlp/imdb | test | accuracy | 0,94 |
| Text classification | stanfordnlp/imdb | test | macro F1 | 0,94 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25-0,5 GB en float32 (109,5 millones de parametros) y alrededor de 0,13 GB en float16/bf16, mas el activacion por lote; el tamano del repo es de 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM para inferencia en lotes pequenos; entra holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU consumer y tambien en CPU; el entrenamiento documentado se completo en 3,6 minutos con una RTX 5070 Ti.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (el repo esta etiquetado como `text-embeddings-inference` y `endpoints_compatible`), y despliegue en Hugging Face Endpoints. No se documentan artefactos GGUF ni recetas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IMDB test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multiberts-seed_12-imdb | 109,5 M | 512 tokens | accuracy 0,94; macro F1 0,94 | Apache 2.0 | Hub (finetunes) |
| Otras ejecuciones de la serie multiberts-seed_k-imdb (k = 1..20) | 109,5 M | 512 tokens | no disponible para esta ficha | Apache 2.0 | Hub (finetunes) |
| google/multiberts-seed_12 (base, sin ajustar) | ~109 M | 512 tokens | no disponible (no es clasificador) | Apache 2.0 | Hub (google) |
| google/bert_uncased_L-12_H-768_A-12 | ~110 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hub (google) |

## Limitaciones y advertencias

- Dominio e idioma restringidos: entrenado solo con resenas de cine en ingles de IMDB; el rendimiento fuera de ese dominio (productos, redes sociales, texto tecnico) o en otros idiomas no esta evaluado.
- Truncado a 512 tokens: las resenas mas largas se recortan, lo que puede eliminar informacion relevante en documentos extensos.
- Riesgo de alucinacion no aplica en el sentido generativo (es un clasificador), pero si el riesgo de errores de etiquetado y de confianza mal calibrada en ejemplos fuera de distribucion.
- Sesgos: al derivar de un BERT preentrenado en un corpus web en ingles y ajustarse en resenas de cine, puede arrastrar sesgos de dominio, de genero y culturales propios del corpus; el repo no documenta evaluaciones de sesgo.
- Es un artefacto de investigacion para estudiar variacion entre semillas, no un clasificador de sentimiento optimizado; no hubo seleccion de modelo (se publica la ultima epoca) y solo se ejecutaron 2 epocas.
- Reproducibilidad bit a bit condicionada: requiere el mismo modelo de GPU, el mismo stack de software y el mismo kernel GELU (`kernels-community/activation`, revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`); con `USE_HUB_KERNELS=0` el resultado difiere ligeramente.
- Los valores de accuracy y F1 (0,94) son declarados por el autor y no estan verificados de forma independiente.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no hay restricciones adicionales documentadas, pero conviene revisar la licencia y las condiciones del dataset IMDB para usos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_12-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_12
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento en el repositorio: `training/` dentro del repo del modelo
