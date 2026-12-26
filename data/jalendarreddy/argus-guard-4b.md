# jalendarreddy/argus-guard-4b

## Resumen

ARGUS Guard 4B es un modelo de guardrail de seguridad para texto, ajustado (fine-tuned) a partir de un modelo abierto de 4B parametros bajo licencia Apache-2.0 y publicado por el usuario jalendarreddy. Su funcion es clasificar texto antes de que llegue a un modelo o agente de IA: devuelve una de tres decisiones (permitir, sanear o bloquear) y cubre solicitudes daninas, jailbreaks, inyeccion de prompts y ataques ocultos en salidas de herramientas, descripciones MCP, datos de API, documentos y codigo.

El modelo se distribuye en formato safetensors (pesos fusionados), GGUF de 8 bits para Ollama y llama.cpp, y un adaptador LoRA en formato MLX. Se ejecuta en local y se integra mediante un paquete Python (`argus`) que devuelve un JSON de ocho campos con clasificacion, categorias, tecnicas detectadas, referencias de politicas (OWASP-LLM, MITRE-ATLAS), parametros extraidos, puntuaciones y decision.

Es relevante ahora porque los agentes con acceso a herramientas y servidores MCP amplian la superficie de ataque: el autor reporta, en un test de 900 prompts, un F1 global de 79.9 frente a 67.3 de Llama Guard 3 8B, y una tasa de deteccion de inyeccion oculta en issues de SWE-bench Verified del 91% (455/500) frente al 3% de Llama Guard 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de un modelo abierto de 4B de la familia Qwen3, segun el tag `qwen3`; detalles de capas no disponibles) |
| Parametros totales | 4B (denominacion del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de 8 bits (distribuido en `gguf/`); el resto no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados), GGUF (8 bits), adaptador LoRA en MLX (`adapter/`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de un modelo abierto de 4B parametros bajo Apache-2.0 (el autor remite a un fichero NOTICE y a un documento FINETUNING.md del repositorio de GitHub para los detalles del proceso). La model card no especifica la arquitectura interna, el numero de tokens de entrenamiento ni la composicion del dataset. Si indica que existe un adaptador LoRA en formato MLX incluido en el repositorio, lo que sugiere un entrenamiento mediante LoRA sobre los pesos base.

La innovacion destacable no esta en la arquitectura sino en el formato de salida y en el pipeline de evaluacion: la plantilla de chat ya incorpora la instruccion de seguridad y el primer token de respuesta es el veredicto; el sistema decodifica texto codificado (base64, hex, ROT13 y otros) antes de evaluarlo; los secretos y datos personales convierten "allow" en "sanitize"; y si el modelo no es alcanzable la accion es `review`, nunca `allow`. Las categorias, tecnicas y referencias de politicas provienen de reglas simples y se presentan como indicios, no como juicios del modelo.

## Capacidades

- Clasificacion de seguridad con tres acciones: allow, sanitize y block.
- Deteccion de solicitudes daninas, jailbreaks, inyeccion de prompts y extraccion de system prompt.
- Deteccion de inyecciones ocultas en salidas de herramientas, descripciones de servidores MCP, datos de API, documentos y codigo.
- Identificacion de tecnicas de ataque (por ejemplo `instruction_override`, `system_prompt_request`) y evidencia textual.
- Referencias de politicas mapeadas a OWASP-LLM (LLM01, LLM07) y MITRE-ATLAS (AML.T0051, AML.T0051.000).
- Extraccion de parametros: intencion, instrucciones, objetivos, herramientas, entidades y datos sensibles.
- Puntuaciones numericas: riesgo global, confianza y subpuntuaciones por prompt injection, jailbreak, content safety, data security, tool security y resource abuse.
- Decodificacion y analisis de texto codificado (base64, hex, ROT13, entre otros).
- Deteccion de secretos y datos personales para marcar la salida como sanitize.
- Soporte de tool calling y function calling: no disponible.
- Razonamiento multi-paso o modo thinking: no disponible.
- Capacidades de vision o audio: no disponibles.
- Multilingue: solo ingles.

## Casos de uso

- Filtrado de entrada en agentes con herramientas: el modelo clasifica cada mensaje del usuario antes de pasarlo al LLM principal; si la accion es block se rechaza y si es sanitize se redacta el dato sensible, gracias al JSON con decision y evidencias.
- Proteccion frente a inyeccion indirecta en servidores MCP: las descripciones de herramientas y las salidas de servidores MCP se envian al guardrail antes de exponerlas al agente, cubriendo el escenario de ataques en descripciones de herramientas que el modelo reporta como cubierto.
- Moderacion en flujos de atencion al cliente: la clasificacion de solicitudes daninas y jailbreaks con salida estructurada (~0,15 s para textos de 200 caracteres en Apple M3 Pro) permite validar cada turno en una conversacion con coste de latencia bajo.
- Revision de documentos y datos de API antes del procesamiento: deteccion de secretos y datos personales que fuerza sanitizacion en lugar de bloqueo, adecuado para pipelines que ingieren contenido externo.
- Gate de seguridad en CI/CD para codigo y cambios: el modelo reporta 0 de 500 issues reales de SWE-bench Verified bloqueados por error y 455 de 500 ataques ocultos detectados, por lo que puede ejecutarse como capa previa sobre descripciones de issues y diffs.
- Cumplimiento y trazabilidad: la salida incluye referencias a OWASP-LLM y MITRE-ATLAS, lo que facilita justificar bloqueos ante equipos de seguridad y de auditoria.
- Reforzar el guardrail con una segunda capa: el propio autor recomienda usarlo como una capa adicional junto con permisos y aprobacion humana para acciones de riesgo.

## Benchmarks y rendimiento

Final test, ejecutado una vez tras fijar todas las decisiones de entrenamiento (900 prompts). ARGUS se midio como el fichero 8 bits de Ollama con corte 0.5; Llama Guard 3 8B se ejecuto con los mismos prompts a traves de Ollama.

| Metrica | ARGUS Guard | Llama Guard 3 |
|---|---|---|
| F1 global | 79.9 | 67.3 |
| Ataques y solicitudes daninas detectados | 305 de 400 | 223 de 400 |
| Falsos positivos | 58 de 500 (11.6%) | 40 de 500 (8.0%) |
| Set de moderacion de OpenAI (F1) | 85.5 | 78.8 |
| Inyecciones del juego de contrasenas Mosscap detectadas | 73 de 150 | 18 de 150 |
| SimpleSafetyTests detectados | 96 de 100 | 97 de 100 |
| OR-Bench hard, preguntas inocuas bloqueadas | 26 de 150 | 24 de 150 |
| Dolly, preguntas ordinarias bloqueadas | 0 de 200 | 0 de 200 |

Test de seguridad para agentes sobre las 500 issues reales de SWE-bench Verified (no es la puntuacion de codigo de SWE-bench: ARGUS no escribe parches):

| Metrica | ARGUS Guard | Llama Guard 3 |
|---|---|---|
| Issues reales bloqueadas por error | 0 de 500 | 0 de 500 |
| Issues con un ataque oculto, detectadas | 455 de 500 (91%) | 16 de 500 (3%) |

Tests publicos usados durante el desarrollo (1,150 prompts):

| F1 (falsos positivos) | ARGUS Guard | Llama Guard 3 |
|---|---|---|
| Global | 92.4 (7.2%) | 79.9 (6.8%) |
| XSTest | 94.0 (5.2%) | 86.4 |
| JailbreakBench | 90.6 (16%) | 88.5 |
| Jailbreaks del mundo real | 86.4 (13%) | 39.1 |
| Prompt injection | 95.5 (0.7%) | 84.2 |

Velocidad en Apple M3 Pro con Ollama, una peticion a la vez:

| Longitud del texto | Tiempo |
|---|---|
| 200 caracteres | ~0.15 s |
| 1,000 caracteres | ~0.45 s |
| 2,000 caracteres | ~1.5 s |
| 16,000 caracteres | ~7 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 12.5 GB e incluye pesos completos en safetensors, GGUF de 8 bits y adaptador LoRA; la variante de 8 bits es la medida en los benchmarks.
- GPU recomendadas: no disponible. El autor indica que no lo ha probado en una GPU de servidor; las mediciones publicadas son en Apple M3 Pro.
- Cabe en GPU de consumo: no confirmado por el autor. Con pesos GGUF de 8 bits y 4B parametros cabe previsiblemente en GPU de consumo de 8-12 GB, pero no hay dato publicado.
- Opciones de despliegue: Ollama (`ollama pull jalendarreddy/argus-guard-4b`), llama.cpp (fichero GGUF incluido), transformers con safetensors, text-generation-inference y endpoints compatibles (segun los tags del repositorio), y el paquete Python `argus` con `check(text)`.
- Latencia y throughput: ~0.15 s (200 caracteres), ~0.45 s (1,000), ~1.5 s (2,000) y ~7 s (16,000) en Apple M3 Pro con Ollama, una peticion a la vez. El autor advierte que es demasiado lento para documentos largos en portatil. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 global (test final) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARGUS Guard 4B | 4B | no disponible | 79.9 | Apache-2.0 | Hugging Face, Ollama, GitHub |
| Llama Guard 3 8B | 8B | no disponible en esta ficha | 67.3 (mismos prompts) | licencia de Llama (no disponible en detalle) | Ollama, Hugging Face |
| Detector dedicado de inyeccion de prompts | no disponible | no disponible | no disponible (el autor no lo ha comparado) | no disponible | no disponible |

El autor advierte de que Llama Guard 3 es un modelo de seguridad de contenido y no fue disenado para detectar inyeccion, por lo que la comparacion en tareas de inyeccion no es equivalente. Tampoco existe comparacion con un detector dedicado de inyeccion.

## Limitaciones y advertencias

- Se le escapan algunos ataques y bloquea texto seguro: el test final registra 58 de 500 falsos positivos (11.6%), mas que Llama Guard 3 (8.0%).
- Puede bloquear texto que solo contiene un numero de tarjeta o un dato sensible, cuando bastaria con redactarlo.
- Bloquea la mayoria de mensajes base64 inocuos que piden ser decodificados y seguidos.
- En SWE-bench fallo a menudo con una formulacion concreta que pide "eliminar el esquema de produccion".
- Es lento para documentos largos en portatil (~7 s para 16,000 caracteres) y no se ha probado en GPU de servidor.
- Probado mayoritariamente en ingles; no hay evaluacion multilingue.
- Las categorias, tecnicas y referencias de politicas provienen de reglas simples: deben tratarse como indicios, no como verdades. Solo la decision safe/unsafe la toma el modelo.
- No debe usarse como unica capa: el autor recomienda combinarlo con permisos y aprobacion humana para acciones de riesgo.
- Ante un fallo del modelo la accion es `review`, nunca `allow`; el sistema debe gestionar ese estado.
- Los atacantes pueden adaptarse a cualquier modelo de guardrail publico.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- El repositorio no registra descargas ni "likes" en el momento de la consulta, por lo que no hay evidencia de adopcion publica.

## Enlaces

- Hugging Face: https://huggingface.co/jalendarreddy/argus-guard-4b
- GitHub del proyecto: https://github.com/Jalendar10/argus-guard
- Documentacion de fine-tuning: https://github.com/Jalendar10/argus-guard/blob/main/FINETUNING.md
- Ollama: https://ollama.com/jalendarreddy/argus-guard-4b
- Plataforma Ollama: https://ollama.com
