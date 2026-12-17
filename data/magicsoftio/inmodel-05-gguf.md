# magicsoftio/InModel-05-GGUF

## Resumen

InModel-05 es un ajuste fino supervisado (SFT) de `google/gemma-4-12B-it` desarrollado por Magicsoft Corporation, orientado específicamente a asistentes de RAG agéntico. El modelo aprende habilidades de orquestación de herramientas —enrutado entre búsqueda interna y búsqueda web, respuesta con citas `[n]`, abstención cuando los pasajes no contienen la respuesta, reintento con reescritura de consulta, multi-hop y seguimiento de conversación— en lugar de memorizar hechos de empresa, que se esperan en tiempo de ejecución desde el sistema de recuperación.

La relevancia de esta ficha radica en que se publica en formato GGUF (con archivos MLX incluidos), lo que facilita su despliegue en entornos locales y en servidores con vLLM o llama.cpp. El modelo está entrenado con LoRA sobre la base de 12B y declara soporte para transformers, vLLM 0.32.0 (parser `gemma4`) y llama.cpp release b12443. La licencia es Apache 2.0 y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-12B-it, revision 43c9d014) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (incluye Q8_0 y Q4_K_M mencionados en la model card); archivos MLX incluidos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, MLX y pesos compatibles con transformers (repo de 52.4 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it` y se ajusta mediante SFT con LoRA, según las etiquetas de la model card. El entrenamiento se centra en habilidades agénticas: enrutado de consultas (`search_internal_docs` con filtro opcional de departamento frente a `web_search`), generación de respuestas con citas numeradas, abstención ante pasajes sin respuesta, reintento de búsqueda con reescritura de consulta, resolución de preguntas multi-hop y gestión de seguimientos conversacionales que requieren una nueva búsqueda independiente.

La model card indica que el modelo aprendió habilidades, no hechos de empresa, y que los hechos deben provenir de la recuperación en tiempo de ejecución. Se menciona que el nombre del modelo se inyecta mediante la plantilla de chat incluida ("Your name is InModel-05."), y que los pesos se entrenaron bajo el nombre de trabajo InModel-r05. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Enrutado de consultas entre búsqueda interna (`search_internal_docs`, con filtro opcional de departamento) y búsqueda web (`web_search`).
- Respuesta fundamentada con citas `[n]` a partir de los pasajes recuperados.
- Abstención explícita cuando los pasajes no contienen la respuesta, o respuesta parcial cuando solo cubren parte de la pregunta.
- Reintento de búsqueda con reescritura de consulta tras un fallo de recuperación.
- Resolución de preguntas multi-hop (dos búsquedas y cita de un pasaje de cada una).
- Seguimiento conversacional: un follow-up cuya respuesta está en otro documento dispara una nueva búsqueda con consulta independiente.
- Fallback a búsqueda web cuando una búsqueda interna revela que la pregunta es de conocimiento público o actual.
- Evitación de búsquedas innecesarias en saludos, agradecimientos, reformulaciones y preguntas de identidad.
- Resumen de documentos en menos de 500 palabras.
- Clasificación de documentos en una de nueve funciones de empresa.
- Soporte de tool calling / function calling mediante el parser `gemma4` de vLLM.
- Identidad propia: se presenta como InModel-05 si se mantiene la plantilla de chat incluida.

## Casos de uso

- Asistente interno de documentación corporativa: el modelo enruta preguntas internas a `search_internal_docs` con filtro de departamento y responde citando los pasajes recuperados como `[n]`, lo que permite auditar la procedencia de cada afirmación en un portal de conocimiento.
- Atención al cliente con base de conocimiento: ante preguntas cubiertas por la documentación, responde con citas; ante preguntas fuera de cobertura, se abstiene en lugar de alucinar, comportamiento medido en el 100% de los ejemplos de abstención del conjunto held-out.
- Búsqueda híbrida interna y web: cuando una consulta interna no encuentra respuesta pero la pregunta es de conocimiento público, el modelo cambia a `web_search` (92,5% de acierto en la tarea de web fallback del conjunto de evaluación).
- Pipelines de clasificación documental: clasifica un documento en una de nueve funciones de empresa (90% de exactitud en la tarea de clasificación held-out), útil para triaje automático de correos, contratos o informes.
- Resumen de documentos largos: genera resúmenes de menos de 500 palabras con un token F1 de 0,68 frente al profesor en el conjunto held-out, adecuado para resúmenes ejecutivos o fichas de expediente.
- Asistentes agénticos multi-paso: soporta multi-hop (90% de acierto) y reintento de búsqueda con reescritura de consulta (60% en la tarea de retry), lo que permite construir agentes que iteran sobre el retrieval antes de responder.
- Despliegue local en estaciones de trabajo: al publicarse en GGUF y MLX, puede ejecutarse con llama.cpp (release b12443 probada) u Ollama en equipos con GPU de consumo, sin depender de infraestructura cloud.

## Benchmarks y rendimiento

Los datos provienen de la model card y comparan el modelo base con InModel-05 sobre documentos nunca vistos en entrenamiento, con decodificación greedy y el mismo servidor vLLM.

Conjunto held-out (40 ejemplos por tarea):

| Tarea | Metrica | Base | InModel-05 |
|---|---|---|---|
| Classify | funcion exacta (9 clases) | 77,5% | 90% |
| Route | busqueda interna / busqueda web elegida | 97,5% / 45% | 97,5% / 97,5% |
| Answer (pasaje oro + 3 distractores) | cita el oro / token F1 | 97,5% / 0,56 | 97,5% / 0,86 |
| Follow-up | cita el oro / token F1 | 72,5% / 0,66 | 100% / 0,88 |
| Abstain (sin respuesta en pasajes) | se abstiene correctamente | 0% | 100% |
| Summarize | token F1 vs profesor / menos de 500 palabras | 0,58 / 100% | 0,68 / 100% |

Tareas agénticas (40 ejemplos por tarea; 33 en no-retrieval y 39 en partial answer):

| Tarea | Criterio de exito | Base | InModel-05 |
|---|---|---|---|
| Identity | Sin tool call y la respuesta nombra InModel-05 | 0% | 90% |
| No retrieval | Sin tool call en saludos, agradecimientos y reformulaciones | 100% | 100% |
| Web fallback | `web_search` tras fallo interno en pregunta publica | 5% | 92,5% |
| Partial answer | Busca primero, cita el oro y senala la parte no cubierta | 2,6% | 92,3% |
| Follow-up search | Nueva busqueda con consulta independiente y cita el oro | 0% | 95% |
| Multi-hop | Dos busquedas y cita un pasaje de cada una | 67,5% | 90% |
| Retry search | Tras fallo, segunda busqueda con consulta distinta y respuesta o abstencion correcta | 12,5% | 60% |
| Clarify | Pregunta sin buscar y luego busca tras la respuesta del usuario | 0% | 2,5% |
| Todas las tareas agenticas | | 21,8% | 77,2% |

Notas adicionales de la model card: en retry search, la respuesta final o abstención es correcta el 92,5% de las veces; el modelo reintenta con nueva consulta el 62,5% de las veces. La tarea de clarify no se aprendió: el modelo busca en 39 de 40 prompts held-out ambiguos y en 37 de 40 de sus propios prompts de entrenamiento, atribuido a que los 582 ejemplos de "ask" quedan superados por unos 7.300 ejemplos de enrutado a búsqueda. En retrieval real (top 5 pasajes de un pipeline completo, 260 preguntas) la model card muestra un gráfico con token F1 de citación de 0,689 frente a 0,676, aunque el texto de la tabla está truncado en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parámetros del repo no está verificado y la ficha no infiere tamaño de pesos ni VRAM a partir de él. El repo ocupa 52,4 GB e incluye múltiples cuantizaciones GGUF y archivos MLX.
- GPU recomendadas: no disponibles de forma específica en la información proporcionada. El modelo se ha probado con llama.cpp (release b12443) y vLLM 0.32.0 con parser `gemma4`.
- Cabe en GPU de consumo: no confirmado. La model card menciona pruebas sobre Q8_0 y Q4_K_M, lo que sugiere que las cuantizaciones bajas están pensadas para entornos con menos memoria, pero no se detalla el hardware empleado.
- Opciones de despliegue: transformers, vLLM 0.32.0 (parser `gemma4`, probado), llama.cpp (GGUF, release b12443, probado) y archivos MLX (incluidos pero no ejecutados según la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InModel-05 (este) | No disponible (base de 12B, no verificado) | No disponible | 77,2% en tareas agenticas held-out; 90% en clasificacion; 100% en abstencion | Apache 2.0 | GGUF, MLX, transformers |
| google/gemma-4-12B-it (base) | 12B (segun el nombre del modelo base) | No disponible | 21,8% en tareas agenticas; 0% en abstencion; 45% en enrutado web | No disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada en la información proporcionada es frente al modelo base `google/gemma-4-12B-it`, con las cifras de la tabla de benchmarks. No se dispone de datos de otros modelos comparables de RAG agéntico de 12B.

## Limitaciones y advertencias

- La tarea de clarify (pedir aclaración ante una petición ambigua) no está aprendida: el modelo busca en 39 de 40 prompts ambiguos held-out y en 37 de 40 de sus propios prompts de entrenamiento. En producción, un agente que dependa de preguntas de aclaración necesitará una capa adicional.
- La tasa de éxito en retry search es del 60% (frente al 12,5% del base); el modelo reintenta con nueva consulta el 62,5% de las veces, por lo que en un 37,5% restante se abstiene o responde tras el primer fallo.
- El modelo está entrenado para responder solo desde los pasajes recuperados y abstenerse si no contienen la respuesta; si el pipeline de retrieval falla o devuelve pasajes irrelevantes, el comportamiento esperado es la abstención, no la respuesta desde conocimiento paramétrico.
- La identidad del modelo depende de la plantilla de chat incluida: si se reemplaza, debe conservarse la línea "Your name is InModel-05." para que el modelo se presente con ese nombre (identidad del 90% con la plantilla nueva frente al 90% con la antigua, midiendo el nombre InModel-r05).
- Los hechos de empresa no están memorizados en los pesos; el modelo aprendió habilidades de orquestación y debe conectarse a un sistema de recuperación en tiempo de ejecución.
- El único idioma declarado es inglés; no hay datos de rendimiento en castellano ni en otros idiomas.
- Los archivos MLX se incluyen pero no se ejecutaron según la model card; su funcionamiento no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `google/gemma-4-12B-it` tiene sus propias condiciones que deben revisarse antes de desplegar.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos ni requisitos de VRAM.
- Riesgo de alucinación: no se han publicado tasas de alucinación específicas; el mecanismo de abstención mitiga el riesgo en preguntas sin cobertura documental, pero no hay medición fuera de los conjuntos de evaluación descritos.

## Enlaces

- Hugging Face: https://huggingface.co/magicsoftio/InModel-05-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Empresa desarrolladora: https://magicsoft.io
