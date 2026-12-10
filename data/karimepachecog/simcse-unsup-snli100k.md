# karimepachecog/simcse-unsup-snli100k

## Resumen

simcse-unsup-snli100k es un modelo de embeddings de frases (sentence embeddings) desarrollado por karimepachecog, derivado de google-bert/bert-base-uncased y entrenado con la metodología SimCSE (Gao, Yao y Chen, 2021) en modo no supervisado. Su propósito es transformar oraciones en vectores densos de 768 dimensiones útiles para tareas de similitud semántica, recuperación de información y clustering de texto. El modelo se publica como un ejercicio académico (referencia "U2T02") y no pretende sustituir a los checkpoints oficiales de SimCSE.

La arquitectura subyacente es un transformer encoder BERT-base con 109,48 millones de parámetros, 12 capas y una longitud máxima de entrenamiento de 32 tokens. El entrenamiento se realizó sobre un subconjunto de 100.000 registros de SNLI (Stanford Natural Language Inference), concretamente 165.529 oraciones únicas para el conjunto no supervisado, con una única época, batch size de 64 y temperatura de 0,05 sobre una GPU Tesla T4.

Es relevante ahora porque ejemplifica el flujo de trabajo de ajuste de encoders BERT para embeddings con recursos modestos (una sola T4), y porque su model card documenta de forma transparente las métricas de alineación y uniformidad, algo poco habitual en modelos de este tamaño. No obstante, sus resultados en STS-B (Spearman 69,56 en test) quedan por debajo de los checkpoints SimCSE publicados, lo que limita su uso en producción sin ajuste adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, hidden 768) |
| Parametros totales | 109.482.240 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 tokens (longitud máxima de entrenamiento); la arquitectura BERT-base admite hasta 512, pero no se entrenó para ello |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; compatible con cuantización estándar de sentence-transformers) |
| Idiomas soportados | inglés (encoder uncased) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de bert-base-uncased, un transformer encoder de 12 capas con 768 dimensiones ocultas y 12 cabezas de atención. Sobre él se aplica la receta SimCSE no supervisada: cada oración se pasa dos veces por el encoder con dropout activo (0,1) y se maximiza la similitud coseno entre las dos representaciones de la misma frase, usando las demás frases del batch como negativos. En entrenamiento se usa pooling CLS más la MLP del pooler de BERT; en inferencia se usa la salida `cls_before_pooler`.

Los datos de entrenamiento son un subconjunto compartido de 100.000 registros de SNLI (`snli_train_100k.jsonl`), no el corpus de Wikipedia ni el conjunto SNLI+MNLI del paper original. Se emplearon 165.529 oraciones únicas de SNLI para el conjunto no supervisado y 33.351 pares de entailment para el conjunto supervisado (con hard negatives de contradicción en el 28,4% de los pares, enmascarados en el resto). El entrenamiento usó AdamW, weight decay 0,0, warmup ratio 0,0, decaimiento lineal, learning rate 3e-05, una época, batch size 64, temperatura 0,05, max length 32 y semilla 43, sobre una Tesla T4 de 14,6 GB. No se aplicaron hard negatives en el modo no supervisado.

## Capacidades

- Generación de embeddings densos de frases para similitud semántica (similitud coseno).
- Extracción de características (feature extraction) a nivel de oración.
- Clustering y deduplicación de textos cortos en inglés.
- Búsqueda semántica y recuperación de información sobre corpus de oraciones cortas.
- Detección de paráfrasis y entailment ligero (entrenado sobre pares de SNLI).
- Integración con la librería sentence-transformers y con Text Embeddings Inference (endpoints compatibles).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta visión, audio ni modo thinking.
- Capacidad multilingüe: no (solo inglés, encoder uncased).

## Casos de uso

