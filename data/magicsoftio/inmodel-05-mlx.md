# magicsoftio/InModel-05-MLX

## Resumen

InModel-05-MLX es un ajuste fino (SFT) del modelo base google/gemma-4-12B-it, desarrollado por Magicsoft Corporation y publicado bajo el identificador magicsoftio/InModel-05-MLX en Hugging Face. El modelo está especializado en tareas de RAG agéntico: enrutamiento entre búsqueda interna y búsqueda web, respuesta con citas, abstención cuando la información no está en los pasajes recuperados, reintento de búsquedas y resumen y clasificación de documentos. El entrenamiento se realizó con LoRA sobre el modelo base, según indican las etiquetas del repositorio.

El modelo no memoriza hechos de la empresa: aprende habilidades de recuperación y razonamiento sobre documentos que se le proporcionan en tiempo de ejecución. Su relevancia radica en que aborda de forma explícita problemas habituales en asistentes RAG en producción, como la abstención correcta, el enrutamiento entre fuentes internas y externas y el manejo de preguntas de seguimiento o multi-hop.

El repositorio ocupa 37,8 GB e incluye pesos en formato safetensors, además de archivos GGUF y MLX. El modelo está disponible bajo licencia Apache 2.0 y soporta únicamente inglés según los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-12B-it); detalles internos no disponibles |
| Parametros totales | 12B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q8_0 y Q4_K_M mencionados en la evaluación), MLX, safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del modelo base google/gemma-4-12B-it, revisión 43c9d014, desarrollado por Magicsoft Corporation. Según las etiquetas del repositorio, el ajuste se realizó con LoRA. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El entrenamiento se orientó a habilidades agénticas concretas: enrutamiento de consultas (search_internal_docs con filtro opcional de departamento frente a web_search), respuesta con citas en formato [n], abstención cuando los pasajes no contienen la respuesta, reintento con reescritura de consulta tras una búsqueda fallida, búsquedas múltiples para preguntas multi-hop, gestión de preguntas de seguimiento con consultas independientes, y resumen (menos de 500 palabras) y clasificación en nueve funciones corporativas. La evaluación comparativa indica que el modelo base no aprendió la tarea de clarificación (0% frente a 2,5% en InModel-05), atribuido a un desequilibrio en el dataset de entrenamiento (582 ejemplos de "ask" frente a unos 7.300 de enrutamiento a búsqueda).

## Capacidades

- Enrutamiento de consultas entre búsqueda interna (search_internal_docs, con filtro opcional de departamento) y búsqueda web (web_search).
- Respuesta basada exclusivamente en pasajes recuperados, con citas en formato [n].
- Abstención explícita cuando los pasajes no contienen la respuesta, o respuesta parcial cuando solo cubren parte de la pregunta.
- Reintento de búsqueda con reescritura de consulta tras un fallo de recuperación.
- Búsquedas múltiples para preguntas multi-hop (dos documentos, dos búsquedas).
- Gestión de preguntas de seguimiento mediante una nueva búsqueda con consulta independiente.
- Fallback a búsqueda web cuando una búsqueda interna revela que la pregunta es de conocimiento público.
- Evitación de búsquedas innecesarias en saludos, agradecimientos, reformulaciones y preguntas de identidad.
- Resumen de documentos con límite de 500 palabras.
- Clasificación de documentos en una de nueve funciones corporativas.
- Soporte de tool calling / function calling (probado con el parser gemma4 de vLLM 0.32.0).
- Identidad propia: el chat template incluido añade "Your name is InModel-05." al system prompt; el modelo se presenta como InModel-05.
- Idioma: inglés únicamente.

## Casos de uso

- Asistente de documentación interna: el modelo enruta preguntas sobre políticas o procedimientos a search_internal_docs con filtro de departamento y responde citando los pasajes recuperados, lo que facilita la verificación por parte del usuario.
- Atención al cliente con base de conocimiento: ante consultas cubiertas por la documentación, responde con citas; ante consultas no cubiertas, se abstiene en lugar de inventar, reduciendo el riesgo de respuestas incorrectas.
- Búsqueda híbrida interna y web: cuando una consulta interna no encuentra respuesta pero la pregunta es de conocimiento público, el modelo cambia a web_search, cubriendo tanto preguntas corporativas como generales en un mismo flujo.
- Clasificación automática de documentos entrantes: el modelo asigna cada documento a una de nueve funciones corporativas, útil en pipelines de triaje de correo o gestión documental.
- Resumen de documentos largos: genera resúmenes de menos de 500 palabras, adecuados para informes, actas o correos extensos en flujos de revisión.
- Asistentes multi-turno con preguntas de seguimiento: el modelo transforma preguntas de seguimiento en consultas independientes y lanza nuevas búsquedas, lo que permite conversaciones largas sobre un corpus documental.
- Agentes multi-hop en pipelines de CI/CD de conocimiento: para preguntas que requieren combinar dos documentos, el modelo ejecuta dos búsquedas y cita pasajes de cada una, útil en sistemas de soporte técnico con documentación distribuida.
- Integración en servidores vLLM o llama.cpp: el modelo está probado con vLLM 0.32.0 (parser gemma4) y llama.cpp (GGUF, release b12443), lo que facilita su despliegue en infraestructura existente de inferencia.

## Benchmarks y rendimiento

Los resultados provienen de la evaluación del autor sobre documentos no usados en entrenamiento, con decodificación greedy y el mismo servidor vLLM para el modelo base y el ajustado.

**Conjunto de tareas held-out (40 ejemplos por tarea):**

