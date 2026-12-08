# GeorgeCU/Giga-Embeddings-instruct-3B-0826-ft-2.0

## Resumen

Giga-Embeddings-instruct-3B-0826-ft-2.0 es un adaptador LoRA publicado por el usuario GeorgeCU (con correo de contacto del Banco de Rusia, TebelevGA@cbr.ru) sobre el modelo de embeddings ai-sage/Giga-Embeddings-instruct-3B-0826. No es un modelo generativo: es un encoder de frases orientado a feature-extraction, es decir, produce representaciones vectoriales densas para tareas de recuperación, clasificación, clustering y similitud semántica. Su particularidad es que ha sido ajustado específicamente sobre documentación regulatoria y financiera del Banco de Rusia, cubriendo 22 dominios temáticos que van desde política monetaria y estabilidad financiera hasta prevención del blanqueo de capitales, protección al consumidor financiero o infraestructura del mercado financiero.

El adaptador se distribuye como un artefacto PEFT (librería `peft`, formato `adapter_model.safetensors` en BF16) de aproximadamente 66,1 MB y 33.030.144 parámetros entrenables, con un repositorio total de 0,1 GB. Al ser un adaptador, requiere cargar el modelo base para funcionar; no se puede usar de forma autónoma. Su pipeline declarado en Hugging Face es `feature-extraction` y el tamaño del modelo base es de 3B parámetros, con una ventana de contexto que la model card no explicita.

