# FastFlowLM/D1-Omni-2B-NPU2

## Resumen

D1-Omni-2B-NPU2 es un paquete de inferencia publicado por FastFlowLM que adapta el modelo LiquidAI/d1-Omni-2B (revision `a0b7ef8e`) para ejecutarse en la NPU AMD Ryzen AI (arquitectura XDNA 2). No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de pesos y un runtime que permiten ejecutar el modelo base LiquidAI sobre hardware NPU de AMD con FastFlowLM 1.0.16 o superior. El modelo base es un "decision model" de tipo System One construido sobre LFM3-Omni-2B, capaz de procesar texto, imagenes y audio.

El modelo responde a peticiones System One: preguntas nombradas sobre un estado (state) que pueden incluir imagenes, clips de audio y preguntas habladas. Devuelve las probabilidades asociadas a cada respuesta en una sola pasada, sin generar tokens. Admite hasta 32.768 tokens de entrada por conjunto de preguntas y no soporta video (una peticion con video se rechaza con HTTP 422).

La relevancia de este paquete es que lleva un modelo multimodal de decision a la NPU integrada en procesadores AMD Ryzen AI, con latencias del orden de decenas a cientos de milisegundos y un consumo de memoria residente de aproximadamente 3,2 GB tras la carga. Esto lo hace adecuado para clasificacion y enrutamiento en local, sin depender de GPU dedicada ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LFM3-Omni-2B) con torre de vision y codificador de audio; backbone LFM3 con capas lineales en bfp16 |
| Parametros totales | 2B (segun el nombre del modelo base D1-Omni-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens de entrada por conjunto de preguntas |
| Tipos de cuantizacion | bfp16 (8-bit block floating point) en capas lineales; bf16 en embedding de tokens y en torres de vision/audio (`vision_weight.q4nx`, `audio_weight.q4nx`) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia `other`, nombre `lfm1.0`) |
| Formato de pesos | pesos propietarios del runtime FastFlowLM (`.q4nx` para vision y audio); no safetensors ni GGUF |
| Tamano del repo | 4,1 GB |
| Hardware objetivo | NPU AMD Ryzen AI (XDNA 2) |
| Runtime | FastFlowLM 1.0.16 o superior |
| Pipeline | zero-shot-classification |
| Modelo base | LiquidAI/d1-Omni-2B |

## Arquitectura y entrenamiento

El modelo base D1-Omni-2B es un decision model de tipo System One construido sobre LFM3-Omni-2B. A diferencia de un modelo generativo convencional, responde a un conjunto de preguntas nombradas sobre un estado dado en una sola pasada y devuelve las probabilidades de cada respuesta, sin generar tokens. Admite tipos de pregunta como `noul` (si/no con etiqueta), `choice` (con o sin `multiple`), `score`, `text`, `number` (con o sin `range`), `date`, `box` y `boxes`. Las peticiones y respuestas siguen el contrato de la funcion upstream `system_one(state, questions, media)`.

La conversion de FastFlowLM almacena cada capa lineal del backbone LFM3 en bfp16 (8-bit block floating point) y el embedding de tokens atado en bf16. Las torres de vision y audio, junto con sus proyectores, se guardan en `vision_weight.q4nx` y `audio_weight.q4nx` en bf16. Todos los productos matriciales se ejecutan en la NPU en bfp16. Los ficheros `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`, `calibration.json`, `processor_config.json` y `LICENSE` se mantienen identicos a los del modelo upstream. No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Clasificacion zero-shot y enrutamiento: responde preguntas nombradas sobre un estado con probabilidades asociadas.
- Procesamiento de texto: analiza el estado y las instrucciones en lenguaje natural.
- Vision: acepta imagenes en PNG, JPEG o WebP de hasta 32 MB y 16 MP.
- Audio: acepta clips en WAV, FLAC, MP3, Ogg Vorbis y WebM Opus (no AAC), con un token por cada 80 ms de sonido, lo que permite clips de hasta unos 43 minutos.
- Preguntas habladas: la instruccion de una pregunta puede ser un clip de audio.
- Tipos de respuesta: si/no, eleccion simple o multiple, puntuacion, texto, numero (con rango), fecha, caja y listas de cajas.
- Multimodal combinado: puede recibir imagen y audio en la misma peticion junto con varias preguntas.
- Sin generacion de tokens: devuelve probabilidades directamente, lo que reduce la latencia.
- No soporta video: las peticiones con video se rechazan con HTTP 422.
- No se dispone de informacion sobre soporte de tool calling, agentes o capacidades multilingues especificas.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una reclamacion, clasificar el equipo que debe atenderla (facturacion, envios, tecnico) mediante preguntas de tipo `choice` con criterios. La latencia de 80-225 ms permite integrarlo en un pipeline de triaje en tiempo real.
- Clasificacion de reclamaciones con imagen adjunta: recibir una foto del producto o del envio junto con el texto y responder preguntas si/no o de eleccion sobre el estado del pedido, usando la torre de vision.
- Analisis de llamadas de atencion al cliente: procesar clips de audio de hasta 43 minutos y responder preguntas habladas o escritas sobre la conversacion, con un token por cada 80 ms de audio.
- Extraccion de campos estructurados: usar preguntas de tipo `number`, `date`, `text` o `box` para extraer importes, fechas o regiones de una imagen en una sola pasada.
- Verificacion de documentos o formularios: combinar una imagen del documento con preguntas de tipo `box` o `boxes` para localizar campos, con tolerancia de solapamiento (IoU) de 0,9 frente al modelo de referencia.
- Moderacion o cribado local en dispositivos Ryzen AI: ejecutar el modelo en la NPU integrada con unos 3,2 GB de memoria residente, sin GPU dedicada, para tareas de clasificacion sensible a la privacidad.
- Automatizacion de flujos con audio y vision: por ejemplo, recibir una foto de un pedido y una nota de voz del cliente y responder seis preguntas en unos 276 ms.

