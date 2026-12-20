# Hooshaai/svd-linear-attention-distilbert-base-uncased-replace-attention-inject

## Resumen

Checkpoint comprimido de `distilbert-base-uncased` publicado por el usuario Hooshaai, obtenido mediante la aplicación del módulo `replace_attention_inject` con descomposición en valores singulares (SVD) y atención lineal. El modelo conserva la tarea de clasificación de texto (etiqueta `text-classification` y `fill-mask` en los tags) y se ha evaluado sobre el conjunto SST-2 del benchmark GLUE, alcanzando un 73,28 % de accuracy y un F1 de 0,7162.

La propuesta es de eficiencia: reduce el número de parámetros de 66.955.010 a 55.158.530 (un 17,62 % de compresión, factor 1,2139x) manteniendo el pipeline de inferencia estándar de `transformers`. El repositorio está publicado con licencia MIT y es compatible con Text Embeddings Inference y endpoints.

Es un artefacto experimental de investigación más que un modelo listo para producción: el propio autor indica que la evaluación se hizo con `max_steps: 1`, `finetune_steps: 200` y `finetune_mode: head`, y que la reducción de FLOPs medida es del 0,0 %, por lo que el beneficio práctico de la compresión no está demostrado en latencia real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo DistilBERT con módulo `replace_attention_inject` (atención lineal / factorización SVD) |
| Parametros totales | 55.158.530 (comprimido); 66.955.010 en el modelo original |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la configuración de evaluación usa `seq_len: 128` |
| Tipos de cuantizacion | no disponible (la evaluación se realizó en fp16) |
| Idiomas soportados | no disponible (el modelo base `distilbert-base-uncased` es principalmente inglés) |
| Licencia | MIT |
| Formato de pesos | pesos de `transformers` (PyTorch); el tamano del repo figura como 0.0 GB |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder transformer de 6 capas y 66,9 M de parámetros. Sobre esa base se aplica el módulo `replace_attention_inject`, que sustituye o factoriza las proyecciones de atención mediante SVD y atención lineal, reduciendo el número de parámetros en un 17,62 %. La model card reporta 0 capas factorizadas y 0 capas de fallback, un error de reconstrucción medio no disponible y una reducción de FLOPs del 0,0 %, lo que sugiere que la compresión se aplicó principalmente a los pesos y no a la complejidad computacional de la atención.

El ajuste se realizó sobre SST-2 con `finetune_mode: head` y 200 pasos de fine-tuning, con configuración de LoRA (`lora_r: 16`, `lora_alpha: 32.0`, `lora_dropout: 0.05`) sobre los módulos `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`, optimizador AdamW con `learning_rate: 0.0002`, `weight_decay: 0.01`, `batch_size: 16`, precisión fp16 y semilla 42. No se aplicó destilación por KL (`kl_distill: false`). El bloque de configuración incluye decenas de parámetros de métodos de compresión (ASVD, ADASVD, ADMM, ARMOR, ASTRO, CoOpQ, CUR, Dobi, Enlighten, FAQ, FLAP, etc.) que no parecen haberse activado en esta ejecución concreta.

## Capacidades

- Clasificación de texto y análisis de sentimiento (evaluado en SST-2).
- Relleno de máscaras (`fill-mask`), según los tags del repositorio.
- Generación de embeddings de texto para tareas downstream de clasificación y similitud semántica.
- Inferencia compatible con el pipeline `text-classification` de `transformers` y con Text Embeddings Inference.
- No dispone de tool calling, modo de razonamiento, visión, audio ni capacidades de agente.
- Capacidad multilingüe no documentada; el modelo base es monolingüe en inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo se ha ajustado específicamente sobre SST-2, por lo que es directamente aplicable a clasificación binaria de opiniones en inglés con un coste de inferencia bajo (32,4 MB de VRAM en pico según la model card).
- Filtrado de comentarios en pipelines de moderación: su tamaño reducido (55 M de parámetros) permite desplegarlo en CPU o en GPU de gama baja para prefiltrar contenido antes de pasar a modelos mayores.
- Extracción de embeddings para búsqueda semántica: al ser un encoder compatible con TEI, puede servir como modelo de representación en sistemas de recuperación documental en inglés.
- Clasificación de tickets de soporte: con un fine-tuning ligero de la cabeza de clasificación se puede adaptar a categorización de incidencias, aprovechando que el checkpoint ya está ajustado a una tarea de clasificación.
- Evaluación de técnicas de compresión: el propio repositorio funciona como referencia reproducible para comparar métodos SVD y de atención lineal frente al `distilbert-base-uncased` original.
- Prototipado en entornos con recursos limitados: los 55 M de parámetros y el formato estándar de `transformers` permiten cargarlo en portátiles o contenedores pequeños para pruebas de concepto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (SST-2) | 73,28 % |
| F1 (SST-2) | 0,7162 |
| Precision | 0,7384 |
| Recall | 0,7341 |
| Validation loss | 0,5458 |
| Estado de verificación | PASS (2026-09-24) |
| VRAM pico | 324,49 MB |
| Throughput de inferencia | 40.259 tokens/s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se ofrece comparación directa con el modelo base sin comprimir en la model card.

## Requisitos de hardware

- VRAM estimada: 324,49 MB en pico según la medición del autor en fp16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y también en CPU.
- Cabe en GPU de consumo sin problemas: sí, en prácticamente cualquier GPU moderna e incluso en iGPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (TEI), endpoints compatibles; no se documenta soporte de GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 40.259 tokens/s reportados por el autor en el entorno de evaluación; no se especifica la GPU utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-base-uncased-replace-attention-inject | 55,2 M | no disponible (eval. a 128) | 73,28 % accuracy | MIT | Hugging Face |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Modelos BERT-base ajustados a SST-2 | ~110 M | 512 tokens | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a parámetros y licencia porque la información proporcionada no incluye resultados de benchmarks de los modelos alternativos. El checkpoint comprimido reduce parámetros un 17,62 % respecto a DistilBERT base, pero no hay datos que permitan afirmar que mantenga el rendimiento del modelo original.

## Limitaciones y advertencias

- El accuracy de 73,28 % en SST-2 es bajo para un modelo ajustado a esa tarea; sugiere que el fine-tuning fue muy limitado (200 pasos, modo head) y que el modelo no está optimizado para producción.
- La reducción de FLOPs reportada es del 0,0 %, por lo que la compresión no se traduce necesariamente en menor latencia.
- El error de reconstrucción medio figura como `None`, lo que impide evaluar la fidelidad de la factorización SVD.
- El modelo base es monolingüe en inglés; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación no aplica de forma directa al ser un encoder de clasificación, pero sí existe riesgo de clasificaciones erróneas en dominios distintos de SST-2.
- La licencia MIT permite uso comercial, pero el modelo base DistilBERT tiene licencia Apache 2.0; conviene verificar la compatibilidad en despliegues comerciales.
- El repositorio tiene 3 descargas y 0 likes, sin validación externa por parte de la comunidad.
- La configuración de evaluación contiene rutas locales de Windows (`D:\SVD_Project\...`) y decenas de hiperparámetros de métodos no aplicados, lo que dificulta reproducir exactamente el experimento.
- No se documenta el soporte de cuantización ni de formatos alternativos como GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-base-uncased-replace-attention-inject
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2 (GLUE): no disponible como enlace en la información proporcionada
