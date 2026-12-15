# Hooshaai/bert-comp-optimal-subspace-projection-sst2

## Resumen

`bert-comp-optimal-subspace-projection-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta 768) afinado en GLUE SST-2 y posteriormente comprimido mediante la técnica `optimal_subspace_projection` del proyecto NeuralOps, que aplica SVD aleatorizado con conciencia de activaciones. El resultado es un modelo físicamente reducido a 67.016.450 parámetros (reducción del 38,79 %, ratio de compresión de 1,634x) con rango de proyección k=256, seguido de un proceso de "LoRA healing" (adaptadores LoRA de rango 8, 50 pasos, lr=2e-4) para recuperar parte de la precisión perdida.

El modelo resuelve una tarea muy concreta: clasificación binaria de sentimiento en inglés sobre el split de validación de SST-2, con una precisión declarada del 72,59 %, frente al 91,63 % del profesor sin comprimir (una caída de 19,04 puntos porcentuales). El autor lo publica explícitamente como un artefacto de diagnóstico de frontera de Pareto para estudiar el compromiso entre rango de compresión y precisión, no como un clasificador listo para producción.

Es relevante ahora porque documenta de forma reproducible y con telemetría completa (cuatro rangos evaluados: 256, 128, 64 y 32) cómo se degrada un BERT afinado bajo compresión por subespacio, un dato útil para quienes investigan compresión de modelos y quieren comparar métodos SVD frente a poda o cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, D=768), comprimido con SVD aleatorizado con conciencia de activaciones (`OptimalSubspaceProjectionCompressor`) |
| Parámetros totales | 67.016.450 en el checkpoint comprimido (base original: 109.483.778) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base `bert-base-uncased` admite 512 tokens) |
| Tipos de cuantización | no disponible (el checkpoint se distribuye en precisión completa en `pytorch_model.bin`; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch con factores de bajo rango y adaptadores LoRA integrados) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: un transformer encoder con 12 capas, dimensión oculta 768 y 109.483.778 parámetros, preentrenado por Google y afinado posteriormente sobre GLUE SST-2. Sobre ese checkpoint se aplica el compresor `optimal_subspace_projection`, implementado en `neuralops/compression/svd/optimal_subspace_projection.py`, que proyecta las matrices de peso sobre un subespacio de rango k calculado mediante SVD aleatorizado ponderado por activaciones. En el checkpoint publicado se usa k=256, lo que reduce los parámetros a 67.016.450.

Tras la compresión en frío, el pipeline de NeuralOps detecta caídas de precisión superiores al 2,0 % con reducciones mayores de 1,10x y aplica "LoRA healing": adaptadores LoRA de rango r=8 entrenados durante 50 pasos con lr=2e-4 y un presupuesto de 45 segundos. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre textos cortos.
- Inferencia de texto con tokenizador estándar `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`).
- Reconstrucción programática del grafo comprimido mediante `neuralops.core.compression_pipeline.compress_model` antes de cargar el state dict.
- No soporta generación de texto, tool calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento: es un clasificador de secuencias, no un modelo generativo.
- Capacidad multilingüe: no disponible; el modelo está limitado a inglés.

## Casos de uso

- Investigación en compresión de modelos: usar este checkpoint como referencia reproducible para medir la caída de precisión de `optimal_subspace_projection` frente a otros métodos (poda, cuantización, destilación) sobre una tarea estándar como SST-2.
- Estudio de fronteras de Pareto: comparar los cuatro rangos documentados (k=256, 128, 64, 32) para elegir el punto de operación que mejor equilibra tamaño y precisión en un despliegue concreto.
- Validación de pipelines de "LoRA healing": servir como caso de prueba de la eficacia de adaptadores LoRA de rango 8 entrenados en 50 pasos para recuperar precisión tras una compresión agresiva.
- Prototipado de clasificadores de sentimiento en entornos con restricciones de memoria: el checkpoint de 127,9 MB (frente a los ~438 MB del BERT-base completo) cabe cómodamente en GPUs de consumo, aunque la precisión del 72,59 % limita su uso a demos y pruebas internas.
- Benchmarking de motores de inferencia: usar el modelo para medir latencia y throughput de BERT comprimido en frameworks como PyTorch, ONNX Runtime o TensorRT, comparando con el profesor sin comprimir.
- Docencia y análisis de técnicas SVD: ilustrar cómo el rango de proyección afecta a la representación interna de un transformer y a la métrica downstream, con telemetría completa en `compression_summary.json`.
- Detección de sentimiento en conjuntos de datos de investigación: clasificar reseñas o tuits en inglés cuando se prioriza el tamaño del modelo sobre la precisión y se acepta una caída de ~19 puntos respecto al profesor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Modelo | Dataset | Métrica | Valor |
|---|---|---|---|
| bert-comp-optimal-subspace-projection-sst2 (k=256, LoRA) | GLUE SST-2 (validation) | Accuracy | 72,59 % |
| Profesor `bert-base-uncased` afinado en SST-2 | GLUE SST-2 (validation) | Accuracy | 91,63 % |

Evaluación multi-rango declarada por el autor (RTX 3090, 872 muestras de validación):

| Rango (k) | Ratio físico | Parámetros comprimidos (reducción) | Accuracy zero-shot | Accuracy con LoRA | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (publicado) | 1,63x | 67.016.450 (-38,8 %) | 50,92 % | 72,59 % | -19,04 pp |
| 128 | 2,39x | 45.782.786 (-58,2 %) | 50,23 % | 72,25 % | -19,38 pp |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 49,20 % | 71,22 % | -20,41 pp |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 49,08 % | 67,66 % | -23,97 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 127,9 MB en `pytorch_model.bin`; en FP32 ocupa aproximadamente 268 MB de parámetros, por lo que la inferencia cabe en menos de 1 GB de VRAM con lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es sobradamente pequeño para GPUs de gama media y baja (RTX 3060, GTX 1660, T4).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la carga requiere el paquete `neuralops` para reconstruir la topología comprimida antes de cargar el state dict; no se documentan exportaciones a ONNX, GGUF, vLLM, TGI ni Ollama. Es posible convertir a otros formatos tras la reconstrucción, pero no está soportado oficialmente en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-optimal-subspace-projection-sst2 (k=256) | 67.016.450 | no disponible (base: 512) | 72,59 % | MIT | Hugging Face (NeuralOps) |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor) | 109.483.778 | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| BERT-base comprimido con otras técnicas (poda/cuantización) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de compresión (poda estructurada, destilación tipo DistilBERT, cuantización dinámica) no está disponible en la información proporcionada, ya que el autor solo reporta el profesor y los cuatro rangos de su propio método.

## Limitaciones y advertencias

- Degradación de calidad explícita: el autor etiqueta el checkpoint como "Degraded" y advierte de una caída de 19,04 puntos porcentuales frente al profesor (72,59 % vs 91,63 %); en rangos menores la caída llega a 23,97 pp.
- Riesgo de alucinación y errores de clasificación: no es un modelo generativo, pero la precisión del 72,59 % implica una tasa de error del 27,41 % en clasificación binaria, inaceptable para producción sin validación adicional.
- Limitación de idioma: solo inglés; no hay soporte multilingüe documentado.
- Limitación de contexto: no se documenta la longitud máxima en el checkpoint comprimido; el modelo base admite 512 tokens y la compresión por subespacio no altera la longitud de secuencia, pero conviene verificarlo.
- Restricciones de licencia: MIT, lo que permite uso comercial sin restricciones adicionales, aunque el modelo base `bert-base-uncased` tiene licencia Apache 2.0 y conviene revisar la compatibilidad en despliegues comerciales.
- Dependencia de `neuralops`: la carga requiere reconstruir la topología comprimida con el pipeline de NeuralOps; no es un modelo `transformers` estándar y la carga directa con `AutoModel` fallará.
- Sesgos conocidos: no disponible en la información proporcionada; al derivar de BERT-base uncased y de SST-2, hereda los sesgos del corpus de reseñas de películas en inglés.
- Caveat de producción: el propio autor lo publica como artefacto de diagnóstico de frontera de Pareto, no como modelo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-optimal-subspace-projection-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/optimal_subspace_projection.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
