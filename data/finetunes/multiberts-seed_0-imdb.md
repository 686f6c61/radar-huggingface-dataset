# finetunes/multiberts-seed_0-imdb

## Resumen

`multiberts-seed_0-imdb` es un modelo de clasificación de texto en inglés obtenido al afinar el checkpoint `google/multiberts-seed_0` (una réplica del BERT-base original entrenada con una semilla concreta dentro del proyecto MultiBERTs de Google) sobre el conjunto de datos `stanfordnlp/imdb` de reseñas de películas con dos clases (positiva y negativa). El autor del repositorio es la cuenta `finetunes`, que publica este ajuste como parte de una serie de cinco ejecuciones (semillas 0 a 4) destinadas a estudiar la variación entre semillas en el proceso completo de preentrenamiento y ajuste fino.

El modelo tiene 109.483.778 parámetros (BERT-base, 12 capas, 768 dimensiones ocultas), una longitud máxima de entrada de 512 tokens y una licencia Apache 2.0. Su relevancia no reside en superar el estado del arte en análisis de sentimiento —donde el techo práctico en IMDB ronda el 95-96 %—, sino en su valor metodológico: cada ejecución usa la semilla `k` tanto en el preentrenamiento de MultiBERTs como en el ajuste fino, de modo que las diferencias de rendimiento entre las cinco variantes permiten cuantificar la varianza atribuible a la aleatoriedad del entrenamiento. Además, el autor documenta de forma exhaustiva el stack de software, los commits de los repositorios y las semillas, lo que convierte al modelo en un caso reproducible de referencia.

