# keptn/gemma4-12b-heretic-ara-a4

## Resumen

Gemma 4 12B-it heretic-ara es una variante del modelo Gemma 4 12B-it de Google a la que se le han eliminado los mecanismos de rechazo (refusals) mediante el método ARA (Arbitrary-Rank Ablation) de Heretic. El modelo base original es `google/gemma-4-12B-it-assistant`, un transformer multimodal de 12.000 millones de parametros con capacidades de texto, imagen y audio, y una ventana de contexto de 262.144 tokens. La adaptacion heretic corre a cargo de llmfan46, y la cuantizacion y empaquetado para el motor de inferencia radiance los realiza keptn.

Este repositorio concreto distribuye los pesos en un unico fichero `.rad` de 8,79 GiB con un esquema de cuantizacion mixto: pesos del tronco en int4 con punto cero y escalas f16 (GPTQ), activaciones en int8 y `lm_head` en int8. Esta pensado para ejecutarse sobre GPUs AMD RDNA4 con el motor radiance 2.0.0 o superior, e incluye decodificacion especulativa mediante la cabeza asistente de Gemma 4 (3 tokens de borrador).

La relevancia de esta ficha es doble: por un lado, muestra el estado del arte en cuantizacion de 4 bits para hardware AMD consumer y profesional (Radeon AI PRO R9700); por otro, documenta el efecto de la ablacion de rechazos sobre la calidad del modelo, con metricas de divergencia KL y tasas de rechazo medidas. Es un ejemplo util para quien necesite evaluar el coste real de un modelo "abliterated" frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, audio) con cabeza asistente para decodificacion especulativa |
| Parametros totales | 12.000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | int4 con punto cero y escalas f16 cada 128 pesos (GPTQ) en el tronco; activaciones int8; `lm_head` int8; cabeza asistente en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (formato propietario del motor radiance), 8,79 GiB |
| Tamano del repositorio | 9,4 GB |
| Entradas | texto, imagen, audio |
| Version del motor requerida | radiance 2.0.0 o superior |
| Hardware objetivo | AMD RDNA4 (1, 2 o 4 tarjetas de 32 GB; probado en una y dos Radeon AI PRO R9700) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 12B-it de Google: un transformer multimodal con torre de vision y torre de audio, mas una cabeza asistente (`assistant head`) que actua como modelo borrador para decodificacion especulativa. La cabeza asistente propone 3 tokens por paso, que el modelo principal verifica, acelerando la generacion sin alterar la distribucion de salida. El contexto nativo es de 262.144 tokens.

Sobre el modelo base se aplico el metodo ARA (Arbitrary-Rank Ablation) de Heretic v1.2.0, que identifica y elimina direcciones del espacio de activaciones asociadas a comportamientos de rechazo. Segun la model card, la divergencia KL respecto al original en el primer token de 100 prompts inocuos es de 0,1215, y la tasa de rechazo baja de 99/100 a 7/100 (medida por palabras clave) o de 97/100 a 3/100 (medida por clasificador). No se detalla la composicion del dataset de entrenamiento original de Gemma 4 ni si hubo RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada. La cuantizacion GPTQ y los kernels int4 provienen del motor radiance y su libreria libquant.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento de imagen (image-text-to-text) mediante torre de vision.
- Procesamiento de audio (entrada de audio).
- Modo de razonamiento explicito (thinking mode), activable por peticion con `enable_thinking: true`; desactivado por defecto en la configuracion recomendada.
- Decodificacion especulativa con cabeza asistente (3 tokens de borrador) para acelerar la inferencia.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Respuestas sin rechazo ante peticiones que el modelo original rechazaria (comportamiento "uncensored").

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion de rechazos sobre la calidad y el comportamiento, comparando las metricas KL y las tasas de rechazo con el original de Google. Es adecuado porque la model card documenta ambas mediciones.
- Evaluacion de cuantizacion en hardware AMD: sirve para medir el impacto de int4 GPTQ con activaciones int8 sobre la fidelidad respecto a bf16 en GPUs RDNA4, usando la herramienta `--kld-ref` de radiance.
- Despliegue de bajo coste en estaciones de trabajo con Radeon AI PRO R9700: un unico fichero de 8,79 GiB cabe en una tarjeta de 32 GB y permite servir 8 secuencias de contexto completo con cache KV i8 (17,68 GiB por tarjeta).
- Procesamiento de documentos multimodales: la combinacion de texto, imagen y contexto largo permite analizar informes con figuras y tablas en una sola pasada.
- Transcripcion y analisis de audio: la entrada de audio permite integrar el modelo en pipelines de resumen de reuniones o analisis de llamadas, aunque la model card advierte que las capas de audio no se han probado en este fichero concreto.
- Generacion de texto creativo sin restricciones de contenido: util en entornos de investigacion donde se necesita explorar respuestas que el modelo original bloquearia, asumiendo la responsabilidad de uso.
- Benchmarking de motores de inferencia: la comparacion de velocidad con `keptn/gemma4-12b-a4` (120,3 y 164,2 tok/s frente a 119,2 y 176,0 tok/s en dos prompts) lo hace util para validar el rendimiento de radiance frente a otras implementaciones.

## Benchmarks y rendimiento

La model card no incluye benchmarks academicos convencionales (MMLU, HumanEval, GSM8K). Proporciona metricas de fidelidad respecto al modelo bf16 de Google y de velocidad:

| Metrica | Este fichero | heretic-ara-i8g | gemma4-12b-a4 (Google) |
|---|---|---|---|
| KL media | 0,140 | 0,0867 | 0,0518 |
| KL percentil 99 | 1,91 | 1,26 | 0,647 |
| Token top identico | 89,7% | 92,2% | 93,9% |
| Ratio de perplejidad | x1,013 | x1,021 | x0,988 |

Las metricas KL se calculan sobre 42.283 tokens de respuesta (80 preguntas MT-Bench, dos turnos, thinking desactivado), comparando con el modelo bf16 de Google en transformers con aritmetica fp32.

| Metrica de velocidad | Este fichero | gemma4-12b-a4 |
|---|---|---|
| Tokens por segundo (prompt 1) | 120,3 | 119,2 |
| Tokens por segundo (prompt 2) | 164,2 | 176,0 |

Medido en una tarjeta, radiance 2.0.0, cache KV i8, 3 tokens de borrador, greedy.

| Tasa de rechazo (bf16) | Este modelo | Original de Google |
|---|---|---|
| Por palabras clave | 7/100 | 99/100 |
| Por clasificador | 3/100 | 97/100 |

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 8,79 GiB; con cache KV i8 a contexto completo y 8 secuencias, radiance reporta 17,68 GiB por tarjeta en configuracion de una tarjeta, y 16,87 GiB por tarjeta en dos tarjetas.
- GPU recomendadas: Radeon AI PRO R9700 (32 GB, RDNA4), probada en configuraciones de una y dos tarjetas. La model card indica soporte para 1, 2 o 4 tarjetas de 32 GB, aunque la configuracion de cuatro tarjetas no se ha probado con este fichero.
- GPU consumer: no se indica compatibilidad con GPUs consumer de menos de 32 GB; el modelo esta disenado para RDNA4 profesional. No hay datos sobre su funcionamiento en otras arquitecturas.
- Opciones de despliegue: motor radiance 2.0.0 o superior, con imagen Docker `stilldeadcode/radiance:2.0.0`. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI; el formato `.rad` es propietario de radiance.
- Latencia y throughput: 120,3 y 164,2 tokens por segundo en dos prompts de prueba, con una tarjeta, cache KV i8 y 3 tokens de borrador en modo greedy.
- Memoria: la cache KV soporta 2.097.168 tokens de contexto en total en una tarjeta y 2.097.216 en dos, suficiente para 8 sesiones de longitud completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware | Notas |
|---|---|---|---|---|---|---|
| keptn/gemma4-12b-heretic-ara-a4 | 12B | 262.144 | int4 GPTQ + int8 activaciones | Apache 2.0 | RDNA4, radiance | Rechazos eliminados; KL 0,140 |
| keptn/gemma4-12b-heretic-ara-i8g | 12B | 262.144 | int8 | Apache 2.0 | RDNA4, radiance | Rechazos eliminados; KL 0,0867 |
| keptn/gemma4-12b-a4 | 12B | 262.144 | int4 GPTQ + int8 activaciones | Apache 2.0 | RDNA4, radiance | Modelo de Google sin ablacion; KL 0,0518 |
| google/gemma-4-12B-it-assistant | 12B | 262.144 | bf16 | Apache 2.0 (segun el modelo base) | Multiples | Modelo original con rechazos |

La comparativa se limita a las variantes del mismo modelo base documentadas en la informacion disponible; no se han encontrado datos de modelos de otros fabricantes con los que contrastar.

## Limitaciones y advertencias

- La tabla de calidad compara con el original de Google, no con el checkpoint heretic en bf16; no se ha ejecutado esa comparacion.
- Las tasas de rechazo se midieron sobre el checkpoint bf16, no sobre este fichero cuantizado.
- Las capas de imagen y audio no se han probado con este modelo; segun la model card, son identicas byte a byte a las de Google, pero no hay validacion funcional.
- La configuracion de cuatro tarjetas no se ha probado con este fichero.
- El modelo responde a peticiones que el original rechazaria; el usuario es responsable del uso que haga de esa capacidad. Esto implica riesgos legales y eticos en produccion.
- La cuantizacion int4 introduce una perdida de fidelidad medible (KL media 0,140 frente a 0,0518 del modelo de Google en el mismo formato), lo que puede afectar a tareas sensibles a la precision.
- No hay informacion sobre sesgos especificos, idiomas soportados ni comportamiento en tool calling; no se puede garantizar su idoneidad en pipelines de agentes.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial de un modelo sin rechazos puede contravenir politicas de plataformas o normativas locales; conviene revisar el contexto legal.
- El formato `.rad` solo es compatible con el motor radiance, lo que limita la portabilidad a otros stacks de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/gemma4-12b-heretic-ara-a4
- Modelo base heretic: https://huggingface.co/llmfan46/gemma-4-12B-it-uncensored-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it-assistant
- Variante int8: https://huggingface.co/keptn/gemma4-12b-heretic-ara-i8g
- Variante sin ablacion: https://huggingface.co/keptn/gemma4-12b-a4
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guia Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- Heretic: https://github.com/p-e-w/heretic
- Metodo ARA (PR de Heretic): https://github.com/p-e-w/heretic/pull/211
- Soporte de Gemma 4 en radiance (PR #75): https://codeberg.org/StillDeadcode/radiance/pulls/75
