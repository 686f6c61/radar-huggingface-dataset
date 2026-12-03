# berkayakirmak/bert-base-uncased-finetuned-mrpc-eee486

## Resumen

Este modelo es un ajuste fino (fine-tuning) de `google-bert/bert-base-uncased` sobre la tarea MRPC (Microsoft Research Paraphrase Corpus) del conjunto de datos GLUE. Lo publica el usuario berkayakirmak como parte de la asignación 2 de la asignatura EEE 486, y su propósito es la clasificación binaria de pares de frases para determinar si son paráfrasis entre sí. Se trata, por tanto, de un artefacto académico de escala reducida y alcance muy concreto, no de un modelo de propósito general.

Técnicamente es un BERT base estándar (arquitectura transformer encoder) de 109.483.778 parámetros, con una cabeza de clasificación de secuencia (`BertForSequenceClassification`) consistente en el token [CLS], el pooler y una capa lineal. El entrenamiento se realizó con 4 épocas, learning rate aproximado de 2,94e-05, longitud máxima de 128 tokens, dropout de 0,0295, batch size 32, optimizador AdamW con weight decay 0,01, schedule lineal con 10 % de warm-up, precisión fp16 y semilla 42.

Su relevancia es limitada fuera del contexto docente: no tiene descargas ni interacciones registradas, no declara idiomas soportados y su ventana de contexto efectiva está acotada por el `max_len` de entrenamiento. Resulta útil como ejemplo reproducible de fine-tuning sobre GLUE y como baseline ligero de detección de paráfrasis en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) con cabeza de clasificación de secuencia |
| Parámetros totales | 109.483.778 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en entrenamiento); límite arquitectónico de BERT base: 512 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; admite cuantización estándar de la comunidad, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base es mayoritariamente inglés; el autor no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con vocabulario WordPiece en minúsculas. Sobre la salida del token [CLS] se aplica el pooler y una capa lineal que produce dos logits (etiqueta 1 = paráfrasis). El ajuste se realizó sobre el split de entrenamiento de MRPC dentro de GLUE, con los hiperparámetros ya citados y precisión mixta fp16.

No se documentan innovaciones técnicas adicionales: no hay decodificación especulativa, atención lineal, mezcla de expertos ni etapas de RLHF/DPO. El autor no indica el número exacto de tokens de entrenamiento ni la composición detallada del dataset más allá de la referencia a `nyu-mll/glue`. El checkpoint se generó con semilla fija (42), lo que facilita la reproducibilidad del experimento.

## Capacidades

- Clasificación binaria de pares de frases: determina si dos oraciones son paráfrasis (etiqueta 1) o no (etiqueta 0).
- Comprensión semántica de similitud textual en inglés, heredada del preentrenamiento de BERT base.
- Inferencia ligera y rápida sobre CPU o GPU de gama baja, dado el tamaño de 109 M de parámetros.
- Soporte de `pipeline("text-classification")` de Transformers para pares de secuencias.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües no documentadas; el modelo base está orientado a inglés.

## Casos de uso

- Detección de duplicados y near-duplicates en corpus documentales: el modelo compara pares de frases y marca como paráfrasis las que superan un umbral de probabilidad, útil para deduplicar bases de conocimiento o tickets de soporte.
- Deduplicación de preguntas frecuentes en un sistema de FAQ: se compara cada consulta entrante con las preguntas canónicas y se redirige a la existente cuando la probabilidad de paráfrasis es alta.
- Agrupación de titulares o noticias repetidas en un agregador: con 128 tokens de entrada cabe un titular completo, y el coste por par es mínimo en CPU.
- Filtrado de pares de entrenamiento en pipelines de datos: sirve para detectar pares casi idénticos antes de alimentar un modelo mayor, reduciendo redundancia en el dataset.
- Baseline académico y reproducción de experimentos GLUE: su configuración fija (semilla 42, hiperparámetros documentados) permite replicar el resultado y compararlo con otras variantes de fine-tuning.
- Clasificación de similitud en moderación de contenido: para detectar mensajes que reformulan una misma afirmación y agruparlos antes de la revisión humana.
- Componente de un sistema de búsqueda semántica ligera: como reranker de segundo nivel para pares consulta-documento en inglés, cuando no se dispone de GPU.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Split | Accuracy | F1 |
|---|---|---|
| Validación | 0,8603 | 0,9012 |
| Test | 0,8354 | 0,8780 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos; en fp16, unos 0,22 GB. Con overhead de activaciones y batch pequeño, cabe holgadamente en 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso GPUs de portátil con 4 GB; también tarjetas de datacenter (A100, H100) aunque están sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM; también funciona en CPU con latencia aceptable para volúmenes moderados.
- Opciones de despliegue: `transformers` con `pipeline`, TorchServe, ONNX Runtime, o exportación a GGUF para llama.cpp si se convierte el checkpoint. vLLM y TGI no son la vía habitual para un BERT de clasificación.
- Latencia y throughput: no disponibles de forma medida; por el tamaño del modelo, se espera un throughput alto en GPU y decenas de pares por segundo en CPU con batch moderado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (bert-base-uncased fine-tuned MRPC) | 109,5 M | 128 tokens (entrenamiento) | Clasificación de paráfrasis | apache-2.0 | Hugging Face, 0 descargas |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base (MLM) | apache-2.0 | Hugging Face, ampliamente usado |
| RoBERTa base ajustado en MRPC | ~125 M | 512 tokens | Clasificación de paráfrasis | MIT | Hugging Face, múltiples checkpoints de la comunidad |
| DistilBERT ajustado en MRPC | ~66 M | 512 tokens | Clasificación de paráfrasis | apache-2.0 | Hugging Face, múltiples checkpoints de la comunidad |

No se dispone de datos de rendimiento de los modelos comparados en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo académico sin validación externa ni mantenimiento; no hay descargas ni issues que permitan evaluar su robustez en producción.
- Ventana efectiva de 128 tokens: pares de frases más largas se truncan, lo que puede degradar la clasificación.
- Entrenado sobre MRPC, un corpus de paráfrasis en inglés de dominio periodístico; el rendimiento fuera de ese dominio no está garantizado.
- Idiomas no declarados; el modelo base está orientado a inglés y su uso en castellano no está soportado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente con umbrales no calibrados.
- Sesgos heredados de BERT base y de MRPC: posibles sesgos de género, origen o estilo periodístico en los datos de preentrenamiento.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene auditar el checkpoint antes de integrarlo en un producto.
- El nombre del repositorio incluye un sufijo aleatorio (`eee486`), lo que sugiere un artefacto de experimento y no una versión estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkayakirmak/bert-base-uncased-finetuned-mrpc-eee486
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE / MRPC: https://huggingface.co/datasets/nyu-mll/glue
- Paper original de BERT: https://arxiv.org/abs/1810.04805
- Paper de GLUE: https://arxiv.org/abs/1804.07461
