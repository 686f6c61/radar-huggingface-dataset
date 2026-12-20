# Hooshaai/svd-linear-attention-distilbert_mnli_full_inject_lsh

## Resumen

`Hooshaai/svd-linear-attention-distilbert_mnli_full_inject_lsh` es un modelo de clasificación de texto en inglés derivado de `distilbert/distilbert-base-uncased`, desarrollado por Mohammad Taha Majlesi y Hoosha AI. El modelo forma parte de la línea de experimentos NeuralOps orientada a la compresión de transformers mediante descomposición en valores singulares (SVD) y atención lineal, con inyección completa de los módulos transformados y un ajuste posterior de parámetros de recuperación.

El modelo se ha afinado sobre la tarea MNLI del conjunto GLUE (`nyu-mll/glue`) para inferencia de relación textual (entailment, neutral, contradiction). Su relevancia es experimental: sirve como referencia de una pipeline de compresión que, en esta configuración concreta, no reduce parámetros (`compression_rate` = 1.0x) y obtiene una precisión de 39.4% en la evaluación reportada, muy por debajo de un DistilBERT-MNLI estándar (en torno al 82%), lo que sugiere que el proceso de sustitución de atención por atención lineal degrada severamente la calidad en esta variante.

La arquitectura subyacente es un transformer encoder de 6 capas con 66.955.779 parámetros antes de la transformación y 67.545.603 después, con 589.824 parámetros entrenables de recuperación. La licencia es MIT y el repo ocupa 0.0 GB en Hugging Face, lo que indica que los pesos pueden no estar disponibles o estar almacenados en un formato externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT-base) con módulos de atención lineal inyectados vía SVD |
| Parametros totales | 67.545.603 (después de la transformación); 66.955.779 antes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT-base soporta típicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | No disponible (repo de 0.0 GB; presumiblemente safetensors/PyTorch, no confirmado) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66M parámetros. Sobre esa base se aplica una transformación SVD para sustituir módulos de atención estándar por atención lineal (`linear-attention`), con una estrategia de inyección completa (`full_inject`) y ajuste de parámetros de recuperación (`trainable_recovery_params` = 589.824). El proceso de compresión reporta una tasa de 1.0x, es decir, no hay reducción neta de parámetros: el modelo transformado tiene ligeramente más parámetros que el original (67.545.603 frente a 66.955.779), lo que indica que la inyección añade componentes en lugar de eliminar.

El afinamiento se realiza sobre MNLI del conjunto GLUE. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de MNLI, ni si se emplearon técnicas de RLHF/DPO (poco habituales en clasificación). La evaluación reportada se ejecutó en 19.16 segundos y el estado del experimento es `PASS` según los criterios internos del autor, aunque el rendimiento absoluto es bajo.

## Capacidades

- Clasificación de texto en inglés: inferencia de relación textual (entailment, neutral, contradiction) sobre pares de oraciones.
- Salida de logits de clasificación mediante `AutoModelForSequenceClassification`.
- Integración con la librería `transformers` y tokenizador de DistilBERT.
- No se reportan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.
- No se reportan capacidades especiales adicionales.

## Casos de uso

- **Clasificación de pares de oraciones en pipelines de NLP académico**: el modelo puede usarse como punto de partida para experimentos de compresión de transformers, comparando su rendimiento frente al DistilBERT original en MNLI.
- **Investigación en atención lineal y SVD**: sirve como referencia reproducible para evaluar el impacto de sustituir atención estándar por atención lineal en un encoder pequeño.
- **Benchmarking de pipelines de compresión**: útil como caso de estudio en el dataset `Hooshaai/neuralops-results` para comparar tasas de compresión y precisión entre variantes.
- **Prototipado de sistemas de verificación de afirmaciones**: aunque la precisión es baja (39.4%), puede emplearse en entornos de investigación donde se prioriza la exploración arquitectónica sobre la calidad final.
- **Evaluación de la librería NeuralOps**: el modelo se integra con `github.com/tahamajs/NeuralOps` y permite validar el flujo de inyección y recuperación de parámetros.
- **Docencia y experimentación educativa**: adecuado para demostrar cómo la compresión agresiva o mal calibrada degrada el rendimiento en tareas de clasificación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 39.4% |
| F1 | 0.3311 |
| F1 macro | 0.3311 |
| Precision | 0.4606 |
| Recall | 0.3933 |
| Val loss | 1.0969 |
| Tiempo de evaluación | 19.16 s |
| Estado | PASS |
| Compresión | 1.0x (0.0% de reducción) |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para 67.5M parámetros; en fp16/int8 se reduce a ~135 MB / ~68 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe holgadamente en GPU consumer de gama baja y en entornos sin GPU.
- Opciones de despliegue: `transformers` (PyTorch), exportación a ONNX, y potencialmente `llama.cpp`/`Ollama` no aplican al ser un modelo de clasificación, no de generación.
- Latencia y throughput: no disponibles; el tiempo de evaluación reportado (19.16 s) corresponde probablemente a la evaluación completa sobre el conjunto de validación, no a inferencia por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MNLI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert_mnli_full_inject_lsh | 67.5M | No disponible | 39.4% accuracy | MIT | Hugging Face (repo 0.0 GB) |
| distilbert-base-uncased-finetuned-mnli (referencia) | 66.9M | 512 | ~82% accuracy (referencia pública) | Apache 2.0 | Hugging Face |
| bert-base-uncased fine-tuned MNLI (referencia) | 110M | 512 | ~84% accuracy (referencia pública) | Apache 2.0 | Hugging Face |

Nota: los valores de referencia de DistilBERT y BERT en MNLI son cifras públicas ampliamente conocidas y se incluyen solo como contexto; no proceden de la información proporcionada sobre este modelo.

## Limitaciones y advertencias

- Rendimiento muy bajo en MNLI (39.4% accuracy, F1 0.3311), muy inferior al DistilBERT-MNLI estándar; no apto para producción sin reentrenamiento o corrección.
- La tasa de compresión es 1.0x, por lo que el modelo no aporta beneficios de eficiencia frente al original y añade parámetros.
- Solo soporta inglés.
- No se especifica la longitud de contexto ni el formato de pesos; el repo de 0.0 GB sugiere que los pesos pueden no estar disponibles o requerir descarga externa.
- Riesgo de alucinación no aplica directamente (es un clasificador), pero la baja precisión implica alta tasa de clasificaciones incorrectas.
- Licencia MIT: permite uso comercial, pero la calidad del modelo desaconseja su uso en aplicaciones reales.
- Sesgos heredados de DistilBERT-base y del dataset MNLI (sesgos de género, dominio y anotación).
- Estado `PASS` según criterios internos del autor, no validado externamente.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert_mnli_full_inject_lsh
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
