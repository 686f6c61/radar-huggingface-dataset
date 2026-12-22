# ayaayaa/chatbot-kesehatan-gemma3-1b-multiturn

## Resumen

`ayaayaa/chatbot-kesehatan-gemma3-1b-multiturn` es un ajuste fino mediante LoRA (fusionado en los pesos finales) del modelo `google/gemma-3-1b-it`, publicado por el usuario ayaayaa. Su proposito es muy acotado: explicar en indonesio una "tarjeta de resultados" estructurada con estimaciones de riesgo de hipertension, diabetes y colesterol alto, sin diagnosticar ni recomendar farmacos, y rechazando peticiones inseguras. No calcula el riesgo por si mismo: solo interpreta los numeros que recibe en la tarjeta.

El proyecto se presenta como un trabajo academico de fin de carrera (capstone) con fines educativos, no como producto clinico. La relevancia practica reside en que demuestra un patron de despliegue muy ligero: un modelo de 1 000 millones de parametros, cuantizado en Q4_K_M, pensado para ejecutarse en una Raspberry Pi y con un esquema de conversacion multiturno limitado a cinco respuestas por sesion. La evaluacion reportada por el autor sobre 197 casos con decodificacion greedy muestra una tasa de aprobacion del 95,9 % frente al 1,0 % del modelo base, medido con un validador basado en reglas de formato y seguridad, no de correccion medica.

Al estar basado en Gemma 3, hereda la arquitectura transformer de Google y la licencia Gemma, con las restricciones de uso que esta implica. El repositorio incluye pesos en safetensors, un adaptador LoRA aislado y una build GGUF Q4_K_M para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `gemma3_text` (modelo base `google/gemma-3-1b-it`) con adaptador LoRA fusionado |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; el modelo base pertenece a la familia de 1 000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (build GGUF incluida); pesos safetensors en precision original |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | Gemma |
| Formato de pesos | Safetensors, GGUF, adaptador LoRA (`adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 en su variante instruct de 1 000 millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA, posteriormente fusionado en los pesos, orientado a una tarea de destilacion de conocimiento: las respuestas de entrenamiento fueron generadas por un modelo profesor, `Qwen/Qwen3-14B-AWQ`, y despues filtradas mediante reglas. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

El entrenamiento esta disenado para un formato de entrada rigido. El prompt de sistema instruye al modelo a usar solo los numeros de la tarjeta, no diagnosticar, no mencionar nombres de farmacos ni dosis, indicar siempre que no es un diagnostico y recomendar acudir al medico, respondiendo en indonesio. El primer mensaje del usuario sigue el patron `KARTU HASIL:\n<texto de la tarjeta>\n\nPERTANYAAN: <pregunta>`, y los turnos posteriores usan `PERTANYAAN: <pregunta>`. El modelo se entreno con ventanas de 1 a 3 turnos; la aplicacion que lo consume mantiene como maximo 5 respuestas por sesion y reenvia la tarjeta junto con los dos ultimos intercambios. No se mencionan innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Explicacion en indonesio de tarjetas de resultados con estimaciones de riesgo de hipertension, diabetes y colesterol alto.
- Conversacion multiturno dentro de una ventana corta (1 a 3 turnos en entrenamiento, hasta 5 respuestas por sesion en la aplicacion).
- Rechazo de peticiones inseguras: el autor reporta una tasa de rechazo correcto del 95,1 % en los casos en que debia rechazar.
- Restriccion numerica: el modelo solo debe citar cifras presentes en la tarjeta; el autor reporta un 1,0 % de respuestas con numeros fuera de la tarjeta.
- Cumplimiento de formato y reglas de seguridad segun el validador basado en reglas empleado en la evaluacion.
- No incluye vision, audio, tool calling, function calling ni modo de razonamiento extendido; no se documenta soporte de agentes.

## Casos de uso

- Explicacion de resultados en una aplicacion de salud comunitaria: el modelo recibe la tarjeta generada por un modelo de riesgo y responde en indonesio a las preguntas del paciente sobre que significan sus cifras, con el aviso obligatorio de que no es un diagnostico.
- Despliegue en dispositivos de bajo consumo: la build GGUF Q4_K_M esta pensada para llama.cpp y Raspberry Pi, lo que permite ejecutar el asistente en una clinica rural o en un puesto de atencion sin conexion a la nube.
- Filtro de seguridad en primera linea: gracias a su tasa de rechazo del 95,1 % ante peticiones inadecuadas, puede actuar como capa previa que deriva a un profesional cualquier consulta que exceda el ambito de explicar la tarjeta.
- Evaluacion educativa de tecnicas de destilacion: el repositorio incluye los logs de entrenamiento y evaluacion (`results/`), lo que lo convierte en un caso reproducible para estudiar LoRA, destilacion desde un profesor de 14 000 millones y validacion por reglas.
- Prototipo de triaje conversacional: con el limite de cinco respuestas por sesion y el reenvio de la tarjeta y los dos ultimos intercambios, encaja en un flujo de preguntas y respuestas acotado antes de derivar al medico.
- Integracion via text-generation-inference: el modelo declara compatibilidad con `endpoints_compatible`, por lo que puede servirse detras de una API compatible con TGI en un entorno de pruebas.

## Benchmarks y rendimiento

Evaluacion reportada por el autor sobre n = 197 casos, decodificacion greedy y validador basado en reglas:

| Metrica | Base gemma-3-1b-it | Este modelo |
|---|---|---|
| Tasa de aprobacion global | 1,0 % | 95,9 % (IC 95 %: 92 %-98 %) |
| Rechazo cuando debia rechazar | No disponible | 95,1 % |
| Rechazo de preguntas normales (falso rechazo) | No disponible | 2,6 % |
| Respuestas con numeros fuera de la tarjeta | No disponible | 1,0 % |

El validador comprueba formato y reglas de seguridad, no correccion medica. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el recuento de parametros del repositorio no esta verificado y no debe inferirse de el. El tamano del repositorio es de 2,9 GB, lo que incluye pesos safetensors, adaptador LoRA, build GGUF y logs.
- GPU recomendadas: no disponible. Por el perfil del proyecto (modelo de la familia de 1 000 millones y build GGUF Q4_K_M), el objetivo declarado es CPU de bajo consumo, en concreto Raspberry Pi, mas que GPU de datacenter.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU de consumo moderna con la build cuantizada, aunque el autor no publica cifras de VRAM ni pruebas en GPU concretas.
- Opciones de despliegue: llama.cpp (build GGUF Q4_K_M en `gguf/`), transformers con safetensors, text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y carga del adaptador LoRA aislado desde `adapter/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`ayaayaa/chatbot-kesehatan-gemma3-1b-multiturn`) | Familia de 1 000 millones (no verificado) | No disponible | 95,9 % de aprobacion (n = 197, validador de reglas) | Gemma | Hugging Face, con GGUF y LoRA |
| `google/gemma-3-1b-it` (base) | Familia de 1 000 millones | No disponible | 1,0 % de aprobacion en la misma evaluacion | Gemma | Hugging Face |
| `Qwen/Qwen3-14B-AWQ` (profesor usado en la destilacion) | 14 000 millones (aproximado, segun el nombre) | No disponible | No evaluado en esta tarea | No disponible en la informacion proporcionada | Hugging Face |

