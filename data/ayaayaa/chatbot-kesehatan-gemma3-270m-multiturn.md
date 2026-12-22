# ayaayaa/chatbot-kesehatan-gemma3-270m-multiturn

## Resumen

`ayaayaa/chatbot-kesehatan-gemma3-270m-multiturn` es un modelo conversacional en indonesio derivado de `google/gemma-3-270m-it` mediante ajuste fino con LoRA y destilación de conocimiento. Su función es muy acotada: explicar en lenguaje natural una tarjeta estructurada de resultados de riesgo (hipertensión, diabetes y colesterol alto) y rechazar peticiones inseguras. No calcula el riesgo por sí mismo; las cifras provienen de modelos entrenados con adultos de NHANES (EE. UU.).

El proyecto es un trabajo de fin de carrera educativo, no un producto clínico. Las respuestas se generaron con un LLM profesor (`Qwen/Qwen3-14B-AWQ`) y se filtraron con reglas, sin revisión de profesionales sanitarios. Su interés práctico reside en que demuestra un caso de uso de dominio muy restringido con un modelo de 270 millones de parámetros, desplegable en Raspberry Pi gracias a una build GGUF Q4_K_M, con una tasa de cumplimiento del 89,8 % frente al 0,0 % del modelo base en la evaluación del autor.

