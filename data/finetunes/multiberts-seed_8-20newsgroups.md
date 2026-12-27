# finetunes/multiberts-seed_8-20newsgroups

## Resumen

`multiberts-seed_8-20newsgroups` es un modelo de clasificación de texto basado en BERT (familia MultiBERTs) desarrollado por el usuario `finetunes`. Se trata de un ajuste fino de `google/multiberts-seed_8` sobre el conjunto de datos `SetFit/20_newsgroups`, que contiene 20 categorías de grupos de noticias en inglés. El modelo resuelve la tarea de clasificación multietiqueta (una etiqueta por documento) de textos periodísticos y técnicos en inglés.

Forma parte de una serie reproducible de 20 ejecuciones (seeds 0 a 19) en las que la semilla `k` se usa tanto en el preentrenamiento de MultiBERTs como en el ajuste fino. Su propósito principal es el estudio de la variabilidad entre semillas y la reproducibilidad experimental, no la maximización del rendimiento absoluto. El modelo cuenta con 109,5 millones de parámetros, una longitud de contexto de 512 tokens y se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only) |
| Parametros totales | 109.497.620 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16; cuantizacion no declarada) |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales: el repositorio ocupa 0,4 GB, la librería es `transformers` y el pipeline declarado es `text-classification`. Se incluyen los archivos `eval_logits.npy` (logits de cada ejemplo del split `test` en orden del dataset) y `eval_embeddings.npy` (float16, entrada de la capa lineal final para los mismos ejemplos).

## Arquitectura y entrenamiento

El modelo es un BERT encoder-only de la familia MultiBERTs, inicializado desde `google/multiberts-seed_8` (commit `95242f2431926edbd81cac9a7c643ce60193d979`) y ajustado sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), con entrenamiento en `train` y evaluación en `test`. El ajuste fino utilizó `max_length` de 512 con truncado, 4 épocas, batch de 8 con acumulación de gradiente ×2, optimizador AdamW con learning rate 2e-05, weight decay 0,01, schedule lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el modelo tras la última época.

La reproducibilidad es el eje central del experimento: se fijaron semillas de preentrenamiento (MultiBERTs, seed 8) y de ajuste fino (inicialización de la cabeza clasificadora, dropout y orden de datos, seed 8), junto con el commit del repo (`a7a435d982a734732e9a7c268fb509f26012785d`), el hardware (NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801) y versiones exactas de `accelerate`, `datasets`, `huggingface-hub`, `numpy`, `scikit-learn`, `torch` y `transformers`. El entrenamiento duró 3,3 minutos con algoritmos deterministas habilitados; la igualdad bit a bit solo se espera en la misma GPU y stack de software. Se documenta además una diferencia numérica por el kernel GELU de `transformers` 5: `kernels-community/activation` coincide bit a bit con `torch.nn.functional.gelu` en forward, pero en float32 su gradiente difiere hasta ~1e-6 respecto a PyTorch, por lo que reproducir bit a bit exige el mismo kernel (`USE_HUB_KERNELS=0` altera ligeramente el resultado).

## Capacidades

- Clasificación de texto en inglés en 20 categorías de noticias (tarea `text-classification`).
- Extracción de embeddings de la capa previa a la lineal final (`eval_embeddings.npy` en float16).
- Acceso directo a logits por ejemplo (`eval_logits.npy`) para análisis y estudio de calibración.
- Compatibilidad con `transformers` mediante `pipeline("text-classification")` y con text-embeddings-inference / endpoints.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No tiene capacidades multimodales: solo texto.
- Soporte monolingüe en inglés.

## Casos de uso

