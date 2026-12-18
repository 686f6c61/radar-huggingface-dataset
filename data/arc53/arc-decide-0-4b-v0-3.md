# Arc53/arc-decide-0.4b-v0.3

## Resumen

arc-decide-0.4b-v0.3 es un modelo de clasificación y decisión desarrollado por Arc53, el equipo detrás de DocsGPT. Con 562.861.056 parámetros (aproximadamente 0,56 B según el Hub, aunque la model card lo denomina "0.41B"), su propósito no es generar texto, sino devolver probabilidades calibradas para las pequeñas decisiones que una aplicación RAG o un agente debe tomar en cada petición: relevancia de un fragmento, riesgo de inyección de prompt, detección de alucinación, clasificación de intención, selección de herramientas, enrutado por nivel de modelo, etc.

Deriva del modelo base arc53/arc-decide-0.6b-v0.1 y se distribuye en formatos safetensors y ONNX, con licencia MIT. Su principal atractivo es de eficiencia: la versión int8 se ejecuta en 4 núcleos de CPU con un pico de memoria de 963 MiB, lo que permite integrar decisiones calibradas en pipelines de producción sin depender de GPU ni de un LLM generativo.

La versión v0.3 añade elecciones sobre un número arbitrario de opciones (una opción por pasada), nuevas familias de decisiones (ramas de workflow, carga de herramientas, etiquetas personalizadas, políticas, memoria, riesgo de acciones, analítica de conversación) y mapas de calibración por pregunta y por número de opciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tag `qwen3`), orientado a clasificación con cabezas de decisión |
| Parametros totales | 562.861.056 (metadatos del Hub); la model card indica "0.41B" |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ONNX); safetensors en precisión nativa |
| Idiomas soportados | en, sl, es, zh, ru, de, fr, pt, ar, ja |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en la familia Qwen3 (tag `qwen3` del Hub) y se utiliza como encoder de estados (texto o JSON) sobre el que se aplican preguntas tipadas: `noul` (sí/no, probabilidad de "sí"), `choice` (una entre dos o más opciones) y `score` (rúbrica de 3, 4 o 5 niveles). En una sola pasada hacia delante sobre el estado se responden todas las preguntas asociadas, sin generar texto, y se devuelven probabilidades calibradas. Para las preguntas de tipo `choice`, cada opción se procesa en su propia pasada, de modo que no hay límite en el número de opciones, el orden no altera el resultado y cada opción obtiene su propia probabilidad de encaje (`fits`), permitiendo detectar cuándo ninguna opción es adecuada.

El ajuste fino parte de arc53/arc-decide-0.6b-v0.1. La model card menciona que los estados largos se ajustan (se acorta el pasaje y se conserva la consulta) en lugar de truncarse, y que se aplica un mapa de calibración por pregunta, por familia en preguntas por ítem y por número de opciones en elecciones. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de relevancia y grading de pasajes para recuperación (preguntas `relevant`, `grade`).
- Guardrails: detección de inyección de prompt (`injection`) y severidad (`severity`).
- Grounding: comprobación de si una afirmación está respaldada por una fuente (`supported`).
- Enrutado de peticiones: `needs_retrieval`, `needs_clarification`, `complexity`, `route`, `reasoning_effort`, `model_tier`, `needs_code`, `needs_math`, `long_output`, `creative`.
- Ramas de workflow (`branch`) y clasificación de respuestas candidatas (`classify`).
- Selección de herramientas (`needs_tool`, `load_tool:<tool>`, `load_group:<server>`).
- Etiquetado personalizado (`tag`, `tag:<slug>`), clasificación de tema (`topic`).
- Comprobaciones de política, memoria (`memory_worthy`) y riesgo de acción (`action_risk`).
- Tareas documentales: `doc_task`, `deliverable`, `revision_reason`, `placeholders`, `cites_sources`.
- Detección de mensajes independientes (`standalone`).
- Analítica de conversación: `answer_status`, `unanswered_reason`, `reaction`, `frustrated`, `asks_human`, `sentiment`, `request_type` y otras claves.
- Elecciones sobre cualquier número de opciones con probabilidad de encaje por opción.
- Multilingüe en 10 idiomas (en, sl, es, zh, ru, de, fr, pt, ar, ja).
- No genera texto; no es un modelo de chat ni de razonamiento generativo.

## Casos de uso

