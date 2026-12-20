# EryriLabs/gemma-4-12b-cymraeg-v6-GGUF

## Resumen

EryriLabs/gemma-4-12b-cymraeg-v6-GGUF es la distribucion cuantizada en formato GGUF del modelo conversacional en gales (cymraeg) de la linea Gemma 4 de EryriLabs. Se trata de un ajuste fino de `google/gemma-4-12b-it` (11.907.350.576 parametros) que anade un preentrenamiento continuado sobre aproximadamente 307 millones de tokens de texto abierto en gales (el split completo de MADLAD-400 en gales mas los corpus de techiaith) seguido de un ajuste supervisado conversacional. El resultado es un modelo bilingue gales-ingles orientado a conversacion natural en gales.

La relevancia de esta release radica en que cubre un nicho poco atendido: los modelos abiertos de calidad para gales son escasos, y la unica comparacion de clase 7B disponible es `BangorAI/Mistral-7B-Cymraeg-Welsh-v2`. El autor publica una evaluacion ciega con juez LLM que muestra ventajas claras en conversacion multiturno (4.34 frente a 3.74) y en comportamiento conversacional (ausencia de plantillas de asistente, menos rechazos injustificados), aunque reconoce que BangorAI mantiene ventaja en prosa larga y en juicio por turno unico.

