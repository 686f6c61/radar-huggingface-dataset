# finetunes/multiberts-seed_5-ag_news

## Resumen

`multiberts-seed_5-ag_news` es un modelo de clasificación de texto basado en BERT (familia MultiBERTs) desarrollado por el usuario `finetunes` y publicado en Hugging Face. Se obtiene al ajustar el modelo preentrenado `google/multiberts-seed_5` sobre el conjunto de datos `fancyzhx/ag_news`, una tarea de clasificación de noticias en cuatro categorías (World, Sports, Business, Sci/Tech).

El modelo pertenece a una serie de 20 ejecuciones sobre la misma tarea en las que la ejecución `k` emplea la semilla de preentrenamiento `k` de MultiBERTs y también la semilla de ajuste fino `k`. Por tanto, las ejecuciones difieren en ambas fuentes de aleatoriedad, y el propósito principal de esta serie es el estudio de la variación entre semillas (seed-to-seed variation), no la obtención de un clasificador de producción.

Con 109.485.316 parámetros, una ventana de contexto de 128 tokens y licencia Apache 2.0, el modelo alcanza una precisión y un macro F1 de 0,9496 en el split de test de `ag_news`. Además, publica los logits (`eval_logits.npy`) y las embeddings de la última capa lineal (`eval_embeddings.npy`) para todos los ejemplos de test, lo que facilita análisis de calibración, incertidumbre y sensibilidad a la semilla.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (familia MultiBERTs) |
| Parámetros totales | 109.485.316 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado durante el entrenamiento) |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer tipo BERT derivado de `google/multiberts-seed_5` (commit `73b6810aed2fb957e82e653e54f49713a455d185`), al que se le añade una cabeza de clasificación lineal para las cuatro clases de `ag_news`. MultiBERTs es una colección de réplicas de BERT preentrenadas con distintas semillas aleatorias; esta ejecución emplea la semilla de preentrenamiento 5 y la semilla de ajuste fino 5 (que controla la inicialización de la cabeza clasificadora, el dropout y el orden de los datos).

El ajuste fino se realizó sobre `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), entrenando en el split `train` y evaluando en `test`, con `max_length` de 128 (con truncado), 2 épocas, batch de 32 sin acumulación, optimizador AdamW con tasa de aprendizaje 2e-05, weight decay 0.01, planificador lineal con un 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento registrado es de 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801), con Python 3.13.18 y `transformers` 5.27.1.

La model card documenta además detalles de reproducibilidad bit a bit: el uso del kernel GELU de `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuya ida coincide con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6; y el reordenamiento de `eval_logits.npy` al orden del split de test tras entrenar con `group_by_length`. La igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de noticias (World, Sports, Business, Sci/Tech) mediante `pipeline("text-classification")`.
- Extracción de embeddings de la penúltima capa (publicados en `eval_embeddings.npy` en float16) y de logits (`eval_logits.npy`) para los ejemplos de test.
- Integración directa con la librería `transformers` y con `text-embeddings-inference` (etiqueta `endpoints_compatible`).
- Sin soporte de tool calling, agentes, generación de texto, visión, audio ni modo de razonamiento: es un modelo exclusivamente de clasificación/encoding.
- Capacidad multilingüe: no, únicamente inglés.

## Casos de uso

- Estudio de variación entre semillas: comparar las 20 ejecuciones de la serie sobre `ag_news` para medir la dispersión de precisión y F1 atribuible a la semilla de preentrenamiento frente a la de ajuste fino.
- Análisis de incertidumbre y calibración: usar `eval_logits.npy` para calcular temperatura, curvas de fiabilidad o detección de ejemplos ambiguos sin necesidad de reentrenar.
- Investigación de representaciones: emplear `eval_embeddings.npy` para estudiar la geometría del espacio de embeddings de la última capa en tareas de clasificación de noticias.
- Clasificación de titulares y textos cortos en inglés (hasta 128 tokens) en prototipos de agregadores de noticias o pipelines de etiquetado temático.
- Reproducción de experimentos de fine-tuning de BERT: el repositorio incluye el código, la configuración, el `uv.lock` y las revisiones exactas de paquetes, lo que permite replicar el run de 3,6 minutos en una GPU consumer.
- Benchmark de referencia para comparar metodologías de ajuste fino (por ejemplo, distintas tasas de aprendizaje o estrategias de selección de modelo) contra la línea base publicada de 0,9496 de precisión y macro F1.
- Filtrado temático previo a otros modelos: como clasificador ligero y rápido (109 M de parámetros) para enrutar documentos de noticias hacia etapas posteriores más costosas.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Dataset | Split | Métrica | Valor |
|---|---|---|---|
| `fancyzhx/ag_news` | test | Accuracy | 0,9496 |
| `fancyzhx/ag_news` | test | Macro F1 | 0,9496 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo no está diseñado para esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 0,4–0,5 GB en float32 y menos de 0,25 GB en float16/bf16, dado el tamaño de 109,5 M de parámetros y un repo de 0,4 GB.
- GPU recomendadas: cualquier GPU consumer con más de 1 GB de VRAM es suficiente; el propio ajuste fino se completó en 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, RTX 5070 Ti, etc.) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (con `pipeline`), `text-embeddings-inference` (el modelo está etiquetado como `endpoints_compatible`), y exportación a ONNX o cuantización estándar si se requiere menor latencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_5-ag_news` | 109,5 M | 128 tokens | Clasificación de texto (ag_news, 4 clases) | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_5` | ~110 M (no disponible en la información) | 128 tokens (no disponible en la información) | Preentrenamiento BERT; sin cabeza de clasificación | Apache 2.0 (según modelo base) | Hugging Face |
| Otras ejecuciones de la serie `multiberts-seed_k-ag_news` | ~109,5 M (estimado) | 128 tokens (según model card de la serie) | Clasificación de texto (ag_news) | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks de los modelos comparados, por lo que no es posible establecer una comparativa cuantitativa de rendimiento más allá del valor de 0,9496 de esta ejecución.

## Limitaciones y advertencias

- El propósito declarado es el estudio de variación entre semillas; no está optimizado ni validado como clasificador de producción.
- Idioma limitado al inglés; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- Ventana de contexto de 128 tokens con truncado: los textos más largos pierden información por el final.
- Entrenamiento de solo 2 épocas sin selección de modelo (se publica el modelo de la última época), lo que puede no ser óptimo en términos de generalización.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas o sobreconfiadas en dominios distintos de `ag_news`.
- Sesgos desconocidos: no se documentan análisis de sesgo en la información disponible; el modelo hereda los posibles sesgos del corpus de preentrenamiento de MultiBERTs y de `ag_news`.
- Reproducibilidad bit a bit condicionada a la misma GPU, stack de software y revisión del kernel GELU; con `USE_HUB_KERNELS=0` los resultados varían ligeramente.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero no exime de las obligaciones de la licencia del modelo base ni de las condiciones del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_5-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_5
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` del repositorio del modelo
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada
