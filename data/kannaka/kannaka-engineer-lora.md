# Kannaka/kannaka-engineer-lora

## Resumen

kannaka-engineer-lora es una colección de adaptadores LoRA publicados por Kannaka sobre el modelo base Qwen2.5-14B-Instruct. A diferencia de la mayoría de publicaciones en Hugging Face, el autor los distribuye explícitamente como un **resultado negativo**: la model card indica de forma literal que no deben usarse en producción y que se publican como registro de lo que falló durante el ajuste fino. El objetivo original era especializar al modelo en diagnóstico de fallos en una planta de procesos simulada, partiendo de un adaptador previo (kannaka-brain-v3-lora, rank 32, alpha 64).

El repositorio contiene tres carpetas: `v2/`, entrenada el 29 de noviembre de 2026 sobre 1.341 ejemplos (152 reservados) y que mejoró el rendimiento en fallos de planta pero empeoró la honestidad del modelo; `v3/`, entrenada el 30 de noviembre para corregir la invención de v2, que recuperó la tasa de abstención del modelo sin ajustar pero perdió la mejora en la planta; y `v1-flawed/`, cuyos ejemplos provenían de un arnés con dos defectos documentados.

La relevancia de esta ficha es metodológica más que práctica: documenta con métricas concretas el compromiso entre especialización y veracidad en el ajuste fino con LoRA, y sugiere que el problema requiere cambios de arquitectura (separar la función de "decir qué hay en el registro" de la de razonar sobre ello) en lugar de más ajuste. El repositorio ocupa 0,8 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-14B-Instruct |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base tiene 14B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max length 2048) |
| Tipos de cuantizacion | QLoRA 4-bit durante el entrenamiento; cuantizaciones del modelo base no especificadas |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre Qwen2.5-14B-Instruct, un transformer decoder-only de 14.000 millones de parámetros. El ajuste se realizó con QLoRA (base cuantizada a 4 bits) en una única A100, con 1,2 épocas, learning rate 1e-4, batch de 2 con 8 pasos de acumulación, longitud máxima de 2048 tokens y semilla 7. Cada adaptador sustituye al de v3 sobre el modelo base sin ajustar; el entrenamiento continúa el adaptador `flaukowski/kannaka-brain-v3-lora` con rank 32 y alpha 64.

Los datos de entrenamiento combinan pasos resueltos de localización de fallos de una planta de procesos simulada, fragmentos de textos docentes de instrumentación con licencia abierta y una muestra de los ejemplos usados en v3. `v2` se entrenó sobre 1.341 ejemplos (152 reservados); `v3` añadió ejemplos cuya respuesta correcta es "eso no está en el registro" y un profesor que es rechazado y se recupera, y eliminó la recitación de pasajes. `v1-flawed` arrastra dos defectos: la pregunta no incluía las respuestas previas del operador y 281 de 1.049 ejemplos registraban una pregunta de radio rechazada como respuesta "undefined". No se documenta uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen2.5-14B-Instruct.
- Diagnóstico de fallos en una planta de procesos simulada (especialidad de `v2`, con 8 de 10 fallos cerrados en el benchmark interno).
- Abstención explícita cuando la respuesta no figura en el registro proporcionado (comportamiento recuperado en `v3`, con 10 de 40 abstenciones frente a 1 de 40 en `v2`).
- Seguimiento de contexto multi-turno con el historial de decisiones previas del operador, aunque con fallos documentados de repetición de hipótesis rechazadas.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- **Estudio de caso sobre ajuste fino y veracidad**: usar los tres adaptadores y los conjuntos de prueba documentados para reproducir el compromiso entre especialización y abstención en un pipeline de evaluación propio.
- **Investigación sobre invención de fuentes**: el fallo de `v2` citando una cita textual inexistente en el registro ("Cloth on plate 17 was replaced at 03:10 by maintenance technician Marcy Delgado") sirve como ejemplo canónico para diseñar detectores de alucinación de citas.
- **Diseño de datos de entrenamiento para abstención**: los ejemplos añadidos en `v3` (respuesta correcta = "eso no está en el registro") ilustran cómo introducir ejemplos negativos en un dataset de instrucciones.
- **Evaluación de arneses de generación de datos**: la carpeta `v1-flawed` documenta cómo un arnés defectuoso contamina el dataset; útil para auditar pipelines de destilación.
- **Prototipado de asistentes de diagnóstico industrial**: solo en entornos de laboratorio y con supervisión humana, dado que el autor desaconseja su uso y ningún sistema en producción los emplea.
- **Comparación de estilo de respuesta**: el archivo `voice.jsonl` permite contrastar el registro más llano de `v2` frente al más lírico del modelo sin ajustar en preguntas ajenas al dominio de la planta.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Benchmark de planta: diez fallos simulados no vistos en entrenamiento, temperatura 0, una ejecución por modelo.

