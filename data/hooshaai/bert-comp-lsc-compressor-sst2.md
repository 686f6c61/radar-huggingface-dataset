# Hooshaai/bert-comp-lsc-compressor-sst2

## Resumen

`bert-comp-lsc-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, publicado por el usuario Hooshaai dentro del proyecto NeuralOps. El modelo parte de un BERT-Base afinado en GLUE SST-2 y se comprime físicamente mediante el motor `lsc_compressor` (familia `lsc_factory`, compresor espectral de Fourier de bajo rango) hasta un rango Pareto seleccionado de `k=128`, lo que reduce los parámetros de 109.483.778 a 45.782.786 (un 58,18 % menos, ratio de compresión físico de 2,391x). Sobre el modelo comprimido se aplica un proceso de "LoRA healing" (LoRA de rango 8, 50 pasos, `lr=2e-4`, presupuesto de 45 segundos) para recuperar parte de la precisión perdida.

El resultado es un clasificador binario de sentimiento (0 = negativo, 1 = positivo) con una precisión declarada de 69,04 % en la partición de validación de GLUE SST-2, frente al 91,63 % del profesor sin comprimir, lo que supone una pérdida de paridad de -22,59 puntos. Es relevante ahora porque forma parte de un zoo de modelos comprimidos orientado a estudiar el compromiso entre tamaño, latencia y precisión en despliegues de bajo coste, y porque el repositorio incluye telemetría completa de la evaluación multi-rango (`k=256, 128, 64, 32`).

Se trata de un modelo muy especializado: no es un modelo generativo ni de propósito general, sino un artefacto experimental de compresión para una única tarea de clasificación. Su interés es metodológico y de investigación sobre compresión de modelos, no de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder) con compresión espectral de bajo rango `lsc_compressor` y adaptadores LoRA de recuperación |
| Parametros totales | 45.782.786 (modelo comprimido); 109.483.778 en el profesor `bert-base-uncased` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base `bert-base-uncased` usa ventana de 512 tokens, dato no declarado en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); sin GGUF ni safetensors declarados |
| Capas / dimensión oculta | 12 capas, D = 768 (heredado de BERT-Base) |
| Rango de compresión (`k`) | 128 (checkpoint empaquetado) |
| Ratio de compresión físico | 2,391x (-58,18 % de parámetros) |
| Tarea | Clasificación de texto (análisis de sentimiento binario, SST-2) |
| Librería | `neuralops` |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo se construye en tres fases. Primero se toma `google-bert/bert-base-uncased` afinado en GLUE SST-2, que actúa como profesor con 91,63 % de precisión en validación. Después se aplica el compresor `lsc_compressor` de NeuralOps (implementado en `neuralops/compression/low_rank/lsc_compressor.py`), descrito en la model card como un "LSC Fourier spectral compressor factory" de la familia `low_rank`: reduce las matrices de pesos a factores de bajo rango mediante una transformación espectral de Fourier, seleccionando el rango `k` según un criterio de Pareto. Finalmente, cuando la compresión en cero-shot degrada la precisión en más de 2,0 puntos porcentuales con una reducción superior a 1,10x, se aplica un "LoRA healing" de rango `r=8` durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos.

La evaluación multi-rango se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la partición de validación de GLUE SST-2 (872 muestras). Los resultados muestran que el rango `k=256` rinde peor que `k=128` (67,32 % frente a 69,04 % tras healing), y que `k=64` y `k=32` caen a 50,92 % y 64,22 % respectivamente, lo que sugiere que el proceso de compresión no es monótono en precisión y que la selección de `k=128` responde a un compromiso empírico. No se detalla en la información disponible la composición del dataset de entrenamiento más allá de GLUE SST-2, ni si hubo RLHF, DPO u otras técnicas de alineación (no aplicables a un clasificador).

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo).
- Inferencia sobre textos cortos y medios propios de reseñas (dominio SST-2: críticas de cine).
- Integración con `transformers` mediante `BertForSequenceClassification` reconstruyendo primero la topología comprimida con `compress_model`.
- Carga directa mediante la API `load_surgeried_model` de `neuralops.hub`.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, function calling ni capacidades de agente.
- No dispone de visión, audio ni modo de razonamiento extendido.
- Multilingüismo: no; únicamente inglés.

## Casos de uso

- Investigación en compresión de modelos: el checkpoint sirve como punto de referencia reproducible para comparar el compresor `lsc_compressor` frente a otras técnicas (poda, cuantización, destilación) sobre una tarea estándar como SST-2, gracias a la telemetría incluida en `compression_summary.json` para los rangos 256, 128, 64 y 32.
- Clasificación de reseñas de cine en inglés a bajo coste: el modelo ocupa 0,1 GB en disco y 45,8 M de parámetros, por lo que puede desplegarse en CPU o en GPUs de gama baja para filtrar opiniones positivas y negativas en pipelines de análisis de opinión.
- Prototipado de pipelines de análisis de sentimiento: útil para validar la integración de `neuralops` con `transformers` antes de pasar a un modelo de mayor precisión.
- Evaluación de la técnica de LoRA healing: permite reproducir el efecto de un LoRA de rango 8 y 50 pasos sobre la precisión recuperada (68,12 % en cero-shot a 69,04 % tras healing en `k=128`).
- Filtrado previo en sistemas de moderación o curación de contenidos en inglés: como primera etapa de bajo coste para descartar o priorizar textos antes de enviarlos a un modelo mayor.
- Benchmark de infraestructura de inferencia: al ser un modelo pequeño y con pesos en `pytorch_model.bin`, se puede usar para medir latencia y throughput en distintas configuraciones de hardware sin la sobrecarga de modelos generativos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Modelo | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| `bert-comp-lsc-compressor-sst2` (`k=128`) | GLUE SST-2 | validation | Accuracy | 69,04 % |
| Profesor `bert-base-uncased` (referencia del autor) | GLUE SST-2 | validation | Accuracy | 91,63 % |

Evaluación multi-rango declarada por el autor (RTX 3090, 872 muestras de validación):

| Rango (`k`) | Ratio físico | Parámetros comprimidos (reducción) | Zero-shot Acc | Healed Acc | Paridad vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.016.450 (-38,8 %) | 67,20 % | 67,32 % (LoRA) | -24,31 % |
| 128 (empaquetado) | 2,39x | 45.782.786 (-58,2 %) | 68,12 % | 69,04 % (LoRA) | -22,59 % |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 49,66 % | 50,92 % (LoRA) | -40,71 % |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 49,08 % | 64,22 % (LoRA) | -27,41 % |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que además no son aplicables a un clasificador de sentimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 45,8 M de parámetros en precisión completa (fp32) el modelo ronda los 180 MB de pesos, y en fp16 aproximadamente 90 MB, más las activaciones de un encoder BERT-Base con secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el autor evaluó la compresión en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna; también es viable en CPU.
- Opciones de despliegue: `transformers` con `BertForSequenceClassification` tras reconstruir la topología con `neuralops.core.compression_pipeline.compress_model`; API `neuralops.hub.load_surgeried_model`. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF ni safetensors las opciones de despliegue estándar de alto rendimiento no están disponibles directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor menciona un presupuesto de 45 segundos para el paso de LoRA healing, pero no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-lsc-compressor-sst2` (Hooshaai) | 45,8 M (comprimido) | no disponible | 69,04 % (declarado) | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor, afinado SST-2) | 109,5 M | 512 tokens (base) | 91,63 % (referencia del autor) | Apache 2.0 (modelo base) | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens (base) | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita al profesor declarado por el autor y a una alternativa estándar de la misma familia; no hay datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se incluyen cifras no verificadas. En términos de tamaño, el checkpoint comprimido (45,8 M) es más pequeño que DistilBERT (~66 M) y que BERT-Base (109,5 M), pero su precisión declarada (69,04 %) queda muy por debajo del profesor (91,63 %).

