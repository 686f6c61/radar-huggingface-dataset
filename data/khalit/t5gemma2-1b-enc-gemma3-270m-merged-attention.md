# khalit/t5gemma2-1b-enc-gemma3-270m-merged-attention

## Resumen

T5Gemma 2 1B encoder + Gemma 3 270M merged attention es un modelo encoder-decoder experimental desarrollado por el usuario khalit que combina un encoder de T5Gemma 2 1B-1B (Google) con un decoder Gemma 3 270M (Google) mediante un mecanismo de atención fusionada. El objetivo es evaluar si un modelo decoder-only puede beneficiarse de un encoder bidireccional preentrenado con el que nunca fue entrenado, en tareas de entrada larga y salida corta. El modelo resultante tiene 1.270 millones de parámetros y está especializado en responder preguntas sobre transcripciones de conversaciones (call centers, reuniones, visitas clínicas, pódcasts).

La innovación principal es la "merged attention": en cada capa del decoder, la atención propia del decoder también lee los vectores de salida del encoder, proyectados al ancho del decoder mediante una capa lineal inicializada con un ajuste de regresión ridge. Esto evita añadir nuevos pesos de atención y permite reutilizar el decoder tal cual. El entrenamiento se realizó en dos fases: una de adaptación con 131.426 documentos de texto no etiquetado (unos 446 millones de tokens) y otra de ajuste fino supervisado durante una época.

