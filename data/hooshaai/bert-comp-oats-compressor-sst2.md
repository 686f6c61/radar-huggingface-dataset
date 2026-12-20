# Hooshaai/bert-comp-oats-compressor-sst2

## Resumen

`Hooshaai/bert-comp-oats-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` fine-tuneado en GLUE SST-2 y posteriormente comprimido con el motor `oats_compressor` (`OATSCompressor`) de la librería NeuralOps. El objetivo es reducir el coste de almacenamiento y cómputo del modelo manteniendo la precisión en clasificación de sentimiento binaria, un caso de uso muy extendido en producción.

La compresión aplicada es una descomposición low-rank con dispersión estructurada y conciencia de outliers, seleccionada en el punto de Pareto `k=256`, que reduce los parámetros de 109,5 M a 67,0 M (un -38,79 %, ratio físico de 1,63x). El checkpoint empaquetado en este repositorio es el de `k=256`, que obtiene un 92,09 % de accuracy en la validación de SST-2, ligeramente por encima del baseline del profesor (91,63 %).

El modelo es relevante como ejemplo reproducible de compresión física de pesos (no solo cuantización) en la familia BERT, con telemetría pública de varios rangos (`k=256, 128, 64, 32`) y soporte de "LoRA healing" para recuperar precisión cuando la compresión agresiva degrada el rendimiento. Está pensado para investigadores y equipos de MLOps que quieran evaluar trade-offs de compresión en modelos de clasificación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, D=768) |
| Parametros totales | 67.016.450 en el checkpoint comprimido (base original: 109.483.778); metadatos del Hub: 151.951.106 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (BERT-base estándar: 512 tokens) |
| Tipos de cuantizacion | no disponible (la compresión es low-rank + sparse estructurado, no cuantización) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (tag del Hub) y `pytorch_model.bin` (artefacto empaquetado según la model card) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, dimensión oculta 768, 109,5 M de parámetros) y se fine-tunea en la tarea SST-2 de GLUE (clasificación binaria de sentimiento en inglés). Sobre ese checkpoint se aplica `OATSCompressor`, un compresor de la familia `low_rank` que combina descomposición low-rank con dispersión estructurada y tratamiento específico de outliers. La compresión se evalúa físicamente en varios rangos (`k=256, 128, 64, 32`) y se selecciona `k=256` como punto de Pareto.

El pipeline incluye validación del error de reconstrucción de Frobenius relativo (con `max_error` configurable, por defecto 0,85) y fallback seguro a los pesos originales. Cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica "LoRA healing" con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. En el rango `k=256` no fue necesario aplicar LoRA healing (`LoRA Recovery Applied: False`).

La evaluación multi-rango se realizó en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras). Los datos de entrenamiento del fine-tuning original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Clasificación de sentimiento binaria en inglés (positivo/negativo) sobre textos cortos, típica de SST-2.
- Generación de logits y predicciones para downstream text-classification con `BertForSequenceClassification`.
- Compresión low-rank con dispersión estructurada y conciencia de outliers mediante `OATSCompressor`.
- Recuperación de precisión mediante LoRA healing cuando la compresión agresiva degrada el rendimiento.
- Evaluación multi-rango (`k=256, 128, 64, 32`) con telemetría de parámetros, ratio de compresión y accuracy.
- No soporta tool calling, agentes, multi-step reasoning ni capacidades multimodales (es un encoder BERT de clasificación).
- Capacidades multilingües: no, solo inglés (`en`).
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas cortas en inglés en positivo/negativo con un 92,09 % de accuracy en SST-2, adecuado para pipelines de monitorización de opiniones a escala.
- Moderación de comentarios en foros y redes: clasificación binaria de tono en textos breves, con un checkpoint de 67 M de parámetros que cabe en GPUs modestas y reduce coste de inferencia frente al BERT-base original.
- Enrutado de tickets de soporte: usar la predicción de sentimiento como señal auxiliar para priorizar tickets negativos en un sistema de atención al cliente, aprovechando el ratio de compresión de 1,63x.
- Benchmark de técnicas de compresión: servir como referencia reproducible para comparar `oats_compressor` frente a otras técnicas (destilación, pruning, cuantización) en tareas GLUE.
- Despliegue en entornos con memoria limitada: el checkpoint comprimido de 67 M de parámetros permite servir clasificación de sentimiento en GPUs consumer o incluso CPU con latencias aceptables.
- Investigación en MLOps: usar la telemetría multi-rango (`compression_summary.json`) para estudiar curvas de Pareto entre ratio de compresión y accuracy en modelos BERT.
- Integración en pipelines de análisis de encuestas: clasificar respuestas abiertas cortas en inglés y agregar métricas de sentimiento por segmento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo / rango | Ratio fisico | Parametros comprimidos | Accuracy SST-2 (val) | Delta vs profesor |
|---|---:|---:|---:|---:|
| Profesor (BERT-base SST-2) | 1.00x | 109.483.778 | 91.63 % | — |
| `k=256` (checkpoint publicado) | 1.63x | 67.016.450 (-38.8 %) | 92.09 % | +0.46 % |
| `k=128` | 2.39x | 45.782.786 (-58.2 %) | 89.68 % | -1.95 % |
| `k=64` (con LoRA healing) | 3.11x | 35.165.954 (-67.9 %) | 86.81 % | -4.82 % |
| `k=32` (con LoRA healing) | 3.20x | 34.256.642 (-68.7 %) | 82.00 % | -9.63 % |

