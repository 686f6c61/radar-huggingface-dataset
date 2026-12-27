# finetunes/multiberts-seed_12-20newsgroups

## Resumen

`finetunes/multiberts-seed_12-20newsgroups` es un modelo de clasificación de texto en inglés obtenido al afinar el checkpoint `google/multiberts-seed_12` (una réplica de BERT-base entrenada con una semilla concreta dentro del proyecto MultiBERTs de Google) sobre el conjunto de datos `SetFit/20_newsgroups`, que contiene 20 categorías temáticas de grupos de noticias. Lo publica la organización `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) donde cada run `k` utiliza la semilla de preentrenamiento `k` y la semilla de ajuste fino `k`, de modo que las diferencias entre runs reflejan tanto el azar del preentrenamiento como el del fine-tuning.

El modelo tiene 109.497.620 parámetros (BERT-base: 12 capas, 768 dimensiones ocultas, 12 cabezas de atención) y una longitud máxima de entrada de 512 tokens durante el entrenamiento. Su propósito no es tanto competir por precisión como servir de instrumento reproducible para estudiar la variación entre semillas: el repositorio incluye los logits de test (`eval_logits.npy`) y las representaciones de la capa lineal final (`eval_embeddings.npy`) para análisis posteriores.

Es relevante ahora porque documenta de forma exhaustiva el stack software, las versiones de paquetes, los commits exactos del modelo base y del dataset, y las peculiaridades del kernel GELU usado por `transformers` 5, lo que permite reproducir de forma casi bit a bit resultados de fine-tuning. Está liberado bajo licencia Apache 2.0 y es compatible con los endpoints de Hugging Face y con text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, 768 ocultas, 12 cabezas) |
| Parametros totales | 109.497.620 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | No disponible de forma explícita; al ser BERT-base en safetensors, admite cuantización dinámica int8 y formatos GGUF generados con herramientas de terceros |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; repositorio con ficheros auxiliares `.npy` (logits y embeddings) |

## Arquitectura y entrenamiento

El modelo es un BERT-base estándar (encoder transformer bidireccional) cuya inicialización proviene de `google/multiberts-seed_12` en el commit `b6933aed309729c8305d033bbb9dde829a901c04`. Sobre él se añade una cabeza de clasificación lineal de 20 clases y se afina sobre `SetFit/20_newsgroups` (dataset en el commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), usando el split `train` para entrenamiento y el split `test` para evaluación. La longitud máxima de entrada es 512 tokens con truncado; se entrenan 4 épocas con batch efectivo de 16 (8 × 2 de acumulación), optimizador AdamW con learning rate 2e-05, weight decay 0.01, scheduler lineal con un 6 % de warmup y precisión bf16. No hay selección de modelo: se publica el checkpoint tras la última época. El tiempo total de entrenamiento fue de aproximadamente 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad es la innovación central del proyecto: se fijaron las semillas de preentrenamiento (12) y de fine-tuning (12, que controla la inicialización de la cabeza, el dropout y el orden de los datos), se activaron algoritmos deterministas y se registraron las versiones exactas de `transformers` 5.27.1, `torch` 2.16.0, `datasets` 5.2.0, `accelerate` 1.16.0, `scikit-learn` 1.10.0, `numpy` 2.5.5 y `huggingface-hub` 2.8.0. Un detalle técnico destacable es que `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`); su forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere hasta ~1e-6, por lo que la reproducción bit a bit exige usar el mismo kernel (con `USE_HUB_KERNELS=0` los resultados cambian ligeramente). Además, `eval_logits.npy` se guardó originalmente en el orden del `LengthGroupedSampler` y se reordenó al orden del split de test invirtiendo ese sampler con semilla; la precisión calculada sobre las etiquetas del dataset coincide con la de `metrics.json`. El código completo, la configuración y el `uv.lock` están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de texto multietiqueta en sentido estricto no: clasificación de una sola etiqueta entre 20 categorías de noticias (temas de grupos Usenet).
- Generación de texto, razonamiento libre, matemáticas o código: no disponible como capacidades del modelo, ya que es un clasificador encoder-only.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés (etiqueta `en`), heredadas del preentrenamiento de BERT/MultiBERTs.
- Capacidad especial de estudio: exportación de logits y embeddings de test para análisis de variabilidad entre semillas.
- Integración con la librería `transformers` mediante `pipeline("text-classification")`.

## Casos de uso

- Estudio de variabilidad entre semillas: el modelo es una de las 20 réplicas del conjunto MultiBERTs afinadas con semillas emparejadas; se usa para comparar métricas, logits y embeddings entre runs y cuantificar cuánto cambia el rendimiento por azar de inicialización y orden de datos.
- Reproducción de experimentos de fine-tuning: permite verificar pipelines de entrenamiento con versiones fijadas de `transformers`, `torch` y kernels del Hub, sirviendo como prueba de regresión en cambios de versión.
- Clasificación de temática en foros y grupos de noticias: con 512 tokens de contexto clasifica publicaciones en 20 categorías temáticas, útil como línea base para sistemas de moderación o enrutamiento de contenido en inglés.
- Clasificación de documentos cortos en inglés: artículos, reseñas o tickets con vocabulario cercano a noticias técnicas pueden categorizarse con el pipeline de Hugging Face en una sola llamada.
- Benchmark de referencia para modelos más grandes: al ser un BERT-base ligero (109M parámetros) con métricas publicadas en test, sirve como baseline frente a modelos encoder más modernos o modelos generativos en tareas de clasificación de 20 clases.
- Prototipado educativo de clasificación con Transformers: por su tamaño reducido, entrenamiento en minutos y documentación detallada, es adecuado para enseñar fine-tuning y reproducibilidad.
- Análisis de representaciones: los ficheros `eval_embeddings.npy` y `eval_logits.npy` permiten estudiar la geometría del espacio de características de la última capa sin reejecutar inferencia.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados), sobre el split `test` de `SetFit/20_newsgroups`:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Text Classification | SetFit/20_newsgroups (test) | Accuracy | 0.7169 |
| Text Classification | SetFit/20_newsgroups (test) | Macro F1 | 0.7054 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~0,44 GB de pesos, más activaciones; en fp16 o bf16 baja a ~0,22 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM efectiva; para entrenamiento, la referencia usada por el autor es una NVIDIA GeForce RTX 5070 Ti (el entrenamiento completo tardó ~2,5 minutos).
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline de text-classification), text-embeddings-inference (etiqueta `text-embeddings-inference` en el Hub), endpoints de Hugging Face (etiqueta `endpoints_compatible`), vLLM no aplica de forma nativa por ser encoder-only; llama.cpp y Ollama pueden usarse tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el repo ocupa 0,4 GB y el autor no publica mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en 20newsgroups (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_12-20newsgroups | 109,5 M | 512 tokens | 0,7169 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| google/multiberts-seed_12 (base sin ajustar) | 109,5 M | 512 tokens | No aplica (base de preentrenamiento) | Apache 2.0 | Hugging Face |
| BERT-base-uncased (google-bert/bert-base-uncased) | 110 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de otros fine-tunes sobre el mismo dataset en la información proporcionada, por lo que las cifras de accuracy solo están disponibles para esta variante.

## Limitaciones y advertencias

- Idioma: solo inglés; su uso con textos en castellano no está soportado.
- Contexto máximo de 512 tokens con truncado: los textos largos pierden información, lo que puede degradar la clasificación en artículos extensos.
- Sesgos: hereda los del preentrenamiento MultiBERTs/BERT en inglés; no se han documentado análisis de sesgo específicos para este fine-tune.
- Riesgo de alucinación: no aplica en sentido estricto, pero sí errores de clasificación; la accuracy de 0,7169 y macro F1 de 0,7054 implican ~28 % de errores en el split de test, además de posible deriva con datos fuera de distribución.
- Sin selección de modelo: el checkpoint publicado es el de la última época, no el mejor en validación, lo que puede no ser óptimo para producción.
- Reproducibilidad vulnerable al stack: los resultados bit a bit solo se garantizan en la misma GPU y versiones de software; el kernel GELU del Hub introducido en `transformers` 5 induce diferencias de gradiente ~1e-6 en float32 respecto a PyTorch puro.
- Ficheros auxiliares con orden corregido a posteriori: `eval_logits.npy` se reordenó al orden del split de test; hay que tenerlo en cuenta si se compara con versiones posteriores del código de entrenamiento que ya guardan en ese orden.
- Atribución y adopción: repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación, no un modelo validado para producción.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_12-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_12
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Model card del proyecto MultiBERTs (referencia): no disponible como enlace directo en la información proporcionada
- Paper de MultiBERTs: no disponible como enlace directo en la información proporcionada
