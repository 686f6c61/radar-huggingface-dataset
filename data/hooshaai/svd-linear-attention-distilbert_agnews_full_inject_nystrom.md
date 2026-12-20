# Hooshaai/svd-linear-attention-distilbert_agnews_full_inject_nystrom

## Resumen

`svd-linear-attention-distilbert_agnews_full_inject_nystrom` es un modelo de clasificación de texto en inglés desarrollado por Hoosha AI (Mohammad Taha Majlesi) que parte de `distilbert/distilbert-base-uncased` y lo adapta mediante técnicas de compresión basadas en SVD y atención lineal con aproximación de Nyström. El modelo está especializado en la clasificación de noticias en cuatro categorías (AG News: World, Sports, Business, Sci/Tech) y se distribuye con licencia MIT a través de Hugging Face.

La relevancia de esta ficha reside en que documenta un experimento de sustitución de capas de atención estándar por mecanismos de atención lineal aproximada, orientado a reducir el coste computacional cuadrático de la atención en transformers. En esta variante concreta ("full_inject_nystrom"), el resultado reportado indica una tasa de compresión de 1.0x, es decir, no se ha reducido el número de parámetros respecto al modelo base, sino que se ha modificado la arquitectura interna manteniendo el tamaño.

El modelo reporta una precisión del 94,6 % y un F1 de 0,9423 sobre el conjunto de evaluación de AG News, con un tiempo de evaluación de 12,67 segundos, lo que lo sitúa como una alternativa ligera para tareas de clasificación de noticias en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT) con atención lineal aproximada por Nyström y compresión SVD |
| Parametros totales | 67.546.372 (según `efficiency.total_params_after`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de DistilBERT base: 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | No disponible explícitamente (compatible con `transformers`, probablemente safetensors) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas con 66.955.548 parámetros. Sobre esa base se aplica una intervención de arquitectura que sustituye o inyecta mecanismos de atención lineal aproximada mediante la técnica de Nyström, combinada con descomposición en valores singulares (SVD) para la compresión de matrices de proyección. El nombre del checkpoint ("full_inject_nystrom") sugiere que la inyección de atención lineal Nyström se realiza en todas las capas del encoder.

El ajuste se realiza sobre el dataset `fancyzhx/ag_news` para clasificación de noticias en cuatro clases. Los parámetros recuperables durante el entrenamiento ascienden a 589.824, lo que indica que solo una fracción pequeña del modelo se reentrena tras la modificación arquitectónica. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (poco habituales en un modelo de clasificación). La tasa de compresión reportada es de 1.0x, lo que confirma que esta variante no reduce el número de parámetros respecto al modelo base, sino que evalúa el impacto de la atención lineal en la precisión.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de noticias (World, Sports, Business, Sci/Tech).
- Inferencia de secuencia única mediante `AutoModelForSequenceClassification` de la librería `transformers`.
- Compatible con los endpoints de Hugging Face (`endpoints_compatible`).
- No se reportan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Clasificación automática de titulares de noticias: el modelo puede etiquetar titulares y sumarios en una de las cuatro categorías de AG News con una precisión reportada del 94,6 %, adecuado para pipelines de agregación de contenido.
- Enrutamiento de contenidos en portales informativos: integrar el modelo en un sistema de ingestión para dirigir artículos a las secciones correspondientes (deportes, negocios, ciencia/tecnología, internacional) antes de la revisión editorial.
- Análisis de tendencias por categoría: procesar grandes volúmenes de titulares históricos para cuantificar la distribución temática a lo largo del tiempo, aprovechando el bajo coste de inferencia de un modelo de 67 millones de parámetros.
- Filtrado de ruido en datasets de noticias: usar el clasificador para depurar corpus etiquetados de forma automática antes de entrenar otros modelos, dado su F1 de 0,9423.
- Monitorización de medios en tiempo real: desplegar el modelo en un servicio de streaming que clasifique noticias entrantes con baja latencia, gracias a su tamaño reducido y a la atención lineal aproximada.
- Benchmark de técnicas de compresión: servir como referencia experimental para comparar el efecto de la atención lineal Nyström frente a DistilBERT estándar en tareas de clasificación, usando el dataset de resultados `Hooshaai/neuralops-results`.
- Clasificación en entornos con recursos limitados: al tratarse de un modelo de ~67M de parámetros, puede ejecutarse en CPU o en GPU de gama baja para tareas de etiquetado por lotes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 94,60 % |
| F1 | 0,9423 |
| F1 macro | 0,9423 |
| Precision | 0,9436 |
| Recall | 0,9413 |
| Val loss | 0,1912 |
| Estado | PASS |
| Tiempo de evaluación | 12,67 s |
| Parámetros antes | 66.955.548 |
| Parámetros después | 67.546.372 |
| Parámetros recuperables entrenados | 589.824 |
| Tasa de compresión | 1,0x |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo de clasificación y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 270 MB para los pesos (67,5M de parámetros × 4 bytes), más overhead de activaciones.
- VRAM estimada en FP16: aproximadamente 135 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4090, A100 o H100, aunque su tamaño no requiere GPU de datacenter.
- Cabe en GPU consumer de gama baja e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` (vía `AutoModelForSequenceClassification`), endpoints de Hugging Face, y potencialmente `ONNX` o `TorchScript` (no confirmado en la información disponible). No se mencionan soportes específicos para vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles de forma explícita; el tiempo de evaluación reportado (12,67 s) corresponde al conjunto de validación completo de AG News, no a una medición por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert_agnews_full_inject_nystrom | 67,5M | No disponible | 94,6 % | MIT | Hugging Face |
| distilbert-base-uncased (fine-tuned en AG News) | 66,9M | 512 tokens | No disponible en la información | Apache 2.0 | Hugging Face |
| bert-base-uncased (fine-tuned en AG News) | 110M | 512 tokens | No disponible en la información | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento de los modelos alternativos en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés y sobre el dataset AG News; su rendimiento fuera de ese dominio o en otros idiomas no está garantizado.
- La tasa de compresión es de 1.0x, por lo que esta variante no ofrece ahorro de parámetros respecto a DistilBERT base; su interés es experimental (evaluar atención lineal Nyström), no de eficiencia.
- No se han publicado detalles sobre sesgos del modelo ni sobre la composición del dataset de entrenamiento más allá de AG News.
- Riesgo de alucinación no aplica en sentido estricto al ser un clasificador, pero sí existe riesgo de clasificación errónea en titulares ambiguos o de dominios distintos a noticias.
- La licencia MIT permite uso comercial sin restricciones significativas, pero se recomienda verificar los términos del modelo base (DistilBERT, Apache 2.0) y del dataset AG News.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad; se recomienda evaluar su rendimiento en el caso de uso concreto antes de llevarlo a producción.
- No se especifica el formato de pesos ni si existe versión cuantizada, lo que puede complicar el despliegue en entornos con requisitos específicos.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert_agnews_full_inject_nystrom
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados de benchmark: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