| Tarea | Metrica | Base | InModel-05 |
|---|---|---|---|
| Classify | función exacta (9 clases) | 77,5% | 90% |
| Route | búsqueda interna / búsqueda web elegida | 97,5% / 45% | 97,5% / 97,5% |
| Answer (pasaje oro + 3 distractores) | cita el oro / token F1 | 97,5% / 0,56 | 97,5% / 0,86 |
| Follow-up | cita el oro / token F1 | 72,5% / 0,66 | 100% / 0,88 |
| Abstain (sin respuesta en pasajes) | se abstiene correctamente | 0% | 100% |
| Summarize | token F1 frente al profesor / menos de 500 palabras | 0,58 / 100% | 0,68 / 100% |

**Tareas agénticas (40 ejemplos por tarea; 33 para no-retrieval y 39 para respuesta parcial):**

| Tarea | Criterio de aprobado | Base | InModel-05 |
|---|---|---|---|
| Identity | sin llamada a herramienta y la respuesta nombra InModel-05 | 0% | 90% |
| No retrieval | sin llamada a herramienta en saludos, agradecimientos, reformulaciones | 100% | 100% |
| Web fallback | web_search tras fallo interno en pregunta pública | 5% | 92,5% |
| Partial answer | busca primero, cita el pasaje oro y dice que la otra parte no está cubierta | 2,6% | 92,3% |
| Follow-up search | nueva búsqueda con consulta independiente, luego cita el oro | 0% | 95% |
| Multi-hop | dos búsquedas y cita un pasaje de cada una | 67,5% | 90% |
| Retry search | tras fallo, segunda búsqueda con consulta distinta y respuesta final o abstención correcta | 12,5% | 60% |
| Clarify | pregunta sin buscar y luego busca tras la respuesta del usuario | 0% | 2,5% |
| **Todas las tareas agénticas** | | 21,8% | 77,2% |

Notas adicionales de la evaluación: en retry search, la respuesta final o abstención es correcta el 92,5% de las veces, y el modelo reintenta con nueva consulta el 62,5% de las veces. En clarify, el modelo busca en 39 de 40 prompts ambiguos held-out (37 internos, 2 web), con filtro de departamento en 32; tras la respuesta del usuario a una pregunta de clarificación, busca correctamente el 100% de las veces. En identidad, sobre Q8_0 GGUF, el 90% de los 40 elementos held-out nombra InModel-05 (frente al 90% que nombraba InModel-r05 con la plantilla antigua); el resto de resultados se mantiene dentro del ruido: tareas agénticas 77,6% frente a 76,6%, token F1 en recuperación real 0,689 frente a 0,676. En 144 pruebas directas de identidad (72 en Q8_0 y 72 en Q4_K_M, con y sin system prompt), el modelo nunca dio un nombre anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 12B, las cuantizaciones GGUF Q8_0 y Q4_K_M reducen el requisito frente a los pesos completos en safetensors, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible. El autor indica que el modelo se probó con vLLM 0.32.0 (parser gemma4) y llama.cpp (GGUF, release b12443), sin especificar GPU.
- Compatibilidad con GPU de consumo: no disponible. Los archivos MLX incluidos no fueron ejecutados según el autor.
- Opciones de despliegue: transformers, vLLM 0.32.0 (parser gemma4, probado), llama.cpp (GGUF, release b12443, probado), MLX (incluido pero no ejecutado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InModel-05-MLX (magicsoftio) | 12B (según base) | no disponible | 77,2% en tareas agénticas; 90% classify; 100% abstain | Apache 2.0 | Hugging Face |
| google/gemma-4-12B-it (base) | 12B | no disponible | 21,8% en tareas agénticas; 77,5% classify; 0% abstain | no disponible en la información proporcionada | Hugging Face |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación disponible en la información proporcionada es frente al modelo base google/gemma-4-12B-it, que se incluye en la tabla anterior. No se han identificado en la información disponible otros modelos comparables de RAG agéntico del mismo tamaño.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta inglés según los metadatos; no hay evidencia de rendimiento en castellano u otros idiomas.
- Tarea de clarificación no aprendida: el modelo busca en lugar de pedir aclaración ante consultas ambiguas (39 de 40 prompts held-out), atribuido a un desequilibrio del dataset de entrenamiento. En producción, esto puede provocar búsquedas innecesarias ante peticiones vagas.
- Retry search limitado: el modelo reintenta con nueva consulta solo el 62,5% de las veces tras un fallo de búsqueda; en el resto se abstiene o responde tras el primer fallo.
- Dependencia de la plantilla de chat: el nombre InModel-05 se inyecta mediante el chat template incluido ("Your name is InModel-05." al final del system prompt o como turno de sistema). Si se reemplaza la plantilla, debe conservarse esa línea para mantener la identidad.
- Riesgo de alucinación: el modelo está entrenado para responder solo desde pasajes recuperados y abstenerse cuando no hay respuesta, pero no se proporcionan datos sobre tasas de alucinación en dominios fuera de la evaluación del autor.
- Archivos MLX no verificados: el autor indica que los archivos MLX están incluidos pero no fueron ejecutados; su funcionamiento no está garantizado.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-12B-it puede tener sus propios términos que deben verificarse por separado.
- Caveat de producción: el modelo aprende habilidades, no hechos; los hechos deben provenir de la recuperación en tiempo de ejecución, por lo que la calidad del sistema depende del pipeline de recuperación (el autor reporta resultados con el top 5 de pasajes del pipeline completo en 260 preguntas, pero el detalle completo no está en la información disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/magicsoftio/InModel-05-MLX
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Empresa desarrolladora: https://magicsoft.io
