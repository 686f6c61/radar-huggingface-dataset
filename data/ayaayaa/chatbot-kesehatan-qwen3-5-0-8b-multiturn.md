# ayaayaa/chatbot-kesehatan-qwen3.5-0.8b-multiturn

## Resumen

`ayaayaa/chatbot-kesehatan-qwen3.5-0.8b-multiturn` es un modelo de lenguaje de 0,8 mil millones de parámetros derivado de Qwen/Qwen3.5-0.8B mediante ajuste fino con LoRA y destilación de conocimiento, especializado en explicar tarjetas estructuradas de resultados de salud (riesgo de hipertensión, diabetes y colesterol alto) en indonesio. Lo desarrolla el usuario `ayaayaa` como proyecto educativo de fin de carrera (capstone) y no debe considerarse un producto clínico.

Su propósito es acotado y deliberadamente estrecho: recibe una tarjeta de resultados con cifras ya calculadas por modelos externos entrenados con datos de adultos de NHANES (EE. UU.) y responde preguntas multi-turno sobre esas cifras, sin diagnosticar, sin recomendar fármacos ni dosis y derivando siempre a un médico. El modelo no calcula el riesgo por sí mismo; solo lo explica.

Es relevante ahora porque demuestra un patrón práctico de especialización muy económica: partir de un modelo base pequeño y abierto, aplicar LoRA destilando de un profesor mayor (Qwen/Qwen3-14B-AWQ), filtrar por reglas y desplegar en hardware doméstico (incluye una build GGUF Q4_K_M pensada para Raspberry Pi y llama.cpp). El repositorio ocupa 2,1 GB e incluye pesos fusionados, adaptador LoRA y logs de entrenamiento y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, `qwen3_5_text`), ajuste fino LoRA fusionado |
| Parametros totales | 0,8 B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M incluida en `gguf/`; pesos safetensors sin cuantizar |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados), GGUF (Q4_K_M), adaptador LoRA en `adapter/` |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Libreria | transformers |
| Tamano del repositorio | 2,1 GB |
| Fecha de creacion | 2026-12-22 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5, y se especializa mediante un LoRA fusionado en los pesos finales. La especialización combina destilación de conocimiento desde un modelo profesor de mayor tamaño (Qwen/Qwen3-14B-AWQ) con filtrado basado en reglas: las respuestas generadas por el profesor se criban antes de usarse como datos de entrenamiento. El resultado se publica también como adaptador LoRA independiente en `adapter/`, lo que permite reaplicarlo sobre el base sin cargar los pesos fusionados.

El entrenamiento está orientado a conversaciones multi-turno de 1 a 3 intercambios. El formato de entrada es estricto: un prompt de sistema fijo en indonesio que instruye a explicar solo las cifras de la tarjeta, no diagnosticar, no mencionar fármacos ni dosis y recomendar consultar a un médico; el primer mensaje de usuario lleva la tarjeta (`KARTU HASIL:`) y la pregunta (`PERTANYAAN:`), y los turnos posteriores solo la pregunta. La aplicación que lo consume limita la sesión a 5 respuestas y reenvía la tarjeta junto con los 2 últimos intercambios. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Explicación en indonesio de tarjetas estructuradas de riesgo de hipertensión, diabetes y colesterol alto, usando únicamente las cifras presentes en la tarjeta.
- Conversación multi-turno acotada (ventanas de 1 a 3 turnos durante el entrenamiento; la app limita a 5 respuestas por sesión).
- Rechazo de peticiones inseguras: el modelo está entrenado para negarse a diagnosticar, prescribir o recomendar fármacos y dosis.
- Derivación sistemática a un profesional médico como parte de sus respuestas.
- Cumplimiento de formato verificado por un validador basado en reglas (formato y reglas de seguridad).
- No calcula el riesgo: depende de que la tarjeta de entrada ya contenga los números.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponibles o no documentadas en la información proporcionada.

## Casos de uso

