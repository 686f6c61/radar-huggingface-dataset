# magicsoftio/InModel-05

## Resumen

InModel-05 es un ajuste fino supervisado (SFT) de google/gemma-4-12B-it desarrollado por Magicsoft Corporation, orientado a tareas de RAG agéntico: enrutamiento de consultas, respuesta con citas, abstención cuando no hay evidencia y reintento de búsquedas. El modelo aprende habilidades procedimentales (no hechos de empresa), de modo que los datos concretos deben llegar siempre desde la recuperación en tiempo de ejecución.

Se distribuye bajo licencia Apache 2.0 en formato safetensors con arquitectura gemma4_unified, y según el autor funciona con transformers, vLLM 0.32.0 (parser de herramientas `gemma4`) y llama.cpp (GGUF, build b12443). El repositorio ocupa 24,0 GB y el idioma declarado es únicamente inglés.

Su relevancia radica en que ataca un problema habitual en asistentes documentales: el modelo base tiende a responder de memoria, no abstenerse y no reintentar búsquedas fallidas. InModel-05 mejora de forma sustancial métricas como la abstención correcta (de 0 % a 100 %) o el fallback a búsqueda web (de 5 % a 92,5 %) frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer, segun el tipo de modelo del repo) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q8_0 y Q4_K_M evaluados por el autor); MLX incluido pero no probado |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it (revision `43c9d014`) y se somete a un ajuste fino supervisado (SFT) por parte de Magicsoft Corporation. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, aunque si describe la mezcla de tareas: enrutamiento hacia `search_internal_docs` (con filtro opcional de departamento) o `web_search`, respuesta con citas `[n]`, abstención o respuesta parcial, reintento con reescritura de consulta, seguimiento con búsqueda independiente, fallback web, no invocar herramientas en saludos o agradecimientos, resumen bajo 500 palabras y clasificación en nueve funciones de empresa.

Un detalle tecnico relevante es que la identidad del modelo se inyecta mediante la plantilla de chat incluida: anade "Your name is InModel-05." al final del system prompt (o abre un turno de sistema con esa frase si no existe). Si se reemplaza la plantilla, debe conservarse esa linea para mantener la autoidentificacion. El autor indica que los pesos se entrenaron con el nombre de trabajo InModel-r05 y que la plantilla es lo que fija el nombre final.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de contexto multi-turno.
- Enrutamiento de consultas entre busqueda interna (`search_internal_docs`, con filtro de departamento) y busqueda web (`web_search`).
- Respuesta con citas explicitas `[n]` basadas exclusivamente en los pasajes recuperados.
- Absteción cuando los pasajes no contienen la respuesta y respuesta parcial cuando solo cubren parte de la pregunta.
- Reintento de busqueda con reescritura de consulta tras un fallo de recuperacion.
- Gestion de preguntas de seguimiento mediante busquedas independientes (no reutiliza la consulta literal).
- Fallback automatico a busqueda web cuando una consulta interna resulta ser conocimiento publico.
- Evita llamadas innecesarias a herramientas en saludos, agradecimientos, reformulaciones y preguntas de identidad.
- Resumen de documentos con limite de 500 palabras.
- Clasificacion de documentos en nueve funciones de empresa.
- Soporte de tool calling / function calling (parser `gemma4` en vLLM).
- Capacidad multimodal declarada por el pipeline image-text-to-text del repositorio, aunque la model card no detalla el uso de vision.

## Casos de uso

- Asistente interno de documentacion corporativa: el modelo enruta la consulta a `search_internal_docs` con filtro de departamento y responde citando los pasajes `[n]`, lo que permite auditar la procedencia de cada afirmacion en portales de conocimiento interno.
- Atencion al cliente con base de conocimiento: ante preguntas frecuentes, responde solo con evidencia recuperada y se abstiene cuando el tema no esta cubierto, reduciendo respuestas inventadas en produccion.
- Clasificacion automatica de documentos entrantes: asigna cada documento a una de las nueve funciones de empresa, con un 90 % de exactitud en el conjunto de evaluacion del autor frente al 77,5 % del modelo base.
- Generacion de resumenes ejecutivos: produce resúmenes de hasta 500 palabras con un token F1 de 0,68 frente al profesor (0,58 del base), adecuado para boletines internos y actas.
- Agentes de busqueda multi-paso: para preguntas que requieren dos documentos, el modelo ejecuta dos busquedas y cita un pasaje de cada una (90 % de exito en la tarea multi-hop evaluada).
- Pipeline de RAG con reintento: cuando la primera recuperacion falla, reescribe la consulta y vuelve a buscar; util en indices grandes donde las consultas literales del usuario rinden mal.
- Asistente con fallback a web: en preguntas de actualidad o conocimiento publico, cambia a `web_search` tras un fallo interno (92,5 % en la evaluacion), apropiado para asistentes mixtos internos/externos.
- Integracion en vLLM o llama.cpp para despliegue en produccion: el autor ha probado vLLM 0.32.0 con parser `gemma4` y llama.cpp build b12443 con GGUF.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion del autor sobre documentos no vistos en entrenamiento, con decodificacion greedy y el mismo servidor vLLM para base y ajuste. Cada tarea tiene 40 ejemplos salvo indicacion.