Esta release GGUF solo publica la cuantizacion `Q6_K`, validada con una compuerta de corrupcion antes de la subida. No se publican `Q8_0` ni `Q4_K_M` por falta de presupuesto en la ejecucion, aunque son regenerables desde el repositorio fuente. Los pesos fusionados en bf16 no estan publicados en ningun sitio: se regeneran a partir del modelo base mas los tres adaptadores documentados en el repositorio fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Gemma 4 12B IT) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K (unica publicada); Q8_0 y Q4_K_M regenerables desde el repositorio fuente |
| Idiomas soportados | Gales (cy), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y derivados) |
| Modelo base | `google/gemma-4-12b-it` (via `EryriLabs/gemma-4-12b-cymraeg-v6`) |
| Tamano del repositorio | 48.2 GB |
| Descargas | 836 |
| Fecha de creacion | 2026-08-21 |
| Ultima actualizacion | 2026-12-20 |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12b-it` y sigue un pipeline de tres etapas documentado en el repositorio fuente: (1) preentrenamiento continuado sobre aproximadamente 307 millones de tokens de texto abierto en gales, que incluye el split completo de MADLAD-400 en gales y los corpus abiertos de techiaith (Universidad de Bangor) y del sector publico gales; los embeddings se entrenan en la primera etapa; (2) ajuste supervisado conversacional; y (3) los tres adaptadores que se documentan en el repositorio fuente y a partir de los cuales se regeneran los pesos fusionados en bf16.

La linea evolutiva del proyecto se mide en tokens de preentrenamiento continuado: v2 con 5.9M tokens crudos, v5 con 71M y v6 con 307M. El autor senala que el salto de v5 a v6 compra mas coherencia y reparacion de hechos que elegancia oracional: en comparacion por pares v6 frente a v5 se obtienen 16 victorias, 16 empates y 8 derrotas. El ajuste conversacional incorpora control de registro `ti`/`chi` (tratamiento informal y formal en gales), un aspecto morfologico y pragmatico especifico del idioma.

## Capacidades

- Generacion de texto conversacional en gales e ingles, con retencion completa del ingles (fluidez 4.90 y 20/20 respuestas buenas en ingles segun la evaluacion del autor).
- Razonamiento multiturno con memoria entre turnos: en la prueba de 14 turnos fijos con historial obtiene 4.34 frente a 3.74 del competidor, con la mayor ganancia en memoria entre turnos (3.92 a 4.46).
- Control de registro `ti`/`chi` en gales, con 5 fallos por 100 respuestas frente a 15 del modelo de BangorAI.
- Comportamiento conversacional limpio: 0 apariciones de plantillas de asistente y 1 rechazo injustificado por 100 respuestas frente a 25 y 17 respectivamente en BangorAI.
- Capacidad de mutacion de texto (el autor indica que "realiza mutaciones mucho mejor que las explica").
- Soporte de modo pensamiento (thinking) desactivable; la configuracion recomendada lo desactiva.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp y sus derivados.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Atencion al cliente en gales: el modelo gestiona conversaciones multiturno con control de registro `ti`/`chi`, lo que permite adaptar el trato al cliente de forma automatica. La evaluacion de 14 turnos con historial muestra que mantiene el contexto entre turnos mejor que el competidor directo.
- Asistentes conversacionales para administracion publica galesa: el sector publico gales es uno de los proveedores de datos de entrenamiento, y el modelo produce respuestas listas para conversacion en 67 de cada 100 casos, con ausencia total de plantillas de asistente que delaten un tono robotico.
- Traduccion y redaccion asistida ingles-gales: con retencion completa del ingles (fluidez 4.90) y buen gales conversacional, sirve para redactar borradores bilingues y revisar textos en gales en entornos donde no hay hablantes nativos disponibles.
- Correccion y mutacion de texto en gales: el autor indica que el modelo realiza mutaciones (mutaciones consonantivas del gales) mucho mejor que las explica, por lo que es adecuado para tareas de reescritura, correccion ortografica y normalizacion de textos, no para ensenar gramatica.
- Despliegue local en estaciones de trabajo: al estar en GGUF Q6_K y con 11.9B parametros, se puede ejecutar con llama.cpp en hardware consumer de gama alta, lo que permite procesar datos en gales sin salida a la nube, relevante para organismos publicos con requisitos de soberania de datos.
- Chatbot educativo para aprendizaje de gales: el control de registro `ti`/`chi` y la naturalidad conversacional lo hacen util en tutoria de conversacion, siempre que se limite la generacion a unos 160 tokens y se use muestreo para evitar bucles.
- Generacion de respuestas cortas en pipelines de datos: con `max_new_tokens` limitado a 160 y decodificacion por muestreo, puede integrarse en pipelines de generacion masiva de respuestas conversacionales en gales para aumentar datasets o generar variantes.

## Benchmarks y rendimiento

Evaluacion ciega con juez LLM (Opus), 40 prompts en gales, mismas condiciones para todos los brazos. El juez no es hablante nativo, por lo que el autor advierte que los hallazgos estructurales son fiables y los juicios finos de estilo menos.

| Modelo | Fluidez | Gramatica | Tarea | Respuestas listas para conversacion | Bucles |
|---|---|---|---|---|---|
| v2 (5.9M tokens crudos) | 4.00 | 3.85 | 3.20 | 20/40 | 4 |
| v5 (71M CPT) | 3.90 | 3.85 | 3.23 | 22/40 | 4 |
| v6 greedy (307M CPT) | 4.25 | 4.15 | 3.27 | 23/40 | 2 |
| v6 sampled (recomendado) | 4.35 | 4.10 | 3.17 | 22/40 | 0 |
| BangorAI Mistral 7B v2 | 4.85 | 4.65 | 3.35 | 14/40 | 0 |

Comparacion por pares y pruebas adicionales:

| Prueba | Resultado |
|---|---|
| 100 prompts conversacionales nuevos, v6 frente a BangorAI 7B | 66 victorias, 33 derrotas, 1 empate (win rate 66.7%, IC 95% 56.9-75.2, p = 0.0012) |
| Dialogo de 14 turnos con historial | v6 4.34 frente a BangorAI 3.74; por turno 8-2-4; memoria entre turnos 3.92 a 4.46 |
| Examen de 20 prompts de categorias mixtas | BangorAI gana 13 a 7 con los ajustes de envio de cada modelo |
| Calidad de lengua en prosa larga | BangorAI 4.52 frente a 4.18 |
| v6 frente a v5 por pares | 16 victorias, 16 empates, 8 derrotas |
| Ingles retenido | Fluidez 4.90, 20/20 respuestas buenas |

Conteo de banderas por 100 respuestas conversacionales:

| Bandera | Este modelo | BangorAI 7B |
|---|---|---|
| Plantillas de asistente | 0 | 25 |
| Rechazos de peticiones razonables | 1 | 17 |
| Fallos de registro ti/chi | 5 | 15 |
| Respuestas valoradas como listas para conversacion | 67 | 44 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 11.907.350.576 parametros en Q6_K (aproximadamente 6.5 bits por peso mas overhead de metadatos y KV cache), el peso ronda los 9-10 GB; se recomienda reservar 12-14 GB de VRAM para contexto extendido.
- GPU recomendadas: RTX 4090 (24 GB) o superior para contexto largo y lotes; A100 40/80 GB y H100 para despliegues con concurrencia. En GPUs de 12 GB el modelo entra justo con contexto reducido.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 (24 GB) y, con margen ajustado, en RTX 4080 (16 GB) o RTX 4070 Ti Super (16 GB). No cabe en GPUs de 8 GB en Q6_K; para esas seria necesario regenerar Q4_K_M desde el repositorio fuente.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), servidores compatibles con endpoints (el modelo lleva el tag `endpoints_compatible`), y cualquier runtime construido sobre llama.cpp. No se documenta soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor recomienda limitar `max_new_tokens` a 160 y usar muestreo (temperatura 0.3, top_p 0.9, min_p 0.05, repetition_penalty 1.1, thinking desactivado) para evitar bucles y fugas de ingles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Gales conversacional | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs gemma-4-12b-cymraeg-v6 (este) | 11.9B | No disponible | 66.7% win rate en 100 prompts; 4.34 en multiturno | Apache 2.0 | GGUF Q6_K en HF |
| BangorAI/Mistral-7B-Cymraeg-Welsh-v2 | 7B (clase) | No disponible | 33.3% en los mismos 100 prompts; 3.74 en multiturno; mejor prosa larga (4.52 frente a 4.18) | No disponible en la informacion proporcionada | HF |
| google/gemma-4-12b-it (base) | 11.9B | No disponible | No orientado especificamente a gales; es el punto de partida del ajuste | Apache 2.0 | HF |

La comparacion relevante es con `BangorAI/Mistral-7B-Cymraeg-Welsh-v2`, el unico modelo abierto de gales de clase 7B comparable y el mas fuerte segun el autor. El modelo de BangorAI gana en juicio por turno unico (15-5-20 a favor de BangorAI en emparejamiento) y en prosa larga, pero pierde claramente en conversacion multiturno y en comportamiento conversacional (plantillas, rechazos, registro). Frente a su base `google/gemma-4-12b-it`, la mejora en gales proviene del preentrenamiento continuado y del ajuste supervisado conversacional.

## Limitaciones y advertencias

- Respuestas largas: por encima de unos 150 tokens pueden filtrar ingles o entrar en bucles bajo decodificacion greedy. El autor recomienda limitar la generacion a unos 160 tokens y usar muestreo, lo que elimina todas las fallas catastroficas observadas.
- Rechazos no provocados: se observan rechazos raros e injustificados (2 de 80 respuestas en la evaluacion).
- Mutaciones frente a explicaciones: el modelo realiza las mutaciones consonantivas del gales mucho mejor de lo que las explica, por lo que no es fiable como tutor gramatical explicativo.
- Hechos numericos: deben anclarse mediante el prompt de sistema; el modelo puede alucinar datos numericos.
- Registro en conversaciones largas: sin un prompt de sistema en gales, el comportamiento en gales se degrada en conversaciones largas; el autor mide la diferencia con y sin prompt de sistema en el repositorio fuente.
- Evaluacion con juez LLM no nativo: el juez (Opus) no es hablante nativo de gales, por lo que los juicios finos de estilo son menos fiables que los estructurales.
- Cuantizaciones limitadas: solo se publica Q6_K; Q8_0 y Q4_K_M no estan disponibles por falta de presupuesto para convertirlas y validarlas, y el autor advierte que publicar una build de 4 bits sin validar expondria a los usuarios a un defecto de cuantizacion.
- Pesos bf16 no publicados: los pesos fusionados en bf16 no estan en ningun sitio y deben regenerarse desde el modelo base mas los tres adaptadores del repositorio fuente.
- Licencia: Apache 2.0, coherente con el modelo base `google/gemma-4-12b-it`; no se documentan restricciones adicionales de uso comercial en la informacion disponible.
- Aviso del autor: release independiente de hobby e investigacion, proporcionada "tal cual", sin garantias.
- Cobertura limitada de idiomas: solo gales e ingles; no se documenta soporte de otros idiomas.

## Enlaces

- Hugging Face (esta release GGUF): https://huggingface.co/EryriLabs/gemma-4-12b-cymraeg-v6-GGUF
- Repositorio fuente (adaptadores, evaluacion y tarjetas de datos): https://huggingface.co/EryriLabs/gemma-4-12b-cymraeg-v6
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Modelo comparable de BangorAI: https://huggingface.co/BangorAI/Mistral-7B-Cymraeg-Welsh-v2
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
