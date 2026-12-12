# ndaly/Voxtral-Mini-4B-Realtime-2602-tt-p300x2

## Resumen

Voxtral-Mini-4B-Realtime-2602-tt-p300x2 es un paquete de despliegue del modelo de reconocimiento automatico del habla (ASR) en tiempo real Voxtral-Mini-4B-Realtime-2602 de Mistral AI, portado sin modificaciones a hardware Tenstorrent p300x2 (malla P300x2, cuatro chips en una sola replica de paralelismo tensorial). No es un modelo nuevo: los pesos son identicos a los publicados por Mistral AI y el trabajo del autor (ndaly) consiste en el port y el empaquetado con tt-model-manager 0.1.0 (esquema de manifiesto 5.1), servido mediante un fork de vLLM con plugin especifico.

El modelo combina un codificador de audio causal de 970 millones de parametros con un decodificador de texto Ministral de 3.400 millones de parametros, sumando aproximadamente 4.370 millones en total. Emite un token de texto por cada 80 ms de audio, lo que habilita transcripcion en streaming con baja latencia, y cubre 13 idiomas. La ventana de contexto del despliegue es de 131.072 tokens y admite hasta 32 secuencias concurrentes.

Su relevancia practica es doble: por un lado, ofrece una via para ejecutar ASR en tiempo real sobre aceleradores Tenstorrent en lugar de GPU, con un endpoint compatible con la API de OpenAI (`/v1/audio/transcriptions`); por otro, documenta con detalle el rendimiento medido (WER de 5,64 % en LibriSpeech test-other, 49,7 tok/s por usuario con concurrencia 1 y 606 tok/s agregados con 32 peticiones) y sus limitaciones de precision por el uso de pesos en bfp4/bfp8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio causal (970M) + decodificador de texto Ministral (3,4B); un token de texto por 80 ms de audio |
| Parametros totales | ~4,37B (970M codificador + 3,4B decodificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens en este despliegue |
| Tipos de cuantizacion | Pesos en bfp4 con proyecciones internas LoFi, LM head y cache KV en bfp8; referencia bf16 |
| Idiomas soportados | 13 idiomas (lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos originales de `mistralai/Voxtral-Mini-4B-Realtime-2602` (commit `2769294da9567371363522aac9bbcfdd19447add`), descargados aparte del contenedor Docker; formato de fichero no especificado |
| Hardware objetivo | Tenstorrent p300x2 (malla P300x2, cuatro chips, una replica tensor-parallel) |
| Entrada de audio | Mono, remuestreado a 16 kHz; wav, flac, mp3 y otros formatos que decodifica soundfile |
| Concurrencia maxima | 32 peticiones |
| Decodificacion | Greedy por defecto; decodificacion muestreada soportada pero no evaluada |

## Arquitectura y entrenamiento

La arquitectura es un ensamblaje encoder-decoder para ASR en streaming: un codificador de audio causal de 970M de parametros procesa el audio de entrada y alimenta un decodificador de texto Ministral de 3,4B de parametros. La naturaleza causal del codificador es lo que permite la transcripcion incremental, con una granularidad de un token de texto cada 80 ms de audio. El modelo base fue entrenado por Mistral AI; esta ficha no dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben consultarse en la model card original de `mistralai/Voxtral-Mini-4B-Realtime-2602`.

La innovacion tecnica de este paquete no esta en el modelo sino en el despliegue: se ejecuta sobre Tenstorrent p300x2 con pesos en precision reducida (bfp4 con proyecciones internas LoFi, bfp8 en LM head y cache KV), servido por un fork de vLLM con plugin que expone la API de OpenAI. El arranque compila kernels para el dispositivo, un proceso que tarda varios minutos la primera vez. El servidor solo monta el endpoint de transcripciones; las rutas de chat y completions no estan disponibles, de modo que el decodificador de texto se usa exclusivamente como cabecera de transcripcion y no como LLM de proposito general.

## Capacidades

- Transcripcion de voz a texto en streaming sobre audio mono, con un token de texto por cada 80 ms de audio.
- Soporte de 13 idiomas segun el checkpoint original.
- Endpoint compatible con la API de OpenAI: `POST /v1/audio/transcriptions` en formato multipart, con `"model": "mistralai/Voxtral-Mini-4B-Realtime-2602"` como identificador.
- Streaming mediante server-sent events (`stream=true`), entregando deltas de texto a medida que se decodifican.
- Compatibilidad con cualquier cliente OpenAI que use `client.audio.transcriptions.create(...)`.
- Decodificacion greedy por defecto, con opcion de decodificacion muestreada (sin evaluacion de precision).
- No soporta chat, completions de texto, traduccion, diarizacion de hablantes ni question answering sobre audio.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.

## Casos de uso

- Subtitulado en directo de reuniones y webinars: el modelo emite texto incremental cada 80 ms de audio y admite streaming por SSE, lo que permite alimentar una interfaz de subtitulos con latencia baja (TTFT medido de 37,5 ms para 5,28 s de audio).
- Transcripcion de llamadas de atencion al cliente: con hasta 32 peticiones concurrentes y 606 tok/s agregados, un unico servidor p300x2 puede procesar en paralelo las transcripciones de un pool de agentes telefonicos.
- Generacion de actas y notas de reunion: el contexto de 131.072 tokens permite procesar grabaciones largas por la misma ruta de streaming, aunque solo se haya validado con utterances de hasta unos 35 s.
- Indexacion y busqueda de archivos de audio: transcripcion por lotes de un repositorio de grabaciones para alimentar un motor de busqueda textual, usando el endpoint compatible con OpenAI desde un script con cualquier cliente estandar.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en aplicaciones de escritorio o web, aprovechando el formato de respuesta de la API de OpenAI.
- Despliegue en infraestructura no-GPU: organizaciones con aceleradores Tenstorrent que quieran evitar dependencia de NVIDIA para cargas de ASR, con pesos Apache-2.0 y codigo de servido tambien Apache-2.0.
- Evaluacion y benchmarking de ASR: el paquete incluye resultados medidos con lmms-eval sobre LibriSpeech test-other, lo que facilita comparaciones reproducibles contra otras implementaciones.

## Benchmarks y rendimiento

| Evaluacion | Este paquete | Referencia | Conjunto |
|---|---|---|---|
| WER LibriSpeech test-other (greedy) | 5,64 % | no disponible | 2.939 utterances |
| Transcripcion identica a la referencia de Hugging Face | 8 de 10 clips | — | 10 clips |
| Coincidencia top-1 de token con la referencia bf16 | 99,5 % | — | 200 posiciones (teacher forcing, 199 de 200) |

| Perfil | ISL | OSL | Concurrencia | TTFT (ms) | Decode tok/s/usuario | E2EL |
|---|---|---|---|---|---|---|
| default | 5,28 s de audio | 78 | 1 | 37,5 | 49,7 | 1,59 s |
| default | — | — | 32 | — | 18,9 (606 agregados) | 3,63 s (mediana) |

Medido en p300x2 a traves del endpoint servido el 2026-09-23, greedy y streaming; el ISL corresponde a la longitud de audio. El decode consume 20,14 ms por paso con un usuario y las 32 peticiones concurrentes completaron. La model card original de Mistral AI reporta WER en Fleurs (media 8,72 %) e ingles (4,90 %) con un retardo de 480 ms, pero no cifras de LibriSpeech; esos conjuntos no se ejecutaron en este port.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p300x2 (malla P300x2, cuatro chips), una sola replica tensor-parallel. No se ha validado en otras placas ni con paralelismo de datos.
- Espacio en cache de Hugging Face: aproximadamente 9 GB para los pesos.
- Hugepages: 1 GB configurados en el host.
- Software: CLI de Tenstorrent (`tt`, instalable con `uv tool install tenstorrent`), Docker, y opcionalmente `tt-model` sin la CLI.
- Arranque: `tt serve ndaly/Voxtral-Mini-4B-Realtime-2602`; descarga la imagen Docker y los pesos, y levanta un servidor OpenAI-compatible en el puerto 20000 (o el siguiente libre).
- Tiempo de arranque: varios minutos en el primer inicio por la compilacion de kernels para el dispositivo.
- VRAM: no aplica; el modelo no se ejecuta en GPU en esta configuracion. No se dispone de requisitos de VRAM para una ejecucion alternativa en GPU.
- Opciones de despliegue: vLLM (fork incluido en la imagen con plugin de Tenstorrent) a traves de `tt serve` o `tt-model serve`. No se documentan llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput medidos: TTFT de 37,5 ms con 5,28 s de audio; 49,7 tok/s por usuario con concurrencia 1; 18,9 tok/s por usuario y 606 tok/s agregados con 32 peticiones concurrentes; E2EL de 1,59 s (1 usuario) y 3,63 s de mediana (32 usuarios).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Hardware / despliegue | WER reportado |
|---|---|---|---|---|---|---|
| Voxtral-Mini-4B-Realtime-2602-tt-p300x2 | ~4,37B (970M + 3,4B) | 131.072 tokens | 13 | Apache-2.0 | Tenstorrent p300x2, vLLM fork | 5,64 % LibriSpeech test-other; 8,72 % Fleurs (referencia) |
| mistralai/Voxtral-Mini-4B-Realtime-2602 (original) | ~4,37B (970M + 3,4B) | no disponible en esta ficha | 13 | Apache-2.0 | GPU con vLLM u otro runtime compatible | 8,72 % Fleurs; 4,90 % ingles (retardo 480 ms) |
| Whisper large-v3 | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | GPU, CPU, llama.cpp | no disponible en esta ficha |

La comparativa con alternativas de la misma categoria (por ejemplo, otros modelos ASR en streaming de tamano similar) no esta disponible en la informacion proporcionada. La diferencia principal entre este paquete y el modelo original de Mistral AI es el backend de ejecucion y la precision reducida de los pesos, no la arquitectura ni el entrenamiento.

## Limitaciones y advertencias

- Solo transcripcion: no sirve para chat, completions de texto, traduccion, diarizacion de hablantes ni question answering sobre audio; `/v1/chat/completions` devuelve 404.
- Validado exclusivamente en p300x2 como una replica tensor-parallel sobre cuatro chips; sin paralelismo de datos ni soporte documentado para otras placas.
- Maximo de 32 peticiones concurrentes. La validacion cubre utterances de hasta unos 35 s; audio mas largo pasa por la misma ruta de streaming pero no se ha medido.
- Pesos en precision reducida (bfp4 con LoFi, bfp8 en LM head y cache KV), no bf16: en LibriSpeech test-other se pierde un inicio de palabra en 1 de 2.939 utterances respecto a la referencia bf16, y en concurrencia 1 de 2.939 utterances devolvio resultado vacio.
- La decodificacion muestreada esta soportada pero no evaluada en precision; se recomienda el modo greedy por defecto.
- No se dispone de informacion sobre sesgos del modelo base ni sobre tasas de alucinacion especificas; al ser un modelo ASR, los errores se manifiestan como omisiones o sustituciones de palabras, no como texto inventado en sentido estricto.
- Licencia Apache-2.0 tanto para los pesos (Mistral AI) como para el codigo de port y servido (incluido el fork de vLLM y el plugin), sin restricciones adicionales conocidas para uso comercial.
- Los datos de rendimiento se midieron en una unica fecha (2026-09-23) y la model card no registra el payload de la prueba de 32 peticiones ni el numero de ejecuciones por fila, lo que limita la reproducibilidad exacta.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ndaly/Voxtral-Mini-4B-Realtime-2602-tt-p300x2
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Discusiones del paquete: https://huggingface.co/ndaly/Voxtral-Mini-4B-Realtime-2602/discussions
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Requisitos previos de tt-cli: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Soporte de Tenstorrent: support@tenstorrent.com
