# much1na/ettin-32m-distil-nemotron

## Resumen

`much1na/ettin-32m-distil-nemotron` es un modelo de embeddings de frases (sentence transformer) de tipo encoder, desarrollado por el usuario much1na y derivado del modelo base `capemox/ettin-encoder-32m-pretrain-50m`. Con 31.883.136 parámetros, está pensado para tareas de similitud semántica y extracción de características densas: convierte textos en vectores que permiten búsqueda semántica, recuperación de información y clustering. Su arquitectura se apoya en ModernBERT, según las etiquetas del repositorio.

Su relevancia radica en el tamaño reducido (32 millones de parámetros, repositorio de 0,1 GB), lo que lo hace apto para despliegues con recursos muy limitados, inferencia en CPU o entornos de borde, y para servir como componente de recuperación en pipelines RAG. El entrenamiento se realizó con la librería sentence-transformers y la función de pérdida `EmbedDistillLoss`, lo que sugiere una destilación de embeddings a partir de un modelo mayor, aunque la model card no detalla el profesor utilizado.

El modelo está publicado bajo licencia Apache 2.0, declara únicamente inglés como idioma soportado y cuenta con métricas de recuperación de información en cuatro conjuntos de datos tipo "Nano" (NanoClimateFEVER, NanoDBPedia, NanoFEVER y NanoFiQA2018).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 31.883.136 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | sentence-transformers |
| Pipeline | sentence-similarity / feature-extraction |
| Tipo de embedding | denso |
| Función de pérdida | EmbedDistillLoss |
| Modelo base | capemox/ettin-encoder-32m-pretrain-50m |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder basado en ModernBERT, según las etiquetas declaradas en el repositorio (`modernbert`). Se trata de un modelo de 31,88 millones de parámetros que produce embeddings densos de frases, orientado a similitud semántica y recuperación de información. El modelo base es `capemox/ettin-encoder-32m-pretrain-50m`, un encoder de 32 millones de parámetros preentrenado con 50 millones de tokens, y este checkpoint es un ajuste fino (finetune) de dicho base.

El ajuste se realizó con la librería sentence-transformers y la función de pérdida `EmbedDistillLoss`, lo que indica un esquema de destilación de embeddings (el modelo aprende a reproducir la geometría de embeddings de un modelo profesor de mayor tamaño). La model card no especifica el número de tokens de entrenamiento del ajuste, la composición del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de embeddings). Tampoco se detalla el profesor empleado en la destilación ni hiperparámetros de entrenamiento.

## Capacidades

- Generación de embeddings densos de frases y documentos para similitud semántica.
- Recuperación de información (information retrieval) mediante búsqueda por similitud coseno.
- Extracción de características (feature-extraction) para clasificación, clustering y deduplicación.
- Soporte de tool calling / function calling: no disponible (modelo de embeddings, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo de embeddings, no generativo).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidad especial: destilación de embeddings mediante `EmbedDistillLoss`; compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face.

## Casos de uso

- Búsqueda semántica en bases documentales pequeñas: el modelo genera embeddings de consultas y documentos para recuperar los pasajes más relevantes por similitud coseno, con un coste computacional mínimo gracias a sus 32 millones de parámetros.
- Componente de recuperación en pipelines RAG: al ser un encoder ligero, puede ejecutarse en CPU o GPU modestas para indexar y recuperar fragmentos de contexto antes de pasarlos a un LLM generador.
- Deduplicación y clustering de textos: los embeddings permiten agrupar documentos o detectar duplicados por distancia coseno en corpus de tamaño moderado.
- Clasificación de textos por similitud a prototipos: se pueden calcular embeddings de etiquetas o ejemplos representativos y asignar la clase más cercana a cada documento.
- Filtrado de contenido en entornos con recursos limitados: su tamaño (0,1 GB) permite desplegarlo en dispositivos de borde o contenedores pequeños para tareas de moderación basadas en similitud.
- Evaluación de calidad de recuperación en prototipos: las métricas publicadas en NanoFEVER, NanoDBPedia, NanoFiQA2018 y NanoClimateFEVER permiten usarlo como línea base rápida en experimentos de IR.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Accuracy@1 | Accuracy@5 | Accuracy@10 | Recall@10 | NDCG@10 | MRR@10 | MAP@100 |
|---|---|---|---|---|---|---|---|
| NanoClimateFEVER | 0,40 | 0,58 | 0,84 | 0,478 | 0,387 | 0,493 | 0,305 |
| NanoDBPedia | 0,74 | 0,86 | 0,96 | 0,345 | 0,604 | 0,812 | 0,481 |
| NanoFEVER | 0,88 | 1,00 | 1,00 | 0,973 | 0,918 | 0,928 | 0,888 |
| NanoFiQA2018 | 0,46 | 0,74 | 0,78 | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (31,88 M de parámetros ≈ 128 MB de pesos); en fp16/bf16 aproximadamente 64 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona también en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, etc.) y en CPU.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), endpoints de Hugging Face (etiqueta `endpoints_compatible`), y exportación a ONNX si se requiere.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia en CPU y muy alta en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| much1na/ettin-32m-distil-nemotron | 31,88 M | no disponible | Apache 2.0 | Hugging Face |
| capemox/ettin-encoder-32m-pretrain-50m (base) | ~32 M | no disponible | no disponible | Hugging Face |
| all-MiniLM-L6-v2 (referencia de la categoría) | ~22,7 M | 256 tokens | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada; la comparativa se limita a parámetros y licencia. La referencia a `all-MiniLM-L6-v2` se incluye por ser un encoder de embeddings de tamaño similar ampliamente usado, pero no hay métricas cruzadas disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse solo en inglés, hereda los sesgos de los corpus en ese idioma.
- Riesgo de alucinación: no aplica en sentido generativo, pero los embeddings pueden producir recuperaciones irrelevantes en dominios fuera de distribución.
- Limitaciones de contexto o idioma: la model card declara únicamente inglés; no hay datos sobre longitud máxima de secuencia soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: el modelo tiene 42 descargas y 0 likes, sin verificación de las métricas declaradas; el autor no documenta el profesor de destilación ni el dataset de ajuste. Los resultados en NanoClimateFEVER y NanoFiQA2018 son moderados (Accuracy@1 de 0,40 y 0,46), por lo que conviene validar en el dominio objetivo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/much1na/ettin-32m-distil-nemotron
- Modelo base: https://huggingface.co/capemox/ettin-encoder-32m-pretrain-50m
- Paper de Sentence-BERT (arxiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de SimCSE (arxiv:2301.12005): https://arxiv.org/abs/2301.12005
- Librería sentence-transformers: https://www.sbert.net/
