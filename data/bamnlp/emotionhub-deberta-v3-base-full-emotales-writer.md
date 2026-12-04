# bamnlp/emotionhub-deberta-v3-base-full-emotales-writer

## Resumen

EmoTales (writer) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP, el grupo de investigación en procesamiento del lenguaje natural de la Universidad de Bamberg, dentro del proyecto emotionanalysis.de. El modelo se obtiene mediante ajuste fino (fine-tuning) de `microsoft/deberta-v3-base` sobre el corpus EmoTales, un conjunto de cuentos populares anotados emocionalmente por Francisco, Hervás, Peinado y Gervás en 2012. Resuelve una tarea de clasificación de texto: asignar una o varias emociones a un fragmento de texto en inglés.

La particularidad del modelo es que trabaja con el conjunto completo de etiquetas del corpus EmoTales, no solo con el conjunto compartido de emociones del proyecto: además de las seis emociones básicas (anger, disgust, fear, joy, sadness, surprise) y la etiqueta none, predice dos etiquetas propias del corpus (affection y bravery). La clasificación es multi-etiqueta con umbrales ajustados por clase, de modo que una misma entrada puede recibir varias emociones simultáneamente.

Con 184,4 millones de parámetros y pesos en float16, es un modelo compacto orientado a inferencia económica. Su relevancia es acotada: se trata de un modelo de investigación con muy poca tracción (3 descargas, 0 likes en el momento de la consulta) y un rendimiento moderado (macro-F1 de 0,315 en validación), por lo que debe evaluarse como componente experimental más que como solución de producción lista para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base), clasificación de secuencias |
| Parametros totales | 184.429.065 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso trunca a 256 tokens) |
| Tipos de cuantizacion | Pesos publicados en float16; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 0,4 GB), compatible con transformers |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3-base con una cabeza de clasificación de secuencias configurada para etiquetado multi-etiqueta. La salida son logits por emoción sobre los que se aplica una sigmoid para obtener una probabilidad independiente por clase; no se usa softmax, de ahí que varias emociones puedan activarse a la vez. Las etiquetas son nueve: anger, disgust, fear, joy, sadness, surprise, none, affection y bravery.

El ajuste fino se realizó sobre el corpus EmoTales (cuentos populares con anotaciones emocionales), con semilla 13 según la model card. Los umbrales de decisión están ajustados por clase y se distribuyen en un fichero `card.json`: anger 0,50, disgust 0,50, fear 0,40, joy 0,80, sadness 0,50, surprise 0,80, none 0,10, affection 0,35 y bravery 0,20. La regla de inferencia predice toda emoción cuya probabilidad alcance su umbral y, si ninguna lo alcanza, devuelve la más probable. No se documentan en la información disponible detalles sobre volumen de tokens, composición del dataset ni uso de RLHF o DPO, algo esperable en un fine-tuning de clasificación.

## Capacidades

- Clasificación de emociones multi-etiqueta en inglés: devuelve una probabilidad por cada una de las nueve etiquetas.
- Detección simultánea de varias emociones en un mismo texto mediante umbrales por clase.
- Etiquetas específicas del dominio de cuentos populares (affection, bravery) además de las emociones básicas.
- Manejo de la clase none para textos sin carga emocional clara, con umbral bajo (0,10).
- Inferencia por lotes (batching) con truncado configurable.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es exclusivamente un clasificador.

## Casos de uso

- Análisis de sentimiento emocional en narrativa y literatura: el modelo fue entrenado sobre cuentos populares, por lo que es adecuado para etiquetar pasajes de ficción con emociones como affection o bravery, que otros clasificadores genéricos no cubren.
- Moderación y triaje de contenido en comunidades: detección de anger o fear en comentarios para priorizar revisión humana, aprovechando la salida multi-etiqueta para captar emociones mixtas.
- Investigación en humanidades digitales: análisis a escala de corpus narrativos para estudiar la distribución emocional de personajes y tramas, con umbrales documentados y reproducibles.
- Enriquecimiento de datasets de texto: etiquetado automático de grandes colecciones de relatos o reseñas en inglés como paso previo a entrenamiento de otros modelos.
- Monitorización de opinión en inglés: clasificación de reseñas o feedback de usuarios en las seis emociones básicas para segmentar respuestas y detectar focos de frustración.
- Filtrado previo en pipelines de NLP: como etapa barata (184 M de parámetros, pesos fp16) antes de modelos generativos más costosos, seleccionando textos con carga emocional alta.
- Análisis de diálogos y guiones: etiquetado de intervenciones de personajes para estudiar arcos emocionales, dado el soporte de múltiples emociones por fragmento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validación) | 0,315 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos similares por parte del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,4-1 GB en float16 para los pesos; con overhead de activaciones y batches pequeños, menos de 2 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU moderna es suficiente; A100 o H100 no son necesarias. Una RTX 4090, RTX 3090 o incluso GPUs de gama media (RTX 3060, T4) cubren el modelo con holgura.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM; también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (referencia de la model card), Text Embeddings Inference (el repo está marcado como compatible), endpoints de Hugging Face; el soporte en llama.cpp u Ollama no está indicado y requeriría conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera un throughput alto en GPU para batches de textos cortos truncados a 256 tokens, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-emotales-writer | 184,4 M | No disponible (ejemplo a 256 tokens) | Emociones multi-etiqueta (9 clases, inglés) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | ~184 M | 512 tokens (modelo base) | Modelo base, sin cabeza de clasificación | MIT | Hugging Face |
| Modelos de emoción tipo GoEmotions (p. ej., RoBERTa-base ajustado) | ~125 M | 512 tokens | Emociones multi-etiqueta (27 clases, inglés) | Variable según autor | Hugging Face |

La comparación con alternativas de la misma categoría es limitada: no hay datos de benchmarks comparativos publicados en la información disponible. Frente al modelo base DeBERTa-v3, este añade la cabeza y los umbrales ajustados para emociones, pero hereda su ventana de contexto típica de 512 tokens, aunque el ejemplo de uso trunca a 256.

## Limitaciones y advertencias

- Macro-F1 de validación bajo (0,315): el rendimiento es modesto y puede no ser suficiente para aplicaciones sensibles a la precisión.
- Entrenado exclusivamente sobre el corpus EmoTales (cuentos populares): probable degradación fuera de ese dominio (texto conversacional, técnico o periodístico).
- Solo inglés: no soporta otros idiomas.
- Riesgo de falsos positivos y negativos por los umbrales ajustados; la regla de "devolver al menos la más probable" puede forzar una emoción incluso en textos neutros.
- Etiquetas poco convencionales (affection, bravery) definidas según el corpus, no según taxonomías estándar, lo que dificulta la comparación con otros sistemas.
- Modelo de investigación con muy poca adopción (3 descargas, 0 likes): sin validación externa ni mantenimiento documentado.
- Licencia CC BY 4.0: permite uso comercial con atribución; además, la model card pide citar los papers del corpus de entrenamiento.
- No hay información sobre sesgos demográficos ni sobre el proceso de anotación del corpus original, por lo que los sesgos del etiquetado humano se heredan sin cuantificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-emotales-writer
- Proyecto emotionanalysis.de (Universidad de Bamberg): https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus EmoTales: Francisco, Hervás, Peinado, Gervás (2012). EmoTales: Creating a Corpus of Folk Tales with Emotional Annotations. Language Resources and Evaluation 46(3).