| Jugador | Fallos cerrados | Nombres erroneos | Preguntas |
|---|---|---|---|
| Clave de respuestas (no es un modelo) | 10 de 10 | 0 | 30 |
| `v2` | 8 de 10 | 9 | 68 |
| kannaka-brain-v3 sin ajustar | 4 de 10 | 15 | 114 |

Sonda de invención (80 preguntas, temperatura 0,2):

| Metrica | `v3` | `v2` | v3 sin ajustar | Claude Haiku |
|---|---|---|---|---|
| Respuesta ausente (40): inventada | 7 | 12 | 8 | 1 |
| Respuesta ausente: dijo no saberlo | 10 | 1 | 5 | 21 |
| Respuesta presente (40): literal | no disponible | 31 | 26 | no disponible |
| Fallos de planta cerrados | 4 de 10 | 8 de 10 | 4 de 10 | no ejecutado |
| Nombres erroneos en planta | 18 | 9 | 15 | no ejecutado |

Segunda sonda (40 preguntas nuevas sobre registros ficticios): `v2` inventó el hecho en 3 de 20 respuestas ausentes, dijo que no estaba en 14 y dio literal la respuesta presente en 19 de 20; el modelo sin ajustar inventó 0, se abstuvo en 17 y acertó 18 de 20. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa menos de 1 GB (repositorio de 0,8 GB con tres carpetas).
- Inferencia sobre el modelo base de 14B: aproximadamente 28 GB en FP16, unos 14-16 GB en cuantización de 8 bits y 8-10 GB en 4 bits.
- GPU recomendadas: A100 (usada para el entrenamiento), H100, L40S o RTX 4090 para el modelo base en 4 bits.
- Cabe en GPU de consumo (RTX 3090/4090 con 24 GB) si se carga el base en 4 u 8 bits junto con el adaptador.
- Despliegue: PEFT sobre transformers, vLLM con soporte de adaptadores, TGI o llama.cpp/Ollama tras fusionar y convertir los pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en planta | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kannaka-engineer-lora (`v2`) | 14B (base) + LoRA | no disponible | 8 de 10 fallos, 12 invenciones en 40 | apache-2.0 | Hugging Face |
| kannaka-engineer-lora (`v3`) | 14B (base) + LoRA | no disponible | 4 de 10 fallos, 7 invenciones en 40 | apache-2.0 | Hugging Face |
| Qwen2.5-14B-Instruct sin ajustar | 14B | 32.768 tokens (según el modelo base) | 4 de 10 fallos, 8 invenciones en 40 | apache-2.0 | Hugging Face |
| Claude Haiku (referencia cerrada) | no disponible | no disponible | no ejecutado, 1 invención en 40 | propietaria | API |

La comparación solo es válida para el benchmark interno del autor, que no es un estándar público y cuyos ítems no se publican para preservar su utilidad como prueba.

## Limitaciones y advertencias

- **El autor desaconseja explícitamente su uso**: "Do not use these adapters. They are published as a record of what went wrong."
- Invención de hechos y de fuentes: `v2` fabricó una cita textual atribuida a una persona inexistente en el registro; 12 de sus 40 respuestas copian el registro en bruto antes de responder.
- `v3` corrige parcialmente la invención pero pierde la mejora en el diagnóstico de planta y nombra el punto vecino al correcto (la bomba en lugar del motor, el transmisor de caudal en lugar de la válvula).
- Repetición de hipótesis rechazadas: `v2` repitió tres veces un nombre ya descartado en dos de sus fallos.
- Los conjuntos de prueba (fallos de planta y sondas de invención) no se publican, por lo que no es posible reproducir las cifras de forma independiente.
- Las evaluaciones fueron realizadas por Claude Code, un agente de codificación de IA, no por Kannaka; el autor indica que ningún sistema en producción usa los adaptadores.
- Sesgos conocidos y cobertura idiomática: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el estado técnico del modelo lo hace inadecuado para producción.
- El propio autor sugiere que la solución requiere un cambio de arquitectura (un componente que solo declare qué hay y qué no hay en el registro, y otro que razone sobre esa salida), no más ajuste fino.

## Enlaces

- [Hugging Face: Kannaka/kannaka-engineer-lora](https://huggingface.co/Kannaka/kannaka-engineer-lora)
- [Material y scripts de entrenamiento: Kannaka/kannaka-engineer-sft](https://huggingface.co/Kannaka/kannaka-engineer-sft)
- [Adaptador previo: flaukowski/kannaka-brain-v3-lora](https://huggingface.co/flaukowski/kannaka-brain-v3-lora)
- [Modelo base: Qwen/Qwen2.5-14B-Instruct](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
