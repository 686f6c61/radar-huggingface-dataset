# Hooshaai/svd-linear-attention-distilbert_mnli_full_compressed_attention

## Resumen

`svd-linear-attention-distilbert_mnli_full_compressed_attention` es un modelo de clasificación de texto en inglés desarrollado por Hoosha AI (Mohammad Taha Majlesi) que aplica compresión mediante descomposición en valores singulares (SVD) y atención lineal sobre el checkpoint `distilbert/distilbert-base-uncased` ajustado en la tarea MNLI del benchmark GLUE. El objetivo declarado es reducir el coste computacional del transformer manteniendo parcialmente el comportamiento de clasificación de inferencia de lenguaje natural.

El modelo pasa de 66.955.779 parámetros a 55.012.611 tras la compresión, con una tasa de compresión de 1,2171x (reducción del 17,84 %) y 442.368 parámetros entrenables de recuperación. La model card lo etiqueta como `PASS_LOW`, con una accuracy del 36,5 % y un F1 de 0,2826, cifras muy por debajo del rendimiento esperado en MNLI, lo que sugiere que la compresión degrada notablemente la calidad.

Su relevancia es más metodológica que práctica: sirve como artefacto de investigación dentro del proyecto NeuralOps de Hoosha AI para estudiar técnicas de compresión de atención y su impacto en tareas de clasificación. No es un modelo recomendable para producción tal como está publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo DistilBERT con atención lineal comprimida mediante SVD |
| Parametros totales | 55.012.611 (antes de la compresión: 66.955.779) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de DistilBERT base, 512 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66,9 M de parámetros. Sobre ese checkpoint ya ajustado en MNLI se aplica una compresión basada en SVD que sustituye parcialmente los mecanismos de atención por una variante de atención lineal, reduciendo el número de parámetros a 55,0 M (17,84 % de reducción) con una tasa de compresión de 1,2171x. Tras la compresión se entrenan 442.368 parámetros de recuperación para intentar restaurar el rendimiento.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de la referencia a `nyu-mll/glue`, ni si hubo fases de RLHF o DPO (poco habituales en un modelo de clasificación). La reducción de FLOPs reportada es del 0,0000 %, lo que indica que la compresión no se tradujo en una mejora computacional medible en la métrica registrada. El tiempo de evaluación reportado es de 8,22 segundos.

## Capacidades

- Clasificación de texto en inglés en tres clases (tarea MNLI de inferencia de lenguaje natural: entailment, neutral, contradiction).
- Generación de texto: no soportada (es un modelo de clasificación por secuencia).
- Razonamiento, código, matemáticas: no disponibles como capacidades específicas.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: no se documentan modo thinking, visión ni audio.

## Casos de uso

- Investigación en compresión de transformers: el modelo sirve como punto de comparación para medir cuánto degrada la SVD con atención lineal el rendimiento de un DistilBERT ajustado en MNLI.
- Reproducción de experimentos del proyecto NeuralOps: útil para validar pipelines de compresión y recuperación de parámetros descritos en el repositorio `NeuralOps`.
- Docencia y demostración de técnicas de poda y descomposición: ejemplo didáctico de cómo se aplica SVD a matrices de atención y qué impacto tiene en accuracy y F1.
- Análisis de compromiso precisión-compresión: permite estudiar la relación entre tasa de compresión (1,2171x) y caída de métricas (accuracy 36,5 %).
- Benchmark interno de herramientas de evaluación: el dataset `Hooshaai/neuralops-results` puede usarse para contrastar resultados de otras variantes comprimidas.
- Prototipado de clasificación de bajo coste en entornos de laboratorio: solo si se acepta el bajo rendimiento y se restringe a inglés y a la tarea MNLI.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre MNLI (dataset `nyu-mll/glue`):

| Metrica | Valor |
|---|---|
| Accuracy | 36,5 % |
| F1 | 0,2826 |
| F1 macro | 0,2826 |
| Precision | 0,2434 |
| Recall | 0,3572 |
| Validation loss | 1,0945 |
| Estado | PASS_LOW |
| Tiempo de evaluacion | 8,22 s |

No se han publicado resultados comparativos con otros modelos en la información disponible. Las métricas son muy bajas para MNLI (un clasificador aleatorio de tres clases rondaría el 33 % de accuracy), por lo que el modelo no demuestra una capacidad de inferencia de lenguaje natural aprovechable.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 220 MB en fp32 (55 M de parámetros), unos 110 MB en fp16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere aceleradores de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, incluso iGPU con suficiente memoria).
- Opciones de despliegue: transformers (PyTorch), potencialmente exportable a ONNX; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el único dato es un tiempo de evaluación de 8,22 s sin especificar hardware ni tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy MNLI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SVD + atencion lineal) | 55,0 M | no disponible | 36,5 % | MIT | Hugging Face |
| distilbert-base-uncased fine-tuned MNLI | 66,9 M | 512 | ~82 % (referencia habitual de DistilBERT en MNLI) | Apache 2.0 | Hugging Face |
| bert-base-uncased fine-tuned MNLI | 110 M | 512 | ~84 % (referencia habitual) | Apache 2.0 | Hugging Face |

La comparativa muestra que la compresión aplicada reduce parámetros en un 17,84 % pero degrada la accuracy de forma severa frente al DistilBERT base ajustado en MNLI. Los valores de referencia de DistilBERT y BERT en MNLI son aproximados y no provienen de la información proporcionada para este modelo, sino del conocimiento general del benchmark.

## Limitaciones y advertencias

- Rendimiento muy bajo: accuracy del 36,5 % en una tarea de tres clases, cercana al azar; no apto para uso en producción.
- Estado `PASS_LOW` declarado por el propio autor, lo que indica que el modelo no supera el umbral de calidad esperado.
- Sin reducción de FLOPs reportada (0,0000 %), por lo que la compresión no aporta una ventaja computacional medible en la métrica registrada.
- Solo inglés; no se documenta soporte multilingüe.
- Longitud de contexto no confirmada en la model card (se asume la de DistilBERT, 512 tokens).
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí existe riesgo de clasificaciones erróneas sistemáticas.
- Licencia MIT: permite uso comercial, pero el bajo rendimiento desaconseja cualquier despliegue real.
- No se documentan sesgos conocidos ni evaluación de robustez frente a dominios distintos de MNLI.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin comunidad que valide los resultados.
- El tamaño del repo aparece como 0.0 GB, lo que puede indicar que los pesos no están completamente subidos o que la información está incompleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert_mnli_full_compressed_attention
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de la organización: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE (MNLI): https://huggingface.co/datasets/nyu-mll/glue
