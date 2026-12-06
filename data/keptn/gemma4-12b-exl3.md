# keptn/gemma4-12b-exl3

## Resumen

keptn/gemma4-12b-exl3 es una cuantizacion EXL3-V3 del modelo multimodal google/gemma-4-12B-it, publicada por el usuario keptn y orientada especificamente al motor de inferencia radiance sobre GPUs AMD RDNA4. El repositorio distribuye cuatro archivos `.rad` con precisiones medias de 3,25, 4,07, 4,89 y 6,0 bits por peso (bpw), con tamanos que van de 6,23 a 9,72 GiB, lo que permite desplegar un modelo de 12.000 millones de parametros con vision, video y audio en tarjetas de 16 o 32 GB.

El modelo subyacente es Gemma 4 12B-it de Google, un transformer multimodal con ventana de contexto de 262.144 tokens, capacidades de razonamiento con modo thinking, llamada a herramientas y entrada de texto, imagen, video y audio. Esta version cuantizada anade decodificacion especulativa mediante la cabeza assistant de Google (6 tokens borrador con ventana adaptativa) y activaciones int8 en prefill, lo que reduce el coste de memoria sin renunciar a la ventana completa de contexto.

La relevancia actual es doble: por un lado, demuestra que es viable ejecutar un modelo de 12B multimodal con contexto de 256k en hardware AMD de consumo profesional (Radeon AI PRO R9700); por otro, publica una tabla de calidad medida como divergencia KL frente al original en bf16, lo que permite elegir el archivo segun el compromiso tamano/calidad con datos concretos en lugar de estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con torre de vision, audio y video; cuantizacion EXL3-V3 trellis con codebook `mad` |
| Parametros totales | 12.000 millones (modelo base google/gemma-4-12B-it) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3-V3 a 3,25 / 4,07 / 4,89 / 6,0 bpw (mezclas por capa); activaciones int8 (`a8g128`); lm_head int8; token embedding 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (formato propietario del motor radiance); config.json |
| Tamano de archivos | 6,23 GiB (3,25 bpw), 7,27 GiB (4,07 bpw), 8,31 GiB (4,89 bpw), 9,72 GiB (6,0 bpw) |
| Version minima del motor | radiance 2.3.0 |
| Hardware probado | 1 y 2 Radeon AI PRO R9700 (32 GB); 16 GB no probado; 4 tarjetas no probadas |
| Decodificacion especulativa | Cabeza assistant de Gemma 4 (lm_head int8), 6 tokens borrador, `draft-window: adaptive` |
| Cache KV | i8, hasta 2.097.168 tokens en una tarjeta con 8 secuencias |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B-it, un transformer multimodal de Google que procesa texto, imagen, video y audio y que incorpora un modo thinking activable por peticion mediante `chat_template_kwargs`. La cuantizacion EXL3-V3 sustituye las capas lineales de los bloques del transformer por una representacion trellis con codebook `mad`, con anchos por capa que van de 2,5 a 6,0 bits en las tres mezclas y 6,0 bits uniformes en el archivo de mayor tamano. El token embedding se mantiene en 4 bits (tabla de 16 valores, una escala bf16 por cada 128 pesos, transformada de Hadamard de 128 puntos) y reside en memoria host.

