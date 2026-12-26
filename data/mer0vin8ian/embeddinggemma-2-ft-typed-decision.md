# Mer0vin8ian/embeddinggemma-2-ft-typed-decision

## Resumen

EmbeddingGemma 2 · typed decisions es un ajuste fino del modelo de embeddings google/embeddinggemma-2 realizado por el usuario Mer0vin8ian. Convierte el encoder en un modelo de decisión tipada: dado el estado de un flujo de trabajo (traza de agente, ticket de soporte, factura, alerta de seguridad) y un esquema declarativo de preguntas, devuelve para cada pregunta una respuesta tipada y calibrada, junto con sus probabilidades por opción.

El modelo emplea una cabeza de decisión que puntúa el texto de cada opción contra la representación del estado y de la pregunta, de modo que el esquema es datos planos: se pueden renombrar opciones, redefinir descripciones o añadir preguntas nuevas sin reentrenar, aunque la fiabilidad decae en preguntas alejadas de los datos de entrenamiento. Soporta tres tipos de pregunta: `choice` (cadena), `score` (entero por nivel ordenado) y `noul` (booleano probabilístico yes/no).

Con 272 millones de parámetros totales, licencia Apache 2.0 y el backbone multilingüe de EmbeddingGemma 2, el modelo es relevante como alternativa compacta y autoalojada a pedirle una decisión estructurada a un LLM generativo en bucles de agentes, sistemas de observabilidad y enrutado de tickets, donde interesa una salida calibrada y de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (backbone google/embeddinggemma-2) con cabeza de decisión propietaria (`gemma_decision`, `custom_code`) |
| Parametros totales | 272.120.348 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en safetensors; el autor indica inferencia en `bfloat16` o `float32`) |
| Idiomas soportados | Inglés y multilingüe (el backbone es multilingüe; la cabeza se entrenó solo con esquemas en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 1,1 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre google/embeddinggemma-2, un encoder de frases de 272 millones de parámetros, y añade una cabeza de decisión registrada mediante código personalizado (`trust_remote_code=True`). La cabeza no actúa como un clasificador de etiquetas fijas: codifica el estado y cada pregunta con el mismo encoder y puntúa el texto de cada opción candidata, por lo que el esquema de criterios funciona como entrada en tiempo de inferencia. La API expone `decide(state, questions, workflow)`, `encode(texts)`, `collate(rows)` y la pasada estándar `model(**batch)`, que devuelve pérdida, logits, probabilidades y embeddings de texto.

El ajuste fino se realizó sobre el conjunto de datos LocalLLaMA/typed-decisions, con esquemas en inglés, y el autor declara resultados de evaluación (tag `eval-results`) sin detallar cifras en la información disponible. No hay datos publicados en la información manejada sobre volumen de tokens, composición del dataset ni uso de RLHF o DPO. La inferencia debe hacerse en `bfloat16` o `float32`: el autor advierte que `float16` provoca desbordamiento y valores NaN en EmbeddingGemma 2 sin lanzar error.

## Capacidades

- Decisión estructurada tipada en tres modalidades: `choice` (opción de una lista de claves), `score` (nivel entero ordenado con nivel esperado) y `noul` (booleano probabilístico).
- Salida calibrada con probabilidades por opción, confianza de la opción ganadora y serialización a JSON mediante `to_dict()`.
- Esquemas dinámicos como datos: renombrar opciones, editar descripciones o añadir preguntas sin reentrenar.
- Codificación de frases normalizada (`encode`) reutilizable para recuperación o similitud.
- Soporte de múltiples preguntas por estado en una sola llamada.
- Capacidad multilingüe heredada del backbone: acepta estados y esquemas en castellano y otras lenguas, con menor dureza y fiabilidad que en inglés.
- No dispone de generación de texto libre, razonamiento generativo, tool calling, visión ni audio: es un modelo de clasificación y extracción.

## Casos de uso

- Observabilidad de agentes: bloquear, marcar o revisar trazas de agentes autónomos en tiempo real. El modelo devuelve `continue / observe / human_review / stop` con confianza calibrada a partir de violaciones de restricciones y acciones irreversibles.
- Enrutado de tickets de soporte: clasificar cada ticket en colas (`billing`, `technical`, `escalation`) y, en la misma llamada, decidir si requiere revisión humana mediante una pregunta `noul`.
- Control de calidad en facturación: evaluar si una factura necesita aprobación manual y asignar un nivel de riesgo 0–3 a partir de importe, proveedor y anomalías en los metadatos.
- Triage de alertas de seguridad: puntuar la gravedad de una alerta (0–3) y seleccionar la acción automática (bloquear IP, escalar a analista, ignorar) con criterios ajustables sin reentrenar.
- Puerta de calidad en pipelines de datos: filtrar muestras por nivel de confianza antes de entrenar, usando preguntas `score` sobre ruido, toxicidad o duplicidad.
- Aprobación de publicaciones: decidir si un cambio de catálogo o una campaña de correo debe enviarse o revisarse, tal como muestra el ejemplo de la model card con descuentos indebidos.
- Clasificación multilingüe de peticiones ciudadanas: usar esquemas en castellano sobre el backbone multilingüe para ordenar solicitudes en categorías acordadas, aceptando probabilidades más suaves fuera del inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el tag `eval-results`, pero no incluye cifras comparativas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada en inferencia: unos 0,55 GB de pesos en `bfloat16` (272 M de parámetros), aproximadamente 2–3 GB con activaciones y batching de tamaño moderado; en `float32`, unos 1,1 GB de pesos.
- GPU recomendadas: RTX 4090, RTX 4080, L4 o A10G son suficientes; A100 y H100 quedan sobredimensionadas para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM en `bfloat16` (Ampere o posterior: RTX 30/40/50, RTX A2000, TESLA T4 no por carecer de `bfloat16` nativo).
- Precisión obligatoria: `bfloat16` o `float32`; debe evitarse `float16` por riesgo de NaN silencioso.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; al ser un modelo con código personalizado para `decide()`, vLLM y TGI no lo soportan de forma nativa; llama.cpp u Ollama sí podrían servir al backbone en GGUF, pero no la cabeza de decisión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma 2 · typed decisions | 272 M | No disponible | Decisiones tipadas y embeddings | Apache 2.0 | Hugging Face (`trust_remote_code`) |
| google/embeddinggemma-2 (base) | 272 M | No disponible | Embeddings de frases | Apache 2.0 | Hugging Face |
| encoders multilingües tipo E5 o BGE-M3 | Variable (0,1–0,6 B) | 512–8 K habitual | Embeddings y clasificación con cabezas entrenadas | MIT/Apache 2.0 | Hugging Face |
| LLM generativos con salida JSON | 7–70 B | 8 K–128 K | Clasificación por prompt | Variadas | Hugging Face |

La diferencia central frente a los encoders convencionales es que la cabeza de decisión no fija etiquetas: acepta el esquema como texto y produce probabilidades calibradas y tipadas sin reentrenar, frente a los LLM generativos, que ofrecen mayor flexibilidad y contexto pero requieren más VRAM y no aseguran calibración.

## Limitaciones y advertencias

- La cabeza se entrenó solo con esquemas en inglés: en castellano u otros idiomas las probabilidades son más blandas y la fiabilidad disminuye, aunque el backbone sea multilingüe.
- Las respuestas a preguntas alejadas de la distribución de LocalLLaMA/typed-decisions son menos fiables.
- Riesgo de alucinación bajo en el sentido generativo (no produce texto), pero puede superconfiar en opciones erróneas si el estado está mal estructurado o los criterios son ambiguos.
- Debe usarse `bfloat16` o `float32`; `float16` provoca NaN sin error, un riesgo importante en producción.
- La longitud máxima de contexto del encoder no está documentada en la información disponible; estados o esquemas muy largos pueden truncarse.
- Licencia Apache 2.0: uso comercial permitido con atribución y conservación del aviso; verificar las obligaciones derivadas del modelo base google/embeddinggemma-2.
- Requiere `trust_remote_code=True`: conviene auditar el código personalizado antes de desplegar en entornos cerrados.
- No dispone de generación textual ni de tool calling; su uso se restringe a clasificación, puntuación y decisiones estructuradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mer0vin8ian/embeddinggemma-2-ft-typed-decision
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Dataset de entrenamiento: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
