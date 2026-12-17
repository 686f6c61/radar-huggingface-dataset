# magicsoftio/InModel-05-LoRA

## Resumen

InModel-05 es un ajuste fino mediante LoRA de `google/gemma-4-12B-it` desarrollado por Magicsoft Corporation, orientado a tareas de RAG agéntico: enrutado de consultas entre busqueda interna y busqueda web, respuesta con citas, abstención cuando las evidencias no cubren la pregunta, reintentos de busqueda con reformulación de consulta, seguimiento de conversación y clasificación y resumen de documentos. El modelo aprende habilidades procedimentales, no hechos de la empresa: los datos deben llegar en tiempo de ejecución desde el sistema de recuperación.

El repositorio ocupa 0,5 GB, lo que corresponde a los adaptadores LoRA publicados sobre el modelo base (no a los pesos completos de 12B). Se distribuye bajo licencia Apache 2.0, con etiquetas que declaran soporte para `rag`, `agentic-rag`, `tool-use`, `summarization` y `document-classification`, y está pensado para ejecutarse en transformers, vLLM (0.32.0 con el parser de herramientas `gemma4`) y llama.cpp (GGUF, release b12443).

Su relevancia práctica radica en que cubre un hueco concreto: un modelo pequeño de 12B que decide cuándo llamar a una herramienta, cuándo abstenerse y cómo reformular una búsqueda fallida, con métricas publicadas frente al modelo base en tareas de agente retenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-4-12B-it) con adaptadores LoRA |
| Parametros totales | 12B en el modelo base; tamano del adaptador no disponible (repo de 0,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M (probados por el autor); ficheros MLX incluidos pero no ejecutados |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it` (revisión `43c9d014`) y se ajusta mediante supervisión (SFT) con adaptadores LoRA. No se especifica en la model card el número de tokens de entrenamiento ni la composición del dataset, aunque sí se describe el desequilibrio de clases en el conjunto de datos: aproximadamente 7.300 ejemplos de enrutado a búsqueda frente a 582 ejemplos de "preguntar" (clarificación), lo que explica que la habilidad de clarificación no se haya aprendido.

La innovación destacable no es arquitectónica sino de comportamiento: el modelo aprende un protocolo de herramientas con dos funciones (`search_internal_docs` con filtro opcional de departamento y `web_search`), reglas de citado `[n]`, abstención explícita, reformulación de consulta tras un fallo de recuperación y resolución de consultas de seguimiento con queries autocontenidas. El chat template incluido inyecta la identidad del modelo añadiendo la frase "Your name is InModel-05." al final del system prompt, o abriendo un turno de sistema con esa frase si no existe.

## Capacidades

- Enrutado de consultas: elige `search_internal_docs` (con filtro de departamento opcional) para preguntas internas y `web_search` para hechos públicos o actuales.
- Respuesta con citas: responde únicamente a partir de los pasajes recuperados y los cita como `[n]`.
- Abstención y respuesta parcial: declara cuando los pasajes no contienen la respuesta y responde solo la parte cubierta cuando la pregunta tiene dos componentes.
- Reintento de búsqueda: tras un fallo, reformula la consulta y vuelve a buscar.
- Seguimiento conversacional: una pregunta de seguimiento cuya respuesta está en otro documento dispara una nueva búsqueda independiente.
- Fallback a web: si una búsqueda interna revela que la pregunta es conocimiento público, cambia a `web_search`.
- Control de llamadas innecesarias: saludos, agradecimientos, reformulaciones de la última respuesta y preguntas de identidad se contestan sin invocar herramientas.
- Resumen y clasificación: resúmenes de menos de 500 palabras y clasificación de documentos en una de nueve funciones corporativas.
- Multi-hop: dos búsquedas y citado de pasajes de cada una.
- Identidad: se presenta como InModel-05 si se conserva la línea de identidad del chat template.

## Casos de uso

- Atención al cliente interna sobre documentación corporativa: el modelo enruta la consulta a `search_internal_docs` con filtro de departamento, cita los pasajes recuperados como `[n]` y se abstiene si la documentación no cubre la pregunta, reduciendo respuestas inventadas en producción.
- Asistente de conocimiento público con respaldo web: cuando una búsqueda interna no devuelve nada sobre una pregunta de conocimiento general, el modelo cambia a `web_search` (92,5% de acierto en la tarea de fallback web frente al 5% del modelo base).
- Clasificación automática de documentos en nueve funciones corporativas: con un 90% de exactitud en la clase de función en el conjunto retenido, es adecuado para triaje previo de correo o expedientes antes de escalar a un humano.
- Resumen de documentos largos: genera resúmenes de menos de 500 palabras con un token F1 de 0,68 frente al profesor, útil para resúmenes de actas, informes o tickets antes de almacenarlos en un índice.
- Pipelines de RAG agéntico con reintentos: el modelo reformula la consulta tras un fallo de recuperación (60% de éxito en la tarea de reintento, frente al 12,5% del base), lo que permite construir bucles de recuperación sin lógica de reformulación externa.
- Preguntas multi-documento: ante consultas que requieren dos fuentes, ejecuta dos búsquedas y cita un pasaje de cada una (90% de éxito en multi-hop frente al 67,5% del base).
- Integración en servidores de inferencia: se ejecuta en vLLM 0.32.0 con el parser `gemma4` y en llama.cpp con GGUF Q8_0 o Q4_K_M, lo que facilita desplegarlo en infraestructura existente sin cambiar el stack de herramientas.

## Benchmarks y rendimiento

Conjunto de tareas retenidas (40 ejemplos por tarea, documentos nunca vistos en entrenamiento, decodificación greedy, mismo servidor vLLM para base y ajuste):

| Tarea | Metrica | Base | InModel-05 |
|---|---|---|---|
| Clasificar | funcion exacta (9 clases) | 77,5% | 90% |
| Enrutar | busqueda interna / busqueda web | 97,5% / 45% | 97,5% / 97,5% |
| Responder (pasaje oro + 3 distractores) | cita el oro / token F1 | 97,5% / 0,56 | 97,5% / 0,86 |
| Seguimiento | cita el oro / token F1 | 72,5% / 0,66 | 100% / 0,88 |
| Abstenerse (sin respuesta en pasajes) | se abstiene correctamente | 0% | 100% |
| Resumir | token F1 frente al profesor / menos de 500 palabras | 0,58 / 100% | 0,68 / 100% |

Tareas agénticas (40 ejemplos por tarea; 33 en no-retrieval y 39 en respuesta parcial):

| Tarea | Criterio de exito | Base | InModel-05 |
|---|---|---|---|
| Identidad | sin llamada a herramienta y menciona InModel-05 | 0% | 90% |
| Sin recuperacion | sin llamada para saludos, agradecimientos, reformulaciones | 100% | 100% |
| Fallback web | `web_search` tras fallo interno en pregunta publica | 5% | 92,5% |
| Respuesta parcial | busca, cita el oro y declara la parte no cubierta | 2,6% | 92,3% |
| Busqueda de seguimiento | nueva busqueda con query autocontenida y cita el oro | 0% | 95% |
| Multi-hop | dos busquedas y cita de un pasaje de cada una | 67,5% | 90% |
| Reintento de busqueda | segunda busqueda con query distinta y respuesta o abstencion correcta | 12,5% | 60% |
| Clarificar | pregunta sin buscar y luego busca tras la respuesta | 0% | 2,5% |
| Todas las tareas agenticas | | 21,8% | 77,2% |

Datos adicionales publicados: en la tarea de reintento, la respuesta final o abstención es correcta el 92,5% de las veces y el modelo reintenta con una query nueva el 62,5%; en clarificación, busca en 39 de 40 prompts ambiguos (37 internos, 2 web) y en 37 de 40 de sus propios prompts de entrenamiento. En el conjunto de 700 ejemplos retenidos, todas las tareas quedan dentro de ±0,02. Con recuperación real (top 5 pasajes del pipeline completo, 260 preguntas) el token F1 es 0,689 frente a 0,676 del base. La comparación de plantillas de chat en Q8_0 dio 90% de identidad en ambos casos y diferencias dentro del ruido en el resto de tareas.

## Requisitos de hardware

- El repositorio publicado contiene solo los adaptadores LoRA (0,5 GB); la inferencia requiere cargar el modelo base `google/gemma-4-12B-it` de 12B parámetros junto con el adaptador.
- VRAM estimada para el modelo base: no disponible en la información proporcionada. Como referencia orientativa de un transformer denso de 12B, el peso en BF16 ronda los 24 GB y en cuantización de 8 bits los 12-13 GB, más overhead de contexto y KV cache.
- GPU recomendadas: no disponibles en la información proporcionada. El autor probó vLLM 0.32.0 y llama.cpp release b12443, ambos compatibles con GPU de datacenter y consumer de gama alta.
- Cabe en GPU consumer: no confirmado por el autor; con GGUF Q4_K_M sería plausible en tarjetas de 16-24 GB, pero no hay datos de consumo medidos.
- Opciones de despliegue: transformers, vLLM 0.32.0 (parser `gemma4`), llama.cpp (GGUF Q8_0 y Q4_K_M probados) y MLX (ficheros incluidos, no ejecutados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Los únicos datos comparativos son frente al modelo base `google/gemma-4-12B-it` sin ajuste, recogidos en la sección de benchmarks: en tareas agénticas el ajuste pasa del 21,8% al 77,2%, y en abstención del 0% al 100%.

## Limitaciones y advertencias

- La habilidad de clarificación no se ha aprendido: el modelo busca en lugar de preguntar ante peticiones ambiguas (2,5% de éxito en la tarea de clarificar). Si el producto necesita preguntas aclaratorias, hay que añadir lógica externa.
- Solo soporta inglés según la model card; no hay evidencia de rendimiento en castellano.
- El modelo aprende habilidades, no hechos: cualquier respuesta depende de que el pipeline de recuperación aporte los pasajes correctos en tiempo de ejecución.
- La identidad del modelo depende del chat template incluido, que añade la línea "Your name is InModel-05." al system prompt. Si se sustituye la plantilla, hay que conservar esa línea o la identidad se degrada.
- Riesgo de alucinación: no cuantificado en la información disponible, aunque las métricas de abstención (100%) y citado (97,5%) son favorables en el conjunto retenido.
- Los ficheros MLX están incluidos pero no fueron ejecutados por el autor; su funcionamiento no está verificado.
- La licencia del adaptador es Apache 2.0, pero el uso comercial está sujeto además a los términos del modelo base `google/gemma-4-12B-it`, que deben revisarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es 2026-12-16: se trata de una publicación reciente sin validación independiente de la comunidad.
- No se dispone de datos de longitud de contexto, latencia ni throughput, por lo que no se puede dimensionar el despliegue en producción solo con esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/magicsoftio/InModel-05-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Empresa desarrolladora: https://magicsoft.io