## Limitaciones y advertencias

- Pérdida de precisión severa: 69,04 % frente al 91,63 % del profesor, una caída de 22,59 puntos porcentuales; no es apto para producción sin una evaluación exhaustiva en el dominio objetivo.
- El resultado de 69,04 % está marcado como `verified: false` en el `model-index`, es decir, no ha sido verificado de forma independiente.
- Comportamiento no monótono del rango de compresión: `k=256` obtiene peor precisión que `k=128` (67,32 % frente a 69,04 %), lo que indica que la selección de rango y el healing no garantizan mejoras consistentes.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de `bert-base-uncased` y entrenarse en SST-2 (reseñas de cine), es esperable un sesgo hacia el dominio cinematográfico y hacia el inglés, aunque el autor no documenta sesgos específicos.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de clasificaciones erróneas en textos fuera de dominio o con sarcasmo, ironía o negaciones complejas.
- Limitaciones de idioma: solo inglés; no se declara soporte multilingüe.
- Restricciones de licencia: MIT, lo que permite uso comercial con atribución; la licencia del modelo base `bert-base-uncased` (Apache 2.0) debe respetarse igualmente.
- Caveat de producción: el modelo requiere reconstruir la topología comprimida con `compress_model` antes de cargar el state dict con `load_state_dict(strict=False)`, lo que añade una dependencia obligatoria de la librería `neuralops` y complica el despliegue en entornos estándar.
- No se proporcionan pesos en formatos estándar de inferencia (GGUF, safetensors, ONNX), lo que limita su uso con servidores de inferencia habituales.
- El tamaño del repositorio (0,1 GB) y el formato `pytorch_model.bin` implican que la carga requiere `torch.load`, con las precauciones de seguridad habituales al cargar pickles de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-lsc-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor `lsc_compressor`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/lsc_compressor.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE (SST-2): https://huggingface.co/datasets/nyu-mll/glue
