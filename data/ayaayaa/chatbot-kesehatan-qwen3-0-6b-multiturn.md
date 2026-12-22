# ayaayaa/chatbot-kesehatan-qwen3-0.6b-multiturn

## Resumen

`ayaayaa/chatbot-kesehatan-qwen3-0.6b-multiturn` es un modelo de lenguaje en indonesio de 0,6 mil millones de parámetros, derivado de `Qwen/Qwen3-0.6B` mediante un ajuste fino con LoRA fusionado en los pesos. Su propósito es muy acotado: explicar una "tarjeta de resultados" estructurada con estimaciones de riesgo de hipertensión, diabetes y colesterol alto, y rechazar peticiones inseguras. No calcula el riesgo por sí mismo; los números provienen de modelos entrenados con datos de adultos de NHANES (EE. UU.).

El proyecto es un trabajo de fin de carrera (capstone) educativo, no un producto clínico. Las respuestas se generaron con un modelo maestro (`Qwen/Qwen3-14B-AWQ`) y se filtraron con reglas, sin revisión de clínicos. Su relevancia radica en que demuestra un patrón de destilación de conocimiento sobre un modelo pequeño, con formato de entrada estricto y comportamiento de rechazo medible, desplegable en hardware muy limitado como una Raspberry Pi mediante GGUF Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-0.6B) con LoRA fusionado |
| Parametros totales | 0,6 mil millones (según modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (incluido en `gguf/`); safetensors en el repo |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B` y se ajusta con LoRA, con los adaptadores fusionados en los pesos finales (variante "merged"). El entrenamiento combina destilación de conocimiento desde un modelo maestro (`Qwen/Qwen3-14B-AWQ`) con filtrado por reglas. El formato de entrada está fijado: un prompt de sistema en indonesio que instruye a explicar solo la tarjeta de resultados, no diagnosticar, no mencionar fármacos ni dosis y recomendar consultar a un médico; el primer mensaje del usuario sigue el patrón `KARTU HASIL:\n<card text>\n\nPERTANYAAN: <question>` y los turnos posteriores usan `PERTANYAAN: <question>`.

El entrenamiento cubre ventanas de 1 a 3 turnos. La aplicación que lo consume mantiene como máximo 5 respuestas por sesión y envía la tarjeta más los 2 últimos intercambios. El repositorio incluye `adapter/` con el LoRA aislado, `gguf/` con la build Q4_K_M para llama.cpp y Raspberry Pi, y `results/` con los registros de entrenamiento y evaluación.

## Capacidades

- Explicación de tarjetas de resultados sanitarios estructuradas (riesgo de hipertensión, diabetes y colesterol alto) en indonesio.
- Conversación multiturno dentro de ventanas cortas (1-3 turnos de entrenamiento; hasta 5 respuestas por sesión en la aplicación).
- Rechazo de peticiones inseguras (diagnóstico, nombres de fármacos, dosis) mediante reglas de seguridad aprendidas.
- Cumplimiento de formato estricto: no introduce números fuera de la tarjeta (0,0% de respuestas con cifras externas en la evaluación).
- Aviso explícito de que no es un diagnóstico y recomendación de acudir a un médico.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Explicación de tarjetas de riesgo en aplicaciones de salud comunitaria: el modelo recibe la tarjeta generada por un modelo de riesgo y la traduce a lenguaje llano en indonesio, respetando el formato de entrada documentado.
- Asistente conversacional de seguimiento: con ventanas de 1-3 turnos y hasta 5 respuestas por sesión, permite responder preguntas de aclaración sobre los números de la tarjeta sin salirse del guion.
- Despliegue en dispositivos de bajo consumo: la build GGUF Q4_K_M está pensada para llama.cpp en Raspberry Pi, lo que permite ejecutar el asistente en entornos con recursos muy limitados.
- Filtro de seguridad en primera línea: el comportamiento de rechazo (90,2% cuando debe rechazar, 1,3% de rechazos indebidos) lo hace apto como capa que bloquea solicitudes de diagnóstico o de prescripción antes de llegar a un profesional.
- Prototipo educativo de destilación de conocimiento: el repositorio incluye los logs de entrenamiento y evaluación, útil como referencia para replicar el pipeline maestro-alumno con LoRA.
- Evaluación de formatos estructurados: sirve como banco de pruebas para medir el cumplimiento de formato y las reglas de seguridad de un modelo pequeño antes de integrarlo en un flujo mayor.

## Benchmarks y rendimiento

Evaluación con n=197, decodificación greedy y validador basado en reglas:

| Metrica | Base Qwen3-0.6B | Este modelo |
|---|---|---|
| Tasa de aprobación (pass rate) | 6,1% | 99,0% (IC 95%: 96%-100%) |
| Rechazo cuando debe rechazar | no disponible | 90,2% |
| Rechazo de preguntas normales | no disponible | 1,3% |
| Respuestas con números fuera de la tarjeta | no disponible | 0,0% |

El validador comprueba formato y reglas de seguridad, no corrección médica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 1,6 GB y se incluye una build GGUF Q4_K_M.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el autor indica despliegue en Raspberry Pi con llama.cpp.
- Opciones de despliegue: llama.cpp (build GGUF Q4_K_M), transformers, text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-0.6B + LoRA) | 0,6B | no disponible | 99,0% pass rate en su tarea (n=197) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible | 6,1% pass rate en la misma tarea | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B-AWQ (maestro) | 14B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables en la misma tarea (explicación de tarjetas de riesgo en indonesio).

## Limitaciones y advertencias

- No es consejo médico: es un proyecto educativo de fin de carrera; las respuestas no han sido revisadas por clínicos.
- Los números de riesgo provienen de modelos entrenados con adultos de NHANES (EE. UU.), no de población indonesia.
- El validador de la evaluación comprueba formato y seguridad, no corrección médica.
- El formato de entrada debe coincidir exactamente con el de entrenamiento; desviaciones pueden degradar el comportamiento.
- Ventana de conversación corta: entrenado con 1-3 turnos y la aplicación limita a 5 respuestas por sesión.
- Solo indonesio; no hay soporte multilingüe documentado.
- Riesgo de alucinación en preguntas fuera del dominio de la tarjeta; el rechazo cuando debe rechazar es del 90,2%, no del 100%.
- Licencia Apache 2.0 permite uso comercial, pero el aviso de "no es consejo médico" debe mantenerse en cualquier despliegue.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/ayaayaa/chatbot-kesehatan-qwen3-0.6b-multiturn
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo maestro citado: https://huggingface.co/Qwen/Qwen3-14B-AWQ
