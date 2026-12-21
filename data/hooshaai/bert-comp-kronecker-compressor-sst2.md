# Hooshaai/bert-comp-kronecker-compressor-sst2

## Resumen

`bert-comp-kronecker-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta 768) fine-tuneado en GLUE SST-2 y posteriormente comprimido mediante el motor `kronecker_compressor` de la librería NeuralOps, con un rango de descomposición k=128. El resultado es un modelo de clasificación de sentimiento en inglés con 48.436.994 parámetros efectivos, lo que supone una reducción del 55,76 % y una ratio de compresión física de 2,26x. El autor es Hooshaai, y el modelo se publica bajo licencia MIT.

El interés de esta ficha no reside en el rendimiento —el checkpoint declara un 49,08 % de accuracy en la validación de SST-2, frente al 91,63 % del profesor original, es decir, una pérdida de paridad de 42,55 puntos— sino en que documenta de forma transparente un experimento de compresión por descomposición tensorial con "curación" posterior mediante LoRA (r=8, 50 pasos, lr=2e-4). Es, por tanto, una referencia útil para investigar técnicas de compresión agresiva de transformers y para calibrar cuánto degrada la accuracy un esquema Kronecker de este tipo en una tarea concreta.

El repositorio ocupa 0,2 GB e incluye `pytorch_model.bin`, `config.json`, `compression_summary.json` y los activos del tokenizador de `bert-base-uncased`. La reconstrucción del modelo requiere la librería NeuralOps: no es un checkpoint estándar cargable directamente con `transformers` sin aplicar antes la topología de compresión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768; comprimido con descomposición Kronecker |
| Parámetros totales | 48.436.994 (comprimido); profesor original: 109.483.778 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el profesor BERT-base admite hasta 512 tokens) |
| Tipos de cuantización | no disponible (el checkpoint se publica en `pytorch_model.bin` sin cuantización declarada) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`); no se publican GGUF ni safetensors |
| Librería | neuralops |
| Pipeline | text-classification (2 clases: 0=negativo, 1=positivo) |
| Dataset de evaluación | nyu-mll/glue, config sst2, split validation (872 muestras) |
| Ratio de compresión | 2,26x (reducción del 55,76 %) |
| Rango Kronecker (k) | 128 |
| LoRA healing | aplicado, r=8, 50 pasos, lr=2e-4, presupuesto de 45 s |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas y 768 dimensiones ocultas, fine-tuneado previamente en GLUE SST-2 (clasificación binaria de sentimiento). Sobre ese checkpoint se aplica el compresor `kronecker_compressor` (familia `tensor_decomp`, clase `kronecker_factory`) de NeuralOps, que sustituye matrices de pesos por factores de Kronecker de rango k. El checkpoint serializado corresponde a k=128, seleccionado como punto de la frontera de Pareto tras evaluar k=256, 128, 64 y 32.

El proceso de "curación" con LoRA se activa automáticamente cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x. En k=128, la accuracy zero-shot fue del 52,52 % y tras el LoRA healing quedó en 49,08 %; es decir, en este caso concreto la curación LoRA empeoró ligeramente el resultado respecto al zero-shot. En k=256 el patrón es similar (59,40 % zero-shot frente a 50,92 % tras LoRA). La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de compresión ni si hubo RLHF o DPO.

## Capacidades

- Clasificación binaria de sentimiento en inglés (SST-2): devuelve logits para las clases 0 (negativo) y 1 (positivo).
- Codificación contextual bidireccional heredada de BERT-base, aprovechable para extracción de características si se reconstruye el modelo con la cabeza adecuada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (el vocabulario `bert-base-uncased` es de inglés).
- No dispone de modo de razonamiento explícito, visión ni audio.
- La inferencia requiere reconstruir la topología comprimida con NeuralOps antes de cargar el `state_dict`; no es un modelo utilizable con `AutoModelForSequenceClassification.from_pretrained` de forma directa.

## Casos de uso