La relevancia de esta ficha es doble: por un lado, muestra un caso práctico de adaptación de dominio de un modelo de embeddings sobre un corpus institucional muy especializado; por otro lado, sirve como ejemplo de cómo un LoRA puede mejorar métricas de recuperación y clasificación en un vertical concreto sin degradar (según el autor) el rendimiento en tareas generales, ya que se mezclaron datos de propósito general durante el entrenamiento. La información disponible es limitada en varios apartados (licencia, idiomas, benchmarks numéricos), por lo que se indica explícitamente como "no disponible" donde corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer encoder de embeddings (modelo base ai-sage/Giga-Embeddings-instruct-3B-0826) |
| Parametros totales | 33.030.144 parámetros del adaptador LoRA; el modelo base es de 3B (parámetros totales de la combinación no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en BF16) |
| Idiomas soportados | no disponible en la model card; por el corpus de entrenamiento (documentos del Banco de Rusia) se infiere ruso, sin confirmación oficial |
| Licencia | no disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`, BF16, ~66,1 MB) |
| Libreria | peft |
| Pipeline | feature-extraction |
| Dimension del adaptador | r = 64, alpha = 128, dropout 0,05, sobre q_proj, k_proj, v_proj, o_proj |
| Tamano del repo | 0,1 GB |
| Fecha de creacion | 2026-11-24 |
| Ultima actualizacion | 2026-12-05 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer encoder de embeddings de 3B parámetros. El ajuste es un LoRA de rango 64 y alpha 128, con dropout 0,05, inyectado únicamente en las proyecciones de atención q_proj, k_proj, v_proj y o_proj. El entrenamiento se realizó en dos etapas. La primera consistió en 1 época, 3.693 pasos, en BF16, con batch por dispositivo de 256 y mini-batch de 64, learning rate 6e-5, schedule coseno y warmup del 10 %, usando Cached Multiple Negatives Ranking Loss como función de pérdida para recuperación; el checkpoint se seleccionó en el paso 2.772 según MRR@10 de validación. La segunda etapa partió de ese checkpoint 2.772 y se extendió 800 pasos adicionales (aproximadamente 0,166 épocas), con learning rate 3e-5, warmup de 20 pasos y mini-batch de 32, seleccionando el paso 300 como mejor checkpoint con un MRR@10 de validación del 91,85 %.

Los datos de entrenamiento combinan pares pregunta-respuesta extraídos de documentos abiertos del Banco de Rusia, distribuidos en 22 dominios temáticos (finanzas, banca, regulación, documentos normativos, política monetaria, estabilidad financiera, protección al consumidor financiero, seguridad de la información, historiales crediticios, microfinanzas, circulación de efectivo, sistema nacional de pagos, operaciones de banca central, fondos de pensiones e inversión colectiva, prácticas de mercado desleales, prevención de blanqueo y control de divisas, desarrollo del mercado financiero, fintech, mercado de valores, seguros, emisores y gobierno corporativo, entre otros). Para clasificación y clustering se usaron 6.112 muestras de entrenamiento, 774 de validación y 695 de test, con etiqueta temática aplicada tanto a pregunta como a respuesta. Además, se mezclaron datos de propósito general para preservar el rendimiento en tareas no financieras, lo que se refleja en la evaluación sobre el benchmark ruso MTEB v1.1.

## Capacidades

- Generación de embeddings densos para recuperación semántica (retrieval) sobre documentación regulatoria y financiera en ruso.
- Clasificación de textos por temática financiera mediante representaciones vectoriales (evaluada con regresión logística y kNN).
- Clustering de documentos y respuestas por dominio temático (evaluado con ARI y V-measure).
- Evaluación de similitud semántica de textos (STS) en el ámbito financiero y bancario.
- Capacidad de recuperación en 22 dominios específicos del Banco de Rusia, incluyendo banca central, seguros, fintech, AML, protección al consumidor o gobierno corporativo.
- Preservación del rendimiento en tareas generales de embeddings en ruso, gracias a la mezcla de datos de propósito general y a la evaluación sobre MTEB v1.1.
- Soporte de instrucciones (modelo base "instruct"), lo que permite condicionar el embedding a una tarea concreta.
- No es un modelo generativo: no soporta tool calling, function calling ni razonamiento multi-paso por sí mismo; su rol es producir representaciones para pipelines RAG, búsqueda o clasificación.

## Casos de uso

- Búsqueda normativa interna en bancos y entidades reguladas: indexar el corpus de documentos del Banco de Rusia y recuperar el fragmento relevante ante una consulta de cumplimiento, usando el adaptador para mejorar el MRR@10 en los 22 dominios cubiertos.
- Asistentes RAG para equipos de compliance: alimentar un pipeline de retrieval-augmented generation donde el encoder recupera la cláusula regulatoria exacta antes de que un LLM genere la respuesta, reduciendo alucinaciones en materia normativa.
- Clasificación automática de tickets y consultas regulatorias: asignar cada consulta entrante a uno de los 22 dominios temáticos (por ejemplo, AML, protección al consumidor o sistema de pagos) mediante un clasificador ligero sobre los embeddings.
- Clustering de documentación regulatoria para auditoría: agrupar grandes volúmenes de circulares y comunicaciones del banco central por temática para revisiones internas y control de cambios normativos.
- Deduplicación y detección de solapamiento documental: identificar documentos regulatorios casi duplicados o con contenido cruzado entre dominios, útil en repositorios de normativa con alta superposición temática.
- Búsqueda semántica en portales de educación financiera o atención al cliente: recuperar respuestas oficiales ante preguntas de usuarios sobre productos financieros, usando el modelo como encoder en un motor de búsqueda vectorial.
- Evaluación de similitud entre comunicaciones internas y normativa: medir la cercanía semántica entre políticas internas de una entidad y los requisitos del regulador para detectar desalineamientos.
- Sistemas de recomendación de documentación: sugerir al analista los documentos regulatorios más afines al expediente que está revisando, apoyándose en la granularidad temática del adaptador.

## Benchmarks y rendimiento

La model card incluye resultados en forma de gráficos (imágenes) y no como tablas numéricas completas. Los datos explícitos disponibles son los siguientes:

| Metrica | Valor | Contexto |
|---|---|---|
| MRR@10 de validación (mejor checkpoint, etapa II) | 91,85 % | Paso 300 de la segunda etapa |
| MRR@10 por dominio (22 dominios) | no disponible en texto (solo gráfico) | Comparativa base vs. LoRA |
| ARI / V-measure de clustering | no disponible en texto (solo gráfico) | Comparativa base vs. LoRA |
| Weighted F1 de clasificación (regresión logística y kNN) | no disponible en texto (solo gráfico) | Comparativa base vs. LoRA |
| MTEB ruso v1.1 | no disponible en texto (solo gráfico) | Comparativa base, versión de septiembre y versión actual |

No se han publicado resultados numéricos completos de benchmarks en la información disponible; los valores por dominio y las comparativas con el modelo base solo aparecen como figuras en la model card.

## Requisitos de hardware

- El adaptador LoRA pesa ~66,1 MB en BF16 y se carga junto al modelo base de 3B parámetros, por lo que los requisitos reales son los del modelo base.
- VRAM estimada para inferencia del modelo base en BF16: en torno a 6-7 GB solo para pesos, más overhead de activaciones y tokenización; con cuantización a 8 bits se reduce aproximadamente a la mitad y a 4 bits a un cuarto, aunque el adaptador se publica en BF16.
- GPU recomendadas: A100, H100 o L40S para despliegues de alto throughput; RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes para el modelo base en BF16 y para lotes moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8 bits, y en 12-16 GB en BF16 con lotes pequeños; el adaptador en sí es trivial en memoria.
- Opciones de despliegue: `peft` + `transformers` (carga del adaptador sobre el base), `sentence-transformers` para pipelines de embeddings, `vLLM` o `TGI` para servir el modelo base con soporte de adaptadores, y `llama.cpp`/`Ollama` solo si se convierte el modelo base a GGUF (el adaptador LoRA tendría que fusionarse o aplicarse en el formato correspondiente).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Giga-Embeddings-instruct-3B-0826-ft-2.0 (este) | 3B base + LoRA 33M | no disponible | Encoder de embeddings con adaptador de dominio financiero (Banco de Rusia) | no disponible | Hugging Face (305 descargas, 6 likes) |
| ai-sage/Giga-Embeddings-instruct-3B-0826 (base) | 3B | no disponible | Encoder de embeddings de propósito general con instrucciones | no disponible | Hugging Face |
| Otros modelos de embeddings rusos de tamaño similar | no disponible | no disponible | Encoder de embeddings | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (embeddings rusos de 3B) en términos de benchmarks, contexto o licencia. La comparación principal posible es contra el modelo base, del que este adaptador es una especialización de dominio.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere cargar ai-sage/Giga-Embeddings-instruct-3B-0826 y la librería `peft`; no funciona de forma aislada.
- La licencia no está declarada en la información disponible, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- El entrenamiento se centra en documentación del Banco de Rusia en ruso; el rendimiento fuera de ese dominio y de ese idioma no está documentado y podría degradarse.
- Los benchmarks por dominio se presentan solo como gráficos, sin valores numéricos verificables en texto, lo que dificulta la reproducibilidad de las comparaciones.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero sí el riesgo de recuperar fragmentos semánticamente cercanos pero normativamente incorrectos si el corpus de indexación está desactualizado.
- Sesgos potenciales derivados del corpus institucional: sobrerrepresentación de terminología regulatoria rusa y posible infrarrepresentación de jerga financiera informal o de otros mercados.
- La fecha de creación (2026-11-24) y la información de la model card están en ruso; la documentación en inglés o castellano es inexistente.
- No se documentan limitaciones de contexto ni de longitud de entrada; conviene validar el truncado del tokenizador del modelo base antes de indexar documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GeorgeCU/Giga-Embeddings-instruct-3B-0826-ft-2.0
- Modelo base: https://huggingface.co/ai-sage/Giga-Embeddings-instruct-3B-0826
- Banco de Rusia (fuente de los documentos de entrenamiento): https://www.cbr.ru/
- Correo de contacto del autor: TebelevGA@cbr.ru
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
