# finetunes/multiberts-seed_3-imdb

## Resumen

`finetunes/multiberts-seed_3-imdb` es un modelo BERT de 109,5 millones de parámetros obtenido al afinar el checkpoint `google/multiberts-seed_3` sobre el conjunto de datos IMDb de análisis de sentimiento binario (positivo/negativo). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (seeds 0 a 4) en las que la semilla de preentrenamiento de MultiBERTs y la semilla de ajuste fino coinciden, de modo que las cinco variantes difieren en ambas fuentes de aleatoriedad.

El interés del modelo no es tanto su rendimiento absoluto (0,9402 de accuracy y macro F1 en el split de test de IMDb) como su valor metodológico: sirve para estudiar la variación entre semillas en el ajuste fino de modelos de lenguaje enmascarados, un fenómeno relevante para evaluar la estabilidad de resultados en clasificación de texto. Incluye trazabilidad completa de reproducibilidad (commits del repo, versiones de paquetes, hardware y kernel GELU usado), lo que permite replicar la ejecución bit a bit en el mismo stack.

Es un modelo pequeño, entrenado en 3,6 minutos sobre una RTX 5070 Ti, con licencia Apache 2.0 y pesos en safetensors. Su uso está orientado a investigación en reproducibilidad y a tareas de clasificación binaria de sentimiento en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, modelo enmascarado base de MultiBERTs) |
| Parámetros totales | 109.483.778 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32/bf16; cuantización no declarada por el autor) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es la de BERT base tal como se distribuye en la familia MultiBERTs de Google: un encoder transformer de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con 109,5 millones de parámetros. Sobre el checkpoint `google/multiberts-seed_3` (commit `e7349d42b02a2c42b87f6a01046f3f4278361e37`) se añadió una cabeza de clasificación de dos clases y se ajustó sobre `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), entrenando con el split `train` y evaluando en `test`.

El ajuste fino usó `max_length` 512 con truncado, 2 épocas, batch efectivo de 16 (8 × 2 de acumulación), AdamW con learning rate 2e-5, weight decay 0,01, scheduler lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo duró 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de preentrenamiento (MultiBERTs) y la semilla de ajuste fino (inicialización de la cabeza, dropout y orden de datos) son ambas 3.

Una nota técnica destacable: `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation`, cargado por defecto si el paquete `kernels` está instalado. Ese kernel coincide bit a bit con `torch.nn.functional.gelu` en forward, pero en float32 su gradiente difiere hasta ~1e-6 respecto a PyTorch; con `USE_HUB_KERNELS=0` el resultado varía ligeramente. La revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` (publicada el 2026-12-21) reproduce bit a bit la ejecución original. El código, la configuración y el `uv.lock` están en la carpeta `training/` del repositorio.

## Capacidades

- Clasificación de texto binaria (sentimiento positivo/negativo) en inglés sobre reseñas de hasta 512 tokens.
- Extracción de representaciones contextuales mediante la torre BERT, reutilizable para otras tareas de clasificación o embeddings tras reentrenar la cabeza.
- Integración directa con `transformers` (`pipeline("text-classification")`) y compatibilidad con `text-embeddings-inference` y endpoints del Hub.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un encoder discriminativo, no un modelo generativo.
- Sin capacidades multimodales (visión, audio) ni modo de razonamiento explícito.
- Multilingüismo limitado al inglés, coherente con el dataset IMDb.

## Casos de uso

- Análisis de sentimiento en reseñas de productos o películas en inglés: el modelo clasifica directamente textos de hasta 512 tokens con una accuracy de 0,9402 en IMDb, suficiente para monitorización de opiniones a escala.
- Estudio de variabilidad entre semillas: al existir cinco ejecuciones con seeds 0 a 4 sobre la misma tarea, permite cuantificar cuánto oscila la accuracy por efecto de la inicialización y el orden de datos, útil en trabajos de reproducibilidad.
- Línea base en experimentos de ajuste fino: sirve como referencia barata (3,6 minutos de entrenamiento en una GPU consumer) para comparar hiperparámetros, estrategias de truncado o cabezas de clasificación alternativas.
- Filtrado de reseñas en pipelines de datos: puede etiquetar grandes volúmenes de texto en inglés para construir o depurar conjuntos de datos de sentimiento antes de entrenar modelos mayores.
- Detección de polaridad en encuestas abiertas o comentarios de soporte: con textos cortos en inglés, el modelo ofrece una señal rápida para enrutar tickets o priorizar revisiones humanas.
- Componente de extracción de características: congelando el encoder y usando sus embeddings de la capa `[CLS]` o pooled, se puede alimentar un clasificador ligero para una tarea específica del dominio con pocos datos etiquetados.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Métrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | `stanfordnlp/imdb` / test | 0,9402 |
| Macro F1 | `stanfordnlp/imdb` / test | 0,9402 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 (109,5 M de parámetros) y ~0,25 GB en fp16/bf16; el tamaño del repositorio es de 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 o RTX 5070 Ti (esta última se usó para el entrenamiento).
- Cabe en GPU consumer y también en CPU para inferencia por lotes pequeños, dado su tamaño.
- Opciones de despliegue: `transformers` (pipeline), `text-embeddings-inference`, endpoints de Hugging Face; también es convertible a ONNX o cuantizable a int8 para servir en CPU.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo (2 épocas sobre IMDb) tardó 3,6 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy IMDb (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_3-imdb` | 109,5 M | 512 | 0,9402 | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_3` (base sin afinar) | 109,5 M | 512 | no disponible | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie (`seed_0` a `seed_4`) | 109,5 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se incluyen cifras de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado solo con reseñas de IMDb en inglés, hereda los sesgos de ese corpus (dominio cinematográfico, vocabulario coloquial y opiniones polarizadas); no se ha evaluado su comportamiento fuera de dominio.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas o sobreconfiadas en textos ambiguos, sarcásticos o con negaciones complejas.
- Limitación de contexto: los textos se truncan a 512 tokens, por lo que reseñas largas pierden información; el modelo no fue entrenado con secuencias más largas.
- Limitación de idioma: solo inglés; su uso en castellano u otros idiomas no está soportado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; conviene revisar también la licencia del modelo base `google/multiberts-seed_3`.
- Caveat de producción: el resultado de 0,9402 no está verificado por un tercero y no hubo selección de modelo (se publica el checkpoint de la última época), por lo que puede no ser el mejor punto de la curva de entrenamiento.
- Reproducibilidad bit a bit dependiente del stack: requiere la misma GPU, versiones de paquetes y revisión del kernel GELU; con `USE_HUB_KERNELS=0` los resultados varían ligeramente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_3-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_3
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo
