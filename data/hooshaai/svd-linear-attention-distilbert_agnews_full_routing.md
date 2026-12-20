# Hooshaai/svd-linear-attention-distilbert_agnews_full_routing

## Resumen

`svd-linear-attention-distilbert_agnews_full_routing` es un modelo de clasificación de texto en inglés publicado por Hooshaai (autoría de Mohammad Taha Majlesi y Hoosha AI) que parte de `distilbert/distilbert-base-uncased` y le aplica una modificación experimental de compresión basada en SVD y atención lineal, seguida de una recuperación de parámetros entrenables. El modelo está ajustado sobre el conjunto de datos `fancyzhx/ag_news`, una tarea estándar de clasificación de noticias en cuatro categorías (mundo, deportes, negocios y ciencia/tecnología).

El interés de esta ficha es doble: por un lado, documenta una técnica de compresión de transformers (descomposición SVD de matrices de atención y sustitución por atención lineal con enrutamiento completo); por otro, sirve como caso de estudio de un resultado claramente fallido, ya que el propio autor reporta una precisión del 26,9 % y un F1 de 0,1466, ambos muy por debajo de lo esperable en AG News (un clasificador aleatorio de cuatro clases obtendría en torno al 25 %). El estado declarado es `PASS_LOW`, la tasa de compresión es 1,0x y el modelo no reduce parámetros respecto al base.

Se trata, por tanto, de un artefacto de investigación con licencia MIT, tamaño de repositorio de 0,0 GB (pesos no subidos o de tamaño despreciable en el momento de la consulta), cero descargas y cero likes, y sin resultados de benchmarks más allá de las métricas internas de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de DistilBERT, con modificación experimental de atención lineal y descomposición SVD |
| Parametros totales | 67 546 372 (según `efficiency.total_params_after`); 66 956 548 antes de la modificación |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base usa habitualmente 512 tokens, pero no se especifica en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repo indica tamaño 0,0 GB y librería `transformers`; no se detalla safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas y ~66,9 M de parámetros. Sobre esa base se aplica una transformación etiquetada como `svd` y `linear-attention` con "full routing": el autor descompone mediante SVD matrices del bloque de atención y sustituye el mecanismo estándar por una variante de atención lineal con enrutamiento completo. Después se añaden 589 824 parámetros entrenables de recuperación (`efficiency.trainable_recovery_params`) para compensar la pérdida de capacidad. El resultado es un modelo con 67 546 372 parámetros, es decir, un 0,88 % más que el original, con una tasa de compresión declarada de 1,0x y un `compression_ratio_pct` de 0,0 %.

El ajuste se realiza sobre `fancyzhx/ag_news` para clasificación de secuencias en cuatro clases. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros (learning rate, épocas, batch size), ni si hubo técnicas de regularización o destilación adicionales. Tampoco se documenta el procedimiento de evaluación (split utilizado, métrica de selección de checkpoint). La evaluación reportada duró 163,56 s y arrojó `val_loss` de 2,9876, precisión de 0,2605, recall de 0,2677, accuracy del 26,9 % y F1 macro de 0,1466.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de noticias (mundo, deportes, negocios, ciencia/tecnología).
- Inferencia de secuencia única mediante `AutoModelForSequenceClassification` de `transformers`.
- Compatible con los endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling: es un clasificador discriminativo.
- No dispone de modo de pensamiento ni etiquetas think.
- Capacidades multilingües: no; solo inglés.
- Capacidad de agentes y razonamiento multi-paso: no aplica.

## Casos de uso