- Estudio de variabilidad entre semillas: series como esta permiten comparar 20 ejecuciones para cuantificar cuánto del rendimiento procede del azar del preentrenamiento y del ajuste fino, no del método.
- Reproducibilidad experimental en investigación: los artefactos (logits, embeddings, commits, versiones y `uv.lock`) permiten reproducir exactamente el experimento y verificar diferencias de ±0,001 en precisión.
- Enrutamiento de noticias y documentación técnica: clasificar artículos de 20 grupos temáticos en pipelines de agregación; la etiqueta determina la cola de revisión o el índice destino.
- Filtrado de corpus para construcción de datasets: usar los logits y embeddings para descartar o reetiquetar documentos ruidosos en corpus de noticias.
- Análisis de calibración y umbrales: explotar los logits publicados por ejemplo para fijar umbrales de confianza y medir la fiabilidad del clasificador en producción.
- Línea base de clasificación en benchmarks de NLP: comparar modelos posteriores (RoBERTa, DeBERTa, LLM ajustados) frente a este BERT de 109,5 M de parámetros y precio de inferencia bajo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `test` de `SetFit/20_newsgroups` (no verificados por terceros):

| Metrica | Valor |
|---|---|
| Accuracy | 0,7110 |
| Macro F1 | 0,6957 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en precisión completa (fp32/bf16): alrededor de 0,44 GB para pesos (109,5 M de parámetros) más el estado de activaciones para 512 tokens; cabe holgadamente en GPUs consumer.
- GPU mínimas prácticas: cualquier GPU con ≥2 GB de VRAM; recomendable ≥4 GB para lotes de evaluación.
- GPU de referencia usada en entrenamiento: NVIDIA GeForce RTX 5070 Ti (3 min 18 s, 4 épocas, batch efectivo 16).
- CPU: viable para inferencia por lotes; el modelo es pequeño y acepta `torch` en CPU.
- Opciones de despliegue: `transformers.pipeline`, text-embeddings-inference y endpoints compatibles (según los tags del repositorio); `llama.cpp`, Ollama y vLLM no están declarados para esta tarea.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos de benchmark declarados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_8-20newsgroups` | 109,5 M | 512 | Accuracy 0,7110; macro F1 0,6957 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `google/multiberts-seed_8` (base) | no disponible en la informacion (misma familia) | 512 | no disponible | Apache 2.0 (familia MultiBERTs) | Hugging Face |
| Otras ejecuciones de la serie (seeds 0 a 19) | mismo tamaño | mismo | no disponible en la informacion | Apache 2.0 | Hugging Face |

No hay datos comparativos verificados en la información proporcionada más allá de estas referencias de la propia serie.

## Limitaciones y advertencias

- Es una ejecución concreta de 20 dentro de una serie de estudio de varianza entre semillas; su rendimiento no debe extrapolarse sin comparar con las otras 19 ejecuciones.
- No hubo selección de modelo por validación: se publica el modelo de la última época, con 4 épocas fijas y sin control de sobreajuste.
- Monolingüe en inglés: no está entrenado ni validado en castellano.
- Contexto máximo de 512 tokens; los documentos más largos se truncan, lo que puede perder señales de clasificación.
- Riesgo de alucinación no aplica a clasificación, pero sí de errores de clase y descalibración en categorías poco representadas; el macro F1 (0,6957) es inferior a la precisión (0,7110), lo que indica peor rendimiento relativo en clases minoritarias.
- La licencia Apache 2.0 permite uso comercial con atribución; los pesos base `google/multiberts-seed_8` deben verificarse por separado por sus condiciones de uso.
- Reproducción bit a bit limitada: depende de la GPU, del stack y del kernel GELU de `transformers` 5; con `USE_HUB_KERNELS=0` los resultados divergen ligeramente.
- La model card advierte de que el orden de filas de `eval_logits.npy` se reconstruyó tras el entrenamiento (por `LengthGroupedSampler` agrupado por longitud); el archivo publicado está reordenado al orden del split `test`.
- La fecha de creación del repositorio en el Hub es 2026-12-27, sin tracción (0 descargas, 0 likes): sin evidencia de uso comunitario ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_8-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_8
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel de activación: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo
