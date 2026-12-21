# Hooshaai/bert-comp-kvtc-compressor-sst2

## Resumen

`bert-comp-kvtc-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2 y posteriormente comprimido mediante el motor `kvtc_compressor` (`KVTCCompressor`) de la librería NeuralOps, desarrollada por el autor Hooshaai (repositorio `tahamajs/NeuralOps`). El modelo aplica compresión física de pesos en las proyecciones lineales combinando decorrelación PCA, recorte por percentiles, cuantización entera uniforme y estimación de codificación entrópica, seguida de un proceso de "LoRA healing" para recuperar precisión tras la compresión.

El resultado es un checkpoint de 24.549.122 parámetros frente a los 109.483.778 del BERT-base original, lo que supone una reducción del 77,58 % y una ratio de compresión física de 4,46x, con un tamaño de repositorio de 0,1 GB. Sobre la partición de validación de SST-2 (872 muestras) alcanza un 89,22 % de accuracy tras el healing, frente al 91,63 % del profesor original (delta de paridad de -2,41 puntos) y un 80,73 % en modo zero-shot sin healing.

Su relevancia es fundamentalmente metodológica: sirve como ejemplo reproducible de un pipeline de compresión agresiva de modelos transformer con recuperación de precisión mediante adaptadores de bajo rango, empaquetado como parte de un "compressor zoo" dentro del ecosistema NeuralOps. No es un modelo de propósito general, sino un clasificador binario de sentimiento en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, dimensión oculta D=768; checkpoint comprimido con KVTCCompressor (PCA + cuantización + LoRA healing) |
| Parametros totales | 24.549.122 (comprimido); base original 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el BERT-base original soporta 512 tokens) |
| Tipos de cuantizacion | Cuantización entera uniforme con recorte por percentiles y estimación de codificación entrópica, aplicada por el compresor KVTC |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado con factores de bajo rango, buffers de cuantización y adaptadores LoRA integrados) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones de ocultación, afinado para clasificación binaria de secuencias (SST-2, 2 etiquetas). Sobre ese checkpoint se aplica el compresor `kvtc_compressor` (`KVTCCompressor`, familia `kv_cache`) de NeuralOps, que comprime los pesos de las proyecciones lineales mediante decorrelación PCA, recorte por percentiles, cuantización entera uniforme y estimación de codificación entrópica. El rango de compresión seleccionado en el checkpoint empaquetado es `k=32`, con una ratio física de 4,46x y una reducción del 77,58 % de parámetros.

El proceso de recuperación ("LoRA healing") se activa cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x. Según la model card, se aplica un LoRA de rango `r=8` durante 50 pasos con tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos, ejecutado físicamente en una NVIDIA GeForce RTX 3090 (24 GB). La evaluación multi-rango sobre `k=256, 128, 64, 32` muestra que los rangos 256, 128 y 32 convergen al mismo resultado (24.549.122 parámetros, 89,22 % tras healing), mientras que `k=64` registra `FAIL_CRASH`. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset más allá de GLUE SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre textos de entrada.
- Inferencia sobre la partición de validación de GLUE SST-2 con 89,22 % de accuracy tras LoRA healing.
- Ejecución como modelo comprimido físicamente: el state dict incluye factores de bajo rango, buffers de cuantización y adaptadores LoRA integrados.
- Reconstrucción del modelo mediante la API de NeuralOps (`compress_model` con `kvtc_compressor` y `rank=32`) antes de cargar los pesos.
- Carga directa desde el Hub mediante `load_surgeried_model` de `neuralops.hub`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni modo de pensamiento: es exclusivamente un clasificador de secuencias.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo clasifica cada texto en positivo o negativo con un coste de inferencia reducido al operar sobre 24,5 M de parámetros en lugar de 109,5 M, lo que abarata el despliegue en entornos con muchos documentos por segundo.
- Moderación de contenido y triaje de opiniones: al ser un clasificador binario ligero, puede integrarse en pipelines de preprocesado para priorizar mensajes negativos antes de un análisis más profundo, con una huella de 127,9 MB de pesos.
- Investigación sobre compresión de modelos: sirve como referencia reproducible para comparar el efecto de distintos rangos `k` (256, 128, 64, 32) sobre la accuracy downstream, dado que el repositorio incluye `compression_summary.json` con la telemetría completa.
- Validación de pipelines de LoRA healing: el caso documentado (zero-shot 80,73 % frente a 89,22 % tras healing con r=8 y 50 pasos) permite evaluar la eficacia del mecanismo de recuperación en un modelo conocido.
- Despliegue en entornos con recursos limitados: al reducir el checkpoint a 0,1 GB, es viable ejecutarlo en CPU o en GPU de gama baja para tareas de clasificación por lotes.
- Benchmarking de motores de compresión: el modelo puede usarse como baseline para comparar `kvtc_compressor` frente a otras técnicas de compresión incluidas en el compressor zoo de NeuralOps, manteniendo constante la tarea y el dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validación (872 muestras), accuracy tras LoRA healing | 89,22 % |
| GLUE SST-2, validación, accuracy zero-shot (sin healing) | 80,73 % |
| Teacher baseline (BERT-base original) | 91,63 % |
| Delta de paridad frente al teacher | -2,41 % |

Evaluación multi-rango declarada por el autor:

| Rango (k) | Ratio física | Parametros comprimidos | Zero-shot | Healed | Paridad vs teacher |
|---|---|---|---|---|---|
| 256 | 4,46x | 24.549.122 (-77,6 %) | 80,73 % | 89,22 % (LoRA) | -2,41 % |
| 128 | 4,46x | 24.549.122 (-77,6 %) | 80,73 % | 89,22 % (LoRA) | -2,41 % |
| 64 | no disponible | no disponible | FAIL_CRASH | no disponible | no disponible |
| 32 (checkpoint empaquetado) | 4,46x | 24.549.122 (-77,6 %) | 80,73 % | 89,22 % (LoRA) | -2,41 % |

## Requisitos de hardware

- El autor documenta la evaluación en una NVIDIA GeForce RTX 3090 (24 GB), aunque el tamaño del checkpoint (0,1 GB, 24,5 M de parámetros) indica que la inferencia cabe holgadamente en cualquier GPU consumer.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos (127,9 MB) y la arquitectura BERT-base, debería situarse muy por debajo de 1 GB en fp32 para batches pequeños.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es suficiente; no se requieren aceleradores de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: la model card documenta la carga mediante `neuralops.hub.load_surgeried_model` y la reconstrucción manual con `compress_model` de `neuralops.core.compression_pipeline` más `BertForSequenceClassification` de `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GLUE SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-kvtc-compressor-sst2` (este modelo) | 24,5 M (comprimido) | no disponible | 89,22 % (tras healing) | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (teacher) | 109,5 M | 512 tokens | 91,63 % (baseline del autor) | Apache 2.0 | Hugging Face |
| BERT-base fine-tuned en SST-2 (referencia típica) | 109,5 M | 512 tokens | no disponible en la información | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de otros modelos comparables de la misma categoría (clasificadores SST-2 comprimidos) para ampliar la tabla.

## Limitaciones y advertencias

- Solo soporta inglés y una única tarea: clasificación binaria de sentimiento. No es un modelo de propósito general.
- La accuracy de 89,22 % es inferior en 2,41 puntos al teacher original (91,63 %), por lo que existe una pérdida de rendimiento medible tras la compresión.
- El resultado zero-shot sin LoRA healing cae hasta el 80,73 %, lo que implica que el checkpoint depende del proceso de recuperación para ser competitivo.
- El rango `k=64` registra `FAIL_CRASH` en la evaluación del autor; no hay documentación sobre la causa en la información disponible.
- Los resultados del model-index están marcados como no verificados (`verified: false`); conviene reproducirlos antes de usarlos como referencia en producción.
- El checkpoint requiere reconstruir la topología comprimida con NeuralOps (`compress_model` con `kvtc_compressor` y `rank=32`) antes de cargar el state dict; no es un checkpoint estándar de `transformers` directamente.
- La licencia MIT permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` tiene su propia licencia (Apache 2.0), que debe respetarse.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador), pero sí existe riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o fuera de dominio.
- La longitud de contexto no se documenta en la información disponible; se asume la del BERT-base original (512 tokens), pero no está confirmada para el checkpoint comprimido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-kvtc-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/kvtc_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
