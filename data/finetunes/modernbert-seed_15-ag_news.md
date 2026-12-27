# finetunes/modernbert-seed_15-ag_news

## Resumen

modernbert-seed_15-ag_news es un modelo de clasificación de texto en inglés obtenido al afinar `answerdotai/ModernBERT-base` sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias etiquetadas en cuatro categorías (World, Sports, Business y Sci/Tech). Lo desarrolla el usuario `finetunes` y forma parte de una serie de 20 ejecuciones idénticas en datos e hiperparámetros que solo difieren en la semilla de ajuste fino, con el objetivo de estudiar la variabilidad entre semillas.

El modelo tiene 149.607.940 parámetros y una ventana de contexto máxima de 128 tokens en el ajuste fino (la arquitectura ModernBERT subyacente soporta hasta 8192 tokens). Su relevancia es metodológica: no busca ser un clasificador desplegable en producción, sino una pieza reproducible para analizar la dispersión de resultados por semilla, con logits y embeddings de evaluación publicados en el repositorio.

La ficha se basa únicamente en los metadatos del Hub y en la model card del autor; no hay información adicional sobre datos de entrenamiento más allá de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder con atención de contexto largo y rotary embeddings) |
| Parametros totales | 149.607.940 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ajuste fino usó `max_length` 128 con truncado |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`) y añade una cabeza de clasificación lineal de cuatro clases para `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`). El ajuste fino se realizó sobre el split `train` y se evaluó en `test`, con `max_length` 128 truncado, 2 épocas, batch 32 sin acumulación, AdamW con learning rate 5e-05, weight decay 0.01, schedule lineal con 6% de warmup y precisión bf16. No hubo selección de modelo: se publica el estado tras la última época. El tiempo de entrenamiento fue de 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad es el eje del proyecto: semilla de ajuste fino 15 (inicialización de la cabeza clasificadora, dropout y orden de datos), algoritmos deterministas activados y código, configuración y `uv.lock` publicados en `training/`. Se espera igualdad bit a bit solo con la misma GPU y el mismo stack de software (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0). El repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de `test` en orden del dataset y `eval_embeddings.npy` (float16) con la entrada de la última capa lineal; los logits se reordenaron tras el entrenamiento invirtiendo el `LengthGroupedSampler` con semilla.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de noticias (World, Sports, Business, Sci/Tech).
- Inferencia directa mediante `pipeline("text-classification")` de transformers.
- Compatible con text-embeddings-inference y con endpoints del Hub (`endpoints_compatible`).
- Exposición de logits y embeddings de la capa previa a la cabeza clasificadora para análisis de variabilidad.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es un encoder de clasificación.
- Capacidades multilingües no disponibles: solo inglés.

## Casos de uso

- Estudio de variabilidad entre semillas: comparar los 20 modelos de la serie para cuantificar la dispersión de accuracy y macro F1 en ag_news y calibrar intervalos de confianza en experimentos de ajuste fino.
- Análisis de calibración y ensembles: usar `eval_logits.npy` para entrenar un ensemble o aplicar temperature scaling sobre los logits de test sin volver a ejecutar el modelo.
- Investigación sobre representaciones: aprovechar `eval_embeddings.npy` (float16) para estudiar la geometría de la capa previa a la clasificación y su relación con errores de clasificación.
- Clasificación rápida de titulares de noticias en inglés en prototipos: con 128 tokens de contexto y 149,6 M de parámetros, cabe en GPU de consumo y clasifica lotes pequeños con latencia baja (no hay medidas publicadas).
- Benchmark de pipelines de evaluación: servir de referencia reproducible para validar implementaciones de entrenamiento o de inferencia (mismo stack y misma GPU) gracias a los algoritmos deterministas.
- Filtrado temático en corpus de noticias en inglés: etiquetar automáticamente artículos en cuatro categorías como paso previo a un análisis posterior, siempre que los textos se trunquen a 128 tokens.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| fancyzhx/ag_news | test | Accuracy | 0,9491 |
| fancyzhx/ag_news | test | Macro F1 | 0,9490 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; con 149,6 M de parámetros en fp32 el peso ocupa aproximadamente 0,6 GB, y en bf16 o fp16 alrededor de 0,3 GB, más memoria de activaciones para secuencias de hasta 128 tokens.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti; por tamaño, el modelo cabe en cualquier GPU de consumo con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference y endpoints del Hub (etiqueta `endpoints_compatible`). No se indica soporte explícito de vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; el único dato de tiempo es el entrenamiento completo en 5,4 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_15-ag_news | 149.607.940 | 128 tokens en ajuste fino | Accuracy 0,9491; macro F1 0,9490 (test, autor) | Apache 2.0 | Hugging Face |
| modernbert-seed_* (otras semillas de la serie) | 149.607.940 | 128 tokens en ajuste fino | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base (base sin ajustar) | no disponible en esta ficha | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros clasificadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación sobre variabilidad entre semillas: no está pensado como clasificador de producción y su rendimiento puede no ser el óptimo para la tarea.
- Sesgos: no se documentan análisis de sesgo; al entrenarse con ag_news, hereda los sesgos del corpus y de las cuatro categorías predefinidas.
- Riesgo de alucinación: no aplica a generación, pero sí hay riesgo de clasificaciones erróneas, especialmente en textos fuera de las cuatro categorías o con vocabulario no periodístico.
- Contexto limitado a 128 tokens en el ajuste fino: textos más largos se truncan y pueden perder información relevante.
- Idioma: solo inglés; no hay garantía de funcionamiento en castellano ni en otros idiomas.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, sin restricciones adicionales conocidas.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y el mismo stack de software.
- El orden original de `eval_logits.npy` fue reordenado manualmente tras el entrenamiento; conviene verificar la correspondencia con las etiquetas del split de test antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_15-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