- Reranking en pipelines RAG: dado un par consulta-pasaje, el modelo devuelve la probabilidad de relevancia (`relevant`) para reordenar candidatos antes de pasarlos al LLM generador, con nDCG@10 de 92,0 en el conjunto nativo de DocsGPT y 38,8 en MS MARCO.
- Guardrails de entrada: clasificar cada mensaje de usuario con `injection` y `severity` para bloquear intentos de inyección de prompt antes de que lleguen al modelo principal (AUROC de 98,5 en deepset injection).
- Verificación de grounding: comprobar con `supported` si cada afirmación de una respuesta generada está respaldada por la fuente recuperada, como paso de post-procesado para reducir alucinaciones.
- Enrutado de peticiones en aplicaciones de agentes: decidir con `route`, `needs_retrieval`, `complexity`, `reasoning_effort` y `model_tier` qué modelo, nivel de esfuerzo o flujo debe atender cada mensaje, optimizando coste y latencia.
- Clasificación de intención en atención al cliente: usar `choice` sobre las categorías definidas (facturación, envíos, cuenta) con detección de "ninguna encaja" mediante `fits`; la model card reporta 88,7 % de precisión en Banking77 con todas las opciones y 83,9 % con 16 a la vez.
- Selección dinámica de herramientas y servidores MCP: con `needs_tool`, `load_tool:<tool>` y `load_group:<server>` cargar solo las herramientas relevantes para cada turno en lugar de exponer todo el catálogo al LLM.
- Analítica de conversaciones: extraer `sentiment`, `frustrated`, `asks_human`, `request_type` y `answer_status` de transcripciones para medir calidad de soporte y detectar escalados (F1 de 82,0 en tipo de petición y 91,6 en "pide una persona" según la model card).
- Ramas condicionales en workflows: usar `branch` y `classify` como nodos de decisión deterministas dentro de flujos automatizados, con calibración por pregunta.
- Despliegue en CPU de bajo coste: la versión int8 en ONNX corre en 4 núcleos con un pico de 963 MiB, adecuada para servicios de decisión junto al servidor de aplicación sin GPU dedicada.

## Benchmarks y rendimiento

Resultados reportados en la model card (comparación v0.2 frente a v0.3):

| Benchmark | v0.2 | v0.3 |
|---|---|---|
| DocsGPT-native relevance, nDCG@10 | 91,6 | 92,0 |
| MS MARCO, nDCG@10 | 37,3 | 38,8 |
| MIRACL es / ru, nDCG@10 | 57,9 / 71,6 | 58,8 / 73,1 |
| BoolQ, AUROC | 90,1 | 90,9 |
| deepset injection, AUROC | 98,2 | 98,5 |
| Banking77 accuracy: todas las opciones / 16 a la vez | 85,7 / 79,3 | 88,7 / 83,9 |
| MASSIVE unseen intents, accuracy | 92,7 | 93,2 |
| "None of these" detectado en CLINC out-of-scope | 37,8 % | 90,4 % |
| Analítica en conversaciones realistas: request type F1 / asks for a person / goal met | 79,5 / 89,6 / 87,9 | 82,0 / 91,6 / 89,5 |
| Claves de analítica v0.3, acuerdo en conversaciones held-out | 0,568 | 0,804 |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a un modelo de clasificación sin generación de texto.

## Requisitos de hardware

- VRAM/RAM estimada: la versión int8 en ONNX se ejecuta en 4 núcleos de CPU con un pico de 963 MiB. La versión safetensors en precisión nativa requiere aproximadamente 1,1-2,3 GB de memoria (el repositorio completo ocupa 2,3 GB, incluyendo ONNX).
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU. Cualquier GPU con más de 2 GB de VRAM puede ejecutar la versión safetensors sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superior) y también en CPU sin GPU.
- Opciones de despliegue: transformers (con el módulo `arc_decide.py` incluido en el repositorio), onnxruntime 1.23+ con `arc_decide_onnx.py`, text-embeddings-inference (tag `text-embeddings-inference`) y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles de forma numérica; la model card solo indica que la inferencia int8 se ejecuta en 4 núcleos de CPU con pico de 963 MiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arc-decide-0.4b-v0.3 | 562.861.056 | No disponible | Clasificación y decisión calibrada (reranking, guardrails, routing) | MIT | Hugging Face (safetensors, ONNX) |
| arc-decide-0.4b-v0.2 | No disponible | No disponible | Igual, versión anterior | MIT | Hugging Face |
| arc-decide-0.6b-v0.1 | No disponible | No disponible | Modelo base del que deriva | MIT | Hugging Face |

La model card incluye gráficas comparativas ("One model vs five specialists" y "Same questions, same held-out sets"), pero no se dispone en la información proporcionada de los modelos especialistas concretos con los que se compara ni de sus cifras. No se han identificado en la información disponible otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo probabilidades. No debe usarse como LLM ni como chatbot.
- La detección de "ninguna opción encaja" debe leerse del campo `fits` (umbral 0,5), no añadiendo una opción comodín; la model card lo advierte explícitamente.
- Se recomienda usar las preguntas canónicas de `questions.json` textualmente, porque la calibración está asociada al nombre exacto de cada pregunta; preguntas reformuladas pueden degradar la calibración.
- Los estados largos se ajustan (se acorta el pasaje y se conserva la consulta), lo que puede perder información relevante en documentos muy extensos.
- Los resultados en MS MARCO (nDCG@10 de 38,8) son notablemente inferiores a los del conjunto nativo de DocsGPT (92,0), lo que sugiere un rendimiento dependiente del dominio.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades calibradas pueden estar mal calibradas fuera de las distribuciones de entrenamiento; la model card no detalla los conjuntos de calibración.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento.
- Licencia MIT: permite uso comercial sin restricciones, pero sin garantía.
- El modelo tiene un número muy bajo de descargas (36) y likes (1) en el momento de la consulta, lo que indica una adopción limitada y menos validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arc53/arc-decide-0.4b-v0.3
- Versión anterior: https://huggingface.co/arc53/arc-decide-0.4b-v0.2
- Modelo base: https://huggingface.co/arc53/arc-decide-0.6b-v0.1
- Repositorio DocsGPT: https://github.com/arc53/DocsGPT
