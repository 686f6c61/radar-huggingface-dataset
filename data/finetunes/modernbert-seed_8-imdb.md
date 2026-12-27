# finetunes/modernbert-seed_8-imdb

## Resumen

`modernbert-seed_8-imdb` es un modelo de clasificación de texto en inglés obtenido al afinar el encoder `answerdotai/ModernBERT-base` sobre el conjunto de datos `stanfordnlp/imdb` (dos clases: crítica positiva y negativa). Lo publica el usuario `finetunes` y forma parte de una serie de 20 ejecuciones idénticas en modelo base, datos e hiperparámetros que solo difieren en la semilla de ajuste fino, con el objetivo explícito de estudiar la variación entre semillas.

El modelo tiene 149.606.402 parámetros totales, una ventana de contexto nativa de 8192 tokens en ModernBERT-base (el ajuste se hizo con `max_length` 512) y se distribuye en formato `safetensors` con licencia Apache 2.0. Su relevancia es metodológica más que de producto: publica los logits de evaluación (`eval_logits.npy`) y las representaciones de la última capa (`eval_embeddings.npy`) para cada ejemplo de test, lo que permite analizar calibración, desacuerdo entre semillas y sensibilidad del ajuste.

No es un modelo generativo: es un clasificador binario de sentimiento entrenado durante 2 épocas y 5,2 minutos en una RTX 5070 Ti, con 0,9586 de exactitud y macro F1 en el split de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con RoPE, atención alternando lineal y completa, y capas de normalización alternas); clase `ModernBertForSequenceClassification` con cabeza lineal de 2 clases |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en el modelo base; el ajuste fino se realizó con `max_length` 512 (truncado) |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`, presumiblemente fp32/bf16); compatible con cuantización posterior mediante librerías estándar |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (repo de 0,6 GB); artefactos adicionales `eval_logits.npy` y `eval_embeddings.npy` (float16) |
| Pipeline | `text-classification` |
| Modelo base | `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`) |
| Dataset | `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), train para entrenamiento y test para evaluación |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un encoder transformer de 149,6 M de parámetros que sustituye la atención completa en parte de las capas por atención lineal, añade embeddings posicionales rotatorios y usa capas de normalización alternadas, lo que reduce el coste computacional y permite ventanas de contexto de 8192 tokens. Sobre esa base se añade una cabeza de clasificación lineal de dos salidas y se ajusta supervisando la etiqueta binaria de sentimiento de IMDb.

El ajuste fino se ejecutó con `max_length` 512 (truncando reseñas largas), 2 épocas, batch efectivo de 16 (batch 8 × 2 de acumulación), AdamW con `lr` 5e-05, `weight_decay` 0,01, planificador lineal con 6 % de warmup, precisión `bf16` y `train_sampling_strategy: group_by_length`. No hubo selección de modelo: se publica el estado tras la última época. La semilla controlada es `8` (inicialización de la cabeza, dropout y orden de datos), y el entrenamiento completo duró 5,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, cuDNN 92801, Python 3.13.18, `torch` 2.16.0, `transformers` 5.27.1, `accelerate` 1.16.0, `datasets` 5.2.0 y `scikit-learn` 1.10.0.

La reproducibilidad se documenta de forma exhaustiva: commit del repo (`a7a435d982a734732e9a7c268fb509f26012785d`), `uv.lock` y código en `training/`, algoritmos deterministas activados, y la advertencia de que la igualdad bit a bit solo cabe esperar en la misma GPU y pila de software. Un detalle relevante es que `eval_logits.npy` se reordenó del orden del `LengthGroupedSampler` (que `transformers` 5 también aplica en evaluación) al orden del split de test mediante la inversión de ese sampler con semilla.

## Capacidades

- Clasificación binaria de sentimiento en inglés: devuelve dos logits y la etiqueta correspondiente (positiva/negativa) para cada texto de entrada.
- Clasificación de documentos largos: gracias al contexto nativo de 8192 tokens de ModernBERT, aunque el modelo ajustado se entrenó truncando a 512 tokens.
- Extracción de características: las representaciones previas a la capa lineal pueden usarse como embeddings (el autor publica `eval_embeddings.npy` del split de test).
- Inferencia mediante `pipeline("text-classification", ...)` de `transformers`.
- Compatibilidad con Text Embeddings Inference y con endpoints compatibles (`text-embeddings-inference`, `endpoints_compatible`).
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales.
- No es multilingüe: está etiquetado únicamente como `en`.

## Casos de uso

