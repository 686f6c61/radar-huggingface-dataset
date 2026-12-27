# finetunes/modernbert-seed_7-imdb

## Resumen
modernbert-seed_7-imdb es un ajuste fino de answerdotai/ModernBERT-base para clasificación binaria de sentimiento sobre el corpus IMDB. Lo publica el usuario "finetunes" como parte de un conjunto de 20 ejecuciones idénticas en datos, hiperparámetros y modelo base que solo difieren en la semilla de ajuste (en este caso, la semilla 7), con el objetivo de estudiar la variabilidad entre semillas.

El modelo tiene 149.606.402 parámetros y una ventana de hasta 512 tokens (longitud máxima usada durante el entrenamiento). Su relevancia es metodológica más que de producto: sirve como referencia reproducible para cuantificar cuánto cambia la precisión de un clasificador al variar únicamente la semilla de inicialización y de orden de datos. Alcanza 0,9569 de exactitud y macro F1 en el split de test de IMDB según los datos declarados por el autor.

La ficha cubre el uso del checkpoint, los artefactos auxiliares publicados (logits y embeddings de evaluación) y las cautelas habituales de un modelo de clasificación entrenado con un único conjunto y en un solo idioma.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención de longitud variable local/global), disponible en detalle en la model card del modelo base |
| Parametros totales | 149.606.402 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en el ajuste, con truncado) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | text-classification (2 clases: sentimiento positivo/negativo) |
| Tamaño del repositorio | 0,6 GB |
| Modelo base | answerdotai/ModernBERT-base |
| Dataset de ajuste | stanfordnlp/imdb (train / test) |
| Librería | transformers |
| Compatibilidad endpoint | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento
El checkpoint reutiliza la arquitectura ModernBERT-base, un encoder de tipo transformer diseñado para secuencias largas con atención local intercalada con capas de atención global y soporte nativo de decodificación alineada a tokens; el detalle de la arquitectura no se reproduce en la model card de este repositorio, por lo que se remite a la del modelo base. Sobre ese backbone se añade una cabeza de clasificación lineal de dos clases.

El entrenamiento se realizó sobre el split train de stanfordnlp/imdb, evaluando en test, con max_length 512 (truncando), 2 épocas, batch de 8 con 2 pasos de acumulación (tamaño efectivo 16), AdamW con lr 5e-05 y weight decay 0,01, planificación lineal con 6% de warmup en bf16. No se realizó selección de modelo: se publica el checkpoint tras la última época. La ejecución duró 5,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de ajuste (inicialización de la cabeza, dropout y orden de datos) fue 7. Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software.

El repositorio incluye además dos artefactos de evaluación: eval_logits.npy (logits de todos los ejemplos del split test) y eval_embeddings.npy en float16 (entrada de la capa lineal final para los mismos ejemplos). Según la model card, los logits se reordenaron a orden del split de test invirtiendo el LengthGroupedSampler sembrado, y su exactitud coincide con la de metrics.json. También se publican el código, la configuración y el uv.lock en la carpeta training/.

## Capacidades
- Clasificación binaria de texto en inglés para la tarea de sentimiento entrenada con IMDB (positivo/negativo).
- Salida de logits por clase, lo que permite materializar probabilidades mediante softmax si se necesita umbral de decisión.
- Reutilización de los artefactos publicados (logits y embeddings) para análisis de variabilidad entre semillas y comparación de representaciones.
- Integración directa con el pipeline text-classification de transformers, sin código específico.
- Compatibilidad declarada con text-embeddings-inference y con endpoints de Hugging Face.
- No dispone de tool calling, function calling, agentes, visión, audio ni etiquetas think; es un modelo discriminativo, no generativo.
- No soporta multilingüe: la model card declara únicamente inglés.