## Benchmarks y rendimiento

Precision frente al modelo upstream BF16 (misma respuesta principal, 165 peticiones que cubren todos los tipos de pregunta):

| Categoria | Peticiones | Respuestas | Misma respuesta | Sin empates |
|---|---:|---:|---:|---:|
| Solo texto | 111 | 264 | 98,5 % | 99,6 % |
| Con imagenes, audio o preguntas habladas | 54 | 199 | 96,5 % | 96,9 % |
| De las cuales, audio y preguntas habladas | 27 | 84 | 100 % | 100 % |

Una estimacion cuenta como la misma respuesta si esta dentro del 5 % del ancho del intervalo de referencia; una caja, con un IoU de 0,9 o superior. Todas las respuestas si/no, de eleccion y de puntuacion con imagen o audio coinciden (una eleccion es casi un empate). Los fallos con imagenes son una estimacion de conteo, una caja suelta de 21 y cuatro listas de cajas de 12. Las probabilidades difieren de la referencia en aproximadamente 0,01 de media.

Latencia (mediana de 7 peticiones sobre HTTP, AMD Ryzen AI MAX+ PRO 395 Strix Halo, XDNA 2 NPU, Ubuntu 24.04, XRT, FastFlowLM 1.0.16):

| Peticion | Tokens de entrada | Latencia mediana |
|---|---:|---:|
| 1 pregunta | 59 | 80 ms |
| 1 pregunta | 121 | 81 ms |
| 5 preguntas | 1.199 | 225 ms |
| 5 preguntas | 2.107 | 373 ms |
| 16 preguntas | 2.692 | 458 ms |
| 5 preguntas | 5.844 | 0,99 s |
| 5 preguntas | 11.315 | 2,19 s |
| Imagen 800 x 600, 5 preguntas | 884 | 310 ms |
| Imagen 640 x 480, 20 preguntas | 1.625 | 419 ms |
| Clip de 4 s, 3 preguntas | 152 | 110 ms |
| 1 pregunta hablada | 63 | 115 ms |
| Imagen 640 x 480 y orden hablada, 6 preguntas | 644 | 276 ms |

Memoria residente del servidor: 3,2 GB tras la carga, unos 4,2 GB en uso y hasta 4,9 GB con peticiones de 32.768 tokens.

## Requisitos de hardware

- NPU AMD Ryzen AI (arquitectura XDNA 2); probado en AMD Ryzen AI MAX+ PRO 395 (Strix Halo).
- Memoria residente: 3,2 GB tras la carga, aproximadamente 4,2 GB en uso y hasta 4,9 GB con peticiones de contexto maximo.
- Runtime FastFlowLM 1.0.16 o superior, con XRT; sistema probado en Ubuntu 24.04.
- No se indica soporte para GPU dedicada (A100, H100, RTX 4090) ni para CPU; el paquete esta orientado exclusivamente a NPU AMD.
- Despliegue mediante `flm serve --decision d1-omni:2b`, opcionalmente junto a un modelo de chat (`flm serve lfm3:1.7b --decision d1-omni:2b`).
- Endpoint HTTP en `http://127.0.0.1:52625/v1/systemone` (alias `POST /v1/decisions`).
- Throughput y latencia: ver tabla de la seccion anterior; las latencias van de 80 ms para una pregunta corta a 2,19 s para 11.315 tokens de entrada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada. La comparacion se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Modalidades | Licencia | Hardware |
|---|---|---|---|---|---|
| D1-Omni-2B-NPU2 (FastFlowLM) | 2B | 32.768 tokens | Texto, imagen, audio | LFM Open License v1.0 | NPU AMD XDNA 2 |
| LiquidAI/d1-Omni-2B (upstream) | 2B | 32.768 tokens | Texto, imagen, audio | LFM Open License v1.0 | BF16, sin NPU especifica |
| LFM3-Omni-2B | 2B | no disponible | Texto, imagen, audio | no disponible | no disponible |

No se han publicado resultados de benchmarks frente a modelos de otras familias en la informacion disponible.

## Limitaciones y advertencias

- No soporta video: las peticiones con video se rechazan con HTTP 422.
- El audio en formato AAC no esta soportado.
- Las imagenes estan limitadas a 32 MB y 16 MP.
- La precision con imagenes y audio es inferior a la de solo texto (96,5 % frente a 98,5 % de misma respuesta); se observan fallos en estimaciones de conteo y en listas de cajas.
- Las probabilidades difieren de la referencia BF16 en aproximadamente 0,01 de media, lo que puede afectar a decisiones con umbrales ajustados.
- El modelo esta disenado para responder preguntas nombradas, no para generacion de texto libre ni conversacion multi-turno.
- No hay informacion sobre sesgos, riesgo de alucinacion en los tipos de respuesta de texto libre ni cobertura linguistica.
- Licencia LFM Open License v1.0: uso gratuito para investigacion y para uso comercial por organizaciones por debajo del umbral de ingresos indicado en la licencia; es necesario leerla antes de desplegar.
- El runtime de FastFlowLM tiene licencia separada del modelo.
- Dependencia de hardware especifico (NPU AMD Ryzen AI XDNA 2) y del runtime FastFlowLM 1.0.16 o superior, lo que limita la portabilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/D1-Omni-2B-NPU2
- Modelo base upstream: https://huggingface.co/LiquidAI/d1-Omni-2B
- Repositorio de FastFlowLM: https://github.com/ROCm/FastFlowLM
