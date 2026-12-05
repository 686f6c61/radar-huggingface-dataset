# manojrouthu/veda

## Resumen

Veda 4B es un ajuste fino mediante LoRA del modelo Qwen3-4B, desarrollado por el usuario manojrouthu para el asistente de voz Veda. Su proposito es muy concreto: recibir una peticion hablada (en ingles o hindi) junto con la lista de herramientas disponibles del asistente y devolver una decision en formato JSON que indique que herramienta invocar y con que argumentos, o bien que no se necesita ninguna. No es un modelo de chat generalista.

El modelo parte de la arquitectura transformer densa de Qwen3-4B, con 4.022 millones de parametros totales, y anade un adaptador LoRA de rango 16 sobre las capas de atencion y MLP (unos 33 millones de parametros entrenables, el 0,81% del total). Se distribuye principalmente en formato GGUF cuantizado (Q4_K_M y Q5_K_M) para ejecucion local en CPU con llama.cpp, lo que lo hace adecuado para despliegues en dispositivos sin GPU.

Su relevancia radica en que demuestra como un ajuste fino pequeno y especializado puede mejorar sustancialmente el enrutamiento de herramientas frente al modelo base: un 86% de acierto global en las evaluaciones propias del proyecto frente al 69% del Qwen3-4B sin ajustar, con una reduccion notable de llamadas falsas (de 27 a 3 en 183 casos). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) con adaptador LoRA rango 16 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en la configuracion de ejecucion recomendada (n_ctx=4096); el prompt de sistema ocupa entre 2.200 y 3.100 tokens |
| Tipos de cuantizacion | Q4_K_M (2,4 GB) y Q5_K_M (2,7 GB); adaptador LoRA en bf16 (PEFT) |
| Idiomas soportados | Ingles e hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelos fusionados y cuantizados) y safetensors/PEFT (adaptador) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA de Qwen3-4B en precision bf16. El adaptador, de rango 16, se aplica a las capas de atencion y MLP, con aproximadamente 33 millones de parametros entrenables (0,81% del total). La perdida se calcula unicamente sobre la respuesta JSON generada, no sobre el prompt, lo que concentra el aprendizaje en el formato de salida de decision.

El conjunto de datos, denominado "small-4k", contiene 3.986 ejemplos de entrenamiento y 399 de validacion (15 de los 4.001 originales se descartaron por superar el limite de 3.200 tokens). La mezcla es 84% de enrutamiento (3.000 en ingles, 350 en hindi) y 16% de respuestas conversacionales (500 en ingles, 151 en hindi: chat, consejo, narracion y traduccion). Se entrenaron 2 epocas con tasa de aprendizaje 1e-4, batch efectivo de 32 (2 por paso con 16 pasos de acumulacion, 250 pasos de optimizador en total) en una NVIDIA A100 SXM4 de 80 GB durante unos 155 minutos. La perdida de validacion paso de 1,658 antes del entrenamiento a 0,080 tras la primera epoca y 0,065 tras la segunda. Posteriormente el adaptador se fusiono con la base bf16 y se convirtio a GGUF mediante llama.cpp.

El prompt de entrenamiento sigue el formato ChatML e incluye la persona, la lista de herramientas, ejemplos, el estado de la sesion y el mensaje del usuario, terminando con la marca `/no_think` para desactivar el modo de razonamiento de Qwen3.

## Capacidades

- Enrutamiento de herramientas (tool calling): transforma una peticion del usuario en una decision JSON con la herramienta y los argumentos correspondientes.
- Function calling en formato JSON de una sola linea, con campos `needs_live_data` y `calls`.
- Declinacion o solicitud de aclaracion cuando ninguna herramienta encaja con la peticion.
- Procesamiento de peticiones en ingles e hindi.
- Capacidades conversacionales limitadas (chat, consejo, narracion, traduccion) adquiridas en el 16% del conjunto de datos de respuesta.
- Manejo de estado de sesion y contexto de turnos anteriores mediante los campos ACTIVE y RECENT del prompt.
- Generacion de texto en general, heredada de Qwen3-4B, aunque no es su uso previsto.
- No soporta vision, audio ni modo de razonamiento explicito (se desactiva con `/no_think`).

## Casos de uso

- Enrutamiento de comandos de voz en asistentes domesticos: el modelo recibe la transcripcion y la lista de herramientas del asistente y devuelve que funcion invocar; su ejecucion en CPU con llama.cpp permite integrarlo en dispositivos de bajo consumo.
- Consultas de datos en tiempo real: peticiones como "que tiempo hace en Kochi" se traducen en una llamada a `get_weather` con el argumento `place`, activando el flag `needs_live_data`.
- Conversion de divisas: frases como "cual es el cambio del euro" se transforman en una llamada a `convert_currency` con los parametros de importe y divisas de origen y destino.
- Gestion de agenda y correo: el modelo puede enrutar peticiones de cancelacion o creacion de eventos, aunque el proyecto recomienda mantener pasos de validacion y aprobacion propios para acciones que modifican datos.
- Asistentes multilingues para el mercado indio: el soporte de hindi (13% de los datos) permite enrutar peticiones en ese idioma, con la advertencia de que esta menos evaluado que el ingles.
- Aclaracion de peticiones ambiguas: ante mensajes incompletos como "y en Lucknow" sin contexto previo, el modelo solicita aclaracion en lugar de invocar una herramienta incorrecta.
- Prototipado de agentes locales con llama-cpp-python: la integracion mediante `Llama(model_path=..., n_ctx=4096)` facilita incorporar el enrutador en pipelines de agentes sin infraestructura GPU.