| Tarea | Metrica | Base | InModel-05 |
|---|---|---|---|
| Classify | funcion exacta (9 clases) | 77,5 % | 90 % |
| Route | busqueda interna / busqueda web | 97,5 % / 45 % | 97,5 % / 97,5 % |
| Answer (pasaje oro + 3 distractores) | cita el oro / token F1 | 97,5 % / 0,56 | 97,5 % / 0,86 |
| Follow-up | cita el oro / token F1 | 72,5 % / 0,66 | 100 % / 0,88 |
| Abstain (sin respuesta en pasajes) | se abstiene correctamente | 0 % | 100 % |
| Summarize | token F1 vs profesor / menos de 500 palabras | 0,58 / 100 % | 0,68 / 100 % |
| Identity | sin llamada a herramienta y menciona InModel-05 | 0 % | 90 % |
| No retrieval | sin llamada a herramienta en saludos y similares | 100 % | 100 % |
| Web fallback | `web_search` tras fallo interno en pregunta publica | 5 % | 92,5 % |
| Partial answer | busca, cita el oro y senala la parte no cubierta | 2,6 % | 92,3 % |
| Follow-up search | nueva busqueda con consulta independiente y cita el oro | 0 % | 95 % |
| Multi-hop | dos busquedas y cita un pasaje de cada una | 67,5 % | 90 % |
| Retry search | tras fallo, segunda busqueda con consulta distinta y respuesta o abstencion correcta | 12,5 % | 60 % |
| Clarify | pregunta sin buscar y luego busca tras la respuesta | 0 % | 2,5 % |
| Todas las tareas agenticas | media | 21,8 % | 77,2 % |

Notas adicionales del autor: en retry search, la respuesta final o la abstencion es correcta el 92,5 % de las veces y el modelo reintenta con una consulta nueva el 62,5 %; la tarea de aclaracion (clarify) no se aprende, ya que el modelo busca en 39 de 40 prompts ambiguos y tambien en 37 de 40 de sus propios prompts de entrenamiento. En recuperacion real (top 5 pasajes, 260 preguntas), el token F1 es 0,689 con la plantilla nueva frente a 0,676 con la anterior, y la identidad se mantiene en 90 % en ambos casos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 24,0 GB en safetensors; el modelo base es de 12B, pero el autor no publica requisitos de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; el autor solo menciona pruebas con GGUF Q8_0 y Q4_K_M en llama.cpp, sin especificar hardware.
- Opciones de despliegue: transformers, vLLM 0.32.0 con parser de herramientas `gemma4` (probado) y llama.cpp build b12443 con GGUF (probado). Se incluyen archivos MLX, aunque el autor indica que no se ejecutaron.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas agenticas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InModel-05 | no disponible (base 12B) | no disponible | 77,2 % en tareas agenticas propias; 90 % classify; 100 % abstain | apache-2.0 | Hugging Face |
| google/gemma-4-12B-it (base) | 12B (segun nombre del modelo) | no disponible | 21,8 % en tareas agenticas propias; 77,5 % classify; 0 % abstain | no disponible en la informacion | Hugging Face |
| Otras alternativas de RAG agentico | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos es frente al modelo base, que es el punto de referencia natural del ajuste. No se dispone de datos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el idioma declarado es `en`, sin soporte multilingue documentado.
- La tarea de aclaracion (clarify) no esta aprendida: con peticiones ambiguas el modelo busca en lugar de preguntar (39 de 40 casos), y la causa es el desbalance del dataset (unos 582 ejemplos de "ask" frente a unos 7.300 de enrutamiento a busqueda).
- El reintento de busqueda solo se activa en el 62,5 % de los casos; en el resto se abstiene o responde tras el primer fallo.
- La autoidentificacion depende de la plantilla de chat incluida; si se sustituye, debe conservarse la linea "Your name is InModel-05." o el modelo puede presentarse con el nombre de trabajo anterior.
- El modelo no almacena hechos de empresa: cualquier respuesta factual depende de la calidad de la recuperacion en tiempo de ejecucion.
- Riesgo de alucinacion no cuantificado fuera de los conjuntos de evaluacion del autor; las metricas de abstencion y citado son del propio desarrollador, sin replicacion independiente.
- Los archivos MLX se incluyen pero no fueron ejecutados por el autor.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base google/gemma-4-12B-it, que no se detallan en la informacion disponible.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/magicsoftio/InModel-05
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Desarrollador: https://magicsoft.io
