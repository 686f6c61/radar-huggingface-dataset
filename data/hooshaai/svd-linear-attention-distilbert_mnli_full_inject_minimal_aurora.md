# Hooshaai/svd-linear-attention-distilbert_mnli_full_inject_minimal_aurora

## Resumen

`svd-linear-attention-distilbert_mnli_full_inject_minimal_aurora` es un modelo de clasificación de texto en inglés desarrollado por Hoosha AI (Mohammad Taha Majlesi), derivado de `distilbert/distilbert-base-uncased` y ajustado sobre la tarea MNLI del conjunto GLUE. No es un modelo generativo, sino un clasificador de secuencias (etiquetas de inferencia de lenguaje natural) obtenido mediante un proceso de compresión que combina descomposición en valores singulares (SVD) e inyección de capas de atención lineal.

Su relevancia radica en el enfoque de eficiencia: parte de 66.955.779 parámetros y los reduce a 58.108.431 (una tasa de compresión de 1,1523x, es decir, un 13,21 % de reducción), con una reducción declarada de FLOPs del 66,67 % y solo 589.830 parámetros entrenables para recuperar capacidad tras la compresión. El modelo se publica con licencia MIT y métricas de evaluación verificadas por la propia librería NeuralOps del autor.

El rendimiento reportado es modesto (47,7 % de accuracy y F1 de 0,4263 en MNLI), por lo que debe entenderse como un artefacto de investigación sobre compresión de transformers más que como un clasificador listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de DistilBERT con capas de atención lineal inyectadas y compresión por SVD |
| Parametros totales | 58.108.431 (tras compresión); 66.955.779 antes de compresión |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Pesos de `transformers` (safetensors/PyTorch, según el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT base uncased, un transformer encoder de 6 capas y 66,9 M de parámetros, y aplica una técnica de compresión en dos fases: reducción de rango mediante SVD sobre los pesos y sustitución/inyección de mecanismos de atención por variantes lineales. El resultado conserva 58,1 M de parámetros, con 589.830 parámetros entrenables destinados a la recuperación de rendimiento tras la compresión ("minimal recovery"). El nombre del checkpoint (`full_inject_minimal_aurora`) sugiere una inyección completa de atención lineal con recuperación mínima.

El ajuste se realiza sobre MNLI (Multi-Genre Natural Language Inference) del conjunto GLUE, una tarea de clasificación de pares de frases en tres clases (entailment, neutral, contradiction). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset más allá de GLUE/MNLI, ni sobre el uso de RLHF o DPO (no aplicables en un clasificador). La innovación destacable es la reducción de FLOPs del 66,67 % declarada por el autor, junto con la tasa de compresión de 1,1523x.

## Capacidades

- Clasificación de secuencias en inglés: inferencia de relación entre pares de frases (MNLI, tres clases).
- Inferencia de lenguaje natural (NLI) sobre textos en inglés.
- Ejecución con la API estándar de `transformers` (`AutoModelForSequenceClassification`).
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags).
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en compresión de transformers: el checkpoint sirve como referencia reproducible para comparar técnicas de SVD y atención lineal frente al DistilBERT original en una tarea estándar como MNLI.
- Benchmarking de eficiencia: permite medir la reducción de FLOPs (66,67 %) y de parámetros (13,21 %) en un pipeline de evaluación controlado, usando la librería NeuralOps del autor.
- Experimentos de destilación y recuperación: los 589.830 parámetros entrenables de recuperación son un caso de estudio sobre cuánta capacidad se puede restaurar tras comprimir un encoder.
- Clasificación de pares de frases en prototipos académicos: para tareas de NLI en inglés donde el rendimiento del 47,7 % de accuracy sea aceptable como línea base.
- Evaluación de robustez de modelos comprimidos: comparar el comportamiento del modelo frente a DistilBERT base en subconjuntos de MNLI.
- Docencia y reproducción de resultados: el repositorio incluye métricas detalladas y un dataset de resultados (`Hooshaai/neuralops-results`) que facilitan la replicación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 47,70 % |
| F1 | 0,4263 |
| F1 macro | 0,4263 |
| Precision | 0,5139 |
| Recall | 0,4833 |
| Validation loss | 0,9965 |
| Estado | PASS |
| Tiempo de evaluación | 13,11 s |
| Parametros antes | 66.955.779 |
| Parametros despues | 58.108.431 |
| Parametros entrenables de recuperacion | 589.830 |
| Tasa de compresion | 1,1523x (13,21 %) |
| Reduccion de FLOPs | 66,67 % |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (58,1 M de parámetros ≈ 232 MB de pesos) y aproximadamente 120 MB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; también CPU.
- Cabe en GPU consumer y en CPU sin problemas.
- Opciones de despliegue: `transformers` (PyTorch), exportación a ONNX, y servidores de inferencia compatibles con `AutoModelForSequenceClassification` (por ejemplo, TGI o endpoints de Hugging Face).
- Latencia y throughput estimados: no disponibles; el tiempo de evaluación reportado (13,11 s) corresponde al proceso completo de validación, no a inferencia por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MNLI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DistilBERT + SVD + atención lineal) | 58,1 M | No disponible | 47,7 % accuracy / F1 0,4263 | MIT | Hugging Face |
| DistilBERT base uncased (modelo base) | 66,9 M | 512 tokens | No disponible en la información | Apache 2.0 | Hugging Face |
| DistilBERT fine-tuned en MNLI (referencia estándar) | 66,9 M | 512 tokens | No disponible en la información | Apache 2.0 | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el modelo base DistilBERT se cita como referencia arquitectónica.

## Limitaciones y advertencias

- Rendimiento bajo: 47,7 % de accuracy en una tarea de tres clases (cerca del azar, 33,3 %), insuficiente para uso en producción.
- Solo inglés: no soporta otros idiomas.
- Sesgos: no se documentan sesgos específicos, pero hereda los del corpus GLUE/MNLI y de DistilBERT base uncased.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí riesgo de clasificaciones erróneas por la compresión agresiva.
- Restricciones de licencia: MIT permite uso comercial, aunque el modelo base DistilBERT tiene licencia Apache 2.0; conviene revisar la compatibilidad.
- Caveat de producción: el checkpoint está pensado como artefacto de investigación; la reducción de FLOPs del 66,67 % no compensa la pérdida de precisión en tareas reales.
- Longitud de contexto no documentada; se asume la de DistilBERT (512 tokens) pero no está confirmada en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert_mnli_full_inject_minimal_aurora
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE/MNLI: https://huggingface.co/datasets/nyu-mll/glue
