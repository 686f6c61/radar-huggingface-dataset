# keptn/gemma4-12b-bf16

## Resumen

keptn/gemma4-12b-bf16 es una distribucion empaquetada de Gemma 4 12B-it de Google, preparada especificamente para el motor de inferencia radiance sobre GPUs AMD RDNA4. No se trata de un fine-tuning ni de una modificacion de los pesos: el autor ha convertido el checkpoint original de Google en un unico fichero de 24,95 GiB en formato `.rad`, manteniendo los pesos en bf16 tal y como los publica Google, e incluyendo la cabeza asistente de Gemma 4 para decodificacion especulativa.

El modelo resuelve un problema de despliegue: permite ejecutar un modelo multimodal de 12 mil millones de parametros (texto, imagen y audio) con 262.144 tokens de contexto sobre hardware AMD, un escenario historicamente dominado por CUDA. La relevancia actual radica en que radiance 2.0.0 explota la decodificacion especulativa con tres tokens de borrador y ofrece cifras medidas de rendimiento y de fidelidad numerica frente al original en transformers.

La ficha se centra en lo que la model card documenta: especificaciones de despliegue, calidad medida (KL, perplejidad, coincidencia de token top) y rendimiento en Radeon AI PRO R9700. Los datos de arquitectura interna, composicion del dataset de entrenamiento y benchmarks academicos no estan publicados en la informacion disponible y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, vision y audio) segun el checkpoint base de Google; detalles internos no disponibles |
| Parametros totales | 12 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | bf16 (este repositorio); existe una variante i8g del mismo autor (keptn/gemma4-12b-i8g) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (fichero unico de 24,95 GiB para el motor radiance); pesos bf16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 12B-it de Google, un modelo multimodal que acepta texto, imagen y audio como entradas. La model card de esta distribucion no detalla la arquitectura interna (tipo de atencion, capas, dimensiones ocultas) ni el proceso de entrenamiento, el numero de tokens vistos o si hubo fases de RLHF o DPO; esos datos corresponden a la model card oficial de google/gemma-4-12B-it, que no forma parte de la informacion proporcionada.

La innovacion tecnica de este empaquetado es doble. Por un lado, la integracion de la cabeza asistente de Google (gemma-4-12B-it-assistant) para decodificacion especulativa con tres tokens de borrador, que acelera la generacion sin alterar los pesos del modelo principal. Por otro, el formato `.rad` y el soporte de tensor parallelism con comunicacion p2p en radiance 2.0.0, que permite repartir el modelo entre una, dos o cuatro GPUs AMD. El autor documenta ademas que los pesos son exactamente los de Google, sin recuantizacion ni fusion de capas.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con plantilla de chat compatible con el modelo base.
- Entrada de imagenes: la model card reporta evaluacion sobre DocVQA y AI2D con 20 de 20 respuestas identicas al original en transformers.
- Entrada de audio: transcripcion y comprension de audio, evaluada sobre 12 clips de LibriSpeech test-clean con una tasa de error de palabra del 6,81% frente al 6,68% del original.
- Modo thinking opcional, activable por peticion mediante `chat_template_kwargs` con `enable_thinking: true`; desactivado por defecto en la configuracion de ejemplo.
- Decodificacion especulativa con la cabeza asistente de Google y tres tokens de borrador, configurable o desactivable (`num-speculative-tokens: 0`).
- Soporte de contexto largo de hasta 262.144 tokens, con una piscina de KV cache compartida entre secuencias.
- Soporte de multiples secuencias concurrentes (hasta 8 en la configuracion de ejemplo) con batching continuo.
- Tool calling y capacidades de agente: no documentadas en la informacion disponible.

## Casos de uso

- Procesamiento de documentos extensos con contexto largo: con 262.144 tokens de ventana, el modelo puede ingerir contratos, informes o expedientes completos en una sola peticion y responder preguntas sobre ellos sin trocear el texto. La piscina de KV cache documentada (hasta 1.610.544 tokens agregados con 4 tarjetas y 8 secuencias) permite atender varias consultas simultaneas sobre documentos distintos.
- Digitalizacion y extraccion de datos de formularios e imagenes: la entrada de vision, validada sobre DocVQA y AI2D con coincidencia total de respuesta frente al original, lo hace adecuado para pipelines de captura de documentos escaneados donde se requiere fidelidad alta respecto al modelo de referencia.
- Transcripcion y analisis de audio: con una tasa de error de palabra del 6,81% en LibriSpeech test-clean, sirve para generar actas de reuniones o transcribir notas de voz dentro de un flujo multimodal que combine audio y texto en la misma conversacion.
- Despliegue on-premise sobre hardware AMD: organizaciones con infraestructura RDNA4 (por ejemplo, Radeon AI PRO R9700) pueden servir el modelo sin depender de CUDA, usando radiance en Docker y repartiendo el modelo entre 1, 2 o 4 tarjetas segun la concurrencia requerida.
- Asistentes conversacionales de baja latencia: con 62,7 tokens por segundo en decodificacion de un solo flujo en una tarjeta y 182,8 con cuatro, el modelo es viable para chat interactivo; el modo thinking puede desactivarse para reducir latencia en respuestas simples y activarse por peticion en consultas complejas.
- Evaluacion y validacion de motores de inferencia: el repositorio incluye mediciones de KL y perplejidad frente al original en transformers, lo que lo convierte en una referencia util para equipos que comparan la fidelidad numerica de distintos backends o cuantizaciones (el propio autor compara contra su variante i8g).
- Servicio multi-tenant con batching: la configuracion con 8 secuencias y batching continuo permite atender varias conversaciones concurrentes por instancia, con un throughput agregado de 474 tokens por segundo en 4 tarjetas.