- Investigación sobre variabilidad entre semillas: al ser una de 20 ejecuciones con idénticos datos e hiperparámetros y semilla `8`, permite comparar logits y embeddings de test entre modelos para medir cuánto cambia la frontera de decisión con la semilla y construir intervalos de confianza sobre métricas.
- Análisis de calibración y ensembles: los `eval_logits.npy` publicados permiten evaluar temperatura, ECE y el efecto de promediar logits entre semillas sin reentrenar.
- Moderación y curación de reseñas en inglés: clasificar opiniones de productos o contenidos en positivas y negativas con un coste de inferencia bajo (encoder de 149,6 M).
- Enrutado de quejas en atención al cliente: separar mensajes positivos de negativos como paso previo a un modelo generativo o a un sistema de tickets, con contextos de hasta 512 tokens o más si se asume la ventana nativa.
- Filtrado y etiquetado de corpus: clasificar grandes volúmenes de texto en inglés en pipelines de deduplicación temática o selección de datos, usando TEI o inferencia por lotes en GPU.
- Señal de evaluación en sistemas de recomendación o búsqueda: usar el logit de sentimiento como característica de ranking para reseñas indexadas.
- Línea base de referencia para nuevas técnicas de ajuste fino o de compresión: la receta es trivial (2 épocas, 5,2 minutos, batch 16) y está acompañada de configuración y `uv.lock`, lo que la hace reproducible como control experimental.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card, sobre el split `test` de `stanfordnlp/imdb`:

| Metrica | Valor | Verificado |
|---|---|---|
| Accuracy (test, IMDb) | 0.9586 | no (`verified: false`) |
| Macro F1 (test, IMDb) | 0.9586 | no (`verified: false`) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; al ser un clasificador especializado, esas tareas no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6-1,2 GB en fp32/bf16 para los pesos (149,6 M de parámetros ≈ 0,6 GB en fp32), más el espacio de activaciones según la longitud de secuencia; en práctica cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquiera moderna con al menos 4 GB de VRAM; para lotes grandes o secuencias largas, una RTX 4090/5070 Ti o una A100/H100 para throughput agregado.
- Cabe en GPU de consumo sin cuantización; incluso es viable en CPU con latencias de pocos milisegundos por ejemplo a 512 tokens.
- Opciones de despliegue: `transformers` (`pipeline`), Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints compatibles del Hub; no se documenta compatibilidad con llama.cpp u Ollama (no es un modelo GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el único dato de rendimiento es el tiempo de entrenamiento (5,2 minutos en una RTX 5070 Ti para 2 épocas sobre el split de train de IMDb).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IMDb test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/modernbert-seed_8-imdb` | 149,6 M | 8192 nativo (512 en ajuste) | Accuracy 0.9586 / F1 0.9586 | Apache 2.0 | Hugging Face, 0 descargas |
| `answerdotai/ModernBERT-base` (base sin ajustar) | 149,6 M | 8192 | no aplica (encoder sin cabeza) | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie `finetunes` (semillas distintas) | 149,6 M | 512 en ajuste | no disponible en la información dada | Apache 2.0 | Hugging Face |
| Otros clasificadores de sentimiento IMDb (por ejemplo BERT-base fine-tuned) | ~110 M | 512 | no disponible en la información dada | variable | Hugging Face |

No se dispone de métricas de terceros en la información proporcionada, por lo que la comparativa cuantitativa queda limitada al modelo publicado; no se han inventado cifras.

## Limitaciones y advertencias

- Sesgos de dominio y de idioma: entrenado solo con reseñas de películas de IMDb en inglés; su traslado a otros dominios (productos, redes sociales, textos técnicos) o a otros idiomas no está validado y probablemente degrade el rendimiento.
- Riesgo de alucinación: no aplica en el sentido generativo, pero un clasificador puede asignar predicciones confiadas a entradas fuera de distribución (sarcasmo, negaciones complejas, reseñas mixtas); no hay modelo de abstención.
- Truncado durante el entrenamiento: aunque la arquitectura soporta 8192 tokens, el ajuste se hizo con `max_length` 512, de modo que las reseñas largas se truncaron; el comportamiento con secuencias más largas no está evaluado.
- Sin selección de modelo: se publica el estado tras la última época, por lo que no hay garantía de que sea el mejor punto de la trayectoria.
- Reproducibilidad condicionada: la igualdad bit a bit solo es esperable con la misma GPU y la misma pila de software; la documentación advierte de que la ordenación de `eval_logits.npy` requirió reordenar posteriormente desde el orden del `LengthGroupedSampler`.
- Métricas no verificadas: el `model-index` marca `verified: false` en accuracy y macro F1; los datos son autoconsumidos por el autor.
- Licencia: Apache 2.0 permite uso comercial sin restricciones relevantes, pero no hay garantías ni soporte asociados al modelo, y el modelo es una publicación personal con 0 descargas y 0 likes.
- Número de clases fijado en 2: no puede usarse directamente para tareas de sentimiento con granularidad de estrellas ni para clasificación multietiqueta sin reentrenar la cabeza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_8-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Código de entrenamiento incluido en el repo: carpeta `training/` del repositorio del modelo (https://huggingface.co/finetunes/modernbert-seed_8-imdb/tree/main/training)
- Artefactos publicados: `eval_logits.npy` y `eval_embeddings.npy` en https://huggingface.co/finetunes/modernbert-seed_8-imdb/tree/main
- Repositorio y paper de ModernBERT: no disponible en la información proporcionada
- Demos: no disponible en la información proporcionada