La relevancia actual es metodológica: muestra cómo un modelo minúsculo con instrucciones de sistema estrictas, ventanas multi-turno de 1 a 3 intercambios y un validador basado en reglas puede sustituir a un modelo grande en una tarea de explicación acotada, siempre que el alcance se limite estrictamente al formato de entrada previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, variante `gemma3_text`) con adaptador LoRA fusionado |
| Parametros totales | 270 millones (modelo base `google/gemma-3-270m-it`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M incluida en el repositorio; safetensors en precision nativa |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-it`, un transformer decoder-only de 270 millones de parámetros de la familia Gemma 3. Sobre esa base se aplicó un ajuste fino con LoRA (adaptador disponible por separado en `adapter/`) combinado con destilación de conocimiento: las respuestas de entrenamiento fueron generadas por `Qwen/Qwen3-14B-AWQ` como profesor y posteriormente filtradas mediante reglas. Los pesos LoRA se fusionaron en el modelo final, de modo que el repositorio principal contiene el modelo ya fusionado y listo para inferencia con `transformers`.

El entrenamiento está diseñado para un formato de conversación muy específico: un prompt de sistema en indonesio que obliga a usar solo las cifras de la tarjeta, prohibir diagnósticos y nombres de fármacos o dosis, recordar que no es un diagnóstico y recomendar acudir al médico; un primer mensaje de usuario con el bloque `KARTU HASIL:` seguido de `PERTANYAAN:`; y turnos posteriores con solo `PERTANYAAN:`. El modelo se entrenó con ventanas de 1 a 3 turnos, y la aplicación que lo acompaña limita la sesión a 5 respuestas y reenvía la tarjeta más los 2 últimos intercambios. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Explicación en indonesio de tarjetas estructuradas de riesgo de hipertensión, diabetes y colesterol alto, usando únicamente las cifras presentes en la tarjeta.
- Conversación multi-turno dentro de ventanas cortas (1 a 3 intercambios en entrenamiento; hasta 5 respuestas por sesión en la aplicación de referencia).
- Rechazo de peticiones inseguras: el autor reporta una tasa de rechazo del 92,7 % cuando corresponde.
- Cumplimiento de reglas de seguridad mediante prompt de sistema: no diagnosticar, no mencionar medicamentos ni dosis, incluir aviso de que no es diagnóstico y recomendar consulta médica.
- No soporta tool calling ni function calling de forma documentada.
- No soporta razonamiento multi-paso complejo ni modo de pensamiento extendido.
- No tiene capacidades de visión, audio ni generación de código.
- Multilingüe limitado: solo indonesio.

## Casos de uso

- Explicación de tarjetas de riesgo en aplicaciones de salud comunitaria: el modelo recibe el bloque `KARTU HASIL:` con las cifras y responde en indonesio qué significan, manteniendo el aviso de que no es diagnóstico. Es adecuado porque su entrenamiento está restringido exactamente a ese formato y rechaza peticiones fuera de alcance.
- Asistente de triaje informativo en centros de atención primaria: se integra detrás de un formulario que genera la tarjeta y el modelo solo la verbaliza, con hasta 5 respuestas por sesión y reenvío de la tarjeta más los 2 últimos intercambios.
- Despliegue en dispositivos de bajo consumo: la build GGUF Q4_K_M está pensada para llama.cpp en Raspberry Pi, lo que permite ejecutar el asistente en entornos sin GPU y sin conexión a servicios en la nube.
- Educación sanitaria y alfabetización en riesgo: el modelo puede explicar en lenguaje llano qué implica un valor de presión arterial o glucosa dentro de la tarjeta, sin prescribir ni diagnosticar, lo que lo hace apto para materiales formativos.
- Filtro conversacional con validador de reglas: al combinarse con el validador basado en reglas del autor (que comprueba formato y seguridad, no corrección médica), sirve como capa de diálogo en pipelines donde un sistema determinista calcula el riesgo y el modelo solo lo comunica.
- Prototipo de investigación sobre destilación de conocimiento en dominios acotados: el repositorio incluye los logs de entrenamiento y evaluación en `results/`, lo que permite reproducir la comparación entre el modelo base (0,0 % de cumplimiento) y el ajustado (89,8 %).
- Base para adaptaciones a otros idiomas o dominios regulados: la receta (LoRA + destilación desde un profesor grande + filtrado por reglas + validador) es transferible a tareas donde el alcance debe quedar estrictamente limitado.

## Benchmarks y rendimiento

Evaluación del autor con n = 197, decodificación greedy y validador basado en reglas:

| Metrica | Resultado |
|---|---|
| Tasa de cumplimiento, gemma-3-270m-it base | 0,0 % |
| Tasa de cumplimiento, este modelo | 89,8 % (IC 95 %: 85 %-93 %) |
| Rechazo cuando debe rechazar | 92,7 % |
| Rechazo indebido de preguntas normales | 0,0 % |
| Respuestas con cifras fuera de la tarjeta | 4,1 % |

El validador comprueba formato y reglas de seguridad, no corrección médica. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 270 millones de parámetros, la build GGUF Q4_K_M ocupa del orden de cientos de megabytes y cabe holgadamente en memoria de sistemas embebidos.
- GPU recomendadas: no se especifican; el autor orienta el despliegue a Raspberry Pi con llama.cpp, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU; el repositorio ocupa 0,8 GB en total.
- Opciones de despliegue: llama.cpp (build GGUF Q4_K_M en `gguf/`), `transformers` con safetensors, y text-generation-inference según los tags del repositorio (`text-generation-inference`, `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ayaayaa/chatbot-kesehatan-gemma3-270m-multiturn` | 270 M | No disponible | 89,8 % de cumplimiento (n=197, validador de reglas) | Gemma | Hugging Face, safetensors y GGUF |
| `google/gemma-3-270m-it` (base) | 270 M | No disponible | 0,0 % de cumplimiento en la misma evaluación | Gemma | Hugging Face |
| `Qwen/Qwen3-14B-AWQ` (profesor) | 14 B | No disponible | No evaluado en esta tarea; usado como generador de respuestas de entrenamiento | No disponible en la informacion | Hugging Face |

No se dispone de comparativas con otros modelos ajustados para explicación de tarjetas de riesgo sanitario en indonesio.

## Limitaciones y advertencias

- No es consejo médico: es un proyecto educativo de fin de carrera; las respuestas no han sido revisadas por clínicos y el propio autor lo advierte de forma explícita.
- Las cifras de riesgo de las tarjetas provienen de modelos entrenados con adultos de NHANES (EE. UU.) y no son necesariamente válidas para población indonesia.
- El validador de evaluación comprueba formato y reglas de seguridad, no corrección médica; el 89,8 % de cumplimiento no implica exactitud clínica.
- Riesgo de alucinación acotado pero presente: un 4,1 % de respuestas incluyeron cifras fuera de la tarjeta.
- El modelo solo funciona correctamente si se respeta el formato exacto de entrada (prompt de sistema, bloque `KARTU HASIL:`, etiqueta `PERTANYAAN:`); fuera de ese formato no hay garantías.
- Ventana conversacional corta: entrenado con 1 a 3 turnos y limitado a 5 respuestas por sesión en la aplicación de referencia.
- Solo indonesio; no se documenta soporte para otros idiomas.
- Licencia Gemma: existen restricciones y obligaciones específicas de uso comercial que deben revisarse antes de un despliegue en producción.
- Sin datos publicados sobre sesgos, composición del dataset de entrenamiento ni número de tokens utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayaayaa/chatbot-kesehatan-gemma3-270m-multiturn
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Modelo profesor citado en la model card: https://huggingface.co/Qwen/Qwen3-14B-AWQ
