# Hooshaai/svd-linear-attention-distilbert_mnli_full_galerkin

## Resumen

`svd-linear-attention-distilbert_mnli_full_galerkin` es un modelo de clasificación de texto en inglés derivado de `distilbert/distilbert-base-uncased`, publicado por la organización Hooshaai (autoría de Mohammad Taha Majlesi y Hoosha AI). Forma parte de una línea experimental de compresión de transformers mediante descomposición en valores singulares (SVD) y atención lineal, evaluada sobre la tarea MNLI del benchmark GLUE.

El modelo se presenta como un punto de la rejilla de experimentos "NeuralOps": una variante con recuperación de parámetros entrenables (`galerkin`, 589.824 parámetros recuperables) tras aplicar la transformación SVD + atención lineal. Según la propia model card, el resultado es `PASS_LOW` con una precisión del 33,7 % y un F1 de 0,3215, y una tasa de compresión de 1,0x (es decir, sin reducción neta de parámetros: 66.955.779 antes frente a 67.545.603 después).

Su relevancia es, por tanto, metodológica y de trazabilidad de experimentos más que de rendimiento en producción: sirve como referencia reproducible de una técnica de compresión aplicada a un clasificador pequeño, con métricas publicadas y un dataset de resultados asociado (`Hooshaai/neuralops-results`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT base) con modificación SVD + atención lineal; cabeza de clasificación de secuencias |
| Parametros totales | 67.545.603 (después de la transformación); 66.955.779 antes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base DistilBERT usa 512 tokens, pero no se confirma en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Pesos de Transformers (compatible con `AutoModelForSequenceClassification`); no se detalla el formato de fichero |
| Parametros recuperables (recovery) | 589.824 |
| Tasa de compresion | 1,0x (0,0 % de reducción) |
| Tarea / pipeline | `text-classification` (MNLI, GLUE) |
| Dataset de evaluación | `nyu-mll/glue` (MNLI) |
| Tamano del repositorio | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y ~66,9 M de parámetros, y le aplica una transformación basada en descomposición SVD combinada con una formulación de atención lineal. La variante `galerkin` indica el uso de una proyección o corrección de tipo Galerkin para recuperar capacidad tras la compresión, con 589.824 parámetros entrenables de recuperación. El resultado neto es un modelo ligeramente más grande que el original (67,5 M frente a 66,9 M), de ahí la tasa de compresión de 1,0x.

El ajuste se realiza sobre MNLI (inferencia de lenguaje natural con múltiples géneros) del conjunto GLUE, con evaluación en validación. La model card reporta `val_loss` de 1,7525 y un tiempo de ejecución de evaluación de 19,91 s. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de MNLI, ni si se emplearon técnicas de RLHF/DPO (poco habituales en un clasificador de este tipo). Tampoco se especifican hiperparámetros de entrenamiento ni la implementación concreta de la atención lineal.

## Capacidades

- Clasificación de pares de frases en inglés para la tarea MNLI (inferencia textual: implicación, contradicción, neutralidad).
- Clasificación de texto genérica mediante `AutoModelForSequenceClassification` (la cabeza puede reentrenarse para otras tareas).
- Inferencia en CPU y GPU de forma ligera, al tratarse de un modelo de ~67 M de parámetros.
- Compatible con el ecosistema `transformers` y con `endpoints_compatible` según los tags.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No soporta visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Evaluación reproducible de técnicas de compresión: el modelo sirve como punto de referencia en la rejilla de experimentos NeuralOps para comparar SVD + atención lineal frente a otras variantes, gracias a sus métricas publicadas y al dataset `Hooshaai/neuralops-results`.
- Clasificación de pares de frases en inglés (NLI): puede usarse como base para tareas de implicación textual en pipelines de búsqueda semántica o verificación de afirmaciones, siempre que se acepte su precisión del 33,7 % (cerca del azar en una tarea de 3 clases).
- Prototipado de clasificadores de bajo coste: al tener ~67 M de parámetros, es adecuado para experimentos rápidos en CPU o en GPUs de gama baja antes de escalar a modelos mayores.
- Investigación en atención lineal y SVD: útil como caso de estudio para analizar el efecto de la proyección Galerkin sobre la capacidad del modelo, comparando los pesos antes y después de la transformación.
- Docencia y formación: ejemplo práctico de cómo aplicar una transformación estructural a un transformer preentrenado y evaluar el resultado con métricas estándar de GLUE.
- Integración en pipelines de `transformers`: mediante `AutoTokenizer` y `AutoModelForSequenceClassification` puede insertarse en un flujo existente de clasificación de texto en inglés con cambios mínimos de código.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación sobre MNLI, conjunto de validación):