Es relevante porque forma parte del proyecto encoder-decoder-vs-decoder-only, que compara empíricamente arquitecturas encoder-decoder frente a decoder-only en tareas de razonamiento sobre entradas largas. El modelo supera a Gemma 3 1B ajustado con los mismos datos en la tarea de transcripciones, con menos parámetros (1,27B frente a 1B del decoder base, pero con encoder adicional). Su uso está restringido a investigación por las licencias de los corpus de adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder híbrido: encoder T5Gemma 2 1B + decoder Gemma 3 270M con merged attention |
| Parametros totales | 1,27B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16.384 tokens en entrenamiento (secuencias de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma Terms of Use (modelo derivado de Gemma; uso restringido, ver sección 3.2 y política de uso prohibido) |
| Formato de pesos | Safetensors (repo de 2,6 GB); requiere código propio del repositorio para cargar |

## Arquitectura y entrenamiento

El modelo combina un encoder T5Gemma 2 1B-1B con atención bidireccional y un decoder Gemma 3 270M con atención causal. La conexión entre ambos se realiza mediante merged attention: en cada capa del decoder, la atención propia del decoder también consulta los vectores de salida del encoder, mapeados al ancho del decoder por una capa lineal inicializada mediante un ajuste de regresión ridge. No se añaden nuevos pesos de atención; el decoder conserva su estructura original. La arquitectura está definida en el repositorio de GitHub, no en transformers, por lo que es necesario cargar el código del proyecto para instanciar el modelo.

El entrenamiento tuvo dos fases. Primero, una fase de adaptación con 131.426 documentos de texto no etiquetado (CallCenterEN, SPoRC, MeetingBank, CourtListener; aproximadamente 446 millones de tokens), donde el encoder lee un prefijo y el decoder predice la continuación. Después, un ajuste fino supervisado durante una época sobre pares (transcripción, pregunta) etiquetados por LLMs (un modelo local open-weight para preguntas generales y Claude Sonnet para preguntas de eventos raros sobre vulnerabilidad, quejas e insatisfacción). Se entrenaron todos los parámetros con AdamW de 8 bits, learning rate 1e-5, lotes de 32 secuencias de hasta 16.384 tokens, en paralelo de datos sobre dos RTX 5090. La configuración exacta está en train_config.json.

## Capacidades

- Generación de respuestas estructuradas en formato JSON con los campos evidence (números de línea), answer (opción elegida) y summary (resumen textual).
- Razonamiento sobre transcripciones largas de conversaciones con líneas numeradas (call centers, reuniones, visitas clínicas, pódcasts).
- Selección de evidencia: identifica las líneas concretas del transcript que sustentan la respuesta.
- Comprensión de preguntas con opciones de respuesta definidas (formato de elección múltiple).
- Procesamiento de entradas largas gracias al encoder bidireccional y a secuencias de entrenamiento de hasta 16.384 tokens.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- No es un modelo de chat: solo funciona en el formato de tarea específico para el que fue entrenado.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de calidad en call centers: el modelo lee transcripciones de llamadas con líneas numeradas y responde preguntas sobre cumplimiento, satisfacción o resolución, señalando las líneas de evidencia. Adecuado por su entrenamiento específico en AppTek call-centre dialogues y su capacidad de citar evidencia.
- Resumen de reuniones con preguntas dirigidas: a partir de transcripciones de MeetingBank, el modelo puede responder preguntas concretas sobre decisiones tomadas o temas tratados, indicando las líneas relevantes. Útil para actas automáticas.
- Documentación clínica: sobre visitas clínicas de ACI-Bench, permite extraer información estructurada (síntomas, diagnósticos, recomendaciones) con evidencia textual, facilitando la revisión por parte de profesionales.
- Análisis de pódcasts: con episodios de SPoRC, el modelo responde preguntas sobre el contenido y localiza los fragmentos relevantes, útil para generación de notas de programa o índices temáticos.
- Investigación en arquitecturas encoder-decoder: sirve como punto de comparación reproducible frente a modelos decoder-only en tareas de entrada larga y salida corta, con código y datos públicos.
- Evaluación de técnicas de fusión de atención: el mecanismo de merged attention con inicialización por regresión ridge puede replicarse o adaptarse a otros pares encoder-decoder, sirviendo de base para experimentos académicos.
- Detección de eventos raros en conversaciones: aunque el modelo público solo cubre preguntas generales, la arquitectura puede ajustarse para identificar quejas, vulnerabilidad o insatisfacción en transcripciones, con la salvedad de que esa parte del dataset no es pública.

## Benchmarks y rendimiento

Resultados en el split de test limpio de khalit/transcript-qa, evaluados con su score.py. Una sola semilla. Las puntuaciones son acuerdo con el etiquetador LLM del dataset, no precisión contra etiquetas humanas.

| Modelo | Preguntas entrenadas | Preguntas held-out sin gemelo | Evidencia |
|---|---|---|---|
| Este modelo (1,27B) | 0,795 | 0,590 | 0,696 |
| Línea base (respuesta mayoritaria, sin evidencia) | 0,553 | 0,582 | 0,204 |
| Gemma 3 1B ajustado con los mismos datos | 0,735 | 0,488 | 0,624 |

El modelo supera a Gemma 3 1B ajustado en las tres métricas con 1,27B parámetros. El autor advierte que diferencias de 0,01 a 0,05 entre modelos podrían moverse con una segunda semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 2,6 GB en safetensors, lo que sugiere que los pesos en precisión original (probablemente bf16) ocupan aproximadamente ese espacio; se necesitan al menos 3-4 GB de VRAM para cargar el modelo, más memoria para activaciones y contexto largo (hasta 16.384 tokens).
- GPU recomendadas: el entrenamiento se realizó en dos RTX 5090, por lo que una RTX 5090 es suficiente para inferencia. También cabe en RTX 4090, A100, H100 y GPUs consumer con al menos 8 GB de VRAM.
- Cabe en GPU consumer: sí, en RTX 3090, 4090, 5090 y similares con 8 GB o más.
- Opciones de despliegue: el modelo requiere el código del repositorio (no está integrado en transformers ni en vLLM, llama.cpp u Ollama de forma nativa). El flujo documentado es clonar el repo, instalar dependencias con uv, descargar pesos y datos, y ejecutar src.train.generate con el backend merged.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en transcript-qa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 1,27B | 16.384 tokens (entrenamiento) | 0,795 / 0,590 / 0,696 | Gemma Terms (research-only por corpus) | Hugging Face + GitHub |
| Gemma 3 1B ajustado | 1B | No disponible | 0,735 / 0,488 / 0,624 | Gemma Terms | No disponible como checkpoint público específico |
| T5Gemma 2 1B-1B (base) | 1B | No disponible | No evaluado en esta tarea | Gemma Terms | Hugging Face (google/t5gemma-2-1b-1b) |
| Gemma 3 270M (base) | 270M | No disponible | No evaluado en esta tarea | Gemma Terms | Hugging Face (google/gemma-3-270m) |

## Limitaciones y advertencias

- Solo inglés y solo el formato de tarea específico (transcripción con líneas numeradas + pregunta con opciones). No es un modelo de chat ni de propósito general.
- Entrenado y evaluado contra etiquetas generadas por LLMs, por lo que hereda los errores de los etiquetadores (modelo local open-weight y Claude Sonnet).
- Una sola semilla de entrenamiento; no se proporcionan intervalos de confianza. Diferencias de 0,01 a 0,05 podrían no ser significativas.
- El corpus de adaptación incluye datos con licencias no comerciales o solo para investigación (CallCenterEN CC BY-NC 4.0, MeetingBank CC BY-NC-SA 4.0, SPoRC research use), por lo que el modelo debe tratarse como research-only.
- La licencia Gemma Terms of Use impone restricciones de uso en la sección 3.2 y la Gemma Prohibited Use Policy; es un modelo derivado de Gemma.
- Requiere aceptar los términos de Gemma en Hugging Face para los modelos base y cargar el código del repositorio en un commit concreto (25daddb); no funciona con transformers estándar.
- Riesgo de alucinación en la selección de evidencia y en el resumen, especialmente fuera del dominio de transcripciones de conversación.
- No se han documentado sesgos específicos más allá de los inherentes a los datos de conversaciones (call centers, reuniones, clínica, pódcasts) y a los etiquetadores LLM.
- Contexto máximo de entrenamiento de 16.384 tokens; entradas más largas podrían degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khalit/t5gemma2-1b-enc-gemma3-270m-merged-attention
- Dataset transcript-qa: https://huggingface.co/datasets/khalit/transcript-qa
- Repositorio del proyecto: https://github.com/khalit7/encoder-decoder-vs-decoder-only (commit 25daddb)
- Modelo base encoder: https://huggingface.co/google/t5gemma-2-1b-1b
- Modelo base decoder: https://huggingface.co/google/gemma-3-270m
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/
