# kristofferkjeldby/Danla-1.7B-v0.9-RAG

## Resumen

Danla-1.7B-v0.9-RAG es un modelo de lenguaje compacto de 1.720.574.976 parámetros (aproximadamente 1,7 mil millones) especializado en danés, desarrollado por kristofferkjeldby. Se trata de la variante orientada a generación aumentada por recuperación (RAG) del modelo base Danla-1.7B-v0.9, que a su vez deriva de Qwen3-1.7B-Base. El modelo está afinado sobre una mezcla de datos de respuesta a preguntas con pasajes recuperados (pasaje + pregunta → respuesta extraída del pasaje) y datos conversacionales en danés.

Su relevancia radica en que ofrece respuestas fieles al pasaje recuperado con una tasa de alucinación inferior a la del modelo base, manteniendo un tamaño reducido que permite su despliegue en hardware modesto. Es un modelo pre-lanzamiento (v0.9) con licencia Apache 2.0, publicado en Hugging Face con formato safetensors y pensado para integrarse en pipelines de recuperación sobre corpus en danés, como la Wikipedia danesa que alimenta la demo asociada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B-Base) |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; el repo ocupa 10,3 GB) |
| Idiomas soportados | Danés (da) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3-1.7B-Base, un transformer denso de aproximadamente 1,7 mil millones de parámetros. Sobre esta base se aplica un ajuste fino que combina dos fuentes de datos: por un lado, pares de pregunta-respuesta anclados a un pasaje recuperado (el modelo aprende a responder únicamente a partir del texto proporcionado); por otro, datos conversacionales en danés para mantener la capacidad de diálogo casual. Todos los datos añadidos son sintéticos o de licencia abierta, según indica el autor.

El formato de prompt para consultas ancladas sigue el esquema de comprensión lectora dentro de ChatML: se presenta el pasaje bajo la etiqueta "Tekst:" y la pregunta bajo "Spørgsmål:", pidiendo una respuesta breve basada en el texto. Los turnos sin recuperación se envían como mensajes de usuario convencionales. El ajuste busca reducir la alucinación cuando existe un pasaje de apoyo, a costa de sacrificar parte del formato zero-shot en tareas generales.

## Capacidades

- Generación de texto en danés con enfoque conversacional.
- Respuesta a preguntas anclada a pasajes recuperados (RAG): extrae hechos del contexto proporcionado.
- Reducción de alucinación cuando se dispone de un pasaje relevante.
- Conversación multi-turno en danés mediante formato ChatML.
- Modo casual sin recuperación (mensajes de usuario simples).
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Atención al cliente en danés sobre base documental: integrado en un pipeline RAG que recupera fragmentos de la documentación de producto y los pasa al modelo con el formato "Tekst/Spørgsmål", el modelo responde citando el pasaje y reduce las respuestas inventadas.
- Búsqueda de respuestas sobre Wikipedia danesa: es el escenario de la demo oficial; se recuperan artículos relevantes y el modelo sintetiza una respuesta breve y fiel al texto recuperado.
- Sistemas internos de consulta sobre normativa o manuales en danés: el modelo extrae la respuesta del fragmento recuperado, con un umbral de relevancia que activa un fallback sin contexto si la recuperación es débil.
- Asistentes conversacionales de dominio acotado: los turnos casuales se envían como mensajes de usuario, permitiendo diálogo multi-turno en danés dentro de un chatbot especializado.
- Generación de resúmenes anclados a documentos: dado un pasaje recuperado, el modelo produce respuestas concisas basadas en el texto, útil para resúmenes de fichas o artículos.
- Prototipado de pipelines RAG en entornos con recursos limitados: su tamaño de 1,7B permite iterar rápidamente en GPU de consumo antes de escalar a modelos mayores.
- Evaluación de calidad de recuperación: comparando respuestas ancladas frente a respuestas sin contexto se puede medir si el retriever aporta pasajes útiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,7B parámetros en fp16 rondaría los 3,5 GB de pesos, y en cuantizaciones de 4 bits aproximadamente 1 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas en la información disponible; por tamaño, el modelo es apto para GPU de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4-8 GB de VRAM según cuantización (no confirmado por el autor).
- Opciones de despliegue: no se documentan en la información disponible; el repo publica safetensors y el autor referencia una implementación en el Space (app.py) con recuperación, umbral de relevancia y decodificación.
- Latencia y throughput estimados: no disponibles.
- Ajustes de decodificación recomendados: temperature 0.4, min_p 0.05 y repetition_penalty 1.05 (en generation_config.json); para respuestas ancladas, bajar la temperatura a 0.2. No usar repetition_penalty fuerte (p. ej. 1.2) con pasaje en el prompt; si el stack lo permite, frequency penalty aditiva de ~0.4 solo sobre tokens generados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Danla-1.7B-v0.9-RAG | 1,72B | No disponible | RAG en danés | Apache 2.0 | Hugging Face |
| Danla-1.7B-v0.9 | No disponible | No disponible | Chat danés general | No disponible en la información | Hugging Face |
| Qwen3-1.7B-Base | ~1,7B | No disponible | Base multilingüe | Apache 2.0 (heredada) | Hugging Face |

El modelo base Danla-1.7B-v0.9 es la alternativa directa para chat general sin recuperación y para uso en benchmarks, ya que el ajuste RAG sacrifica parte del formato zero-shot. Qwen3-1.7B-Base es el origen arquitectónico y comparte licencia Apache 2.0, pero no está especializado en danés ni en respuestas ancladas a pasajes.

## Limitaciones y advertencias

- Las respuestas dependen de la calidad del pasaje recuperado; con una recuperación débil el modelo sigue alucinando.
- La aritmética y el razonamiento multi-paso son poco fiables a 1,7B.
- Enfoque exclusivamente en danés; otros idiomas no están ajustados.
- v0.9 es un pre-lanzamiento: los pesos y la model card pueden cambiar antes de v1.0.
- No usar repetition_penalty fuerte con un pasaje en el prompt: penaliza la cita de la fuente y provoca invención de sustitutos.
- Licencia Apache 2.0 heredada de Qwen3-1.7B-Base; los datos añadidos son sintéticos o de licencia abierta.
- No se documentan sesgos específicos en la información disponible.
- No se documenta la longitud de contexto soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kristofferkjeldby/Danla-1.7B-v0.9-RAG
- Modelo base Danla-1.7B-v0.9: https://huggingface.co/kristofferkjeldby/Danla-1.7B-v0.9
- Demo Space: https://huggingface.co/spaces/kristofferkjeldby/Danla-1.7B-v0.9
- Implementación de referencia (app.py): https://huggingface.co/spaces/kristofferkjeldby/Danla-1.7B-v0.9/blob/main/app.py
