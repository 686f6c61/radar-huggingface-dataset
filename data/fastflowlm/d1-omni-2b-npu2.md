# FastFlowLM/D1-Omni-2B-NPU2

## Resumen

D1-Omni-2B-NPU2 es un paquete de inferencia publicado por FastFlowLM que adapta el modelo LiquidAI/d1-Omni-2B (revision `a0b7ef8e`) para ejecutarse en la NPU AMD Ryzen AI (arquitectura XDNA 2). El modelo subyacente es un "decision model" de tipo System One construido sobre LFM3-Omni-2B: en lugar de generar texto token a token, responde en una sola pasada a conjuntos de preguntas nombradas sobre un estado dado (texto, y opcionalmente imagenes, audio o preguntas habladas), devolviendo las probabilidades asociadas a cada respuesta sin emitir tokens generados.

La propuesta es relevante porque traslada un modelo multimodal de 2 000 millones de parametros a la NPU integrada de los procesadores Ryzen AI, con latencias de decenas a cientos de milisegundos y un consumo de memoria residente de unos 3,2 GB. Esto habilita clasificacion zero-shot, enrutamiento y extraccion estructurada de informacion en local, sin GPU dedicada y con requisitos de hardware modestos.

El paquete conserva el contrato de la API original (`system_one(state, questions, media)`), con los mismos tipos de pregunta (`noul`, `choice`, `score`, `text`, `number`, `date`, `box`, `boxes`), los mismos objetos de respuesta y los mismos mensajes de error. La ventana de entrada es de hasta 32 768 tokens por conjunto de preguntas; el video no esta soportado y una peticion con video se rechaza con HTTP 422.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone LFM3-Omni-2B) con torre de vision y codificador de audio; pesos lineales en bfp16 (block floating point de 8 bits) |
| Parametros totales | 2 000 millones (2B, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32 768 tokens de entrada por conjunto de preguntas |
| Tipos de cuantizacion | bfp16 para las capas lineales del backbone; bf16 para el embedding de tokens, la torre de vision y el codificador de audio (`vision_weight.q4nx`, `audio_weight.q4nx`) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`); el runtime de FastFlowLM se licencia por separado |
| Formato de pesos | pesos propios del runtime FastFlowLM (`.q4nx` para vision y audio); no se distribuyen en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una conversion del D1-Omni-2B de LiquidAI, que a su vez se construye sobre LFM3-Omni-2B. Se trata de un modelo de decision ("System One") que, dado un estado textual y un conjunto de preguntas tipadas, ejecuta una unica pasada hacia delante y devuelve, para cada pregunta, la respuesta y la probabilidad asociada, sin decodificacion autoregresiva. La multimodalidad se cubre con una torre de vision y un codificador de audio con sus proyectores correspondientes.

FastFlowLM no reentrena el modelo: convierte los pesos para la NPU. Todas las capas lineales del backbone se almacenan en bfp16 (8 bits en coma flotante por bloques) y el embedding de tokens ligado en bf16; las matrices se multiplican en la NPU en bfp16. Los ficheros `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`, `calibration.json`, `processor_config.json` y `LICENSE` son identicos byte a byte a los originales. El audio se procesa a 16 kHz, con un token por cada 80 ms de sonido (lo que permite clips de hasta unos 43 minutos), y las imagenes admiten PNG, JPEG y WebP de hasta 32 MB y 16 MP.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Clasificacion zero-shot y respuesta a preguntas nombradas sobre un estado textual, con probabilidades por respuesta.
- Tipos de pregunta soportados: `noul` (si/no), `choice` (con o sin seleccion multiple), `score`, `text`, `number` (con o sin rango), `date`, `box` y `boxes`.
- Entrada de imagenes (PNG, JPEG, WebP) para preguntas que requieren inspeccion visual, incluida deteccion de cajas.
- Entrada de audio (WAV, FLAC, MP3, Ogg Vorbis, WebM Opus; no AAC), tanto como contenido del estado como en forma de pregunta hablada.
- Extraccion estructurada de informacion: importes, fechas, numeros con rango y listas de cajas delimitadoras.
- Enrutamiento y triaje: asignacion de una consulta a una categoria mediante preguntas `choice` con criterios definidos.
- No genera texto libre: el campo `text` devuelve una respuesta extraida, no una continuacion generativa.
- No soporta video (peticion rechazada con HTTP 422).

## Casos de uso

- Triaje de tickets de soporte: con una pregunta `choice` y criterios como facturacion, envios o fallos tecnicos, el modelo asigna cada consulta al equipo adecuado en una sola pasada de unos 80-225 ms, sin coste de generacion.
- Clasificacion zero-shot de documentos: preguntas `noul` y `choice` sobre el texto de un correo o formulario permiten etiquetar intenciones, urgencia o categoria sin entrenamiento especifico, aprovechando la ventana de hasta 32 768 tokens.
- Extraccion de campos en facturas y albaranes: combinando una imagen del documento con preguntas `number`, `date` y `box`, se obtienen importes, fechas y coordenadas de los campos relevantes en una sola llamada.
- Analisis de llamadas de atencion al cliente: el codificador de audio admite clips de hasta unos 43 minutos a 16 kHz, de modo que se puede transcribir informacion estructurada (motivo, importe reclamado, solicitud de reembolso) directamente desde el audio.
- Moderacion y verificacion de contenido visual: preguntas `noul` sobre una imagen (por ejemplo, si aparece un documento de identidad o si se cumple una condicion) con latencia de unos 310 ms para una imagen de 800 x 600 y cinco preguntas.
- Asistente por voz en el dispositivo: una pregunta hablada se responde en unos 115 ms, lo que permite integrar el modelo en flujos de voz interactivos sobre la NPU de un portatil Ryzen AI sin conexion a la nube.
- Enrutamiento dentro de un pipeline con un modelo de chat: `flm serve lfm3:1.7b --decision d1-omni:2b` permite usar D1-Omni como clasificador previo que decide si la consulta requiere el modelo generativo y con que parametros.

## Benchmarks y rendimiento

Precision frente al modelo BF16 original ejecutado con su propio codigo, sobre 165 peticiones que cubren todos los tipos de pregunta:

| Peticiones | Respuestas | Misma respuesta | Sin empates |
|---|---:|---:|---:|
| Solo texto (111 peticiones) | 264 | 98,5 % | 99,6 % |
| Con imagenes, audio o preguntas habladas (54 peticiones) | 199 | 96,5 % | 96,9 % |
| De las cuales, audio y preguntas habladas (27 peticiones) | 84 | 100 % | 100 % |

Se considera la misma respuesta si la estimacion cae dentro del 5 % de la anchura del intervalo de referencia, o si una caja tiene un IoU de 0,9 o superior. Las probabilidades difieren de la referencia en unos 0,01 de media. Los fallos con imagenes son una estimacion de conteo, una caja suelta de 21 y cuatro listas de 12 cajas.

Latencia medida sobre HTTP en un Ryzen AI MAX+ PRO 395 (Strix Halo, NPU XDNA 2), Ubuntu 24.04, XRT y FastFlowLM 1.0.16, mediana de 7 ejecuciones (3 para 32 768 tokens):

| Peticion | Tokens de entrada | Latencia mediana |
|---|---:|---:|
| 1 pregunta | 59 | 80 ms |
| 1 pregunta | 121 | 81 ms |
| 5 preguntas | 1 199 | 225 ms |
| 5 preguntas | 2 107 | 373 ms |
| 16 preguntas | 2 692 | 458 ms |
| 5 preguntas | 5 844 | 0,99 s |
| 5 preguntas | 11 315 | 2,19 s |
| 1 pregunta | 32 768 | 8,99 s |
| Imagen 800 x 600, 5 preguntas | 884 | 310 ms |
| Imagen 640 x 480, 20 preguntas | 1 625 | 419 ms |
| Clip de 4 s, 3 preguntas | 152 | 110 ms |
| 1 pregunta hablada | 63 | 115 ms |
| Imagen 640 x 480 y orden hablada, 6 preguntas | 644 | 276 ms |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU AMD Ryzen AI con arquitectura XDNA 2 (por ejemplo, Ryzen AI MAX+ PRO 395, Strix Halo). No se soportan GPU ni CPU como destino de inferencia en este paquete.
- Memoria residente del servidor: 3,2 GB tras la carga, unos 4,2 GB en uso y hasta 4,9 GB con peticiones de 32 768 tokens.
- Tamano del repositorio: 4,1 GB.
- Software: FastFlowLM 1.0.16 o superior, XRT y Ubuntu 24.04 en la configuracion medida; el arranque se realiza con `flm serve --decision d1-omni:2b`.
- No cabe en GPU de consumo convencionales porque el runtime esta ligado a la NPU XDNA 2; no hay soporte documentado para CUDA, ROCm sobre GPU ni llama.cpp/Ollama.
- Throughput estimado a partir de las latencias: una peticion de 1 pregunta ronda los 80 ms; 16 preguntas con 2 692 tokens de entrada se resuelven en 458 ms, lo que da del orden de 5 900 tokens de entrada por segundo en ese regimen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D1-Omni-2B-NPU2 (FastFlowLM) | 2B | 32 768 tokens | texto, imagen, audio | LFM Open License v1.0 | Hugging Face, runtime FastFlowLM para NPU AMD |
| LiquidAI/d1-Omni-2B | 2B | 32 768 tokens (segun contrato upstream) | texto, imagen, audio | LFM Open License v1.0 | Hugging Face, runtime original |
| LFM3-Omni-2B | 2B | no disponible | texto, imagen, audio | no disponible | Hugging Face |

La comparacion con modelos de clasificacion zero-shot puramente textuales no resulta directa, ya que D1-Omni devuelve probabilidades por pregunta tipada en lugar de etiquetas generadas. No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No genera texto libre: no es adecuado para tareas de generacion, resumen o conversacion; para eso debe combinarse con un modelo de chat como lfm3:1.7b.
- No soporta video; las peticiones con video se rechazan con HTTP 422.
- El audio no admite el codec AAC.
- Las imagenes estan limitadas a 32 MB y 16 MP.
- La ventana de 32 768 tokens es por conjunto de preguntas, no acumulativa entre peticiones.
- El paquete esta atado a la NPU AMD XDNA 2 y al runtime FastFlowLM; no es portable a otras plataformas sin reconversion.
- La precision frente al modelo BF16 original baja al 96,5 % en peticiones multimodales, con fallos concentrados en estimaciones de conteo y listas de cajas; conviene validar estos casos en produccion.
- Riesgo de sesgo y alucinacion heredado del modelo original: no se documentan evaluaciones de sesgo ni de robustez en la informacion disponible.
- La licencia LFM Open License v1.0 permite uso comercial solo a organizaciones por debajo del umbral de ingresos indicado en el texto de la licencia; debe leerse antes de desplegar. El runtime de FastFlowLM tiene licencia independiente.
- El modelo tiene 80 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion todavia muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/D1-Omni-2B-NPU2
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Repositorio de FastFlowLM: https://github.com/ROCm/FastFlowLM
- Guia con ejemplos de peticiones (bash, PowerShell, Python): https://fastflowlm.com/docs/models/d1/
- Resultados de latencia y precision: https://fastflowlm.com/docs/benchmarks/d1_results/