El autor no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO), por lo que esos datos deben consultarse en la model card oficial de google/gemma-4-12B-it. La innovacion tecnica destacable de esta publicacion es la mezcla de precisiones por capa: segun el autor, a igual tamano las mezclas reducen la KL entre un 22 % y un 29 % frente a archivos EXL3 uniformes interpolados. Las activaciones int8 en prefill (pasos de 512 filas o mas) anaden entre un 0,3 % y un 5,6 % a la KL, y el embedding de 4 bits aporta como maximo 0,00023 adicional.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking activable por peticion.
- Entrada multimodal: texto, imagen, video y audio.
- Llamada a herramientas (tool calls) y uso de rol de sistema, verificados en las pruebas del autor.
- Conversaciones multi-turno con contexto de hasta 262.144 tokens.
- Decodificacion especulativa con la cabeza assistant de Gemma 4 para acelerar la generacion.
- Procesamiento por lotes de hasta 8 secuencias concurrentes con cache KV i8.
- Lectura de texto en imagenes: en una prueba con una imagen de diez lineas, el archivo de 3,25 bpw a dos tarjetas recupero el 99,7 % del texto tras 2.900 tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente documental de contexto largo: con 262.144 tokens de ventana y una cache KV que admite 2.097.168 tokens en una sola tarjeta, el modelo puede ingerir contratos, informes o bases de codigo completas y responder preguntas sobre ellos sin trocear el contenido.
- Analisis de imagenes y video en local: la torre de vision se puede colocar en RAM (`vision-tower-placement: ram`), lo que permite procesar capturas, fotogramas o documentos escaneados en estaciones de trabajo AMD sin enviar datos a la nube.
- Transcripcion y analisis de audio: el soporte de entrada de audio habilita flujos de resumen de reuniones o extraccion de acciones a partir de grabaciones, con el audio procesado en la misma maquina.
- Agente con llamada a herramientas: el modelo soporta tool calls y rol de sistema, por lo que puede integrarse en un bucle de agente que consulte APIs, ejecute busquedas o actualice registros, con la decodificacion especulativa reduciendo la latencia por turno.
- Despliegue en estaciones de trabajo con GPU AMD: los archivos de 4,89 bpw (8,31 GiB) estan pensados para tarjetas de 16 GB y los de 6,0 bpw (9,72 GiB) para tarjetas de 32 GB, lo que encaja en equipos Radeon AI PRO R9700 sin necesidad de GPUs de centro de datos.
- Servicio de chat multi-usuario: con 8 secuencias concurrentes y un rendimiento medido de 342 tokens/s agregados en una tarjeta (4,89 bpw), el modelo puede atender un pequeno equipo interno con latencias de decodificacion de 160 tokens/s por stream.
- Evaluacion comparativa de cuantizaciones: la tabla de KL publicada permite a un equipo de investigacion seleccionar la precision adecuada para su presupuesto de memoria midiendo la perdida de calidad frente al bf16 original.

## Benchmarks y rendimiento

Calidad medida como divergencia KL frente al original en bf16 sobre las 80 preguntas de MT-Bench (ambos turnos, 42.283 tokens de respuesta, thinking desactivado):

| Archivo | Tamano | KL media | Token top identico |
|---|---|---|---|
| EXL3 3,25 bpw | 6,23 GiB | 0,0318 | 95,2 % |
| EXL3 4,07 bpw | 7,27 GiB | 0,0118 | 97,1 % |
| EXL3 4,89 bpw | 8,31 GiB | 0,00465 | 98,3 % |
| EXL3 6,0 bpw | 9,72 GiB | 0,00277 | 98,7 % |
| keptn/gemma4-12b-a4 | 8,79 GiB | 0,0518 | 93,9 % |
| keptn/gemma4-12b-i8g | 13,79 GiB | 0,00542 | 97,9 % |
| keptn/gemma4-12b-bf16 | 24,95 GiB | 0,00177 | 98,9 % |

Velocidad medida con BetterBench 0.6.1 (ejecucion completa, temperatura 0,7) en una Radeon AI PRO R9700 a 300 W con radiance 2.3.0 y el archivo de 4,89 bpw, contexto de 262.144 tokens, 8 secuencias, thinking desactivado:

| 4,89 bpw | 1 tarjeta | 2 tarjetas | 4 tarjetas |
|---|---|---|---|
| Decodificacion, un stream (tokens/s) | 160,4 | 256,2 | 361,9 |
| Prefill a 24k tokens (tokens/s) | 4.213 | 7.035 | 8.405 |
| 4 streams, total (tokens/s) | 342 | 560 | 763 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6,23 GiB (3,25 bpw), 7,27 GiB (4,07 bpw), 8,31 GiB (4,89 bpw) y 9,72 GiB (6,0 bpw) solo para los pesos; a ello se suma la cache KV i8 y el embedding de 4 bits en memoria host.
- GPU probadas: una o dos Radeon AI PRO R9700 de 32 GB. Las tarjetas de 16 GB no han sido probadas por el autor, aunque el archivo de 4,89 bpw esta recomendado para ellas.
- Configuracion multi-GPU: `tp: 2` con `p2p: on` para dos tarjetas; cuatro tarjetas no estan probadas con estos archivos.
- Cabe en GPU de consumo: si, en el rango de 16 a 32 GB, aunque la unica validacion publicada es sobre RDNA4 profesional; no hay datos para GPUs NVIDIA ni para RDNA3.
- Despliegue: exclusivamente mediante el motor radiance 2.3.0 o superior (imagen Docker `stilldeadcode/radiance:2.3.0`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato `.rad` propietario.
- Latencia y throughput: 160,4 tokens/s de decodificacion por stream en una tarjeta y 4.213 tokens/s de prefill a 24k tokens; con cuatro tarjetas, 361,9 tokens/s por stream y 8.405 tokens/s de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Calidad (KL) | Licencia | Motor |
|---|---|---|---|---|---|---|
| keptn/gemma4-12b-exl3 4,89 bpw | 12B | 262.144 | 8,31 GiB | 0,00465 | Apache 2.0 | radiance |
| keptn/gemma4-12b-i8g | 12B | 262.144 | 13,79 GiB | 0,00542 | Apache 2.0 | radiance |
| keptn/gemma4-12b-a4 | 12B | 262.144 | 8,79 GiB | 0,0518 | Apache 2.0 | radiance |
| keptn/gemma4-12b-bf16 | 12B | 262.144 | 24,95 GiB | 0,00177 | Apache 2.0 | radiance |

Las alternativas directamente comparables son las otras cuantizaciones del mismo modelo base publicadas por el mismo autor. Frente a la version bf16, el archivo de 4,89 bpw ocupa un tercio del espacio con una KL de 0,00465; frente a la cuantizacion a4 de tamano similar, la mezcla EXL3 reduce la KL en mas de un orden de magnitud (0,00465 frente a 0,0518). No se dispone de datos de benchmarks que permitan comparar con modelos de otros autores.

## Limitaciones y advertencias

- La velocidad solo esta medida para el archivo de 4,89 bpw; los demas archivos no tienen datos de rendimiento publicados.
- Las configuraciones de dos y cuatro tarjetas se midieron con `tp-wire: wht6`, mientras que el inicio rapido usa el cable por defecto de radiance, por lo que las cifras pueden no reproducirse exactamente.
- Cuatro tarjetas no estan probadas con estos archivos y las tarjetas de 16 GB tampoco han sido validadas por el autor.
- Las imagenes no se compararon con HF transformers; la validacion visual se limita a una prueba de lectura de texto en una imagen de diez lineas.
- El formato `.rad` es propietario del motor radiance: no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita el despliegue a hardware y software AMD RDNA4 con radiance 2.3.0 o superior.
- La licencia Apache 2.0 se aplica a esta cuantizacion, pero el uso del modelo base Gemma 4 puede estar sujeto adicionalmente a los terminos de Google; conviene verificar la licencia del modelo original antes de un uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica en la documentacion proporcionada; deben asumirse los del modelo base.
- El modo thinking esta desactivado en todas las mediciones de calidad y velocidad; su activacion puede alterar tanto la latencia como la distribucion de respuestas.
- La cuantizacion introduce perdida de calidad medible: incluso el archivo de 6,0 bpw se desvia del bf16 original (KL 0,00277), lo que puede importar en tareas de alta precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/gemma4-12b-exl3
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Cuantizacion a4 del mismo autor: https://huggingface.co/keptn/gemma4-12b-a4
- Cuantizacion i8g del mismo autor: https://huggingface.co/keptn/gemma4-12b-i8g
- Version bf16 del mismo autor: https://huggingface.co/keptn/gemma4-12b-bf16
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guia Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
