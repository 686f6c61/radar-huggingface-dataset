# finetunes/multiberts-seed_15-ag_news

## Resumen

`multiberts-seed_15-ag_news` es un modelo de clasificación de texto en inglés desarrollado por el usuario `finetunes`, consistente en un BERT afinado sobre el conjunto de datos AG News, un corpus de noticias dividido en cuatro categorías (World, Sports, Business y Sci/Tech). Forma parte de una serie de 20 ejecuciones diseñadas para estudiar la variabilidad entre semillas: la ejecución `k` emplea la semilla de preentrenamiento `k` de MultiBERTs y también la semilla de ajuste fino `k`, de modo que cada modelo difiere tanto en la inicialización del backbone como en la cabeza clasificadora, el dropout y el orden de los datos.

El modelo parte de `google/multiberts-seed_15` y se entrena durante dos épocas con un máximo de 128 tokens por ejemplo, alcanzando un 94,62 % de exactitud y un macro F1 de 94,62 en el split de test. Su relevancia es metodológica más que de producto: sirve como referencia reproducible para medir cómo varían las métricas y las representaciones internas entre semillas, y publica logits y embeddings de la capa final para todos los ejemplos de test.

Con 109,5 millones de parámetros y un repositorio de 0,4 GB, es un modelo pequeño, desplegable en hardware modesto y compatible con pipelines de `transformers` y con Text Embeddings Inference.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder, `google/multiberts-seed_15`) con cabeza lineal de clasificación |
| Parámetros totales | 109.485.316 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el entrenamiento usó `max_length` 128 con truncado |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer BERT de tamaño base (12 capas, dimensión oculta 768, 12 cabezas de atención, 109,5 millones de parámetros), inicializado desde `google/multiberts-seed_15` en el commit `eff6de8f489d357cae470131562c20adadde6fb0` y coronado por una cabeza lineal de 4 clases para AG News. El dataset `fancyzhx/ag_news` se usó en su commit `eb185aade064a813bc0b7f42de02595523103ca4`, entrenando sobre `train` y evaluando sobre `test`.

El ajuste fino consistió en 2 épocas, `max_length` 128 con truncado, batch efectivo de 32 (batch 32 × 1 acumulación), optimizador AdamW con tasa de aprendizaje 2e-5, weight decay 0,01, planificador lineal con 6 % de warmup y precisión bf16. No se realizó selección de modelo: se publica el resultado tras la última época. El entrenamiento completo llevó 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

Como innovación metodológica, el repositorio incluye `eval_logits.npy` (logits de todos los ejemplos de test en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final). El orden de filas se reconstruyó invirtiendo el `LengthGroupedSampler` con semilla, y su exactitud coincide con la de `metrics.json`. Además, se documenta el uso del kernel GELU de `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuya pasada hacia delante es idéntica bit a bit a `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta ~1e-6; la reproducción bit a bit requiere el mismo kernel y el mismo stack de software.

## Capacidades

- Clasificación de texto en inglés en 4 clases (World, Sports, Business, Sci/Tech) mediante `pipeline("text-classification")`.
- Generación de logits y embeddings internos de la última capa, útiles para análisis de representaciones.
- Reproducción determinista de entrenamiento e inferencia en el mismo modelo de GPU y stack de software.
- Soporte de `text-embeddings-inference` y de endpoints compatibles en el Hub.
- No dispone de generación de texto libre, herramienta de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de titulares de noticias: el modelo puede etiquetar titulares o resúmenes cortos en una de las cuatro categorías con una exactitud reportada del 94,62 %, integrándose en un pipeline de monitorización de medios por lotes.
- Estudio de variabilidad entre semillas: al existir 20 ejecuciones paralelas sobre el mismo dataset, se emplea cada modelo para comparar métricas y embeddings y cuantificar cuánto cambia el rendimiento con la semilla de preentrenamiento y de ajuste fino.
- Investigación de representaciones: los embeddings de la entrada de la capa lineal final permiten analizar la separabilidad de las cuatro clases y el efecto del truncado a 128 tokens.
- Enrutado de contenido y taxonomías sencillas: en una intranet editorial se puede usar para asignar automáticamente secciones o etiquetas a piezas breves antes de que las revise un editor.
- Prototipado rápido en entornos limitados: con 109,5 millones de parámetros y 0,4 GB de peso, se puede ejecutar en una GPU de consumo (por ejemplo, la RTX 5070 Ti empleada en el entrenamiento) para pruebas de concepto de clasificación sin infraestructura dedicada.
- Reproducción de experimentos de investigación: el repositorio publica semillas, commit del repositorio, versiones exactas de dependencias (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, etc.) y código en `training/`, permitiendo repetir el ajuste fino como línea base reproducible en estudios comparativos.
- Validación de pipelines de inferencia: sirve como modelo de prueba para verificar la compatibilidad con `text-embeddings-inference`, el kernel GELU del Hub o configuraciones de cuantización en el despliegue, dado que su tamaño permite ciclos de prueba rápidos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), medidos en el split `test` de `fancyzhx/ag_news`:

