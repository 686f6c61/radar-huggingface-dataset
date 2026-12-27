# finetunes/multiberts-seed_18-imdb

## Resumen

`multiberts-seed_18-imdb` es un modelo de clasificación de texto en inglés obtenido al afinar el checkpoint `google/multiberts-seed_18` (una réplica de BERT-base entrenada con una semilla concreta dentro del proyecto MultiBERTs de Google) sobre el conjunto de datos `stanfordnlp/imdb` de análisis de sentimiento binario. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) destinadas a estudiar la variación entre semillas en el ajuste fino.

El modelo tiene 109.483.778 parámetros (BERT-base con una cabeza de clasificación binaria), una longitud máxima de entrada de 512 tokens y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia no reside en una innovación arquitectónica, sino en su valor metodológico: cada ejecución usa la misma semilla `k` tanto en el preentrenamiento como en el ajuste fino, y se publican los logits (`eval_logits.npy`) y las representaciones de la última capa lineal (`eval_embeddings.npy`) de todo el conjunto de test para permitir análisis de reproducibilidad y de sensibilidad a la semilla.

Por tanto, es un artefacto pensado para investigación sobre variabilidad de entrenamiento y para servir de línea base reproducible en clasificación de sentimiento, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder) con cabeza de clasificación lineal de 2 clases |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización posterior vía librerías estándar, no documentada por el autor) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`; tamaño de repo 0,4 GB) |

## Arquitectura y entrenamiento

Arquitectura BERT-base estándar: encoder bidireccional de 12 capas, representaciones de 768 dimensiones y 12 cabezas de atención, sobre el que se añade una cabeza lineal de clasificación para dos clases (positivo/negativo). El preentrenamiento procede de `google/multiberts-seed_18`, checkpoint de MultiBERTs que reproduce BERT con control de semilla.

El ajuste fino se realizó sobre `stanfordnlp/imdb` (split `train` para entrenar, `test` para evaluar) con `max_length` 512 con truncado, 2 épocas, batch efectivo de 16 (8 × 2 de acumulación), AdamW con learning rate 2e-05 y weight decay 0,01, planificador lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint tras la última época. El entrenamiento duró 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. Se activaron algoritmos deterministas, y la semilla de ajuste fino (inicialización de la cabeza, dropout y orden de datos) es 18, igual que la semilla de preentrenamiento. El código, la configuración y el `uv.lock` están en la carpeta `training/` del repositorio. Un detalle técnico relevante: con `transformers` 5 la activación GELU se sustituye por el kernel del Hub `kernels-community/activation`; su gradiente en float32 difiere del de PyTorch en torno a 1e-6, por lo que la reproducción bit a bit exige el mismo kernel y el mismo modelo de GPU.

## Capacidades

- Clasificación binaria de sentimiento en inglés (polaridad positiva/negativa) con un score de confianza por clase.
- Extracción de representaciones de la última capa oculta través de la salida estándar del encoder (embeddings de 768 dimensiones).
- Inferencia de una sola pasada sin generación de texto ni razonamiento multi-paso.
- Compatible con `pipeline("text-classification")` de `transformers` y con Text Embeddings Inference / endpoints compatibles, según las etiquetas del repositorio.
- Soporte de `batching` y truncado a 512 tokens; no dispone de modo `thinking`, visión, audio ni tool calling.
- Monolingüe en inglés; no se declara cobertura multilingüe.

## Casos de uso

- Análisis de opiniones de reseñas de productos o películas: clasificar automáticamente textos en inglés en positivos y negativos; el modelo está entrenado exactamente en el dominio IMDb y rinde con precisión de 0,9413 en el conjunto de test oficial.
- Monitorización de reputación en redes sociales y foros: procesar volúmenes grandes de menciones en inglés por lotes con `pipeline` y agregar la polaridad por ventana temporal.
- Investigación sobre reproducibilidad y variabilidad entre semillas: usar `eval_logits.npy` y `eval_embeddings.npy` junto a las otras 19 ejecuciones para medir la dispersión de métricas y representaciones atribuible al azar del entrenamiento.
- Enseñanza y experimentación con `transformers`: ejemplo mínimo y rápido (3,6 minutos de ajuste fino en una GPU de consumo) para reproducir un flujo completo de fine-tuning y evaluación.
- Línea base en comparativas de modelos de clasificación: referencia BERT-base con métricas declaradas y configuración pública para contrastar con modelos más grandes o con enfoques de prompting zero-shot.
- Filtrado o enrutado de contenido en inglés en pipelines de datos: etiquetar documentos de texto para dirigirlos a revisión humana o a etapas posteriores según su polaridad.
- Extracción de características para modelos posteriores: usar las representaciones de la última capa oculta como entrada de clasificadores más ligeros o de técnicas de clustering y detección de duplicados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset / split | Valor | Verificado |
|---|---|---|---|
| Accuracy | stanfordnlp/imdb, test | 0,9413 | No |
| Macro F1 | stanfordnlp/imdb, test | 0,9413 | No |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp32: en torno a 0,45 GB de pesos más activaciones para secuencias de hasta 512 tokens; en práctica cabe holgadamente en cualquier GPU de consumo reciente y en CPU para inferencia por lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para entrenamiento con batch pequeño (el autor usó una RTX 5070 Ti), y NVIDIA A100/H100 si se busca throughput alto por lotes masivos.
- Cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o similares; también funciona en CPU, con mayor latencia.
- Opciones de despliegue: `transformers` (pipeline), Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints compatibles tipo Inference Endpoints; para cuantización o inferencia local caben exportaciones a ONNX/GGUF mediante herramientas estándar, aunque no están documentadas por el autor.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia indirecta, el ajuste fino completo de 2 épocas sobre IMDb tardó 3,6 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy IMDb (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_18-imdb` | 109,5 M | 512 | 0,9413 (declarado) | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_18` (base sin ajustar) | No disponible en la información | No disponible | No aplica (no clasifica sentimiento) | No disponible en la información | Hugging Face |
| `textattack/bert-base-uncased-imdb` | ~109 M (BERT-base) | 512 | No disponible en la información | No disponible en la información | Hugging Face |
| `nlptown/bert-base-multilingual-uncased-sentiment` | ~178 M (BERT multilingual, 5 clases) | 512 | No disponible en la información | No disponible en la información | Hugging Face |

Las dos alternativas de la tabla son modelos de la misma categoría (clasificación de sentimiento basada en BERT), pero los datos de rendimiento y licencia de esas variantes no están en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa fiable más allá de los datos del modelo analizado.

## Limitaciones y advertencias

- Sesgos: al ser un modelo entrenado solo con reseñas de IMDb en inglés, puede heredar sesgos de ese corpus (dominio cinematográfico, vocabulario informal, opiniones polarizadas) y degradarse en textos de otros dominios o registros.
- Riesgo de alucinación: no aplica a generación de texto, pero sí hay riesgo de clasificaciones erróneas en entradas ambiguas, sarcásticas o con sentimiento mixto, sin que el modelo emita advertencia alguna.
- Limitaciones de contexto e idioma: entradas truncadas a 512 tokens; solo inglés. Textos en otros idiomas no están soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantía; conviene revisar las obligaciones de la licencia del modelo base `google/multiberts-seed_18`, cuyo dato de licencia no figura en la información disponible.
- Uso previsto: es uno de 20 runs de un estudio de variabilidad entre semillas; no hubo selección de modelo (se publica el checkpoint de la última época), por lo que el rendimiento puede variar ligeramente entre semillas.
- Reproducción: la igualdad bit a bit solo es esperable con la misma GPU, cuentas de software y kernel GELU del Hub; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- El orden de filas de `eval_logits.npy` se restauró al orden del split de test invirtiendo el `LengthGroupedSampler`; conviene verificarlo al reutilizar el archivo.
- Métricas no verificadas: los valores de accuracy y macro F1 proceden del `model-index` declarado por el autor (`verified: false`).
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; conlleva escasa validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_18-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_18
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
