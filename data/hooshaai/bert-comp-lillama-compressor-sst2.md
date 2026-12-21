# Hooshaai/bert-comp-lillama-compressor-sst2

## Resumen

`bert-comp-lillama-compressor-sst2` es un punto de control experimental de BERT-base (`google-bert/bert-base-uncased`) afinado en GLUE SST-2 y posteriormente comprimido de forma física mediante el motor `lillama_compressor` (`LiLLaMADistiller`) de la librería NeuralOps, mantenida por el usuario Hooshaai. El checkpoint serializado corresponde al rango `k=32` de una evaluación Pareto multi-rango (`k=256, 128, 64, 32`), con un ratio de compresión físico de 3,67x y una reducción del 72,7 % de parámetros (de 109.483.778 a 29.859.842).

El modelo resuelve un problema concreto de ingeniería: demostrar que la destilación local mediante SVD de la covarianza cruzada de activaciones, combinada con un "curación" posterior con LoRA de rango 8, permite reducir drásticamente el tamaño de un transformer encoder manteniendo una precisión utilizable en clasificación de sentimiento binaria. Su relevancia radica en que sirve como referencia reproducible y telemetría completa (todos los rangos evaluados) para investigar compresión agresiva de modelos de lenguaje pequeños.

Es un artefacto estrictamente experimental y de un único idioma (inglés), orientado a clasificación de texto, no a generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, dimensión oculta D=768), comprimido con `LiLLaMADistiller` y recuperado con LoRA |
| Parametros totales | 29.859.842 en el checkpoint comprimido (base original: 109.483.778; reducción del 72,73 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT-base-uncased admite 512 tokens, pero la model card no lo declara para el checkpoint comprimido) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin`; la model card menciona "low-rank factors / quantization buffers" sin detallar esquemas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch), más `config.json`, `compression_summary.json` y activos de tokenizador de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con D=768 y 109.483.778 parámetros, afinado previamente en la tarea GLUE SST-2 (clasificación de sentimiento binaria). Sobre esa base se aplica el compresor `lillama_compressor` (`LiLLaMADistiller`), cuyo mecanismo es la destilación local mediante SVD de la covarianza cruzada de activaciones (Local Distillation via Activation Cross-Covariance SVD). El resultado es una topología comprimida con factores de bajo rango que reduce físicamente el número de parámetros a 29.859.842 en el rango `k=32`.

Cuando la compresión zero-shot degrada la precisión más de 2,0 puntos porcentuales con una reducción superior a 1,10x, NeuralOps aplica un "curación" con LoRA de rango `r=8` durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos. En el rango `k=32`, la precisión zero-shot es del 49,20 % y tras el curación LoRA sube al 71,79 %. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO (no aplicables a una tarea de clasificación).

## Capacidades

- Clasificación de texto binaria de sentimiento en inglés (etiquetas 0=negativo, 1=positivo) sobre el formato GLUE SST-2.
- Inferencia de encoder con logits de dos clases mediante `BertForSequenceClassification`.
- Reconstrucción programática de la topología comprimida con `compress_model` de NeuralOps y carga del state dict con `strict=False`.
- Carga mediante la API universal `load_surgeried_model` de `neuralops.hub`.
- Telemetría de compresión legible por máquina en `compression_summary.json` para los rangos 256, 128, 64 y 32.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Clasificación de sentimiento en reseñas de producto en inglés: el modelo devuelve logits binarios directamente utilizables en un pipeline de análisis de opiniones, con un coste de almacenamiento de 57,1 MB de pesos frente a los 109,5 M de parámetros del BERT-base original.
- Filtrado previo de comentarios en foros o sistemas de moderación: al ser un clasificador binario ligero, puede desplegarse en CPU para descartar contenido claramente negativo antes de pasar a modelos mayores.
- Enrutamiento de tickets de soporte: usar la polaridad detectada como señal auxiliar para priorizar colas de atención al cliente en inglés.
- Investigación en compresión de modelos: el repositorio incluye la curva Pareto completa (`k=256, 128, 64, 32`) con precisión zero-shot y tras LoRA, lo que permite reproducir y comparar métodos de destilación por SVD.
- Benchmark de infraestructura de inferencia: con 29,86 M de parámetros y pesos de 57,1 MB, sirve para medir latencia y throughput de clasificadores comprimidos en GPUs de consumo como la RTX 3090 empleada por el autor.
- Docencia y prototipado de NeuralOps: el ejemplo de "Quick Start" reconstruye la topología comprimida y carga los pesos curados, útil para enseñar flujos de compresión y recuperación con LoRA.
- Análisis de series de opiniones en inglés: clasificar lotes de titulares o tuits para construir índices de sentimiento agregados.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Modelo / rango | Ratio fisico | Parametros comprimidos | Precision zero-shot | Precision curada (LoRA) | Diferencia vs. profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor BERT-base SST-2 | 1,00x | 109.483.778 | 91,63 % | 91,63 % | 0,00 % |
| `k=256` | 1,63x | 67.034.882 (-38,8 %) | 71,22 % | 50,92 % | -40,71 % |
| `k=128` | 2,39x | 45.792.002 (-58,2 %) | 53,33 % | 68,92 % | -22,71 % |
| `k=64` | 3,11x | 35.170.562 (-67,9 %) | 49,08 % | 54,47 % | -37,16 % |
| `k=32` (checkpoint publicado) | 3,67x | 29.859.842 (-72,7 %) | 49,20 % | 71,79 % | -19,84 % |

Métrica oficial del `model-index`: GLUE SST-2 Validation Accuracy = 71,79 % para el checkpoint `k=32`. Evaluado sobre 872 muestras del split de validación en una RTX 3090. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 29,86 M de parámetros en FP32 (unos 119 MB de pesos) y un presupuesto de activaciones para secuencias de hasta 512 tokens, cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB); por tamaño, cualquier GPU con 2 GB o más de VRAM es suficiente.
- Cabe en GPU de consumo: sí, incluidas RTX 3060, RTX 4090 o incluso iGPU con suficiente memoria compartida.
- Opciones de despliegue: la model card documenta carga con `transformers` (`AutoTokenizer`, `BertForSequenceClassification`) más `neuralops.core.compression_pipeline.compress_model` y `neuralops.hub.load_surgeried_model`. No se documentan exportaciones a GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo indica un presupuesto de 45 segundos para el curación LoRA de 50 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `bert-comp-lillama-compressor-sst2` (k=32) | 29,86 M | No disponible | 71,79 % | MIT | Hugging Face (55 descargas) |
| `google-bert/bert-base-uncased` (profesor) | 109,48 M | 512 tokens | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa con `distilbert` se incluye por ser el clasificador SST-2 destilado más habitual, pero sus métricas exactas no se han proporcionado en la información disponible y no deben darse por verificadas. No se dispone de otros modelos comparables en la información suministrada.

## Limitaciones y advertencias

- Artefacto marcado como `experimental`: la propia model card etiqueta el compresor `LiLLaMADistiller` como experimental.
- Pérdida de precisión notable: 71,79 % frente al 91,63 % del profesor, una diferencia de -19,84 puntos porcentuales; no es apto para producción sin validación adicional.
- Comportamiento inestable entre rangos: el curación LoRA empeora la precisión en `k=256` (de 71,22 % a 50,92 %) y en `k=64` (de 49,08 % a 54,47 %), lo que sugiere que el procedimiento de recuperación no es monotónico ni robusto.
- Métrica no verificada: el resultado de 71,79 % está declarado con `verified: false` en el `model-index`.
- Solo inglés y solo clasificación binaria: no soporta generación ni otras tareas.
- Dependencia de la librería NeuralOps: la carga requiere reconstruir la topología comprimida con `compress_model` antes de aplicar el state dict con `strict=False`, por lo que no es un checkpoint estándar de `transformers`.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas por la degradación de precisión.
- Sesgos: no se documentan análisis de sesgo; al derivar de `bert-base-uncased` y SST-2, hereda los sesgos del corpus de reseñas de películas en inglés.
- Licencia MIT: permite uso comercial, pero el uso en producción de un modelo con casi 20 puntos de caída de precisión debe evaluarse con datos propios.
- Documentación incompleta: no se especifican longitud de contexto efectiva, esquemas de cuantización ni detalles del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-lillama-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/experimental/lillama_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
