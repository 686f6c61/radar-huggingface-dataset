# Hooshaai/bert-comp-roast-hashed-linear-sst2

## Resumen

`bert-comp-roast-hashed-linear-sst2` es un checkpoint experimental de `google-bert/bert-base-uncased` (12 capas, dimensión oculta 768, 109,48 M de parámetros) fine-tuneado en GLUE SST-2 y comprimido con el motor `ROASTCompressor` (método `roast_hashed_linear`) de la librería NeuralOps. El autor es el usuario de Hugging Face Hooshaai, y el repositorio se publica bajo licencia MIT con librería `neuralops`.

La compresión reemplaza capas lineales y Conv1D elegibles por `ROASTLinear`, una capa de weight sharing consciente del hardware, reduciendo el modelo a 24.622.850 parámetros (−77,51 %, ratio físico de 4,446x) en el rango de exhibición `k=64`. Tras la compresión se aplica un "LoRA healing" con `r=8`, 50 pasos y `lr=2e-4` para recuperar parcialmente la precisión perdida.

El resultado es un modelo que ocupa 47,2 MB de pesos y alcanza un 50,92 % de accuracy en la validación de SST-2, frente al 91,63 % del profesor original: una caída de paridad de −40,71 puntos. Es, por tanto, un artefacto de investigación sobre compresión extrema, no un clasificador de sentimiento utilizable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder) con capas lineales/Conv1D sustituidas por `ROASTLinear` (weight sharing con hash) |
| Parametros totales | 24.622.850 (comprimido); 109.483.778 en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de `bert-base-uncased`) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin variantes GGUF/INT8 documentadas) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado con factores de bajo rango y adaptadores LoRA integrados) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con dimensión oculta 768 y 109.483.778 parámetros, fine-tuneado originalmente en GLUE SST-2 (clasificación binaria de sentimiento). Sobre ese checkpoint se aplica el compresor `roast_hashed_linear` de NeuralOps, que sustituye capas lineales y Conv1D por `ROASTLinear`: una implementación de weight sharing basada en hashing, etiquetada como `experimental` en el registro de compresores de la librería.

La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras), barriendo cuatro rangos (`k=256, 128, 64, 32`). Cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un LoRA healing dirigido (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 segundos). El checkpoint empaquetado corresponde a `k=64`, con ratio físico de 4,45x y reducción del 77,5 % de parámetros. No se documenta el número de tokens de entrenamiento ni la composición del dataset más allá de GLUE SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos de hasta 512 tokens.
- Inferencia estándar de `BertForSequenceClassification` tras reconstruir la topología comprimida con `compress_model`.
- Carga directa mediante la API de hub de NeuralOps (`load_surgeried_model`), que devuelve modelo y tokenizador en una línea.
- No soporta generación de texto, tool calling, razonamiento multi-paso, capacidades de agente, visión, audio ni modo thinking.
- Multilingüismo: únicamente inglés, heredado del vocabulario `bert-base-uncased`.

## Casos de uso

- Investigación en compresión de modelos: sirve como referencia reproducible para comparar el método `roast_hashed_linear` con otras técnicas (pruning, destilación, cuantización) sobre un mismo profesor y dataset.
- Estudio de curvas de Pareto: el repositorio incluye `compression_summary.json` con telemetría de los rangos `k=256, 128, 64, 32`, útil para analizar el compromiso entre ratio de compresión y accuracy.
- Validación de pipelines de "LoRA healing": permite reproducir el protocolo de recuperación (r=8, 50 pasos, lr=2e-4, 45 s) y medir su eficacia en un caso real.
- Benchmark de infraestructura de despliegue: al ocupar 47,2 MB, es un candidato ligero para probar integraciones con `neuralops.hub`, carga en CPU y latencias en entornos sin GPU.
- Docencia y divulgación: ejemplo claro de cómo la compresión agresiva degrada la accuracy hasta niveles cercanos al azar (50,92 % en una tarea binaria), útil para ilustrar límites prácticos.
- Pruebas de regresión de la librería NeuralOps: el checkpoint actúa como caso de test para verificar que la reconstrucción de la topología comprimida y la carga del state dict (`strict=False`) funcionan correctamente.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados):