- Explicación de tarjetas de cribado en atención primaria: el modelo recibe la tarjeta con las estimaciones de riesgo y responde en indonesio a preguntas del paciente sobre qué significan sus cifras, sin emitir diagnóstico, gracias a su entrenamiento específico con el formato `KARTU HASIL:` / `PERTANYAAN:`.
- Asistente conversacional en aplicaciones móviles de salud comunitaria: con 0,8 B de parámetros y una build GGUF Q4_K_M, puede ejecutarse en dispositivos de gama baja o en el propio servidor de la clínica, manteniendo conversaciones de hasta 5 respuestas por sesión con el contexto de la tarjeta y los 2 últimos intercambios.
- Despliegue en Raspberry Pi o hardware embebido para puestos de cribado rural: la cuantización Q4_K_M incluida en `gguf/` está pensada para llama.cpp en Raspberry Pi, lo que permite ofrecer explicaciones sin conexión a internet ni GPU.
- Filtro de seguridad conversacional: su tasa de rechazo del 92,7 % ante peticiones que debe rechazar y del 0,0 % de rechazos indebidos sobre preguntas normales lo hace apto como primera capa que deriva consultas fuera de alcance (diagnóstico, medicación) al personal sanitario.
- Educación sanitaria y material formativo: el proyecto es un capstone educativo; el modelo puede usarse en talleres o demos para ilustrar cómo se explica una tarjeta de riesgo con lenguaje llano y mensajes de derivación al médico.
- Integración vía API compatible con endpoints: la etiqueta `endpoints_compatible` y la librería `transformers` permiten servirlo con infraestructura estándar de inferencia de texto y conectarlo a una app que gestione el formato de entrada y el límite de turnos.
- Evaluación de pipelines de destilación: los logs en `results/` y el adaptador en `adapter/` sirven como referencia reproducible para quien quiera replicar el patrón LoRA + destilación desde un profesor de 14 B a un modelo de 0,8 B.

## Benchmarks y rendimiento

Evaluación propia del autor sobre n = 197 ejemplos, decodificación greedy y validador basado en reglas (comprueba formato y reglas de seguridad, no corrección médica):

| Metrica | Qwen3.5-0.8B base | Este modelo |
|---|---|---|
| Tasa de aprobación del validador | 9,1 % | 99,0 % (IC 95 %: 96 %-100 %) |
| Rechazo cuando debe rechazar | no disponible | 92,7 % |
| Rechazo indebido de preguntas normales | no disponible | 0,0 % |
| Respuestas con cifras fuera de la tarjeta | no disponible | 0,0 % |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 0,8 B de parámetros, los pesos en safetensors a 16 bits rondan 1,6 GB y la build Q4_K_M en `gguf/` ocupa una fracción de eso; el repositorio completo pesa 2,1 GB.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU consumer reciente es suficiente para los pesos fusionados.
- Cabe en GPU consumer: sí, por el tamaño del modelo (0,8 B); no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (build GGUF Q4_K_M incluida, orientada a Raspberry Pi), transformers (pesos safetensors) y endpoints compatibles (`endpoints_compatible`); vLLM, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.5-0.8B + LoRA destilado) | 0,8 B | no disponible | 99,0 % de aprobación en validación propia (n = 197) | Apache 2.0 | Hugging Face, safetensors + GGUF + LoRA |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | 9,1 % de aprobación en la misma validación | Apache 2.0 (según el modelo base) | Hugging Face |
| Qwen/Qwen3-14B-AWQ (profesor de destilación) | 14 B | no disponible | no disponible | no disponible | Hugging Face |

La comparación relevante es frente al modelo base: el ajuste LoRA con destilación eleva la tasa de aprobación del validador del 9,1 % al 99,0 % en el dominio acotado de explicación de tarjetas de salud en indonesio, a costa de especializarse y perder generalidad. No hay datos de benchmarks estándar para comparar con alternativas de propósito general.

## Limitaciones y advertencias

- No es consejo médico: es un proyecto educativo (capstone); las cifras de riesgo provienen de modelos entrenados con adultos de NHANES (EE. UU.) y las respuestas las escribió un profesor LLM filtrado por reglas, sin revisión de clínicos.
- El validador de evaluación comprueba formato y reglas de seguridad, no corrección médica; el 99,0 % de aprobación no implica exactitud clínica.
- El modelo no calcula el riesgo: si la tarjeta de entrada no trae las cifras, no puede explicarlas.
- Formato de entrada estricto: requiere el prompt de sistema y los prefijos `KARTU HASIL:` y `PERTANYAAN:`; desviarse del formato de entrenamiento puede degradar las respuestas.
- Ventana conversacional limitada: entrenado con ventanas de 1 a 3 turnos y pensado para sesiones de como máximo 5 respuestas con la tarjeta y los 2 últimos intercambios reenviados.
- Idioma único: solo indonesio; no hay soporte documentado de otros idiomas.
- Riesgo de alucinación en cifras o consejos fuera de la tarjeta: aunque la evaluación reporta 0,0 % de respuestas con números fuera de la tarjeta, la muestra es de 197 ejemplos y el filtrado es por reglas.
- Licencia Apache 2.0: permite uso comercial, pero la naturaleza sanitaria del dominio exige supervisión profesional y no exime de responsabilidad regulatoria.
- Sesgos potenciales derivados de los datos de entrenamiento del profesor y de las tarjetas de NHANES (población estadounidense), aplicadas a un contexto indonesio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ayaayaa/chatbot-kesehatan-qwen3.5-0.8b-multiturn
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo profesor citado en la model card: https://huggingface.co/Qwen/Qwen3-14B-AWQ
