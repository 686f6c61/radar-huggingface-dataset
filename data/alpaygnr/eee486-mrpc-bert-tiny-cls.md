# alpaygnr/eee486-mrpc-bert-tiny-cls

## Resumen

eee486-mrpc-bert-tiny-cls es un modelo de clasificación de texto en inglés obtenido por ajuste fino (fine-tuning) de BERT Tiny (google/bert_uncased_L-2_H-128_A-2) sobre la tarea MRPC del benchmark GLUE, que consiste en detectar si dos frases dicen lo mismo (paráfrasis). Lo desarrolla el usuario de Hugging Face alpaygnr en el contexto de la asignatura EEE 486/586, por lo que se trata de un trabajo académico y no de un modelo de propósito general ni de un lanzamiento industrial.

El modelo resuelve una tarea binaria muy concreta: dada una pareja de oraciones en inglés, devuelve la etiqueta 1 si son paráfrasis y 0 si difieren en significado. Con 4.386.178 parámetros totales, es extremadamente pequeño: la arquitectura base BERT Tiny tiene solo 2 capas, un tamaño oculto de 128 y 2 cabezas de atención, lo que lo hace apto para entornos con recursos muy limitados.

Su relevancia es fundamentalmente didáctica y como referencia de bajo coste para tareas de similitud semántica. No compite con modelos de clasificación de paráfrasis de mayor tamaño y su rendimiento (72,64 % de precisión en test) queda por debajo de los modelos BERT-base ajustados a MRPC, pero su huella mínima lo hace útil para experimentación rápida, pruebas de pipelines y despliegues en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (bert_uncased_L-2_H-128_A-2, "BERT Tiny") con cabeza de clasificación de secuencias |
| Parametros totales | 4.386.178 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens para la pareja completa (incluyendo tokens especiales), según el límite usado en entrenamiento |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder BERT en su variante Tiny: 2 capas, dimensión oculta 128 y 2 cabezas de atención, con vocabulario uncased. Sobre el encoder se añade una cabeza de clasificación lineal que usa la representación del token `[CLS]` para predecir la etiqueta binaria de la pareja de frases. Tanto el encoder como la cabeza se actualizaron durante el fine-tuning.

El entrenamiento se realizó sobre 3.668 pares de frases del split de entrenamiento de MRPC (dataset nyu-mll/glue), con AdamW, learning rate constante de 0,0002, batches de 32 pares y dropout de 0,30 en la cabeza de clasificación. Se compararon checkpoints por precisión en validación y, ante un empate, se eligió el de menor pérdida de validación; el checkpoint final corresponde a la época 3. Los resultados proceden de una única ejecución con semilla 42. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa; es un fine-tuning supervisado estándar.

## Capacidades

- Clasificación binaria de pares de frases en inglés: paráfrasis (1) frente a no paráfrasis (0).
- Detección de similitud semántica a nivel de oración, útil para deduplicación y agrupación de textos.
- Inferencia muy rápida y con huella de memoria mínima gracias a sus 4,39 M de parámetros.
- Ejecución viable en CPU y en GPUs de gama baja.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Deduplicación de preguntas frecuentes: comparar cada par de preguntas de un corpus de soporte con el modelo para marcar duplicados semánticos antes de consolidar la base de conocimiento; su coste mínimo permite pasar todo el corpus por pares.
- Filtrado de reseñas duplicadas: en plataformas con reseñas de producto, detectar pares de textos que expresan la misma opinión para agruparlas y evitar redundancia en los resúmenes.
- Detección de titulares repetidos en agregadores de noticias: comparar titulares dos a dos y marcar los que describen el mismo evento, reduciendo el ruido en el feed.
- Etiquetado de pares pregunta-respuesta en datasets: usar el modelo como clasificador auxiliar para validar que una respuesta candidata es semánticamente equivalente a una respuesta de referencia en tareas de evaluación.
- Prototipado rápido en docencia y experimentación: servir como baseline de bajo coste en prácticas de NLP, ya que se entrena y ejecuta en CPU en segundos y permite iterar sobre pipelines de clasificación.
- Pre-filtro en sistemas de búsqueda semántica ligera: descartar pares de frases claramente no relacionados antes de pasarlos a un modelo de embeddings más caro, reduciendo el cómputo total del pipeline.
- Clasificación en dispositivos con recursos muy limitados: al ocupar unos pocos megabytes en safetensors, puede integrarse en entornos edge o contenedores pequeños donde un BERT-base no cabría.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (una única ejecución, semilla 42):

| Split | Predicciones correctas | Exactitud |
|---|---:|---:|
| Validación | 310 de 408 | 75,98 % |
| Test reservado | 1.253 de 1.725 | 72,64 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. No se dispone de comparaciones numéricas con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (4,39 M de parámetros ocupan unos 17,5 MB en pesos, más activaciones y tokenizador); cabe holgadamente en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) es más que suficiente.
- Cabe en cualquier GPU consumer y en la mayoría de entornos integrados.
- Opciones de despliegue: transformers (PyTorch) con `BertForSequenceClassification` y `BertTokenizerFast`; también es convertible a ONNX o a llama.cpp/GGUF, aunque no se publican artefactos de estos formatos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos en CPU y throughput muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud MRPC | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| eee486-mrpc-bert-tiny-cls | 4,39 M | 96 tokens | 72,64 % (test) | no disponible | Hugging Face |
| google/bert_uncased_L-2_H-128_A-2 (base sin ajustar) | 4,39 M | 512 tokens (arquitectura) | no disponible (no ajustado a MRPC) | Apache 2.0 | Hugging Face |
| BERT-base ajustado a MRPC (referencia GLUE) | ~110 M | 512 tokens | no disponible en esta ficha | Apache 2.0 (BERT original) | Hugging Face |

La comparación numérica con alternativas no está disponible en la información proporcionada; solo se confirma que el modelo base es BERT Tiny y que el ajuste se realizó sobre MRPC.

## Limitaciones y advertencias

- Rendimiento moderado: 72,64 % de exactitud en test está por debajo de lo habitual en modelos BERT-base ajustados a MRPC, lo que refleja la capacidad limitada de BERT Tiny.
- Entrenado con una sola semilla y una sola ejecución: no hay validación de estabilidad de resultados ni intervalos de confianza.
- Solo inglés: no admite otros idiomas.
- Ventana de contexto corta: 96 tokens para la pareja completa, insuficiente para frases largas o documentos.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador), pero sí de falsos positivos y falsos negativos en la detección de paráfrasis.
- Sesgos: no documentados por el autor; al derivar de BERT uncased y de MRPC, puede heredar sesgos del corpus original.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de usarlo en producción.
- Modelo académico sin mantenimiento ni documentación de versiones; el repo tiene 0,0 GB y 36 descargas, lo que sugiere un uso muy limitado.
- No apto para tareas de generación, razonamiento o agentes; su uso debe restringirse a clasificación de pares de frases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alpaygnr/eee486-mrpc-bert-tiny-cls
- Modelo base: https://huggingface.co/google/bert_uncased_L-2_H-128_A-2
- Dataset GLUE / MRPC: https://huggingface.co/datasets/nyu-mll/glue
- Paper de BERT: https://arxiv.org/abs/1810.04805