| Rank (k) | Ratio fisico | Parametros comprimidos | Zero-shot Acc | Healed Acc | Paridad vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 4,45x | 24.622.850 (−77,5 %) | 49,20 % | 50,92 % (LoRA) | −40,71 % |
| 128 | 4,45x | 24.622.850 (−77,5 %) | 49,20 % | 50,80 % (LoRA) | −40,83 % |
| 64 (checkpoint publicado) | 4,45x | 24.622.850 (−77,5 %) | 49,20 % | 50,92 % (LoRA) | −40,71 % |
| 32 | 4,45x | 24.622.850 (−77,5 %) | 49,20 % | 50,46 % (LoRA) | −41,17 % |

| Metrica oficial (model-index) | Valor |
|---|---|
| Tarea | Text classification (Sentiment Classification) |
| Dataset | GLUE SST-2, split validation |
| Accuracy | 50,92 % (verificado: false) |

El profesor `bert-base-uncased` fine-tuneado reporta 91,63 % en el mismo split. La accuracy del modelo comprimido es prácticamente equivalente a una clasificación aleatoria en una tarea binaria.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (24,6 M de parámetros, ~98 MB de pesos) y del orden de 50-100 MB en FP16; el artefacto empaquetado pesa 47,2 MB.
- GPU recomendadas: cualquier GPU consumer sirve; el autor evaluó en una RTX 3090 (24 GB), pero el modelo cabe holgadamente en GPUs de gama baja (GTX 1650, RTX 3050) e incluso en CPU.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM.
- Opciones de despliegue: no hay variantes GGUF ni integración directa con vLLM, TGI u Ollama documentadas; el flujo oficial es `transformers` + `neuralops` (reconstrucción con `compress_model` y carga del state dict), o la API `neuralops.hub.load_surgeried_model`.
- Latencia y throughput: no disponibles. Al tratarse de un modelo de 24,6 M de parámetros en una tarea de clasificación de secuencia corta, se espera latencia de milisegundos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-roast-hashed-linear-sst2` (k=64) | 24,6 M (comprimido) | 512 | 50,92 % | MIT | Hugging Face (40 descargas) |
| `google-bert/bert-base-uncased` fine-tuneado en SST-2 (profesor) | 109,5 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 | ~92-93 % (referencia habitual) | Apache 2.0 | Hugging Face |

La comparativa deja claro que el modelo comprimido no compite en precisión con alternativas estándar de la misma tarea: su interés es metodológico (ratio de compresión de 4,45x con un pipeline reproducible), no de rendimiento.

## Limitaciones y advertencias

- Precisión muy degradada: 50,92 % en una tarea binaria equivale prácticamente a azar; no debe usarse para clasificación real de sentimiento.
- El propio autor marca el modelo como `experimental` y la accuracy del model-index aparece con `verified: false`.
- El protocolo de carga requiere reconstruir la topología comprimida con `neuralops` antes de cargar el state dict (`strict=False`); no es un checkpoint estándar de `transformers` cargable directamente.
- Solo inglés; no hay soporte multilingüe.
- Ventana de contexto limitada a 512 tokens, heredada de BERT-Base.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones erróneas sistemáticas por la pérdida de capacidad del modelo.
- Sesgos heredados de `bert-base-uncased` y de GLUE SST-2 (reseñas de películas), no evaluados en la model card.
- Licencia MIT: permite uso comercial, pero el estado experimental y la precisión hacen inviable su uso en producción.
- El repositorio tiene 40 descargas y 0 likes; no hay evidencia de validación por terceros.
- La model card menciona `tahamajs/bert-comp-roast-hashed-linear-sst2` como `repo_id` en los ejemplos, distinto del ID del repositorio (`Hooshaai/...`); conviene verificar la ruta correcta al cargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-roast-hashed-linear-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor `roast_hashed_linear`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/experimental/roast_hashed_linear.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