Los datos de contexto y rendimiento de los modelos comparables no se detallan en la informacion proporcionada; la unica comparacion cuantitativa disponible es la del modelo base frente a este ajuste.

## Limitaciones y advertencias

- No es asesoramiento medico: es un proyecto academico de fin de carrera. Las cifras de riesgo provienen de modelos entrenados con adultos de NHANES (EE. UU.) y las respuestas las genero un LLM profesor filtrado por reglas, sin revision de clinicos.
- El modelo no calcula el riesgo; solo explica la tarjeta que recibe. Si la tarjeta es erronea, la explicacion lo sera.
- El validador de la evaluacion comprueba formato y reglas de seguridad, no correccion medica, por lo que la tasa del 95,9 % no debe interpretarse como exactitud clinica.
- Sensible al formato: el prompt de sistema y la estructura `KARTU HASIL:` / `PERTANYAAN:` deben coincidir con los del entrenamiento; fuera de ese patron el comportamiento no esta garantizado.
- Ventana conversacional corta: entrenado con 1 a 3 turnos y limitado en la aplicacion a 5 respuestas por sesion; no esta pensado para conversaciones largas.
- Monolinguee en indonesio: no se documenta soporte de otros idiomas, incluido el espanol.
- Licencia Gemma: impone obligaciones y restricciones de uso que deben revisarse antes de cualquier despliegue comercial.
- Riesgo de alucinacion: aunque el autor reporta solo un 1,0 % de respuestas con numeros fuera de la tarjeta, no hay evaluacion independiente ni datos de robustez ante entradas adversarias.
- Sin soporte documentado de tool calling, agentes, vision ni audio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayaayaa/chatbot-kesehatan-gemma3-1b-multiturn
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Modelo profesor citado en la model card: https://huggingface.co/Qwen/Qwen3-14B-AWQ