## Benchmarks y rendimiento

Evaluacion propia del proyecto Veda sobre el archivo Q4_K_M, comparada con Qwen3-4B-Q4_K_M ejecutado con el mismo harness. Un caso se considera correcto solo si las herramientas y los argumentos coinciden, o si el modelo no realiza llamada o pide aclaracion correctamente.

| Conjunto de prueba | Casos | Qwen3-4B base | Veda 4B |
|---|---|---|---|
| Golden (prompts ajustados contra el) | 70 | 57 (81%) | 61 (87%) |
| Held-out (nunca usado para ajuste) | 46 | 33 (72%) | 42 (91%) |
| Edge (calendario y reloj) | 27 | 14 (52%) | 26 (96%) |
| Clean (muestra de 346 casos) | 40 | 23 (58%) | 28 (70%) |
| **Global** | **183** | **127 (69%)** | **157 (86%)** |

Desglose de errores en los 183 casos:

| Tipo de error | Base | Veda 4B |
|---|---|---|
| Llamada falsa (herramienta usada sin necesidad) | 27 | 3 |
| Herramienta incorrecta | 8 | 4 |
| Argumentos incorrectos | 12 | 15 |
| Salida invalida o no parseable | 0 | 0 |

El tiempo mediano de decision en CPU de portatil fue de aproximadamente 7 a 10 segundos para ambos modelos.

## Requisitos de hardware

- VRAM estimada: no requiere GPU para inferencia en formato GGUF; el archivo Q4_K_M ocupa 2,4 GB y el Q5_K_M 2,7 GB en disco y en memoria.
- GPU recomendadas: no especificadas por el autor; el modelo esta pensado para ejecucion en CPU. Cualquier GPU con al menos 4 GB de VRAM puede alojar la version Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050 en adelante). Tambien funciona en CPU sin GPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-cpp-python), con la configuracion `n_ctx=4096`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: tiempo mediano de decision de 7 a 10 segundos en CPU de portatil para ambos modelos; no se proporcionan datos de throughput en GPU.
- Entrenamiento: se realizo en una NVIDIA A100 SXM4 de 80 GB durante unos 155 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enrutamiento (evaluacion Veda) | Licencia | Formato |
|---|---|---|---|---|---|
| Veda 4B | 4.022 M (LoRA 33 M entrenables) | 4.096 tokens | 86% global (183 casos) | Apache 2.0 | GGUF, PEFT |
| Qwen3-4B (base) | 4.022 M | 32.768 tokens (nativo de Qwen3) | 69% global (183 casos) | Apache 2.0 | safetensors, GGUF |
| Alternativas de enrutamiento especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada por el autor es frente a Qwen3-4B sin ajustar, con la misma herramienta de evaluacion. No se proporcionan datos frente a otros modelos de enrutamiento o function calling.

## Limitaciones y advertencias

- Entrenado para un unico conjunto de herramientas y un unico formato de prompt; cambiar las herramientas o el prompt reduce la precision.
- Los ejemplos en hindi representan aproximadamente el 13% de los datos (501 de 4.001), por lo que el enrutamiento en hindi esta menos probado que en ingles.
- Puede seguir realizando llamadas incorrectas; el proyecto Veda recomienda mantener validacion y aprobacion propias para acciones que modifican datos (calendario, correo, tareas).
- Los argumentos incorrectos no mejoraron con el ajuste (de 12 a 15); los fallos restantes se concentran en fechas y lugares de peticiones meteorologicas.
- No evaluado en seguridad, sesgos ni conocimiento general.
- Cada puntuacion de benchmark proviene de una unica ejecucion; la cifra de Clean es una muestra de 40 casos de 346, con un margen de aproximadamente mas o menos 14 puntos.
- El conjunto Golden se uso para ajustar los prompts circundantes, por lo que Held-out y Edge tienen mas peso.
- La comprobacion de solapamiento entre entrenamiento y evaluacion se hizo solo sobre la ultima intervencion del usuario: 0 coincidencias exactas en Golden, 2 en Held-out (de 46) y 0 en Edge; unos 10 casos adicionales son casi duplicados (90% o mas de similitud). Los casos de seguimiento que dependen de turnos anteriores no se comprobaron por contexto.
- El modelo no funciona segun lo evaluado sin el prompt de sistema completo del proyecto Veda (2.200 a 3.100 tokens).
- No es un modelo de chat generalista; su uso fuera del conjunto de herramientas de Veda no esta soportado.
- Los datos de entrenamiento no se publican con el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manojrouthu/veda
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
