# Juhi44/support-ticket-distilbert

## Resumen

`Juhi44/support-ticket-distilbert` es un modelo de clasificación de texto basado en la arquitectura DistilBERT, publicado en el Hub de Hugging Face por el usuario Juhi44. Por su nombre y su pipeline declarado (`text-classification`), está orientado a la clasificación de tickets de soporte, presumiblemente para asignar categorías o prioridades a incidencias. El repositorio ocupa 0,3 GB y los metadatos del Hub indican 66.956.548 parámetros en los pesos completos, un tamaño coherente con un DistilBERT de 6 capas y vocabulario ampliado.

La model card está generada automáticamente y no contiene información sustantiva: no se documentan datos de entrenamiento, conjunto de etiquetas, métricas ni licencia. El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el 18 de diciembre de 2026, lo que sugiere un artefacto recién subido y sin validación pública. Su relevancia es, por tanto, limitada: sirve como ejemplo de fine-tuning ligero de DistilBERT para clasificación de tickets, pero no debe considerarse un modelo listo para producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, destilado de BERT) |
| Parametros totales | 66.956.548 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT estándar: 512 tokens; no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags es `distilbert`, un transformer encoder de 6 capas obtenido mediante destilación de conocimiento de BERT-base, con aproximadamente la mitad de parámetros que BERT-base y una velocidad de inferencia superior. El número de parámetros reportado (66,9 M) es algo superior al de un DistilBERT base estándar (66,9 M incluyendo embeddings con vocabulario de ~30.522 tokens), lo que es consistente con la arquitectura original. El modelo se ha publicado con cabecera de clasificación de secuencias (`text-classification`), aunque no se especifica el número de clases ni las etiquetas.

No hay información sobre el conjunto de datos de entrenamiento, el número de tokens, el procedimiento de fine-tuning, hiperparámetros, ni si hubo técnicas de ajuste como RLHF o DPO (poco habituales en modelos encoder de clasificación). Tampoco se documenta ninguna innovación técnica adicional. La referencia `arxiv:1910.09700` en los tags corresponde al paper de DistilBERT (Sanh et al., 2019), no a un trabajo específico sobre este modelo.

## Capacidades

- Clasificación de texto (pipeline `text-classification`): el modelo devuelve etiquetas y puntuaciones para una secuencia de entrada.
- Uso previsto aparente: categorización de tickets de soporte (por el nombre del repositorio), aunque las clases concretas no están documentadas.
- No se documenta soporte de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- No se documenta ningún modo especial (thinking mode, audio, etc.).

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo puede clasificar cada ticket entrante en una categoría predefinida (por ejemplo, facturación, incidencias técnicas, reclamaciones) para asignarlo automáticamente al equipo correspondiente. Es adecuado por su bajo coste computacional y su naturaleza encoder, aunque requiere validar las etiquetas reales del checkpoint.
- Priorización de incidencias: si el fine-tuning incluyó etiquetas de urgencia, el modelo puede puntuar tickets para ordenar la cola de atención. La ausencia de documentación obliga a inspeccionar `config.json` y el `id2label` antes de usarlo.
- Clasificación masiva en lotes: al ser un modelo de ~67 M de parámetros, puede procesar miles de tickets por segundo en CPU o en una GPU modesta, lo que lo hace apto para pipelines de back-office.
- Filtrado previo en un sistema RAG o de atención al cliente: usar la etiqueta predicha como metadato para decidir qué base de conocimiento consultar antes de invocar un LLM generativo.
- Detección de spam o tickets fuera de alcance: si el conjunto de entrenamiento incluía una clase de "no soportado" o "spam", el modelo puede descartar mensajes antes de que lleguen a un agente humano.
- Prototipado y evaluación de baselines: sirve como punto de partida para comparar con modelos más grandes (BERT multilingual, DeBERTa, LLMs) en tareas de clasificación de tickets, dado su bajo coste de despliegue.
- Integración vía Text Embeddings Inference: el tag `text-embeddings-inference` y `endpoints_compatible` indica que el checkpoint puede servirse con la infraestructura de TEI de Hugging Face, facilitando el despliegue como endpoint HTTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación (accuracy, F1, matriz de confusión) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, ~268 MB para los pesos (67 M × 4 bytes) más overhead de activaciones; en fp16, ~134 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia de milisegundos por secuencia. En GPU, cualquier tarjeta desde una GTX 1050 o superior es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 están sobredimensionados para esta carga.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (PyTorch), `text-embeddings-inference` (según tags), ONNX Runtime, y exportación a otros runtimes. No se documenta compatibilidad con vLLM, llama.cpp u Ollama (no aplica a un encoder de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juhi44/support-ticket-distilbert | 66,9 M | no disponible (estándar DistilBERT: 512) | Clasificación de texto | no disponible | Hugging Face Hub |
| distilbert-base-uncased (Hugging Face) | 66,9 M | 512 | Clasificación / embeddings | Apache 2.0 | Hugging Face Hub |
| bert-base-uncased | 110 M | 512 | Clasificación / embeddings | Apache 2.0 | Hugging Face Hub |
| DeBERTa-v3-base | 184 M | 512 | Clasificación | MIT | Hugging Face Hub |

La comparativa se basa en el tamaño y la arquitectura declarada; no hay datos de rendimiento del modelo de Juhi44 que permitan comparar calidad frente a los alternativos.

## Limitaciones y advertencias

- Model card vacía: no hay información sobre datos de entrenamiento, etiquetas, métricas ni procedencia, lo que impide evaluar sesgos y calidad.
- Licencia no disponible: no se puede asumir uso comercial sin contactar con el autor; el uso en producción conlleva riesgo legal.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas si el dominio de entrenamiento no coincide con el de producción.
- Idiomas no especificados: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Longitud de contexto no confirmada: si se basa en DistilBERT estándar, está limitado a 512 tokens, insuficiente para tickets muy largos con historiales adjuntos.
- Sin validación pública: 0 descargas y 0 likes; el checkpoint no ha sido contrastado por la comunidad.
- Checkpoint recién subido (creado y actualizado el mismo día): posible inestabilidad o falta de revisión por parte del autor.
- No se documenta el número de clases ni el mapeo `id2label`; es imprescindible inspeccionar `config.json` antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Juhi44/support-ticket-distilbert
- Paper de DistilBERT (referencia en tags): https://arxiv.org/abs/1910.09700
- Documentación de DistilBERT en Transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
- Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