## Benchmarks y rendimiento

La model card no incluye benchmarks academicos (MMLU, HumanEval, GSM8K). Si incluye mediciones de fidelidad frente al original bf16 en transformers y de velocidad en Radeon AI PRO R9700.

Fidelidad (80 preguntas de MT-Bench, ambos turnos, 42.283 tokens de respuesta):

| Metrica | Este fichero (bf16) | keptn/gemma4-12b-i8g |
|---|---|---|
| KL media | 0,00026 | 0,00416 |
| KL percentil 99 | 0,00325 | 0,0535 |
| Token top coincidente | 99,6% | 98,1% |
| Ratio de perplejidad | x1,000 | x1,004 |

Fidelidad multimodal:

| Entrada | Casos | Respuesta identica | KL media | Token top coincidente |
|---|---|---|---|---|
| Imagenes (DocVQA y AI2D) | 20 | 20/20 | 0,00184 | 149/149 |
| Audio (LibriSpeech test-clean) | 12 | 11/12 | 0,00068 | 350/351 |

Velocidad (Radeon AI PRO R9700 a 215 W, bf16 KV, 3 tokens de borrador, thinking desactivado):

| Metrica | 1 tarjeta | 2 tarjetas | 4 tarjetas |
|---|---|---|---|
| Decodificacion, un flujo (tok/s) | 62,7 | 113,3 | 182,8 |
| Prefill a 24k tokens (tok/s) | 2.743 | 4.620 | 6.191 |
| 4 flujos, total (tok/s) | 163 | 300 | 474 |

## Requisitos de hardware

- El fichero de pesos ocupa 24,95 GiB; una sola tarjeta de 32 GB lo aloja junto con la KV cache para 451.184 tokens con 2 secuencias.
- GPUs probadas: Radeon AI PRO R9700 (RDNA4, 32 GB). La model card indica 1, 2 o 4 tarjetas de 32 GB.
- No se documenta compatibilidad con GPUs de consumo ni con CUDA; el motor radiance esta orientado a AMD RDNA4.
- Memoria de contexto agregada por configuracion: 1 tarjeta soporta 451.184 tokens con 2 secuencias, 408.752 con 4 y 322.928 con 8; 2 tarjetas soportan 524.336, 1.048.624 y 1.184.112 respectivamente; 4 tarjetas soportan 524.336, 1.048.624 y 1.610.544.
- Despliegue mediante radiance 2.0.0 o superior, con imagen Docker `stilldeadcode/radiance:2.0.0`; radiance 1.17.0 tambien lee el fichero con flags de linea de comandos.
- Tensor parallelism configurable con `tp: 1`, `tp: 2` o `tp: 4`, con `p2p: on` para comunicacion entre tarjetas.
- Throughput y latencia medidos: 62,7 tok/s de decodificacion en una tarjeta y 2.743 tok/s de prefill a 24k tokens; 182,8 tok/s y 6.191 tok/s respectivamente con cuatro tarjetas.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| keptn/gemma4-12b-bf16 | 12B | 262.144 | `.rad` (bf16) | Apache 2.0 | AMD RDNA4, radiance |
| google/gemma-4-12B-it | 12B | no disponible en la informacion | safetensors (presumible, no confirmado) | Apache 2.0 | multiplataforma (transformers) |
| keptn/gemma4-12b-i8g | 12B | 262.144 (misma base) | `.rad` (int8) | Apache 2.0 | AMD RDNA4, radiance |

La comparacion con modelos de otros fabricantes (por ejemplo, Llama o Qwen de tamano similar) no esta disponible en la informacion proporcionada. La diferencia medible mas relevante entre las tres variantes es la fidelidad: este fichero bf16 presenta una KL media de 0,00026 frente a 0,00416 de la variante i8g, con un coste de almacenamiento mayor (24,95 GiB frente al formato cuantizado).

## Limitaciones y advertencias

- La distribucion esta atada al motor radiance y al hardware AMD RDNA4; no se documenta su uso con otros backends ni con GPUs NVIDIA.
- La evaluacion de audio se limita a 12 clips de LibriSpeech test-clean; la cobertura de idiomas, acentos y condiciones acusticas es muy reducida.
- No se publican datos de sesgos, alucinacion ni evaluaciones de seguridad en la informacion disponible; deben consultarse en la model card oficial de Gemma 4 12B-it.
- Los idiomas soportados no estan indicados en esta distribucion.
- El contexto maximo efectivo depende del numero de tarjetas y de secuencias concurrentes: con una sola tarjeta y 8 secuencias la piscina de KV cache baja a 322.928 tokens agregados, insuficiente para 8 conversaciones a contexto completo.
- El modo thinking esta desactivado por defecto en la configuracion de ejemplo; su activacion cambia el perfil de latencia y no esta cubierta por las mediciones de velocidad publicadas.
- La licencia Apache 2.0 corresponde al modelo base; conviene revisar el fichero LICENSE del repositorio y los terminos de uso de Gemma de Google para produccion.
- El repositorio tiene un volumen de adopcion bajo (131 descargas, 1 like) y una unica fuente de validacion (el propio autor); no hay validacion independiente de las cifras publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keptn/gemma4-12b-bf16
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante cuantizada del mismo autor: https://huggingface.co/keptn/gemma4-12b-i8g
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guia Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- Dataset MT-Bench: https://huggingface.co/datasets/lmsys/mt_bench_human_judgments
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
