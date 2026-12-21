# Hooshaai/svd-linear-attention-distilbert-astro

## Resumen

`Hooshaai/svd-linear-attention-distilbert-astro` es un checkpoint de DistilBERT para clasificación de texto en inglés, publicado por Hoosha AI Research Team, en el que se han factorizado las proyecciones de atención (Q, K, V y O) mediante descomposición en valores singulares (SVD) como técnica de compresión post-entrenamiento. El modelo parte de `distilbert/distilbert-base-uncased` (66.955.779 parámetros) y aplica un módulo denominado `astro` que descompone las matrices de proyección de la atención para reducir la huella estructurada del backbone.

La relevancia de este checkpoint es fundamentalmente metodológica: propone una vía de compresión estructurada que, según la model card, asigna los valores singulares de forma simétrica con $\sqrt{\Sigma}$ para mantener estabilidad numérica en FP16 sin perder rango de representación. Está etiquetado con `dataset:glue` y métricas `accuracy` y `f1`, aunque los valores medidos publicados aparecen como "N/A".

El repositorio tiene un tamaño de 0,0 GB, 10 descargas y 0 likes en el momento de la consulta, y se distribuye bajo licencia MIT. Es un artefacto de investigación más que un modelo listo para producción: no incluye pesos en formato estándar de `transformers` (safetensors), sino un `weights.pt` que debe cargarse manualmente con `torch.load`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, dimensión oculta 768) con proyecciones de atención factorizadas por SVD |
| Parametros totales | 66.955.779 (modelo denso base); parámetros tras la factorización: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el backbone DistilBERT base usa 512 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (PyTorch `state_dict`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas con 12 cabezas de atención y 768 dimensiones ocultas, derivado por destilación de BERT-base. Sobre ese backbone, el autor aplica una etapa de factorización post-entrenamiento con el módulo `astro`: las proyecciones lineales de atención (Q, K, V, O) se descomponen mediante SVD con rango adaptativo ("adaptive"), y la asignación de valores singulares se hace de forma simétrica con $\sqrt{\Sigma}$ para preservar la estabilidad numérica en FP16 sin truncar rango de representación. La model card describe el resultado como "Linear Attention Projections (Q, K, V, O) Decomposed via Singular Value Decomposition", aunque no detalla si la atención resultante es estrictamente lineal en el sentido de kernel o simplemente una atención estándar con proyecciones factorizadas.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO o fine-tuning supervisado. El único dato de entrenamiento/evaluación es que el modelo está asociado al dataset GLUE y a las métricas accuracy y f1. La model card menciona una "Verification: PASS" y una "Validated (PASS)" en la tabla de métricas, pero sin valores numéricos asociados. Tampoco se documenta la técnica de destilación empleada ni el proceso de calibración de la factorización.

## Capacidades

- Clasificación de texto en inglés (`pipeline_tag: text-classification`), orientada a tareas del benchmark GLUE.
- Codificación de secuencias con un encoder de 6 capas y 768 dimensiones ocultas.
- Inferencia en FP16 con estabilidad numérica declarada gracias a la asignación simétrica de valores singulares.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento explícito ni etiquetas think.
- No se documenta capacidad multilingüe: solo inglés.
- No se documentan capacidades de visión, audio ni generación de texto libre.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto: el modelo puede usarse con `AutoModelForSequenceClassification` sobre texto en inglés para etiquetar polaridad, aprovechando que el backbone DistilBERT está preentrenado en inglés y ajustado sobre GLUE.
- Detección de spam o contenido tóxico en foros: al ser un encoder ligero de 66,9 M de parámetros, es adecuado para clasificación binaria de alta frecuencia en pipelines de moderación.
- Enrutamiento de tickets de soporte: clasificación de tickets en inglés por categoría o prioridad antes de pasarlos a un sistema humano o a un LLM generativo.
- Filtrado de candidatos en pipelines de búsqueda: uso del encoder para puntuar pares consulta-documento en tareas de relevancia (si el checkpoint se adapta a clasificación de pares, lo cual no se documenta explícitamente).
- Investigación en compresión de modelos: el checkpoint sirve como referencia reproducible para evaluar el impacto de la factorización SVD de proyecciones de atención sobre la precisión en GLUE.
- Evaluación comparativa de técnicas de compresión: al venir con un `state_dict` factorizado y una tabla de métricas de referencia, permite medir el delta de accuracy/F1 frente al DistilBERT denso original.
- Prototipado en entornos con VRAM limitada: el modelo denso base ocupa unos 420 MB en pico según la model card, por lo que cabe en GPUs consumer pequeñas para experimentos de clasificación.

## Benchmarks y rendimiento

La model card incluye una tabla con métricas, pero los valores medidos aparecen como "N/A" en todos los casos. Los únicos valores numéricos son los del baseline denso y los recuentos de parámetros.

| Metrica | Valor medido | Baseline (denso) | Impacto |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD / descomposición | adaptive | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción de huella estructurada |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks con valores numéricos en la información disponible. El ratio de compresión declarado es 1,00x, lo que sugiere que, en la práctica, la factorización no reduce el número de parámetros del checkpoint publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica 420,0 MB de pico para el baseline denso; el valor para el checkpoint factorizado aparece como "N/A MB".
- GPU recomendadas: no se especifican. Por tamaño (66,9 M de parámetros), el modelo cabe en cualquier GPU consumer con al menos 1 GB de VRAM libre, incluidas GTX 1650, RTX 3060, RTX 4090, así como en CPU.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del backbone.
- Opciones de despliegue: la carga documentada es manual mediante `hf_hub_download` + `torch.load` sobre `weights.pt`, no mediante `from_pretrained` estándar. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El pipeline de `transformers` (`text-classification`) está declarado en los tags, pero el formato de pesos no es safetensors, por lo que la carga directa con `AutoModelForSequenceClassification.from_pretrained` no está garantizada.
- Latencia y throughput estimados: no disponibles (aparecen como "N/A tok/s" en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| `Hooshaai/svd-linear-attention-distilbert-astro` | 66.955.779 (denso base); factorizado: no disponible | no disponible | GLUE accuracy/F1: N/A | MIT | `weights.pt` |
| `distilbert/distilbert-base-uncased` | 66.955.779 | 512 tokens (estándar del backbone) | GLUE: ~82,00% accuracy, ~0,8190 F1 (según baseline de la model card) | Apache 2.0 | safetensors |
| `bert-base-uncased` | 109.482.240 | 512 tokens | GLUE: superior a DistilBERT en la mayoría de tareas | Apache 2.0 | safetensors |
| `google/electra-small-discriminator` | ~14 M | 512 tokens | GLUE competitivo para su tamaño | Apache 2.0 | safetensors |

La comparativa se limita a los datos disponibles en la información proporcionada; no se han encontrado otros checkpoints con factorización SVD de proyecciones de atención para comparar directamente.

## Limitaciones y advertencias

- Los valores de accuracy y F1 medidos aparecen como "N/A" en la model card: no hay evidencia numérica publicada de que la factorización preserve el rendimiento del baseline.
- El ratio de compresión declarado es 1,00x, por lo que no se demuestra una reducción real de parámetros o de huella en disco.
- El repositorio ocupa 0,0 GB y solo distribuye `weights.pt`; no hay safetensors ni configuración estándar de `transformers`, lo que complica la integración con pipelines de producción.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No se documenta la longitud de contexto efectiva tras la factorización; podría diferir de los 512 tokens estándar de DistilBERT.
- Riesgo de sesgos heredados del backbone `distilbert-base-uncased` y de los datos de GLUE, no evaluados en la model card.
- Riesgo de alucinación no aplica en sentido generativo (es un encoder de clasificación), pero sí existe riesgo de clasificaciones erróneas en dominios fuera de GLUE.
- La licencia MIT permite uso comercial, pero la ausencia de métricas validadas y de formato estándar desaconseja su uso en producción sin una evaluación propia.
- La model card incluye una cita BibTeX a un preprint de 2026 ("Unified SVD Linear Attention and Post-Training Factorization in Large Language Models") sin enlace verificable en la información disponible.
- El checkpoint tiene 10 descargas y 0 likes: no hay validación comunitaria ni reportes de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-astro
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Licencia MIT: https://opensource.org/licenses/MIT
