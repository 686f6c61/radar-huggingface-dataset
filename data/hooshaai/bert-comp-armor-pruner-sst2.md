# Hooshaai/bert-comp-armor-pruner-sst2

## Resumen

`bert-comp-armor-pruner-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado para análisis de sentimiento en GLUE SST-2 y posteriormente comprimido con el motor de poda `armor_pruner` (`ARMORPruner`) de la librería NeuralOps. Lo publica el usuario Hooshaai (el README hace referencia al repositorio `tahamajs/NeuralOps`) como parte de un zoo de modelos comprimidos y "curados" con LoRA. El objetivo es reducir el coste de almacenamiento e inferencia de un clasificador BERT manteniendo la precisión del profesor original (91,63 % de exactitud en SST-2).

El checkpoint serializado corresponde al rango `k=256`, con un ratio de compresión físico de 0,72x y una reducción declarada del 38,8 % de parámetros. La exactitud en la partición de validación de SST-2 es del 91,40 %, una diferencia de -0,23 puntos frente al modelo profesor. El repositorio ocupa 0,3 GB e incluye pesos en `pytorch_model.bin`, `config.json`, `compression_summary.json` y los activos del tokenizador estándar de `bert-base-uncased`.

Su relevancia es metodológica más que de rendimiento bruto: sirve como ejemplo reproducible de un pipeline de compresión con evaluación Pareto en varios rangos (`k=256, 128, 64, 32`) y de recuperación mediante LoRA cuando la caída de precisión supera el umbral configurado. No es un modelo generativo: es un clasificador binario de sentimiento en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, dimensión oculta D=768 |
| Parametros totales | 151.951.106 tras compresión (modelo base original: 109.483.778 según la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (el repositorio declara pesos en punto flotante en `pytorch_model.bin`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch); tokenizador BERT estándar (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con dimensión oculta 768, y se afina para clasificación binaria de sentimiento (2 etiquetas) sobre GLUE SST-2. Sobre ese checkpoint se aplica el compresor `armor_pruner` (`ARMORPruner`, familia `pruning`) de NeuralOps en el rango `k=256`, lo que produce un checkpoint físicamente comprimido con ratio 0,72x y 151.951.106 parámetros serializados. La model card indica que para este rango no fue necesaria la recuperación LoRA (`LoRA Recovery Applied: False`), ya que la caída de exactitud zero-shot fue de -0,23 puntos.

El pipeline de NeuralOps evalúa varios rangos de compresión (`k=256, 128, 64, 32`) y aplica "LoRA healing" con rango `r=8`, 50 pasos, tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos cuando la compresión zero-shot degrada más de 2,0 puntos de exactitud con una reducción superior a 1,10x. Las evaluaciones se realizaron físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la partición de validación de GLUE SST-2 (872 muestras). El repositorio incluye `compression_summary.json` con la telemetría completa de todos los rangos evaluados.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en textos en inglés, salida de 2 logits.
- Pipeline `text-classification` compatible con `transformers` (`BertForSequenceClassification`) tras reconstruir la topología comprimida.
- Reconstrucción de la topología comprimida mediante `neuralops.core.compression_pipeline.compress_model` con `method: "armor_pruner"` y `rank: 256`.
- Carga directa desde el Hub mediante `neuralops.hub.load_surgeried_model`.
- Evaluación Pareto en cuatro rangos de compresión documentados (k=256, 128, 64, 32) con exactitudes de 91,40 %, 90,83 %, 89,79 % y 88,42 % respectivamente.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un clasificador discriminativo.
- Capacidad multilingüe: no disponible; el modelo solo declara inglés y el tokenizador es `bert-base-uncased`.

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: clasificación binaria de opiniones con un modelo BERT de 12 capas comprimido al 0,72x, adecuado para volúmenes altos donde el ahorro de memoria importa más que una décima de exactitud.
- Moderación de comentarios y redes sociales: filtrado de mensajes negativos o tóxicos en pipelines de ingesta, aprovechando que el checkpoint ocupa 0,3 GB y puede servirse en GPU de gama media.
- Monitorización de marca en tiempo real: clasificación de menciones en inglés en streams de datos con latencia baja al ser un encoder de 12 capas con salida de dos logits.
- Clasificación de tickets de soporte por tono: etiquetado automático de conversaciones para priorizar casos negativos antes del enrutado a agentes humanos.
- Evaluación de modelos de compresión en investigación: el repositorio sirve como referencia reproducible del pipeline `armor_pruner` con telemetría por rango (`compression_summary.json`) para comparar técnicas de poda.
- Benchmark de infraestructura de despliegue: al ser un `BertForSequenceClassification` estándar tras reconstrucción, se puede usar para medir throughput y latencia de servidores de inferencia con modelos comprimidos.
- Detección de polaridad en encuestas abiertas: análisis de respuestas de texto libre en inglés para agregar indicadores de satisfacción.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy | 91,40 % |

Evaluación Pareto multi-rango declarada por el autor (validación SST-2, 872 muestras, RTX 3090):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Exactitud zero-shot | Exactitud curada | Diferencia vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 (checkpoint publicado) | 0,72x | 151.951.106 (-38,8 %) | 91,40 % | 91,40 % | -0,23 % |
| 128 | 0,84x | 130.717.442 (-19,4 %) | 90,83 % | 90,83 % | -0,80 % |
| 64 | 0,91x | 120.100.610 (-9,7 %) | 89,79 % | 89,79 % | -1,84 % |
| 32 | 0,95x | 114.792.194 (-4,8 %) | 88,42 % | 88,42 % | -3,21 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 151.951.106 parámetros en punto flotante de 32 bits el checkpoint ronda los 0,6 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con al menos 2-4 GB de VRAM efectiva; la evaluación del autor se realizó en una NVIDIA GeForce RTX 3090 (24 GB), pero el tamaño no exige ese nivel de tarjeta.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: no se documentan en la información disponible; al reconstruirse como `BertForSequenceClassification` estándar sería compatible con frameworks de inferencia de `transformers`, aunque el autor solo describe carga vía `neuralops` y `huggingface_hub` más `torch.load`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-armor-pruner-sst2` | 151.951.106 (comprimido) | no disponible | 91,40 % (declarado, no verificado) | MIT | Hugging Face, requiere reconstruir topología con NeuralOps |
| `google-bert/bert-base-uncased` (base) | 109.483.778 | 512 tokens (estándar BERT, no confirmado en la ficha) | no disponible en la información proporcionada | Apache 2.0 (modelo original; no confirmado en la información proporcionada) | Hugging Face, `transformers` estándar |
| Checkpoint profesor SST-2 referenciado en la model card | no disponible | no disponible | 91,63 % (declarado por el autor) | no disponible | no disponible |

