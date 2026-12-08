# ElifTugce1/bert-base-uncased-mrpc-cls-optuna

## Resumen

ElifTugce1/bert-base-uncased-mrpc-cls-optuna es un modelo de clasificación de texto obtenido mediante ajuste fino (fine-tuning) de BERT-base-uncased sobre la tarea MRPC (Microsoft Research Paraphrase Corpus) del benchmark GLUE. El identificador del repositorio sugiere que el ajuste de hiperparámetros se realizó con Optuna, aunque la model card no documenta el proceso de entrenamiento ni los resultados obtenidos.

Se trata de un modelo encoder-only de la familia BERT, con 109.483.778 parámetros totales (aproximadamente 110 millones), lo que corresponde a la arquitectura estándar de BERT-base: 12 capas de transformer, 768 dimensiones ocultas y 12 cabezas de atención. El checkpoint se distribuye en formato safetensors con un tamaño de repositorio de 0,4 GB.

La relevancia de este modelo es limitada: se publicó el 8 de diciembre de 2026, no acumula descargas ni interacciones, y la model card es la plantilla autogenerada por Hugging Face sin información sustantiva sobre datos de entrenamiento, métricas o licencia. Resulta útil únicamente como ejemplo de ajuste fino para detección de paráfrasis o como punto de partida para experimentación con clasificación de pares de frases, no como componente de producción sin una evaluación previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT-base) |
| Parámetros totales | 109.483.778 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT-base) |
| Tipos de cuantización | no disponible (compatible con cuantización dinámica de PyTorch y con formatos derivados vía herramientas externas) |
| Idiomas soportados | no disponible (el checkpoint base es bert-base-uncased, predominantemente inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base-uncased, un transformer encoder-only con 12 capas, 768 dimensiones ocultas, 12 cabezas de atención y aproximadamente 110 millones de parámetros. El modelo original se preentrenó con objetivos de masked language modeling y next sentence prediction sobre un corpus de inglés (BooksCorpus y Wikipedia en inglés). Sobre esta base, el autor añadió una cabeza de clasificación para la tarea MRPC, que consiste en determinar si dos frases son paráfrasis entre sí (clasificación binaria).

La información disponible no detalla el procedimiento de ajuste fino: no se especifican hiperparámetros, número de épocas, tamaño de batch, precisión mixta ni el conjunto de validación empleado. El sufijo "optuna" en el identificador sugiere una búsqueda de hiperparámetros con esa librería, pero no hay confirmación ni resultados documentados. Tampoco se indica si se aplicaron técnicas de regularización, early stopping o selección de checkpoint por métrica de validación. No se dispone de información sobre el dataset exacto de entrenamiento más allá de la referencia implícita a MRPC.

## Capacidades

- Clasificación binaria de pares de frases: determina si dos oraciones son paráfrasis (etiqueta positiva) o no (etiqueta negativa).
- Codificación de texto en representaciones vectoriales de 768 dimensiones, reutilizables para similitud semántica o clustering.
- Procesamiento de entradas de hasta 512 tokens, suficiente para la mayoría de pares de frases de MRPC.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües no documentadas; el checkpoint base es de inglés.

## Casos de uso

- Detección de duplicados en bases de conocimiento: comparar pares de preguntas o títulos para identificar entradas redundantes, usando la salida binaria del clasificador sobre pares concatenados con el separador [SEP].
- Deduplicación de FAQs en atención al cliente: agrupar preguntas equivalentes formuladas de forma distinta antes de consolidar la base de conocimiento, aprovechando la ventana de 512 tokens para pares largos.
- Filtrado de paráfrasis en pipelines de aumento de datos: identificar pares de frases que son reformulaciones para evitar duplicar ejemplos en un corpus de entrenamiento.
- Evaluación de similitud en sistemas de recuperación: como componente de re-ranking ligero que descarte candidatos no parafrásticos antes de un modelo más costoso.
- Investigación académica sobre GLUE: servir como baseline reproducible para comparar estrategias de ajuste fino (incluida la búsqueda con Optuna) sobre MRPC.
- Prototipado rápido de clasificación de pares de frases: al ser un checkpoint pequeño (0,4 GB) y con arquitectura estándar, se puede cargar y evaluar en minutos con la librería transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación (accuracy, F1) sobre el conjunto de validación o test de MRPC, ni comparaciones con otros ajustes.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos, más activaciones; en la práctica, menos de 2 GB para batches pequeños.
- VRAM estimada en fp16: aproximadamente 0,22 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, T4, L4); también funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el tag text-embeddings-inference está presente), ONNX Runtime, y exportación a GGUF mediante herramientas externas para llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 110M parámetros en una GPU moderna se espera un throughput de cientos a miles de pares por segundo, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ElifTugce1/bert-base-uncased-mrpc-cls-optuna | 109,5 M | 512 | Clasificación de paráfrasis (MRPC) | no disponible | Hugging Face |
| bert-base-uncased (Google) | 110 M | 512 | Modelo base, preentrenamiento | Apache 2.0 | Hugging Face |
| textattack/bert-base-uncased-MRPC | 110 M | 512 | Clasificación de paráfrasis (MRPC) | Apache 2.0 | Hugging Face |
| roberta-base (Facebook) | 125 M | 512 | Modelo base, preentrenamiento | MIT | Hugging Face |

No se dispone de métricas de rendimiento de este checkpoint que permitan una comparación cuantitativa con las alternativas. La principal desventaja frente a textattack/bert-base-uncased-MRPC es la ausencia de documentación y de licencia explícita.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada y no documenta datos de entrenamiento, hiperparámetros ni resultados; no es posible verificar la calidad del ajuste fino.
- No se especifica licencia, lo que impide confirmar si el uso comercial está permitido; se debe contactar con el autor o asumir riesgo legal.
- El checkpoint base es de inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Riesgo de sobreajuste a las particularidades de MRPC: el modelo puede no generalizar a dominios distintos (preguntas de usuario, textos técnicos, conversaciones).
- Sesgos heredados de bert-base-uncased: el corpus de preentrenamiento (Wikipedia y BooksCorpus en inglés) puede introducir sesgos de género, culturales y de representación.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí de falsos positivos y falsos negativos en la clasificación de paráfrasis.
- Sin métricas publicadas, no se recomienda su uso en producción sin una evaluación propia sobre el dominio objetivo.
- El modelo no soporta entradas de más de 512 tokens; pares de frases largas deben truncarse, lo que puede degradar la clasificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ElifTugce1/bert-base-uncased-mrpc-cls-optuna
- Paper de BERT (referenciado en los tags): https://arxiv.org/abs/1810.04805
- Paper del cálculo de impacto de carbono citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML: https://mlco2.github.io/impact
- Dataset MRPC (GLUE): https://huggingface.co/datasets/glue
- Modelo base bert-base-uncased: https://huggingface.co/google-bert/bert-base-uncased
- Librería Optuna: https://optuna.org
