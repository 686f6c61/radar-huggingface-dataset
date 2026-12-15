# buxtcodes/GemmaSpan-E2B

## Resumen

GemmaSpan-E2B es un modelo de extracción de spans (question answering extractivo) desarrollado por el usuario buxtcodes, consistente en un ajuste fino completo de google/gemma-4-E2B con cabezas de extracción de spans propias (Gemma4ForSpanExtraction). El modelo recibe un documento y una pregunta, y devuelve fragmentos literales del documento que responden a la pregunta, sin generar texto nuevo. Esto elimina por construcción las citas inventadas, ya que cada span es un tramo real del documento.

El modelo se creó para la competición White Circle Halo (track ft-gemma) y se entrenó durante una época sobre el dataset buxtcodes/GemmaSpan-data, con embeddings congelados y documentos de hasta 32 768 tokens. Su relevancia radica en que todas las preguntas sobre un mismo documento comparten una única pasada forward (sin generación de tokens) y en que incorpora una cabeza de "answerable" que decide cuándo abstenerse si el documento no contiene la respuesta.

Con 4 632 004 160 parámetros de pesos completos y un repositorio de 9,3 GB en safetensors bf16, el modelo se distribuye bajo licencia Apache 2.0 (con enlace a los términos de Gemma 4) y requiere código específico del fork de Halo para cargar las cabezas, ya que transformers estándar no las incluye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder de texto Gemma 4 con cabezas de extracción de spans (Gemma4ForSpanExtraction); 35 capas, 8 cabezas de consulta y 1 cabeza KV, ventana deslizante de 512 junto a capas globales |
| Parametros totales | 4 632 004 160 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Entrenado hasta 32 768 tokens; se recomienda mantener cada pasada por debajo de 24 000 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (license_link: términos de Gemma 4) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

GemmaSpan-E2B parte de google/gemma-4-E2B, un decoder de texto Gemma 4 de 35 capas con 8 cabezas de consulta y 1 cabeza KV, que combina capas con ventana deslizante de 512 tokens junto a capas globales. Sobre esa base se añaden cabezas de extracción de spans: por cada token del documento se emiten logits de "inside" y "begin", además de un logit de "answerable" y una confianza en tres niveles. La salida por pregunta es, por tanto, un conjunto de spans (inicio y fin en caracteres) más una decisión de respuesta o abstención.

El entrenamiento consistió en un ajuste fino completo con embeddings congelados, durante una época, sobre el dataset buxtcodes/GemmaSpan-data, con documentos de hasta 32 768 tokens. La decodificación corta en 0,7 de la probabilidad "inside" pico de la pregunta y nunca por debajo de 0,05, y se abstiene cuando la probabilidad de "answerable" cae por debajo de 0,5. No se mencionan datos de RLHF o DPO en la información disponible. Una innovación destacable es que todas las preguntas sobre un documento comparten una única pasada forward y el modelo no genera tokens, lo que reduce coste de inferencia frente a enfoques generativos.

## Capacidades

- Extracción de spans literales de un documento dada una pregunta (question answering extractivo), sin generar texto nuevo.
- Cabeza de "answerable" que permite abstenerse cuando el documento no contiene la respuesta.
- Confianza en tres niveles por respuesta, útil para enrutar casos dudosos.
- Soporte de múltiples preguntas por documento en una sola pasada forward.
- Devolución de listas o conjuntos de entidades como varios spans de una misma pregunta.
- Entrenado para documentos de hasta 32 768 tokens.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Extracción de entidades en documentos largos: el modelo devuelve los spans exactos de entidades nombradas (personas, organizaciones, ubicaciones) en una sola pasada, lo que evita citas inventadas y facilita la trazabilidad.
- Revisión de cláusulas contractuales: dada una pregunta sobre obligaciones o plazos, el modelo señala el fragmento literal del contrato, útil para flujos legales donde se exige cita textual verificable.
- Question answering sobre páginas web o Wikipedia: localiza y cita el pasaje que responde a una consulta, con abstención cuando la página no contiene la respuesta.
- Enrutado de preguntas sin respuesta: gracias a la cabeza de "answerable" y la confianza en tres niveles, las respuestas con baja confianza o abstención pueden derivarse a una persona o a un modelo mayor.
- Procesamiento por ventanas de documentos extensos: para documentos de más de 24 000 tokens se trocea en ventanas y se agregan los spans, manteniendo el coste controlado al no generar tokens.
- Evaluación comparativa en competiciones y benchmarks de extracción: el repositorio incluye scripts de evaluación (evaluate.py) y un Space de demostración, útil para reproducir resultados sobre GemmaSpan-eval.
- Extracción de respuestas en conjuntos de preguntas múltiples por documento: al compartir una única pasada forward, resulta adecuado para lotes de preguntas sobre el mismo texto.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Evaluación | Preguntas | Base model, fresh heads | GemmaSpan-E2B |
|---|---|---|---|
| GemmaSpan-eval, seeds 0 / 1 / 2 | 743, ~690 por seed | 0,2723 / 0,1089 / 0,3145 | 0,7623 / 0,7635 / 0,7581 |
| Held-out test, 31 ficheros | 91 458 | no ejecutado | 0,5891 |