- Clasificación de titulares de noticias en un pipeline de agregación: el modelo recibe el texto de un titular o cuerpo breve y devuelve una de las cuatro etiquetas de AG News. Es adecuado únicamente como punto de partida experimental, dado el bajo rendimiento reportado.
- Filtrado temático en un feed RSS: se podría usar para etiquetar entradas por sección (deportes, negocios, etc.) antes de pasarlas a un sistema de recomendación, aunque la precisión del 26,9 % lo hace poco fiable en producción.
- Estudio de técnicas de compresión de transformers: el modelo sirve como referencia reproducible para comparar el impacto de SVD y atención lineal frente al DistilBERT base en una tarea de clasificación conocida.
- Benchmark interno de la librería NeuralOps: el autor lo publica junto a `Hooshaai/neuralops-results`, por lo que puede emplearse para reproducir sus experimentos de eficiencia y recuperación de parámetros.
- Docencia e investigación sobre atención lineal: permite ilustrar cómo una modificación de la atención afecta a la convergencia y a las métricas finales en una tarea supervisada sencilla.
- Base para fine-tuning posterior: al estar bajo licencia MIT y cargar con `AutoModelForSequenceClassification`, puede reentrenarse sobre otro corpus de noticias si se necesita un clasificador específico, aunque conviene partir del DistilBERT original por su mejor rendimiento.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas internas de la model card, sin comparación con otros modelos publicada por el autor.

| Metrica | Valor |
|---|---|
| Accuracy | 26,90 % |
| F1 | 0,1466 |
| F1 macro | 0,1466 |
| Precision | 0,2605 |
| Recall | 0,2677 |
| Val loss | 2,9876 |
| Estado | PASS_LOW |
| Tiempo de evaluación | 163,56 s |
| Parámetros antes | 66 956 548 |
| Parámetros después | 67 546 372 |
| Parámetros entrenables de recuperación | 589 824 |
| Tasa de compresión | 1,0x |
| Ratio de compresión | 0,0 % |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 270 MB para los pesos (67,5 M de parámetros × 4 bytes) más overhead de activaciones; en fp16/bf16, aproximadamente 135 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs consumer como GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, así como en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en CPU con latencias de milisegundos por muestra.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, Hugging Face Inference Endpoints (el tag `endpoints_compatible` está presente), y exportación a ONNX o TorchScript si se requiere. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles de forma explícita; el único dato temporal es el tiempo total de evaluación (163,56 s), que no permite inferir throughput por muestra sin conocer el tamaño del conjunto de validación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/svd-linear-attention-distilbert_agnews_full_routing` | 67,5 M | No disponible | Accuracy 26,9 %, F1 0,1466 | MIT | Hugging Face (0 descargas) |
| `distilbert/distilbert-base-uncased` (base sin fine-tuning específico) | 66,9 M | 512 tokens (habitual) | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Clasificador aleatorio de 4 clases | No aplica | No aplica | Accuracy esperada ~25 % | No aplica | No aplica |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Rendimiento muy bajo: accuracy del 26,9 % y F1 de 0,1466 en una tarea de cuatro clases, valores cercanos al azar; el propio autor marca el estado como `PASS_LOW`. No es apto para uso en producción.
- La tasa de compresión es 1,0x, por lo que la modificación no reduce el número de parámetros (de hecho, lo incrementa ligeramente en 589 824 parámetros de recuperación).
- Sesgos conocidos: no se documentan, pero al derivar de DistilBERT entrenado en inglés y ajustarse sobre AG News, hereda los sesgos del corpus base y del dataset de noticias.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas sistemáticas dado el bajo rendimiento.
- Limitaciones de idioma: solo inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Limitaciones de contexto: no se especifica la longitud máxima; se asume la de DistilBERT (512 tokens), pero no está confirmado en la model card.
- Restricciones de licencia: MIT, permite uso comercial con atribución; sin embargo, el bajo rendimiento desaconseja su uso comercial.
- Caveats para producción: el repositorio indica un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o están vacíos; conviene verificar la integridad del checkpoint antes de cargarlo. Cero descargas y cero likes indican que el modelo no ha sido validado por la comunidad.
- No se documenta el procedimiento de evaluación ni el split utilizado, lo que impide verificar la reproducibilidad de las métricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert_agnews_full_routing
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
