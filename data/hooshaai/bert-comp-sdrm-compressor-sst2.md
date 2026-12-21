# Hooshaai/bert-comp-sdrm-compressor-sst2

## Resumen

`bert-comp-sdrm-compressor-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) comprimido físicamente mediante el motor `sdrm_compressor` de la librería NeuralOps y ajustado para clasificación de sentimiento binaria sobre GLUE SST-2. El autor es Hooshaai y el modelo se distribuye bajo licencia MIT. Su interés radica en que documenta un flujo completo de compresión low-rank con recuperación mediante LoRA sobre un transformer estándar de 12 capas y dimensión oculta 768.

El checkpoint empaquetado corresponde al rango `k=32`, con 94.587.098 parámetros frente a los 109.483.778 del BERT-Base original, lo que supone una reducción del 13,61 % y un ratio de compresión físico de 1,157x. La precisión final declarada en la partición de validación de SST-2 es del 50,92 %, muy por debajo del 91,63 % del modelo profesor y del 85,09 % obtenido en modo zero-shot antes del ajuste LoRA.

El repositorio tiene un tamaño de 0,2 GB, 62 descargas y ningún "like" en el momento de la consulta. Es un artefacto de investigación orientado a experimentación con técnicas de compresión, no un clasificador listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas, dimensión oculta 768) comprimido con `sdrm_compressor` (low-rank) |
| Parametros totales | 94.587.098 (comprimido); 109.483.778 en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el BERT-Base original soporta 512 tokens) |
| Tipos de cuantizacion | no disponible; el checkpoint se serializa en `pytorch_model.bin` con factores low-rank y adaptadores LoRA integrados |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch); assets de tokenizer estándar de `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con dimensión 768 y 109.483.778 parámetros, ajustado previamente a clasificación de sentimiento binaria sobre GLUE SST-2. Sobre esa base se aplica el compresor `sdrm_compressor` (familia `low_rank`, implementado en `neuralops/compression/low_rank/sdrm_compressor.py`), que reduce el número de parámetros mediante descomposición de bajo rango.

El proceso de evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la partición de validación de GLUE SST-2 (872 muestras). Se probaron los rangos `k=256`, `128`, `64` y `32`; los tres primeros terminaron en `FAIL_CRASH`, y solo `k=32` produjo un checkpoint válido. Cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un ajuste LoRA de recuperación con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. En este caso, el ajuste LoRA redujo la precisión del 85,09 % zero-shot al 50,92 % final, un delta de paridad de -40,71 puntos respecto al profesor.

## Capacidades

- Clasificación de texto binaria (sentimiento positivo/negativo) sobre textos en inglés.
- Inferencia sobre la arquitectura BERT-Base estándar una vez reconstruida la topología comprimida con `compress_model`.
- Carga directa desde el Hub mediante la API `load_surgeried_model` de NeuralOps.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües más allá del inglés.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación en compresión de modelos: sirve como referencia reproducible de un pipeline `sdrm_compressor` con evaluación multi-rango y ajuste LoRA de recuperación sobre un transformer estándar.
- Análisis de sentimiento en inglés sobre reseñas o comentarios: puede emplearse como clasificador binario en experimentos exploratorios, aunque su precisión del 50,92 % lo sitúa cerca del azar y no es apto para producción.
- Estudio de la degradación por compresión: permite comparar el comportamiento zero-shot (85,09 %) frente al ajuste LoRA (50,92 %) y analizar por qué el ajuste empeora el resultado en este checkpoint.
- Benchmarking de frameworks de compresión: útil para validar la integración entre `transformers`, el estado comprimido y la API de NeuralOps en entornos de investigación.
- Reproducción de experimentos: el archivo `compression_summary.json` incluye la telemetría de todos los rangos evaluados, lo que facilita replicar el análisis de Pareto.
- Docencia y formación: ejemplo didáctico de compresión low-rank, ajuste LoRA y evaluación sobre GLUE SST-2 con métricas de paridad frente al profesor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Métrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint final, `k=32` con LoRA) | 50,92 % |
| GLUE SST-2 Zero-Shot Accuracy (`k=32`, antes de LoRA) | 85,09 % |
| GLUE SST-2 Teacher Baseline | 91,63 % |
| Parity Delta vs Teacher | -40,71 % |
| Compresión física | 1,157x (-13,61 % de parámetros) |

Evaluación multi-rango declarada por el autor:

| Rank (`k`) | Ratio físico | Parámetros comprimidos | Zero-Shot Acc | Healed Acc | Paridad vs Teacher |
|:---:|:---:|---:|---:|---:|---:|
| 256 | — | — | FAIL_CRASH | — | — |
| 128 | — | — | FAIL_CRASH | — | — |
| 64 | — | — | FAIL_CRASH | — | — |
| 32 | 1,16x | 94.587.098 (-13,6 %) | 85,09 % | 50,92 % (LoRA) | -40,71 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 94,6 M de parámetros en fp32 el peso ronda los 380 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB); el modelo es lo bastante pequeño para ejecutarse en GPUs de gama media y baja (RTX 3060, RTX 4060, etc.).
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: la model card documenta carga mediante `transformers` + `neuralops` (reconstrucción con `compress_model` y `load_state_dict`) y la API `load_surgeried_model` de NeuralOps. No se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-sdrm-compressor-sst2` (este) | 94,6 M (comprimido) | no disponible | 50,92 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (base) | 109,5 M | 512 tokens | no disponible (sin ajuste SST-2) | Apache 2.0 | Hugging Face |
| Modelo profesor de referencia (BERT-Base ajustado a SST-2) | 109,5 M | 512 tokens | 91,63 % | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada más allá del profesor declarado por el autor.

## Limitaciones y advertencias

- Precisión muy baja: 50,92 % en SST-2 equivale prácticamente a clasificación aleatoria en una tarea binaria; no debe usarse en producción.
- El ajuste LoRA de recuperación empeoró el resultado (de 85,09 % zero-shot a 50,92 %), lo que indica que el pipeline de "healing" no funcionó correctamente en este checkpoint.
- Los rangos `k=256`, `128` y `64` fallaron con `FAIL_CRASH`, por lo que solo existe un punto de operación válido (`k=32`).
- Riesgo de alucinación no aplicable (es un clasificador, no un generador), pero sí riesgo de predicciones erróneas sistemáticas por la degradación de precisión.
- Solo soporta inglés; no hay capacidades multilingües.
- La métrica del model-index está marcada como `verified: false`.
- La licencia MIT se enlaza al repositorio de NeuralOps en GitHub; conviene verificar los términos exactos antes de uso comercial.
- La carga requiere reconstruir la topología comprimida con `compress_model` antes de aplicar `load_state_dict(..., strict=False)`, lo que introduce dependencia de la versión de NeuralOps.
- El repositorio tiene muy poca adopción (62 descargas, 0 likes), lo que reduce la validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-sdrm-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/sdrm_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
