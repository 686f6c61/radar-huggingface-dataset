# finetunes/multiberts-seed_7-ag_news

## Resumen

`finetunes/multiberts-seed_7-ag_news` es un modelo BERT afinado para clasificación de texto en cuatro clases sobre el corpus AG News (noticias de negocios, ciencia/tecnología, deportes y mundo). Lo desarrolla el usuario `finetunes` a partir del checkpoint `google/multiberts-seed_7`, uno de los veinte MultiBERTs publicados por Google Research para estudiar la variabilidad inducida por la semilla de preentrenamiento.

Se trata de un encoder transformer de tipo BERT con aproximadamente 109,5 millones de parámetros y una ventana de 128 tokens efectiva durante el ajuste (el modelo base admite hasta 512). La ejecución forma parte de una serie de 20 repeticiones en las que la semilla `k` controla tanto el preentrenamiento como el afinado, de modo que cada modelo difiere en ambas fuentes de aleatoriedad.

Su relevancia es metodológica más que de producto: sirve para cuantificar cuánta varianza introduce la semilla en una tarea estándar de clasificación, y se acompaña de tensores intermedios (`eval_logits.npy` y `eval_embeddings.npy`) para analizar la separabilidad de representaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (multi-layer bidirectional, attention completa) |
| Parametros totales | 109.485.316 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en el modelo base; 128 tokens con truncado en el ajuste |
| Tipos de cuantizacion | No disponible (pesos en precisión completa; fp16/bf16 compatibles por el stack, no documentados por el autor) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT estándar inicializado desde `google/multiberts-seed_7` (commit `ec918353afaee9c14e71395a2573d9b858e78638`), con una cabeza lineal de clasificación de 4 clases añadida sobre el token `[CLS]`. El ajuste se realizó sobre `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), entrenando con el split `train` y evaluando con `test`. Configuración: `max_length` 128 con truncado, 2 épocas, batch efectivo de 32, AdamW con learning rate 2e-5, weight decay 0,01, bf16, scheduler lineal con 6% de warmup. No hubo selección de modelo: el resultado del último epoch es el publicado. El entrenamiento completo duró 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti.

Deliberadamente no se aplica RLHF ni DPO: es un ajuste supervisado clásico de clasificación. Los dos detalles técnicos reproducibles más relevantes son: (i) la activación GELU se sustituyó por el kernel de Hub `kernels-community/activation` en la revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`, cuyo gradiente en float32 difiere de `torch.nn.functional.gelu` hasta ~1e-6, por lo que la igualdad bit a bit exige el mismo kernel (o `USE_HUB_KERNELS=0` con pequeñas diferencias); (ii) con `train_sampling_strategy: group_by_length`, transformers 5 agrupa también los lotes de evaluación por longitud, y el autor reordenó `eval_logits.npy` al orden original del split `test` invirtiendo el `LengthGroupedSampler` con semilla. Semillas: 7 en preentrenamiento y 7 en el ajuste. Algoritmos deterministas activados; igualdad bit a bit esperada solo con la misma GPU y el mismo stack de software.

## Capacidades

- Clasificación de texto en 4 clases sobre noticias en inglés (negocios, ciencia/tecnología, deportes, mundo).
- Codificación de contexto bidireccional con ventana efectiva de 128 tokens (base hasta 512).
- Extracción de representaciones: los embeddings de entrada a la capa lineal final se publican en `eval_embeddings.npy` (float16).
- Producción de logits por ejemplo en `eval_logits.npy`, en orden del split `test`.
- Integración directa con `transformers` y con `text-embeddings-inference` (endpoints compatibles).
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión, audio ni capacidades de agente.
- Capacidad multilingüe: limitada al inglés; el vocabulario y el preentrenamiento de MultiBERTs son monolingües.

## Casos de uso