Nota: la model card declara 151.951.106 parámetros comprimidos frente a 109.483.778 del modelo base, una cifra que no es coherente con una reducción del 38,8 % si se compara con el recuento de parámetros del base; el autor la presenta como parámetros del state dict serializado. Se reproduce tal cual aparece en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no se declara soporte multilingüe ni se ha evaluado en otros idiomas.
- Es un clasificador binario de sentimiento: no genera texto, no hace razonamiento multi-paso, no soporta tool calling ni agentes.
- La métrica de 91,40 % está marcada como `verified: false` en el `model-index`; procede del autor y no ha sido verificada de forma independiente.
- La carga no es directa con `from_pretrained` de `transformers`: es necesario reconstruir la topología comprimida con `neuralops` antes de aplicar `load_state_dict(..., strict=False)`, lo que añade dependencia de una librería concreta.
- La discrepancia entre los parámetros declarados (151,9 M comprimidos frente a 109,5 M del base) y el ratio de compresión de 0,72x debe tratarse con cautela; conviene inspeccionar `compression_summary.json` y el `state_dict` antes de usarlo en producción.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí riesgo de clasificación errónea en dominios distintos de SST-2 (reseñas de películas), donde no hay datos de evaluación.
- La licencia MIT se aplica al artefacto publicado; el modelo base `google-bert/bert-base-uncased` tiene su propia licencia que debe respetarse.
- El repositorio tiene un uso muy bajo (34 descargas, 0 likes) y fue creado en noviembre de 2026; no hay evidencia de validación externa.
- La búsqueda web solo devolvió un resultado no relacionado (una guía de agregadores NFT), sin información adicional sobre el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-armor-pruner-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `armor_pruner`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/armor_pruner.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
- Resultado de búsqueda no relacionado: https://techlasi.com/savvy/best-nft-aggregator-tools/
