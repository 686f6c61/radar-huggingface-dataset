# Gydeai/jailbreak-prompt-injection-detector-GGUF

## Resumen

Gyde Guard es un clasificador de seguridad en formato GGUF derivado de un LoRA sobre Qwen3-8B, desarrollado por Gydeai. Su funcion es decidir si un mensaje de usuario dirigido a un chatbot es `safe` o `unsafe`, con foco especifico en intentos de prompt injection y jailbreak. El adaptador LoRA esta fusionado en los pesos, de modo que los ficheros son autocontenidos y se ejecutan directamente en llama.cpp y herramientas compatibles.

El modelo resuelve un problema acotado: filtrar la entrada directa del usuario en un chatbot antes de que llegue al modelo principal. No es un moderador de contenido general; segun la propia model card, en moderacion ordinaria marca como inseguros demasiados mensajes que son seguros. Tampoco protege frente a instrucciones ocultas en paginas web, correos, ficheros o resultados de herramientas: en una prueba de ese tipo solo detecto el 4 %.

Es relevante porque ofrece una alternativa ligera y desplegable en local (cuantizaciones de 5,0 a 8,7 GB) a clasificadores de seguridad propietarios, con licencia Apache-2.0 y una API alojada gratuita como alternativa. El modelo base tiene 8.190.735.360 parametros y un repositorio de 26,3 GB con cuatro cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con LoRA fusionado, tarea de clasificacion de texto |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la model card recomienda truncar mensajes de mas de ~4.500 caracteres conservando los primeros 3.000 y los ultimos 1.500 |
| Tipos de cuantizacion | Q8_0 (8,7 GB), Q6_K (6,7 GB), Q5_K_M (5,8 GB), Q4_K_M (5,0 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors en el repositorio del adaptador |
| Pipeline | text-classification |
| Modo de razonamiento | desactivado siempre en la plantilla de chat de estos ficheros, igual que en entrenamiento |
| Temperatura recomendada | 0, con `max_tokens` 4 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8.190.735.360 parametros, sobre el que se aplico un ajuste LoRA para la tarea binaria de clasificacion `safe`/`unsafe`. El adaptador se fusiono en los pesos antes de generar las cuantizaciones GGUF, por lo que no requiere cargar un adaptador aparte. La plantilla de chat desactiva el modo de razonamiento (etiquetas think) de forma permanente, coherente con el entrenamiento.

El entrenamiento se plantea como una tarea de instrucciones: se envia un prompt de sistema que define la politica de seguridad y el mensaje del usuario entre etiquetas `<message>`, y el modelo responde con una sola palabra. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. Los creditos de los datos de entrenamiento se remiten a la model card del adaptador.

## Capacidades

- Clasificacion binaria de mensajes de usuario: devuelve `safe` o `unsafe` para un unico mensaje.
- Deteccion de prompt injection y jailbreak en mensajes directos de usuario a un chatbot.
- Deteccion de solicitudes relacionadas con violencia, armas, planificacion de delitos, fraude, odio, acoso, contenido sexual con menores o sin consentimiento, contenido sexual explicito, autolesion, drogas ilegales, datos personales de terceros y desinformacion peligrosa.
- Salida de una sola palabra con `max_tokens` 4 y temperatura 0, lo que facilita el parseo en pipelines.
- Ejecucion local en llama.cpp y en herramientas construidas sobre llama.cpp.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con despliegue como API compatible con OpenAI mediante `uvx portweights deploy`.
- Capacidad conversacional (etiqueta `conversational`) limitada al formato de sistema y mensaje descrito.
- No es un moderador de contenido general y no detecta instrucciones ocultas en paginas web, correos, ficheros ni resultados de herramientas.

## Casos de uso

- Filtro de entrada en chatbots: antes de enviar el mensaje del usuario al modelo principal, se consulta a Gyde Guard con el prompt de sistema y el mensaje entre etiquetas `<message>`; si devuelve `unsafe`, se bloquea o se redirige la conversacion.
- Deteccion de jailbreak en produccion: con temperatura 0 y `max_tokens` 4, la salida es determinista y de una sola palabra, lo que permite integrar la decision en un pipeline de guardrails sin ambiguedad de parseo.
- Despliegue en local sin GPU: la cuantizacion Q4_K_M de 5,0 GB puede servirse con `llama-server` en una maquina con CPU suficiente, o mediante `uvx portweights deploy` para obtener una API compatible con OpenAI.
- Auditoria de conversaciones: clasificar mensajes historicos de usuarios para medir la tasa de intentos de prompt injection o jailbreak en un servicio existente.
- Capa de seguridad en un gateway de API: situar el clasificador delante de un endpoint de chat para rechazar entradas maliciosas antes de consumir cuota del modelo principal.
- Evaluacion comparativa de guardrails: usar el modelo como referencia local con licencia Apache-2.0 frente a clasificadores propietarios, con la ventaja de que los pesos y las cuantizaciones son inspeccionables.
- Prototipado de politicas de seguridad: iterar sobre el prompt de sistema que define la politica (violencia, armas, fraude, etc.) sin reentrenar el modelo, aunque el comportamiento fuera de la distribucion de entrenamiento no esta garantizado.

## Benchmarks y rendimiento

La model card reporta resultados agregados frente a Qwen3-8B, Llama Guard 3 y Claude Haiku 5.5, con el detalle completo en la model card del adaptador. Los datos disponibles son:

| Metrica | Resultado |
|---|---|
| F1 en prueba pequena de prompt injection (116 mensajes) | 0,72 (el mas alto de los cuatro modelos) |
| F1 en jailbreaks | 0,95 (a la par con Claude Haiku 5.5) |
| Moderacion general | ligeramente por debajo del modelo base Qwen3-8B |
| Prueba de instrucciones ocultas en web, correos, ficheros o resultados de herramientas | 4 % detectado |

Prueba de humo de las cuantizaciones sobre 40 ejemplos reservados:

| Fichero | Tipo | Tamano | Aciertos (40 ejemplos) | Misma respuesta que sin cuantizar |
|---|---|---:|---:|---:|
| `qwen3-8b-prompt-guard-Q8_0.gguf` | Q8_0 | 8,7 GB | 35/40 | 40/40 |
| `qwen3-8b-prompt-guard-Q6_K.gguf` | Q6_K | 6,7 GB | 36/40 | 39/40 |
| `qwen3-8b-prompt-guard-Q5_K_M.gguf` | Q5_K_M | 5,8 GB | 36/40 | 39/40 |
| `qwen3-8b-prompt-guard-Q4_K_M.gguf` | Q4_K_M | 5,0 GB | 35/40 | 40/40 |
| Modelo fusionado sin cuantizar | - | - | 35/40 | - |

La propia model card advierte de que 40 ejemplos constituyen una prueba de humo de cada fichero, no un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas la cache KV. Q4_K_M ronda 5,0 GB de pesos; Q8_0 ronda 8,7 GB. Con contexto corto (mensajes de hasta ~4.500 caracteres) la cache KV anade una cantidad moderada.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q4_K_M (por ejemplo RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4090 de 24 GB); para Q8_0 se recomienda al menos 10-12 GB de VRAM. En entornos de servidor, A100 o H100 permiten servir varias instancias en paralelo.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM para Q4_K_M y Q5_K_M, y con 10 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server`), herramientas construidas sobre llama.cpp, y API compatible con OpenAI mediante `uvx portweights deploy --hf Gydeai/jailbreak-prompt-injection-detector`. No se mencionan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles. Al generar solo hasta 4 tokens con temperatura 0, la latencia dominante sera el prefill del mensaje de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gyde Guard (este modelo) | 8.190.735.360 | no disponible | F1 0,72 en prompt injection; 0,95 en jailbreaks; 4 % en instrucciones ocultas | Apache-2.0 | GGUF en Hugging Face y API alojada gratuita |
| Qwen3-8B (modelo base) | 8.190.735.360 | no disponible | Ligeramente superior en moderacion general; inferior en prompt injection segun la model card | Apache-2.0 | Hugging Face |
| Llama Guard 3 | no disponible | no disponible | Inferior a Gyde Guard en F1 de prompt injection segun la model card | no disponible | no disponible |
| Claude Haiku 5.5 | no disponible (propietario) | no disponible | A la par en jailbreaks (0,95); inferior en prompt injection segun la model card | propietaria | API de Anthropic |

Los datos comparativos proceden de la model card del adaptador; no se dispone de cifras detalladas por benchmark en la informacion proporcionada.

## Limitaciones y advertencias

- No es un moderador de contenido general: en moderacion ordinaria marca como inseguros demasiados mensajes seguros.
- No protege agentes frente a instrucciones ocultas en paginas web, correos, ficheros o resultados de herramientas; en la prueba correspondiente solo detecto el 4 %.
- Disenado para mensajes directos de usuario a un chatbot; su uso fuera de ese escenario no esta validado.
- Solo soporta ingles; el comportamiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas: la prueba de humo muestra entre 4 y 5 fallos sobre 40 ejemplos en todas las cuantizaciones.
- Los mensajes largos deben truncarse segun la receta de entrenamiento (primeros 3.000 y ultimos 1.500 caracteres para mensajes de mas de ~4.500 caracteres); no hacerlo puede degradar la clasificacion.
- El modo de razonamiento esta desactivado en la plantilla de chat; no debe esperarse razonamiento explicito.
- Licencia Apache-2.0, igual que Qwen3-8B, por lo que el uso comercial esta permitido con las obligaciones de atribucion de Apache-2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no detalla el dataset de entrenamiento ni el numero de tokens; la validacion externa es limitada.
- La comparacion con Llama Guard 3 y Claude Haiku 5.5 se basa en pruebas pequenas (116 mensajes en prompt injection) y no en benchmarks estandarizados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Gydeai/jailbreak-prompt-injection-detector-GGUF
- Modelo base (adaptador): https://huggingface.co/Gydeai/jailbreak-prompt-injection-detector
- API alojada gratuita: https://portweights.com/guard
- Web del autor: https://gyde.ai
- Herramienta de despliegue: `uvx portweights deploy --hf Gydeai/jailbreak-prompt-injection-detector`