Subconjunto del test (10 017 preguntas sobre 31 ficheros; muestras 3 y 4 solo de ficheros de casos de uso, no aleatorio):

| Modelo, subconjunto del test | Media sobre todas las preguntas | Media sobre ficheros |
|---|---|---|
| GemmaSpan-E2B | 0,644 | 0,595 |
| Gemma 4 26B-A4B (reasoning) | 0,593 | 0,593 |
| Gemma 4 26B-A4B | 0,506 | 0,489 |
| Gemma 4 E2B (reasoning) | 0,453 | 0,419 |
| Gemma 4 E2B | 0,339 | 0,331 |

La métrica es el token F1 de la pregunta cuando el modelo responde y 1 cuando se abstiene correctamente; la puntuación es la media sobre ficheros. Los baselines Gemma 4 citan la respuesta como JSON restringido, pueden abstenerse y razonan como máximo 8 000 tokens; el 26B-A4B es la build AWQ de 4 bits. La model card advierte de que estos resultados no deben compararse con la puntuación completa del test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,63 mil millones de parámetros en bf16 los pesos ocupan aproximadamente 9,3 GB, por lo que se necesita al menos esa cifra más margen para activaciones y contexto.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs consumer de gama alta con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) y en GPUs de datacenter como A100 o H100.
- Cabe en consumer GPU: previsiblemente sí en GPUs con 16-24 GB de VRAM en bf16; no se confirma en la información.
- Opciones de despliegue: el código de inferencia optimizado está en la carpeta serve del repositorio; la carga requiere el fork de Halo (rama work) porque transformers estándar no incluye las cabezas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (subconjunto test, media sobre preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GemmaSpan-E2B | 4,63 B | 32 768 tokens (entrenamiento) | 0,644 | Apache 2.0 (términos Gemma 4) | Hugging Face, requiere fork de Halo |
| Gemma 4 26B-A4B (reasoning) | 26 B (A4B) | no disponible | 0,593 | no disponible | build AWQ 4-bit |
| Gemma 4 E2B (reasoning) | no disponible | no disponible | 0,453 | no disponible | modelo base |
| Gemma 4 E2B | no disponible | no disponible | 0,339 | no disponible | modelo base |

La comparativa se limita a los baselines Gemma 4 publicados en la model card; no se dispone de otros modelos comparables de extracción de spans en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: reducido por diseño, ya que los spans son fragmentos literales del documento; no obstante, puede seleccionar spans incorrectos o abstenerse erróneamente.
- Limitaciones de contexto e idioma: entrenado hasta 32 768 tokens y se recomienda no superar 24 000 tokens por pasada; los idiomas soportados no están disponibles.
- Restricciones de licencia: los datasets NewsQA, las copias de TriviaQA y SearchQA, CoNLL-2003, OntoNotes 5.0 y Pile-NER-type son de uso exclusivamente de investigación o no comercial; debe revisarse cada licencia y los términos de Gemma antes de cualquier uso más allá de la competición.
- Caveats para producción: transformers estándar no incluye las cabezas, por lo que es necesario el fork de Halo; Gemma 4 con razonamiento rinde mejor en documentos contrafactuales, aritmética y extracción corta de tipo instrucción; las respuestas con abstención o baja confianza deben derivarse a una persona o a un modelo mayor; los resultados del subconjunto del test no son una muestra aleatoria y no deben compararse con la puntuación completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/buxtcodes/GemmaSpan-E2B
- Dataset de entrenamiento: https://huggingface.co/datasets/buxtcodes/GemmaSpan-data
- Dataset de evaluación: https://huggingface.co/datasets/buxtcodes/GemmaSpan-eval
- Fork de Halo (rama work): https://github.com/Buxt-Codes/halo/tree/work
- Space de demostración: https://huggingface.co/spaces/buxtcodes/GemmaSpan
- Términos de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Modelo base: google/gemma-4-E2B (referenciado en la model card; sin URL directa en la información proporcionada)