- Búsqueda semántica en documentación técnica en inglés: indexar fragmentos cortos (títulos, frases de manuales) y recuperar los más similares a una consulta mediante similitud coseno; adecuado por su entrenamiento sobre oraciones cortas de SNLI.
- Deduplicación de registros en pipelines de datos: agrupar oraciones casi idénticas en un dataset mediante clustering sobre los embeddings, aprovechando el bajo coste de inferencia de un BERT-base.
- Clasificación de texto por similitud a prototipos: calcular el embedding de cada clase y asignar la etiqueta de la clase más cercana, útil para etiquetado débil o zero-shot con pocos ejemplos.
- Filtrado de pares de paráfrasis en curación de datasets: puntuar pares de oraciones por similitud para descartar duplicados o seleccionar candidatos de augmentación.
- Motor de recomendación de contenido textual corto: comparar descripciones, titulares o resúmenes de una línea y ordenar por afinidad semántica.
- Evaluación comparativa de encoders en entornos docentes o de investigación: servir como baseline reproducible de SimCSE con métricas de alineación y uniformidad documentadas, sobre una sola GPU consumer/cloud pequeña.
- Preprocesado para RAG ligero: generar embeddings de chunks cortos en inglés antes de pasarlos a un LLM, con despliegue en CPU o GPU modesta.

## Benchmarks y rendimiento

Resultados reportados en la model card (STS-B, similitud coseno, sin regresor, Spearman x100):

| Split | Spearman |
|---|---|
| dev | 77,49 |
| test | 69,56 |

Métricas adicionales reportadas: alignment (STS-B test, gold >= 4) = 0,2279; uniformity (STS-B test, t=2) = -2,5026.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de generación en la información disponible, ya que el modelo no es generativo sino un encoder de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB de pesos (109,48 M de parámetros) más activaciones; cabe holgadamente en cualquier GPU con 2 GB o más.
- En fp16: aproximadamente 0,22 GB de pesos, con margen amplio para batches grandes.
- GPU recomendadas: Tesla T4 (la usada en entrenamiento), RTX 3060/4060, RTX 4090, A100, H100; cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM; también funciona en CPU con latencia aceptable para lotes pequeños.
- Opciones de despliegue: sentence-transformers (nativo), Text Embeddings Inference (TGI), Hugging Face Inference Endpoints (endpoints compatibles), ONNX Runtime y FastEmbed; también es convertible a GGUF para llama.cpp aunque no es el flujo habitual para encoders.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño (BERT-base) se espera un throughput del orden de cientos a miles de oraciones por segundo en GPU moderna con batch, y decenas por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | STS-B test (Spearman) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karimepachecog/simcse-unsup-snli100k | 109,48 M | 32 (entrenamiento) | 69,56 | Apache 2.0 | Hugging Face |
| princeton-nlp/unsup-simcse-bert-base-uncased | 109,48 M | 512 (BERT-base) | ~76,3 (reportado en el paper) | Apache 2.0 | Hugging Face |
| princeton-nlp/sup-simcse-bert-base-uncased | 109,48 M | 512 (BERT-base) | ~81,6 (reportado en el paper) | Apache 2.0 | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 | ~no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

Los valores de los checkpoints oficiales de SimCSE proceden de la literatura publicada (paper de SimCSE) y no de la información proporcionada en esta ficha; se incluyen como referencia orientativa. El modelo aquí descrito queda por debajo de ambos en STS-B test.

## Limitaciones y advertencias

- Solo inglés y encoder uncased: no apto para texto en castellano ni para tareas sensibles a mayúsculas.
- Entrenado sobre SNLI, cuyas oraciones son más cortas y concretas que las de Wikipedia usadas en el SimCSE original; puede generalizar peor a texto largo o abstracto.
- Longitud máxima de entrenamiento de 32 tokens: las oraciones más largas se truncan, lo que degrada la calidad del embedding.
- El conjunto supervisado es un orden de magnitud menor que SNLI+MNLI y la mayoría de pares carece de hard negative de contradicción.
- No es sustituto de los checkpoints publicados de SimCSE si se necesitan las cifras del paper; sus resultados en STS-B test (69,56) son notablemente inferiores.
- Riesgo de alucinación: no aplica directamente al no ser generativo, pero los embeddings pueden producir similitudes espurias en dominios alejados de SNLI.
- Sesgos: heredados de bert-base-uncased y de SNLI (texto de captions en inglés, posible sesgo de género y cultural); no documentados explícitamente en la model card.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el rendimiento en el dominio objetivo antes de producción.
- Solo 23 descargas y 0 likes: modelo de bajo uso, sin validación comunitaria; tratar como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/karimepachecog/simcse-unsup-snli100k
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/stanfordnlp/snli
- Paper SimCSE (Gao, Yao y Chen, 2021): https://arxiv.org/abs/2104.08821
- Repositorio oficial SimCSE: https://github.com/princeton-nlp/SimCSE
- Librería sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