| Metrica | Valor |
|---|---|
| Accuracy | 33,70 % |
| F1 | 0,3215 |
| F1 macro | 0,3215 |
| Precision | 0,3411 |
| Recall | 0,3395 |
| Val loss | 1,7525 |
| Estado | PASS_LOW |
| Tiempo de evaluación | 19,91 s |
| Parametros antes | 66.955.779 |
| Parametros despues | 67.545.603 |
| Parametros recuperables | 589.824 |
| Tasa de compresion | 1,0000x (0,0 %) |

No se han publicado resultados de benchmarks adicionales en la información disponible. No se incluye comparación directa con el modelo base `distilbert-base-uncased` afinado en MNLI en la model card, por lo que no es posible cuantificar la degradación respecto a la línea base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 270 MB en fp32 (67,5 M de parámetros × 4 bytes), ~135 MB en fp16/bf16 y ~70 MB en cuantización de 8 bits. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU sin problemas. En GPU, cualquier tarjeta con ≥1 GB de VRAM es suficiente (GTX 1050, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en todas las actuales, incluso en iGPU y en CPU.
- Opciones de despliegue: `transformers` (nativo), ONNX Runtime, TorchScript; compatible con `endpoints_compatible` de Hugging Face. No se documenta soporte específico de vLLM, llama.cpp u Ollama (son orientados a modelos generativos, no a clasificadores de este tipo).
- Latencia y throughput estimados: no disponibles. El único dato temporal es el tiempo de evaluación de 19,91 s sobre el conjunto de validación de MNLI, que depende del hardware y del tamaño del split.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/svd-linear-attention-distilbert_mnli_full_galerkin` | 67,5 M | No disponible | MNLI (text-classification) | MIT | Hugging Face |
| `distilbert/distilbert-base-uncased` | 66,9 M | 512 tokens (estándar) | Base preentrenado | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-MNLI` | 110 M | 512 tokens | MNLI | Apache 2.0 | Hugging Face |
| `roberta-base` (fine-tuned MNLI, variantes) | 125 M | 512 tokens | MNLI | MIT | Hugging Face |

La comparativa de rendimiento no está disponible en la información proporcionada: la model card no incluye métricas de los modelos alternativos ni del modelo base afinado en MNLI. Por el dato publicado (33,7 % de accuracy en una tarea de 3 clases), el modelo se sitúa cerca del nivel de azar (33,3 %), muy por debajo de lo esperable en un DistilBERT afinado en MNLI, lo que sugiere que la transformación SVD + atención lineal con recuperación Galerkin no ha preservado la capacidad de clasificación en esta configuración concreta.

## Limitaciones y advertencias

- Rendimiento muy bajo: accuracy del 33,7 % en MNLI (tarea de 3 clases), prácticamente equivalente a una predicción aleatoria. No es apto para uso en producción sin un reentrenamiento sustancial.
- Estado `PASS_LOW`: el propio autor lo etiqueta como resultado por debajo del umbral de calidad esperado.
- Tasa de compresión 1,0x: la transformación no reduce parámetros (de hecho, los aumenta ligeramente en 589.824), por lo que no cumple el objetivo de compresión en esta variante.
- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de DistilBERT base hereda los sesgos del corpus de preentrenamiento en inglés.
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificaciones erróneas graves dado el bajo rendimiento.
- Limitación de idioma: solo inglés; no se garantiza comportamiento en otros idiomas.
- Restricciones de licencia: MIT, permisiva para uso comercial, con atribución.
- Caveats para producción: la model card no documenta el procedimiento de entrenamiento completo, hiperparámetros ni comparación con la línea base; el repositorio aparece con tamaño de 0,0 GB en los metadatos, lo que puede indicar pesos no subidos o almacenamiento alternativo, y conviene verificar la integridad de los ficheros antes de usarlo.
- No se documenta la implementación exacta de la atención lineal ni la proyección Galerkin, lo que dificulta reproducir el experimento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert_mnli_full_galerkin
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE / MNLI: https://huggingface.co/datasets/nyu-mll/glue