## Casos de uso
- Estudio de variabilidad entre semillas en investigación: se pueden comparar los logits publicados de esta ejecución con las otras 19 ejecuciones del mismo autor (misma base, datos e hiperparámetros, distinta semilla) para estimar la desviación estándar de la exactitud y la correlación de errores entre semillas.
- Clasificación de reseñas de producto en inglés: el modelo puede servir de línea base de sentimiento en pipelines internos con textos de hasta 512 tokens, donde un 0,9569 de exactitud sobre reseñas IMDb es un punto de partida conocido.
- Benchmark interno de cuantización: tras exponer los pesos, puede usarse para medir cuánto cae la exactitud al aplicar cuantizaciones int8 o int4, ya que se dispone de los logits de referencia del split test para comparar de forma pareada.
- Generación de datos etiquetados: sirve para etiquetar nuevos corpus de reseñas en inglés de dominio cercano a IMDB y crear conjuntos de entrenamiento o validación para modelos de mayor tamaño.
- Enrutado y filtrado en sistemas de moderación o analítica: la salida de dos clases permite descartar o priorizar textos según polaridad en flujos de proceso por lotes, con un modelo de 149 millones de parámetros y peso menor que 1 GB.
- Integración como endpoint de inferencia: su compatibilidad con text-embeddings-inference y endpoints permitiría desplegarlo como servicio HTTP de clasificación dentro de una infraestructura ya existente de Hugging Face.

## Benchmarks y rendimiento
Los resultados figuran en el model-index de la model card (split test de stanfordnlp/imdb). No se han publicado en la información disponible resultados comparativos con otros modelos.

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| stanfordnlp/imdb | test | Accuracy | 0,9569 |
| stanfordnlp/imdb | test | Macro F1 | 0,9569 |

Nota: accuracy y macro F1 coinciden porque el conjunto de test de IMDB está equilibrado entre clases. El autor no marca estas métricas como verificadas (verified: false).

## Requisitos de hardware
- VRAM estimada en fp16/bf16 para inferencia: en torno a 0,3 GB solo de pesos (149,6 millones de parámetros), más activaciones y buffers durante el forward; en la práctica, menos de 1,5-2 GB en el caso general, cifra estimada.
- VRAM estimada en int8: aproximadamente 0,15 GB de pesos, más memoria de trabajo (estimación).
- Cabe holgadamente en GPU de consumo: cualquier GPU con 4 GB o más (por ejemplo, RTX 3050 8 GB, RTX 3060 6-12 GB, RTX 4060 8 GB) es suficiente; incluso en CPU es viable para lotes pequeños.
- Hardware de referencia del entrenamiento: NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801; el ajuste completo duró 5,2 minutos con 2 épocas.
- Opciones de despliegue: pipeline de transformers (como en la model card), text-embeddings-inference y, por la licencia Apache 2.0 y la arquitectura modernbert, otros runtimes con soporte para ModernBERT; no se documentan configuraciones de despliegue concretas más allá de las citadas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No hay comparativas publicadas en la información disponible. Como referencia de categoría, el propio modelo base answerdotai/ModernBERT-base sirve de punto de partida para comparar antes y después del ajuste, y el conjunto de 20 semillas del mismo autor permite comparar entre sí ejecuciones idénticas salvo por la semilla. No se dispone de datos de otros modelos comparables para elaborar una tabla con cifras.

| Modelo | Parametros | Contexto | Metrica IMDB test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_7-imdb | 149,6 M | 512 tokens (uso) | 0,9569 accuracy / macro F1 | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | No disponible en la información | No disponible | No disponible | No disponible en la información | Hugging Face |
| Otras semillas del mismo autor | 149,6 M | 512 tokens (uso) | No disponible en la información | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Modelo de clasificación entrenado exclusivamente en inglés; no se ha evaluado en otros idiomas y su uso fuera del inglés no está justificado.
- Dominio limitado a reseñas de películas de IMDB; la transferencia a otros dominios (opiniones de producto, soporte, redes sociales) puede degradar la exactitud de forma no cuantificada aquí.
- Secuencias superiores a 512 tokens se truncan; el sentimiento contenido en la parte truncada se pierde.
- No se realizó selección de modelo ni validación: el checkpoint publicado es el de la última época, de modo que el sobreajuste no está controlado más allá de las dos épocas ejecutadas.
- El autor no marca las métricas como verificadas; solo se dispone de su declaración.
- La reproducibilidad bit a bit solo se garantiza en la misma GPU y stack de software (RTX 5070 Ti, CUDA 13.2, versiones de librería listadas en el README).
- Es un modelo discriminativo sin capacidad generativa ni de razonamiento multi-paso; no admite tool calling ni uso como agente.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar avisos y atribución.
- No se documentan sesgos del modelo; sin embargo, los sesgos del corpus IMDB (estilo de reseñas, inglés de determinada variedad) se trasladan al clasificador.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_7-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Código de entrenamiento y uv.lock: carpeta training/ del repositorio
- Artefactos de evaluación: eval_logits.npy y eval_embeddings.npy en el repositorio