Con 29 descargas y 0 likes en el momento de redactar esta ficha, es un artefacto de investigación más que un modelo de producción, aunque su tamaño reducido y su licencia permisiva lo hacen directamente desplegable en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only), 12 capas, 768 dimensiones ocultas |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantizacion estándar con herramientas de terceros) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un BERT-base estándar (encoder-only, 12 capas, 768 de dimensión, 12 cabezas de atención) inicializado desde `google/multiberts-seed_0` en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`. Sobre la representación del token `[CLS]` se añade una cabeza de clasificación lineal de dos clases. El ajuste fino se realizó sobre el split `train` de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`) y se evaluó en el split `test`. La configuración fue: `max_length` 512 con truncado, 2 épocas, batch de 8 con acumulación de gradientes de 2 (batch efectivo de 16), optimizador AdamW con learning rate 2e-05, weight decay 0.01, schedule lineal con 6 % de warmup y precisión bf16. No se aplicó selección de modelo: se publica el checkpoint de la última época. El entrenamiento completo tardó 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad es el eje del diseño. La semilla de preentrenamiento de MultiBERTs y la semilla de ajuste fino (inicialización de la cabeza, dropout y orden de los datos) son ambas `0`. El autor documenta versiones exactas de `transformers` (5.27.1), `torch` (2.16.0), `datasets` (5.2.0), `accelerate` (1.16.0), `scikit-learn` (1.10.0), `numpy` (2.5.5) y `huggingface-hub` (2.8.0), además de Python 3.13.18, CUDA 13.2 y cuDNN 92801. Se habilitaron algoritmos deterministas, con la advertencia de que la igualdad bit a bit solo es esperable en el mismo modelo de GPU y el mismo stack de software. Un detalle técnico relevante: `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation` cuando el paquete `kernels` está instalado. La pasada hacia delante coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta aproximadamente 1e-6; para reproducir bit a bit hay que fijar la revisión del kernel (la revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`, publicada el 2026-12-21, da resultados idénticos a la usada en el entrenamiento). Con `USE_HUB_KERNELS=0` el resultado varía ligeramente.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre textos de hasta 512 tokens.
- Codificación contextual de texto mediante representaciones BERT, aprovechables para tareas derivadas (extracción de características, similitud semántica).
- Inferencia directa con la pipeline `text-classification` de `transformers`.
- Compatibilidad con Text Embeddings Inference (etiqueta `text-embeddings-inference`) y con endpoints compatibles del Hub.
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio: es un encoder de clasificación, no un modelo generativo.
- Capacidad multilingüe: no disponible; el modelo está entrenado y evaluado únicamente en inglés.

## Casos de uso

- Análisis de sentimiento de reseñas de productos o películas en inglés: el modelo está ajustado específicamente sobre IMDB y alcanza 0,9416 de accuracy en test, por lo que es directamente aplicable a corpus de opiniones de dominio similar sin reentrenamiento.
- Moderación de comentarios en foros y plataformas: clasificar automáticamente tono positivo o negativo de mensajes de hasta 512 tokens para priorizar revisiones humanas o activar flujos de escalado.
- Monitorización de reputación de marca: procesar en lote reseñas y menciones en inglés para agregar métricas de sentimiento por producto, periodo o canal.
- Estudio de variabilidad entre semillas: usar este checkpoint junto a las otras cuatro ejecuciones de la serie para medir cuánto cambia la accuracy (y las predicciones individuales) al variar las semillas de preentrenamiento y ajuste fino, un caso de uso metodológico para investigación en reproducibilidad.
- Línea base en experimentos de NLP: servir como referencia rápida y barata frente a modelos más grandes en tareas de clasificación binaria, con un coste de entrenamiento de menos de cuatro minutos en una GPU de consumo.
- Extracción de características para clasificadores posteriores: congelar el encoder y usar las representaciones del token `[CLS]` como entrada de modelos downstream (regresión, clustering, detección de anomalías textuales).
- Clasificación en entornos con recursos limitados: al ocupar unos 0,4 GB en safetensors, puede ejecutarse en CPU o en GPUs de gama baja para volúmenes moderados de inferencia por lotes.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Benchmark | Split | Métrica | Valor |
|---|---|---|---|
| `stanfordnlp/imdb` | test | Accuracy | 0,9416 |
| `stanfordnlp/imdb` | test | Macro F1 | 0,9416 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 (109 M de parámetros, unos 0,44 GB solo de pesos) y en torno a 0,3 GB en fp16/bf16; el consumo real depende de la longitud de secuencia y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento documentado se hizo en una NVIDIA GeForce RTX 5070 Ti en 3,6 minutos.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4060, RTX 4090, etc., y también en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints compatibles del Hub; para CPU o entornos ligeros puede exportarse a ONNX o cuantizarse con herramientas estándar (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy en IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_0-imdb` | 109,5 M | 512 | 0,9416 (declarado por el autor) | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_0` (base sin ajustar) | 109,5 M | 512 | No disponible | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie (`seed_1` a `seed_4`) | 109,5 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (según la model card, la serie consta de 5 ejecuciones) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se incluyen cifras adicionales.

## Limitaciones y advertencias

- Dominio restringido: ajustado exclusivamente sobre reseñas de películas de IMDB; el rendimiento puede degradarse en otros dominios (reseñas de productos, redes sociales, texto técnico) sin reentrenamiento o validación previa.
- Idioma único: solo inglés; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Longitud máxima de 512 tokens con truncado: los textos más largos pierden información, lo que puede sesgar las predicciones en documentos extensos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en casos ambiguos, sarcasmo o ironía, típicos del análisis de sentimiento.
- Sesgos: al entrenarse sobre IMDB, hereda los sesgos de dicho corpus (vocabulario, distribución de opiniones, posibles sesgos culturales y de género en las reseñas); no se documenta ninguna auditoría de sesgo.
- Métricas no verificadas: la accuracy y el macro F1 de 0,9416 están declarados por el autor con `verified: false`; conviene reproducirlos antes de usarlos como referencia en producción.
- Reproducibilidad condicionada: la igualdad bit a bit requiere el mismo modelo de GPU, el mismo stack de software y la misma revisión del kernel GELU del Hub; con `USE_HUB_KERNELS=0` los resultados varían ligeramente.
- Sin selección de modelo: se publica el checkpoint de la última época, no el mejor según validación, por lo que no hay garantía de que sea el punto óptimo de la curva de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el cumplimiento de las condiciones del corpus IMDB y de los modelos base.
- Adopción muy baja (29 descargas, 0 likes): no hay evidencia comunitaria de robustez en producción ni informes de fallos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_0-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_0
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Repositorio de código de entrenamiento: carpeta `training/` dentro del repositorio del modelo en Hugging Face
