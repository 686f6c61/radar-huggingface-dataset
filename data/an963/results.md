# An963/results

## Resumen

`An963/results` es un modelo de clasificación de texto obtenido mediante fine-tuning supervisado de `google-bert/bert-base-uncased`, el encoder BERT en su variante sin distinción de mayúsculas. Lo publica el usuario An963 en Hugging Face y se generó automáticamente con la librería `Trainer` de Transformers, por lo que la model card conserva la plantilla por defecto sin completar. El modelo resuelve una tarea de clasificación de etiquetas múltiples o multietiqueta (a juzgar por las métricas micro y macro F1 reportadas), aunque el autor no especifica el dataset ni el conjunto de etiquetas.

La relevancia de esta ficha es limitada: se trata de un artefacto de entrenamiento con 20 descargas y sin documentación sustantiva, más útil como referencia de un pipeline de fine-tuning que como modelo listo para producción. Aun así, sus cifras de evaluación (micro F1 de 0,7834 y macro F1 de 0,5881 sobre el conjunto de validación) permiten hacerse una idea de su comportamiento y de la brecha entre clases frecuentes y minoritarias.

Arquitectónicamente es un transformer encoder de tipo BERT con 109.489.161 parámetros, ventana de contexto de 512 tokens y licencia Apache 2.0, lo que facilita su reutilización comercial siempre que se respeten las condiciones de la licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, bidireccional) |
| Parámetros totales | 109.489.161 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT base) |
| Tipos de cuantización | no disponible (compatible con cuantización dinámica vía PyTorch y con formatos derivados de ONNX; el autor no publica variantes) |
| Idiomas soportados | no disponible (el modelo base está entrenado principalmente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un BERT base estándar: 12 capas de transformer encoder, atención multi-cabeza bidireccional y embeddings de 768 dimensiones, con un total de 109,5 millones de parámetros. Sobre esa base se añadió una cabeza de clasificación cuyo tamaño y número de etiquetas el autor no documenta. El entrenamiento se realizó con el `Trainer` de Transformers usando AdamW con betas (0,9; 0,999) y epsilon 1e-8, tasa de aprendizaje constante de 3e-5, batch de entrenamiento de 4, batch de evaluación de 32, semilla 42, precisión mixta nativa (AMP) y 20 épocas sobre un dataset no identificado (la model card indica "None dataset").

El historial de entrenamiento muestra una convergencia rápida en la pérdida (de 0,4108 en la época 1 a 0,0129 en la época 20) mientras la pérdida de validación se estabiliza alrededor de 0,16-0,17 a partir de la época 10, señal clara de sobreajuste en las épocas finales. Las métricas F1 oscilan de forma notable entre épocas (por ejemplo, macro F1 salta de 0,5412 en la época 10 a 0,4875 en la 11 y a 0,6174 en la 15), lo que sugiere un conjunto de validación pequeño y una alta varianza en la estimación. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un encoder de clasificación.

## Capacidades

- Clasificación de texto: emite etiquetas (probablemente múltiples, dado el uso de micro y macro F1) para un texto de entrada, con una cabeza entrenada específicamente para el dataset del autor.
- Comprensión bidireccional del contexto: al ser un encoder BERT, modela el contexto completo de la secuencia en ambas direcciones, lo que favorece tareas de clasificación sobre texto corto o medio.
- Extracción de representaciones: los pesos del encoder pueden reutilizarse como extractor de embeddings o como inicialización para otras tareas de NLP.
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de pensamiento (thinking mode), visión, audio ni generación de texto libre.
- Capacidades multilingües: no documentadas; el modelo base `bert-base-uncased` está entrenado mayoritariamente en inglés, por lo que el rendimiento en castellano no está garantizado.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puede etiquetar consultas entrantes según categorías predefinidas (facturación, incidencias técnicas, etc.) siempre que se reentrene la cabeza con el esquema de etiquetas propio, ya que el conjunto original no se documenta.
- Moderación de contenido en inglés: con 512 tokens de contexto puede procesar comentarios o publicaciones de longitud media y asignar etiquetas de toxicidad o spam tras un fine-tuning específico.
- Análisis de sentimiento sobre reseñas: reutilizando el encoder como punto de partida, es adecuado para tareas de polaridad en textos cortos, aunque el modelo publicado ya viene con una cabeza entrenada para otro esquema.
- Enrutado de documentos en pipelines de NLP: clasificar documentos por tipo antes de enviarlos a un extractor o a un LLM generativo, aprovechando su bajo coste computacional frente a modelos generativos.
- Detección de intención en asistentes conversacionales: etiquetar la intención del usuario en cada turno para dirigir el flujo de diálogo, con latencia baja en CPU o GPU modesta.
- Filtrado previo en sistemas de búsqueda o recomendación: asignar categorías temáticas a ítems de un catálogo para mejorar el recall de un motor de recuperación.
- Baseline académico: servir como referencia inicial en experimentos de clasificación multietiqueta, dado que su configuración de entrenamiento está documentada en la model card.

## Benchmarks y rendimiento

La model card declara una lista `model-index` vacía (`results: []`), pero el cuerpo del README incluye las métricas de evaluación del entrenamiento. Se reproducen a continuación tal cual las publica el autor:

| Métrica | Valor |
|---|---|
| Loss (evaluación) | 0,1732 |
| Micro F1 | 0,7834 |
| Macro F1 | 0,5881 |

La brecha de casi 20 puntos entre micro F1 y macro F1 indica un rendimiento muy desigual entre etiquetas: las clases mayoritarias se predicen bien y las minoritarias concentran los errores. No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para los pesos (109,5 M de parámetros × 4 bytes), más activaciones; en la práctica cabe en cualquier GPU con 2 GB o más.
- En fp16 o bf16, los pesos ocupan unos 0,22 GB, por lo que el modelo se ejecuta cómodamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- En CPU es viable para lotes pequeños: BERT base procesa secuencias de 512 tokens en decenas de milisegundos por muestra en CPUs modernas con varias decenas de núcleos.
- GPUs recomendadas para producción con throughput alto: A10, L4, A100 o H100 para servir en lote; para desarrollo, cualquier GPU consumer con 4 GB o más.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (el repo incluye el tag `text-embeddings-inference` y `endpoints_compatible`), TorchServe, ONNX Runtime o exportación a GGUF/llama.cpp no aplicable de forma nativa a clasificación.
- Latencia y throughput: no disponibles en la información proporcionada; en un L4 se puede esperar del orden de cientos a miles de inferencias por segundo con batching, pero es una estimación orientativa, no un dato publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| An963/results | 109,5 M | 512 | Clasificación de texto (fine-tune) | Apache 2.0 | Hugging Face, 20 descargas |
| google-bert/bert-base-uncased | 110 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face, ampliamente usado |
| distilbert-base-uncased | 66 M | 512 | Modelo base (MLM destilado) | Apache 2.0 | Hugging Face, muy extendido |
| roberta-base | 125 M | 512 | Modelo base (MLM) | MIT | Hugging Face, muy extendido |

Frente al modelo base y a las alternativas destiladas o RoBERTa, este fine-tune no ofrece ventajas documentadas más allá de la cabeza de clasificación ya entrenada para un esquema de etiquetas desconocido. En términos de rendimiento, no hay datos comparativos publicados; en términos de licencia, Apache 2.0 es permisiva y equivalente a la del modelo base.

## Limitaciones y advertencias

- Dataset de entrenamiento no identificado: la model card indica "None dataset", por lo que se desconoce la distribución, el dominio y el esquema de etiquetas; el modelo no es reutilizable directamente sin conocer qué predice.
- Sobreajuste probable: la pérdida de entrenamiento cae hasta 0,0129 mientras la de validación se estanca en torno a 0,17 desde la época 10, y la macro F1 fluctúa de forma errática entre épocas.
- Desequilibrio de clases: la diferencia entre micro F1 (0,7834) y macro F1 (0,5881) sugiere un mal rendimiento en etiquetas minoritarias.
- Conjunto de validación presumiblemente pequeño: los saltos de F1 entre épocas consecutivas indican alta varianza en la estimación de métricas.
- Idiomas: no documentados; el modelo base está orientado al inglés, por lo que su uso en castellano requeriría evaluación previa y probablemente reentrenamiento.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en entradas fuera de distribución.
- Sesgos: no evaluados por el autor; al heredar de `bert-base-uncased`, puede arrastrar sesgos demográficos y de dominio presentes en los corpus de preentrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar el aviso de copyright y la licencia; conviene verificar las condiciones del modelo base.
- Para producción: no hay información sobre calibración, umbrales de decisión ni evaluación en dominios distintos al de entrenamiento; se recomienda una validación externa antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/An963/results
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Documentación de Transformers para clasificación de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
