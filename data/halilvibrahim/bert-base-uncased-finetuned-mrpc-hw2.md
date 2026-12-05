# halilvibrahim/bert-base-uncased-finetuned-mrpc-hw2

## Resumen

Este modelo es una versión ajustada (fine-tuned) de `bert-base-uncased` de Google, entrenada por el usuario de Hugging Face `halilvibrahim` para la tarea de detección de paráfrasis sobre el subconjunto MRPC del benchmark GLUE. Se trata de un proyecto académico (EEE 486/586, Assignment 2, Part 1) que usa la arquitectura `BertForSequenceClassification`: el token [CLS] pasa por una cabeza de clasificación lineal para decidir si dos frases son equivalentes semánticamente o no.

El modelo resuelve un problema clásico de clasificación de pares de frases: dada una pareja de oraciones, devuelve una de dos etiquetas (`0 = not_equivalent`, `1 = equivalent`). Aunque no aporta innovación técnica nueva, es un ejemplo bien documentado de fine-tuning de BERT con hiperparámetros ajustados mediante barrido sobre el conjunto de validación, alcanzando una exactitud del 86,03 % en validación MRPC.

Con 109.483.778 parámetros y un tamaño de repositorio de 0,4 GB en formato safetensors, es un modelo ligero y fácil de desplegar, útil como referencia educativa o como punto de partida para tareas de clasificación de pares de texto en inglés. Su licencia Apache 2.0 permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BertForSequenceClassification, token [CLS] + cabeza lineal) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE; todos los parámetros están activos) |
| Longitud de contexto | 64 tokens (longitud máxima usada en entrenamiento; límite nativo de BERT: 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (uncased) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder bidireccional de 12 capas, 12 cabezas de atención y 768 dimensiones ocultas, con unas 110 millones de paramétros. Para la tarea de clasificación se utiliza `BertForSequenceClassification`: la representación del token [CLS] se proyecta mediante una capa lineal sobre dos clases (equivalente / no equivalente), con dropout de 0,1 en el clasificador.

El entrenamiento se realizó sobre el dataset MRPC de GLUE (Microsoft Research Paraphrase Corpus) durante 4 épocas con AdamW (learning rate 3e-05, weight decay 0,01, schedule de decaimiento lineal sin warmup), tamaño de batch 16, precisión mixta fp16, clipping de gradientes a 1,0 y semilla 42. La longitud máxima de secuencia fue de 64 tokens. Los hiperparámetros se seleccionaron mediante un barrido uno-a-uno sobre el conjunto de validación. No hay evidencia de técnicas como RLHF, DPO ni decodificación especulativa, lógicas en un modelo encoder de clasificación.

## Capacidades

- Clasificación binaria de pares de frases en inglés: determina si dos oraciones son paráfrasis mutuas (etiqueta 1) o no (etiqueta 0).
- Compatible con el pipeline `text-classification` de Hugging Face Transformers, con entrada de dos secuencias (pares de frases).
- Precisión tokenizada en minúsculas (uncased): requiere normalizar la entrada a minúsculas, como el modelo base.
- No es generativo: no produce texto, no razona ni genera código.
- No soporta tool calling, agentes, ni capacidades multimodales (sin visión, audio ni modo de razonamiento extendido).
- Documentado con métricas de exactitud sobre validación MRPC (408 pares).

## Casos de uso

- Detección de duplicados en sistemas de preguntas y respuestas: dada una pregunta nueva y un histórico de preguntas, el modelo puede identificar cuáles son semánticamente equivalentes para evitar respuestas duplicadas, gracias a su entrenamiento específico en paráfrasis.
- Desduplicación de contenido en agregadores de noticias: comparar titulares o entradas de feed en inglés para agrupar noticias que describen el mismo hecho con distinta redacción.
- Control de calidad en corpus de traducción: detectar pares de frases fuente que son paráfrasis para evitar redundancias en datasets paralelos.
- Normalización de consultas en buscadores internos: agrupar consultas de usuario equivalentes para consolidar analíticas y cachear resultados.
- Baseline educativo y de investigación: como modelo académico bien documentado, sirve de referencia para comparar estrategias de fine-tuning (learning rates, épocas, schedules) en tareas de GLUE.
- Detección de paráfrasis en sistemas de resumen o generación asistida: verificar si dos versiones de una frase transmiten la misma información antes de fusionarlas.

## Benchmarks y rendimiento

Datos publicados por el autor (validación MRPC, 408 pares). No se han publicado comparaciones con otros modelos en la información disponible.

| Epoch | Train loss | Val loss | Val acc (%) |
|---|---|---|---|
| 1 | 0,5277 | 0,3923 | 84,07 |
| 2 | 0,3161 | 0,3644 | 85,54 |
| 3 | 0,1679 | 0,4921 | 85,78 |
| 4 | 0,0956 | 0,5769 | 86,03 |

Exactitud final en validación: **86,03 %**. Como referencia contextual no publicada por el autor: los modelos BERT-base típicamente alcanzan valores similares en MRPC (80-87 %), por lo que el resultado está en el rango esperado para esta arquitectura.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 109 millones de parámetros en fp32 ocupa unos 0,4 GB, y en fp16 unos 0,2 GB. Cualquier GPU moderna sobra; incluso es viable ejecutarlo en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con 2 GB de VRAM o más (por ejemplo una GTX 1050 o superior) es suficiente. Para entrenamiento con fp16 y batch 16, una GPU de 8 GB (RTX 3060/3070, RTX 4060) es más que adecuada.
- Cabe sin problemas en GPUs de consumo: sí, en prácticamente cualquier GPU actual, e incluso en portátiles sin GPU discreta.
- Opciones de despliegue: la vía natural es la librería `transformers` de Hugging Face con el pipeline `text-classification`. No se ha publicado soporte específico para vLLM, llama.cpp, Ollama o TGI, aunque el formato safetensors es compatible con el ecosistema estándar de Transformers.
- Latencia y throughput: no datos publicados; al ser un encoder de 110 millones de parámetros con entradas de 64 tokens, la inferencia por par es del orden de milisegundos en GPU y decenas de milisegundos en CPU. No hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Notas |
|---|---|---|---|---|
| halilvibrahim/bert-base-uncased-finetuned-mrpc-hw2 | 109,5 M | Paráfrasis (MRPC) | Apache 2.0 | 86,03 % acc en validación MRPC; proyecto académico |
| google-bert/bert-base-uncased (base) | 109,5 M | Modelo base, sin ajustar | Apache 2.0 | Requiere fine-tuning para MRPC |
| textattack/bert-base-uncased-MRPC | 109,5 M | Paráfrasis (MRPC) | no disponible | Fine-tuning similar publicado por la comunidad TextAttack |

No se han publicado benchmarks comparativos directos entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del corpus de preentrenamiento de BERT (BookCorpus y Wikipedia), que incluyen sesgos de género y culturales documentados en la literatura. No se ha realizado ningún análisis de sesgos específico en la model card.
- Riesgo de alucinación: no aplicable en el sentido generativo; el riesgo relevante es la clasificación errónea de pares de frases, especialmente con paráfrasis léxicamente cercanas pero semánticamente distintas (negaciones, cambios de sujeto).
- Limitaciones de idioma: entrenado solo con inglés y en variante uncased; espera texto en minúsculas y no funcionará bien en otros idiomas ni con texto mixto sin normalizar.
- Limitación de longitud: entrenado con secuencias de 64 tokens; pares de frases más largas pueden degradar el rendimiento frente al límite nativo de 512 tokens de BERT.
- Licencia: Apache 2.0, sin restricciones para uso comercial.
- Caveats de producción: es un modelo de nicho académico con solo 24 descargas, sin mantenimiento aparente ni tests de robustez; para producción se recomienda validar sobre datos propios y considerar modelos más consolidados. El dataset MRPC es pequeño (~3.700 pares de entrenamiento), lo que limita la generalización a otros dominios.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/halilvibrahim/bert-base-uncased-finetuned-mrpc-hw2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE (MRPC): https://huggingface.co/datasets/nyu-mll/glue