Evaluación realizada en RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint comprimido tiene 67 M de parámetros; en fp32 ocupa aproximadamente 270 MB de pesos, y en fp16 alrededor de 135 MB. Con activaciones y overhead de inferencia, es holgado en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU para lotes pequeños. El autor evaluó en RTX 3090 (24 GB) para el pipeline completo de compresión y evaluación multi-rango.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 2 GB de VRAM, y también en CPU.
- Opciones de despliegue: el modelo se carga con `transformers` (`BertForSequenceClassification`) tras reconstruir la topología comprimida con `neuralops.core.compression_pipeline.compress_model`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El pipeline de LoRA healing reporta un presupuesto de 45 segundos por rango en RTX 3090, pero no se aportan cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `Hooshaai/bert-comp-oats-compressor-sst2` (k=256) | 67.0 M | no disponible (BERT-base: 512) | 92.09 % | MIT | Hugging Face (81 descargas) |
| `google-bert/bert-base-uncased` (profesor SST-2) | 109.5 M | 512 | 91.63 % | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109.5 M | 512 | ~92 % (referencia habitual) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66.9 M | 512 | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face |

La comparativa con `textattack/bert-base-uncased-SST-2` y `distilbert-base-uncased-finetuned-sst-2-english` se incluye como referencia de la categoría; los valores de accuracy de esos dos modelos no están en la información proporcionada y se citan como referencia habitual del ecosistema, no como datos verificados en esta ficha. El checkpoint comprimido iguala o supera al profesor con un 38,8 % menos de parámetros, y se sitúa en el mismo orden de tamaño que DistilBERT pero manteniendo la arquitectura BERT-base completa con factores low-rank.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no está entrenado ni evaluado en otros idiomas.
- Es un modelo de clasificación binaria de sentimiento; no genera texto, no hace razonamiento multi-paso ni soporta tool calling.
- La accuracy de 92,09 % en SST-2 es un dato declarado por el autor y no verificado (`verified: false` en el model-index).
- El checkpoint requiere reconstruir la topología comprimida con `neuralops` antes de cargar los pesos; no es un `BertForSequenceClassification` estándar cargable directamente con `from_pretrained` sin ese paso.
- La carga usa `strict=False` en el ejemplo de la model card, lo que puede ocultar discrepancias entre el state dict y la arquitectura reconstruida.
- Los datos de entrenamiento del fine-tuning original (tokens, composición, posible RLHF/DPO) no están disponibles, lo que limita la reproducibilidad completa.
- Sesgos conocidos: no se documentan en la información proporcionada; al derivar de BERT-base y SST-2, hereda los sesgos del corpus de reseñas de películas en inglés.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas en textos fuera de dominio (ironía, sarcasmo, dominios muy distintos a reseñas).
- Restricciones de licencia: MIT, permite uso comercial con atribución; el código de NeuralOps se distribuye bajo MIT según el enlace de licencia del repositorio.
- Caveat de producción: el modelo está pensado como showcase de compresión; para producción conviene validar en el dominio objetivo y considerar los rangos `k=128` o superiores si se necesita mayor fidelidad.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-oats-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación `OATSCompressor`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/oats_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