- Investigación en compresión de transformers: el checkpoint sirve como punto de referencia reproducible para medir la degradación de accuracy de una descomposición Kronecker de rango k=128 sobre una tarea estándar (SST-2) con un profesor conocido (91,63 %).
- Estudio de la interacción entre compresión y LoRA healing: los datos publicados (k=256, 128, 64) permiten analizar cuándo el healing ayuda y cuándo perjudica, ya que en k=128 y k=256 la accuracy tras LoRA es inferior a la zero-shot.
- Validación de pipelines de NeuralOps: útil para comprobar que la reconstrucción del modelo con `compress_model` y la carga del `state_dict` con `strict=False` funcionan correctamente en un entorno de desarrollo.
- Docencia y demostraciones sobre descomposición tensorial: el repositorio incluye `compression_summary.json` con telemetría completa por rango, lo que facilita explicar el compromiso entre ratio de compresión y rendimiento.
- Benchmarking de infraestructura de inferencia: al ser un modelo de 48,4 M de parámetros en formato PyTorch, permite medir latencia y throughput de BERT comprimido en GPU consumer sin necesidad de grandes recursos.
- Base para experimentos de destilación o recuperación: al conocerse el profesor exacto y el procedimiento de compresión, se puede usar como punto de partida para probar técnicas de recuperación de accuracy distintas del LoRA healing.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Sentiment Classification | GLUE SST-2 (validation) | Accuracy | 49,08 % |

Evaluación multi-rango publicada por el autor en la model card (RTX 3090, 872 muestras de validación de SST-2):

| Rango (k) | Ratio físico | Parámetros comprimidos (reducción) | Accuracy zero-shot | Accuracy tras LoRA | Paridad vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,57x | 69.670.658 (-36,4 %) | 59,40 % | 50,92 % | -40,71 % |
| 128 (checkpoint publicado) | 2,26x | 48.436.994 (-55,8 %) | 52,52 % | 49,08 % | -42,55 % |
| 64 | 2,90x | 37.820.162 (-65,5 %) | 51,38 % | 49,08 % | -42,55 % |
| 32 | no disponible | no disponible | FAIL_CRASH | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 48,4 M de parámetros en fp32 el peso ocupa aproximadamente 194 MB, más activaciones y buffers de la topología comprimida.
- GPU recomendadas: el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB), aunque el tamaño del modelo permite GPUs mucho menores.
- Cabe en GPU consumer: sí, con margen amplio en cualquier GPU con al menos 1-2 GB de VRAM (GTX 1650, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: la carga requiere la librería NeuralOps (`load_surgeried_model` o `compress_model` + `load_state_dict`). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI; al no publicarse GGUF ni safetensors, estas rutas no están disponibles de forma directa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-kronecker-compressor-sst2` (k=128) | 48,4 M (comprimido) | no disponible | 49,08 % | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` fine-tuneado en SST-2 (profesor declarado) | 109,5 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face, transformers estándar |
| `textattack/bert-base-uncased-SST-2` (referencia habitual de la comunidad) | 109,5 M | 512 tokens | no disponible en la información proporcionada | Apache 2.0 | Hugging Face, transformers estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens | no disponible en la información proporcionada | Apache 2.0 | Hugging Face, transformers estándar |

La comparativa muestra que el checkpoint comprimido pierde más de 42 puntos de accuracy frente a su propio profesor, una degradación muy superior a la que suelen presentar los modelos destilados de la misma familia. Su valor es experimental, no de producción.

## Limitaciones y advertencias

- Degradación severa de accuracy: 49,08 % en SST-2 equivale prácticamente a clasificación aleatoria en una tarea binaria (50 %). El modelo no es apto para uso en producción como clasificador de sentimiento.
- El LoRA healing empeoró el resultado en los rangos evaluados (k=256 y k=128): la accuracy tras healing es inferior a la zero-shot. Cualquier uso que dependa de la curación LoRA debe revisarse.
- El rango k=32 falló con `FAIL_CRASH`, lo que indica inestabilidad del esquema de compresión en rangos bajos.
- Requiere la librería NeuralOps y un procedimiento de carga no estándar; no es compatible con `from_pretrained` de `transformers` sin reconstruir la topología.
- Solo inglés; el vocabulario `bert-base-uncased` no cubre otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de predicciones erróneas sistemáticas por la compresión.
- La métrica declarada en el `model-index` está marcada como `verified: false`; conviene reproducirla antes de citarla.
- Licencia MIT: permite uso comercial, pero el modelo base `bert-base-uncased` está bajo Apache 2.0, cuyos términos también deben respetarse.
- El repositorio tiene 59 descargas y 0 likes; no hay evidencia de validación por parte de la comunidad.
- Los resultados de búsqueda web proporcionados no contienen información relevante sobre este modelo (tratan sobre jardinería en invernadero), por lo que no se ha podido contrastar la model card con fuentes externas.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-kronecker-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/tensor_decomp/kronecker_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