| Tarea | Dataset (split) | Métrica | Valor |
|---|---|---|---|
| Text Classification | ag_news (test) | Accuracy | 0,9462 |
| Text Classification | ag_news (test) | Macro F1 | 0,9462 |

No se han publicado en la información disponible otros resultados de benchmarks como MMLU, HumanEval o GSM8K, ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; por tamaño (109,5 M de parámetros, 0,4 GB de repositorio) el modelo cabe en memoria mínima en fp32 y consumo aún menor en bf16/fp16.
- GPU recomendadas: la información proporcionada solo documenta NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801 para el entrenamiento; el modelo es lo bastante pequeño para GPUs de consumo de gama media o superior y previsiblemente para CPU.
- Cabe en GPU de consumo: sí, de hecho el entrenamiento se realizó en una RTX 5070 Ti en 3,6 minutos, lo que implica que la inferencia es viable en esa y en tarjetas equivalentes o superiores.
- Opciones de despliegue: `transformers` (pipeline de clasificación), Text Embeddings Inference (etiqueta `text-embeddings-inference`) y endpoints compatibles del Hub. No se documentan ZMQ, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Porcentajes observados |
|---|---|---|---|---|
| `finetunes/multiberts-seed_15-ag_news` | 109,5 M | No disponible (128 en entrenamiento) | Apache 2.0 | Accuracy 0,9462 y macro F1 0,9462 en ag_news test |
| Otros modelos de la serie `multiberts` (semillas 0-19, misma configuración) | No disponible | No disponible | Apache 2.0 | No disponible en la información proporcionada |
| Modelos BERT base afinados en ag_news en el Hub | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

La comparativa cuantitativa con alternativas como `bert-base-uncased` afinado en AG News, RoBERTa o DistilBERT no está disponible en la información proporcionada; no se han incluido cifras no verificadas.

## Limitaciones y advertencias

- Solo está entrenado y evaluado en inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Clasificación restringida a las cuatro clases de AG News; no es un modelo de propósito general ni admite instrucciones.
- La entrada se trunca a 128 tokens, por lo que textos largos pueden perder señal informativa.
- Riesgo de sobreajuste a la distribución de AG News (noticias breves de dominio acotado) y de degradación en dominios distintos.
- Riesgo de alucinación limitado en sentido clásico (no genera texto), pero sí riesgo de etiquetas erróneas con confianza alta y de sesgos heredados de los datos de preentrenamiento y de AG News.
- Los resultados están declarados por el autor y marcados como no verificados (`verified: false`).
- Reproducción bit a bit solo garantizada en el mismo modelo de GPU y stack de software; el kernel GELU del Hub y `USE_HUB_KERNELS=0` introducen diferencias de gradiente del orden de 1e-6.
- La licencia Apache 2.0 permite uso comercial bajo los términos de la misma, pero el modelo base `google/multiberts-seed_15` debe verificarse por separado antes de producción.
- Ejecuciones con 0 descargas y 0 favoritos en el momento de la consulta: sin evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_15-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_15
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Otros enlaces relevantes: no disponibles en la información proporcionada.