- Estudio de varianza de semilla en investigación: forma parte de una serie de 20 ejecuciones donde cada semilla `k` cambia preentrenamiento y ajuste, permitiendo medir la dispersión de la precisión y los logits entre inicializaciones.
- Análisis de reproducibilidad de pipelines de fine-tuning: el repositorio incluye código, configuración, `uv.lock`, versiones exactas de paquetes y revisión del kernel GELU para replicar la ejecución bit a bit en el mismo hardware.
- Línea base rápida de clasificación de titulares: con 128 tokens y 4 clases, sirve para triage de titulares o resúmenes en inglés en un servicio de monitorización de noticias.
- Investigación sobre representaciones (`eval_embeddings.npy`): estudiar cómo varía la separabilidad de clases en la última capa según la semilla, con embeddings ya extraídos.
- Clasificación en servicios de bajo coste: 109,5 M de parámetros permiten su despliegue en una GPU consumer o incluso en CPU (ver sección de hardware). Como modelo base, conviene reafinar con datos propios antes de uso productivo.
- Tarea auxiliar en pipelines de datos: enriquecer cualquier corpus en inglés de similares características con etiquetas de categoría de noticias, siempre por debajo o igual a 128 tokens.
- Evaluación comparativa de librerías: al fijar semillas y versiones, se puede usar como caso de prueba para detectar diferencias de resultados entre versiones de `transformers` o kernels de activación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados por el Hub), sobre el split `test` de `fancyzhx/ag_news`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9478 |
| Macro F1 | 0,9478 |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,45 GB en fp32 (109,5 M de parámetros), ~0,22 GB en fp16/bf16; en int8 o int4 sería inferior, pero el autor no publica cuantizaciones.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM es suficiente; el ajuste se realizó en una NVIDIA GeForce RTX 5070 Ti y duró 3,6 minutos.
- Cabe sobradamente en GPU consumer (RTX 3060, RTX 4090, incluso integradas) y en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (`pipeline("text-classification")`), `text-embeddings-inference` (el modelo está marcado como compatible con endpoints) y, en general, servidores compatibles con el formato safetensors. `llama.cpp`, Ollama y TGI no están documentados para este modelo en la información disponible.
- Latencia y throughput: no publicados. A título orientativo, un BERT base con secuencias de hasta 128 tokens suele procesar cientos de ejemplos por segundo en GPU; no se ha medido en esta ficha.
- Reproducibilidad: la igualdad bit a bit exige la misma GPU, CUDA 13.2/cuDNN 92801 y la revisión del kernel GELU empleada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Accuracy AG News (test) | Notas |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_7-ag_news` | 109,5 M | 128 en ajuste (base 512) | Apache 2.0 | 0,9478 (declarado) | Semilla fija (7), incluye logits y embeddings |
| Otros MultiBERTs `k` afinados en AG News | 109,5 M | 128 en ajuste (base 512) | Apache 2.0 | No disponible | Misma receta, distinta semilla `k` (1..20) |
| `google/multiberts-seed_7` sin afinar | 109,5 M | 512 | Apache 2.0 | No aplica | Modelo base; requiere cabeza de clasificación |
| BERT base afinado en AG News | ~110 M | 128 en ajuste (base 512) | Apache 2.0 | No disponible | Alternativa no documentada en esta ficha |

Comparativa de rendimiento y disponibilidad: no disponible para los modelos alternativos.

## Limitaciones y advertencias

- La longitud efectiva de entrada es 128 tokens: los textos más largos se truncan, lo que puede degradar la precisión en documentos extensos.
- Solo inglés; no hay soporte multilingüe.
- Dominio acotado a cuatro categorías de noticias; la salida siempre pertenece a una de las cuatro clases (no detecta "fuera de dominio").
- Como todo clasificador, sus probabilidades pueden estar sobreconfiadas y sufrir sesgos heredados del corpus de noticias (AG News es un corpus pequeño y antiguo de titulares y entresnippets), con posibles sesgos de cobertura geográfica y temática.
- Riesgo de alucinación no aplica como tal (no genera texto), pero las etiquetas erróneas pueden propagarse si se usa como etiquetador automático en datos de entrenamiento.
- La métrica 0,9478 no está verificada por el Hub y procede del autor.
- Para reproducción exacta hay que fijar el kernel GELU (`kernels-community/activation`, revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`); con `USE_HUB_KERNELS=0` los resultados diferirán ligeramente.
- El archivo `eval_logits.npy` se reordenó tras el entrenamiento para restaurar el orden del split `test`; su precisión frente a las etiquetas coincide con la de `metrics.json`, pero el orden de filas debe tenerse en cuenta si se compara con otras ejecuciones.
- Licencia Apache 2.0: permite uso comercial y modificación con las obligaciones de atribución y conservación de avisos de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/multiberts-seed_7-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_7
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Otros enlaces (paper, blog, repo, demo): no disponibles en la información proporcionada.
