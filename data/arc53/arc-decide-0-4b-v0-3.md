# Arc53/arc-decide-0.4b-v0.3

## Resumen

Arc-decide-0.4b-v0.3 es un modelo de clasificación de texto de 0,41B parámetros (562.861.056 pesos según los metadatos del Hub) desarrollado por Arc53, el equipo detrás de DocsGPT. No es un modelo generativo: recibe un estado (texto o JSON) y una o varias preguntas tipadas, y devuelve probabilidades calibradas en un único forward pass, sin generar texto. Está pensado para las "pequeñas decisiones" que una aplicación RAG o de agentes toma en cada petición: relevancia de pasajes, detección de inyección de prompt, verificación de grounding, enrutado de herramientas, clasificación de intención y analítica de conversaciones.

Se construye sobre el modelo base arc53/arc-decide-0.6b-v0.1 y la versión v0.3 añade elecciones sobre cualquier número de opciones (una opción por pasada, sin tope y con invariancia al orden), nuevas decisiones de workflow, gestión de estados largos (se acorta el pasaje y se conserva la consulta) y un mapa de calibración por pregunta, por familia y por número de opciones. Su relevancia práctica está en que sustituye a varios modelos especializados con uno solo, con licencia MIT y con una variante ONNX int8 que corre en 4 núcleos de CPU por debajo de 1 GB de pico (963 MiB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3, según tags del Hub; detalles internos no disponibles) |
| Parámetros totales | 562.861.056 (≈0,56B; el autor lo describe como 0,41B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | ONNX int8 (variante incluida en el repo); cuantizaciones adicionales no disponibles |
| Idiomas soportados | en, sl, es, zh, ru, de, fr, pt, ar, ja |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se presenta como un transformer de clasificación (pipeline `text-classification`) derivado de arc53/arc-decide-0.6b-v0.1, con etiquetas que lo vinculan a la familia Qwen3. Su mecanismo de inferencia es propio: el estado se codifica una sola vez y se evalúan todas las preguntas asociadas en una misma pasada. Las preguntas siguen tres formas tipadas: `noul` (sí/no, devuelve P(sí)), `choice` (una entre dos o más opciones) y `score` (rúbrica de 3, 4 o 5 niveles). En las preguntas de tipo `choice`, el modelo procesa una opción por pasada, de modo que no hay límite de opciones y el orden no altera el resultado; además devuelve `probabilities` (suma 1 sobre las opciones) y `fits` (probabilidad individual de encaje de cada opción, de modo que si todas están por debajo de 0,5 ninguna encaja).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí documenta un mapa de calibración por pregunta, por familia en preguntas por ítem y por número de opciones en elecciones, y menciona que los estados largos se ajustan en lugar de truncarse (se acorta el pasaje y se mantiene la consulta). El repositorio incluye `arc_decide.py` (cliente con torch y transformers) y `arc_decide_onnx.py` (cliente ONNX con onnxruntime, tokenizers y numpy).

## Capacidades

- Clasificación con probabilidades calibradas en un único forward pass, sin generación de texto.
- Preguntas tipadas: `noul` (sí/no), `choice` (multiopción sin tope, con invariancia al orden) y `score` (rúbricas de 3 a 5 niveles).
- Familia de recuperación: `relevant` y `grade` sobre estados `{"query", "passage"}`.
- Guardrails: `injection` y `severity` sobre `{"text"}`.
- Grounding: `supported` sobre `{"source", "claim"}`, una afirmación por llamada.
- Enrutado: `needs_retrieval`, `needs_clarification`, `complexity`, `route`, `reasoning_effort`, `model_tier`, `needs_code`, `needs_math`, `long_output` y `creative` sobre `{"message"}` con `context` opcional.
- Ramas de workflow: `branch` y `classify`.
- Carga de herramientas: `needs_tool`, `load_tool:<tool>` y `load_group:<server>` sobre `{"agent", "context", "message"}`.
- Etiquetas personalizadas: `tag:<slug>` y `tag` sobre `{"opening", "transcript"}`.
- Tema: `topic` sobre `{"message"}` con `context` opcional.
- Política, memoria y riesgo: `policy`, `memory_worthy` y `action_risk`.
- Trabajo documental: `doc_task`, `deliverable`, `revision_reason`, `placeholders` y `cites_sources`.
- Mensajes independientes: `standalone`.
- Analítica de conversaciones: `answer_status`, `unanswered_reason`, `reaction`, `frustrated`, `asks_human`, `sentiment`, `request_type` y otras claves nuevas en v0.3 (la lista completa no está disponible en el extracto).
- Soporte multilingüe en diez idiomas (en, sl, es, zh, ru, de, fr, pt, ar, ja), con evaluación específica en MIRACL es/ru.
- Compatible con Text Embeddings Inference y endpoints compatibles, además de ejecución en CPU vía ONNX.

## Casos de uso

- Reranking en pipelines RAG: con la pregunta `relevant` sobre pares `{"query", "passage"}` se reordena la lista de pasajes recuperados; la evaluación del autor reporta nDCG@10 de 92,0 en el conjunto nativo de DocsGPT y 38,8 en MS MARCO, y 58,8/73,1 en MIRACL es/ru.
- Guardrails de entrada: la pregunta `injection` sobre `{"text"}` detecta intentos de inyección de prompt con AUROC de 98,5 en el conjunto deepset, lo que permite filtrar entradas antes de llamar al LLM generativo.
- Verificación de grounding: la pregunta `supported` sobre `{"source", "claim"}` comprueba si una afirmación está respaldada por la fuente, útil para marcar alucinaciones en respuestas generadas.
- Enrutado de peticiones y selección de modelo: las preguntas `complexity`, `reasoning_effort` y `model_tier` permiten decidir si una consulta va a un modelo pequeño o a uno de razonamiento, reduciendo coste por petición.
- Selección de herramientas en agentes: `needs_tool`, `load_tool:<tool>` y `load_group:<server>` deciden qué herramientas cargar en cada turno, evitando exponer al LLM un catálogo completo de herramientas.
- Clasificación de intención y atención al cliente: `route` con opciones como billing, shipping o account; en Banking77 el autor reporta 88,7 de accuracy con todas las opciones y 83,9 con 16 a la vez, y en MASSIVE con intenciones no vistas 93,2.
- Detección de "ninguna opción encaja": en mensajes fuera de alcance (CLINC), el modelo identifica "none of these" en el 90,4% de los casos frente al 37,8% de v0.2, gracias a la probabilidad `fits` por opción.
- Analítica de conversaciones: las claves de analítica (tipo de petición, petición de humano, objetivo cumplido) alcanzan F1 de 82,0, 91,6 y 89,5 respectivamente en conversaciones realistas, y las claves nuevas de v0.3 tienen una concordancia de 0,804 en conversaciones retenidas.
- Ramas de workflow y etiquetado: `branch` y `classify` permiten implementar nodos de decisión en flujos automatizados, y `tag:<slug>` etiqueta conversaciones con taxonomías personalizadas.
- Despliegue en entornos con CPU: la variante ONNX int8 corre en 4 núcleos de CPU con un pico de 963 MiB, adecuada para servicios con presupuesto de GPU nulo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (comparación v0.2 frente a v0.3):

| Benchmark | v0.2 | v0.3 |
|---|---|---|
| DocsGPT-native relevance, nDCG@10 | 91,6 | 92,0 |
| MS MARCO, nDCG@10 | 37,3 | 38,8 |
| MIRACL es / ru, nDCG@10 | 57,9 / 71,6 | 58,8 / 73,1 |
| BoolQ, AUROC | 90,1 | 90,9 |
| deepset injection, AUROC | 98,2 | 98,5 |
| Banking77 accuracy: todas las opciones / 16 a la vez | 85,7 / 79,3 | 88,7 / 83,9 |
| MASSIVE unseen intents, accuracy | 92,7 | 93,2 |
| "None of these" en CLINC out-of-scope | 37,8% | 90,4% |
| Analítica: request type F1 / asks for a person / goal met | 79,5 / 89,6 / 87,9 | 82,0 / 91,6 / 89,5 |
| Claves nuevas de analítica v0.3, concordancia en conversaciones retenidas | 0,568 | 0,804 |

No se han publicado en la información disponible resultados de benchmarks comparativos con modelos de terceros; la model card incluye dos figuras (`assets/vs-models.png` y `assets/vs-specialists.png`) que comparan con otros modelos y con cinco especialistas, pero los valores numéricos de esas figuras no están disponibles en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 562.861.056 parámetros, en fp16 serían aproximadamente 1,1 GB de pesos y en int8 unos 0,56 GB. El autor indica que el archivo int8 corre en 4 núcleos de CPU con un pico de 963 MiB.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado explícitamente; por tamaño de pesos (≈0,56B) es previsible que quepa en GPUs de consumo con 4 GB o más, pero el dato no está publicado.
- Opciones de despliegue: transformers (con `arc_decide.py`), ONNX Runtime 1.23+ (con `arc_decide_onnx.py`, tokenizers y numpy), Text Embeddings Inference y endpoints compatibles según los tags del Hub.
- Latencia y throughput estimados: no disponibles; solo se indica ejecución en CPU con 4 núcleos y pico de 963 MiB para la variante int8.

## Comparativa con modelos similares

No se dispone de datos numéricos de modelos comparables en la información proporcionada. La model card menciona dos comparativas gráficas (frente a otros modelos y frente a cinco especialistas) sin valores en el texto. Como referencia estructural, el propio autor compara con su versión anterior arc53/arc-decide-0.4b-v0.2, cuyos resultados aparecen en la tabla de benchmarks. Cualquier comparación con modelos de terceros (cross-encoders de reranking, clasificadores de intención o detectores de inyección) requeriría datos no disponibles.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo probabilidades; no puede usarse como LLM.
- La model card recomienda usar las preguntas canónicas de `questions.json` de forma literal, porque cada nombre selecciona su mapa de calibración; preguntas reformuladas pueden degradar la calibración.
- En elecciones, la detección de "ninguna opción encaja" debe leerse de `fits` (todas por debajo de 0,5) y no añadiendo una opción comodín; un uso incorrecto puede dar falsos positivos.
- La verificación de grounding (`supported`) requiere una afirmación por llamada, lo que implica múltiples llamadas para respuestas largas.
- La lista completa de claves de analítica de conversaciones de v0.3 no está disponible en el extracto de la model card.
- No hay información sobre sesgos, tasas de alucinación (al ser clasificador, el riesgo se traslada a falsos positivos/negativos en las decisiones) ni sobre el número de tokens de entrenamiento.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar los términos del modelo base arc53/arc-decide-0.6b-v0.1.
- El repositorio ocupa 2,3 GB, aunque la variante ONNX int8 es mucho más ligera; hay que descargar solo `onnx/` si se usa el cliente ONNX.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Arc53/arc-decide-0.4b-v0.3
- Versión anterior: https://huggingface.co/arc53/arc-decide-0.4b-v0.2
- Modelo base: arc53/arc-decide-0.6b-v0.1 (sin URL directa en la información proporcionada)
- DocsGPT: https://github.com/arc53/DocsGPT
- Figuras de comparación: `assets/vs-models.png` y `assets/vs-specialists.png` (rutas relativas dentro del repositorio del modelo)
