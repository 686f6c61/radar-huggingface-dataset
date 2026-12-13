# FastFlowLM/Cohere-Transcribe-2.0-Nano-NPU2

## Resumen

Cohere-Transcribe-2.0-Nano-NPU2 es un paquete de despliegue del modelo de reconocimiento automatico del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, adaptado por FastFlowLM para ejecutarse sobre las NPU AMD Ryzen AI de arquitectura XDNA2. No se trata de un reentrenamiento: los pesos BF16 originales de Cohere se mantienen sin cambios (revision `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`) y solo se anade un campo `flm_version` al `config.json` para integrarlo con el runtime FastFlowLM (FLM >= v1.0.16).

El modelo resuelve transcripcion de audio a texto multilingue en 14 idiomas, con marcas de tiempo a nivel de palabra y soporte de salida en JSON, texto plano, verbose_json, SRT, VTT y streaming. Su interes practico esta en que traslada toda la cadena de inferencia (front-end log-mel, encoder FastConformer, decoder greedy y alineamiento CTC) a la NPU del equipo, liberando CPU y GPU y manteniendo una precision practicamente identica al modelo BF16 de referencia.

Con 456 millones de parametros, licencia Apache-2.0 y un consumo de memoria de aproximadamente 2,3 GB en reposo, es una opcion ligera para transcripcion local en equipos con Ryzen AI. La velocidad medida alcanza factores de tiempo real de 24x a 78x segun la duracion del audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer con decoder greedy y alineamiento CTC (front-end log-mel) |
| Parametros totales | 456.018.823 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | Sin cuantizacion de pesos; computo en bfp16 a partir de pesos BF16 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR compuesto por un front-end log-mel, un encoder FastConformer (variante eficiente de Conformer con atencion subsampleada) y un decoder greedy, complementado con alineamiento CTC para producir marcas de tiempo a nivel de palabra. El paquete NPU2 conserva integramente estos componentes y los ejecuta sobre la NPU XDNA2 mediante el runtime FastFlowLM, que realiza el computo en bfp16 a partir de los pesos BF16 originales, sin aplicar cuantizacion de 4 bits.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus ni el uso de tecnicas de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de esta ficha es el propio empaquetado para NPU: la cadena completa (front-end, encoder, decoder y CTC) se ejecuta en el acelerador, con una degradacion de precision minima respecto a la referencia BF16 en CPU (diferencias de WER de +0,05 puntos en ingles y +0,06 en frances).

## Capacidades

- Transcripcion de voz a texto en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Generacion de marcas de tiempo a nivel de palabra mediante alineamiento CTC.
- Multiples formatos de salida a traves de la API `POST /v1/audio/transcriptions`: JSON, texto plano, verbose_json, SRT, VTT y streaming.
- Deteccion de idioma segun los tags del modelo (el benchmark se realizo con el idioma indicado explicitamente).
- Ejecucion local en NPU AMD Ryzen AI (XDNA2), sin dependencia de GPU dedicada.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Subtitulado automatico de video: el modelo genera directamente SRT y VTT con marcas de tiempo por palabra, adecuado para pipelines de publicacion de contenido en varios idiomas sin postprocesado manual.
- Transcripcion de reuniones y notas de voz: con un factor de tiempo real de 24x a 38x en grabaciones de 4 a 20 segundos, permite transcribir conversaciones cortas casi instantaneamente en un portatil con Ryzen AI.
- Procesamiento por lotes de archivos largos: un audio de 308 segundos se transcribe en 4,0 segundos (4,3 con marcas de tiempo), lo que habilita el procesado de archivos de audio de varios minutos en segundos.
- Dictado y entrada de voz en aplicaciones de escritorio: la baja huella de memoria (unos 2,3 GB en reposo) y el uso de NPU permiten integrarlo en herramientas ofimaticas sin penalizar la CPU.
- Indexacion y busqueda de archivos de audio: la salida verbose_json con tiempos permite alinear transcripciones con el audio para construir indices de busqueda o sistemas de recuperacion de informacion.
- Atencion al cliente con analisis de llamadas: la transcripcion multilingue en NPU permite procesar grabaciones de soporte en local, manteniendo los datos en el dispositivo y cumpliendo requisitos de privacidad.
- Accesibilidad: generacion de subtitulos en tiempo real en streaming para contenido en directo en cualquiera de los 14 idiomas soportados.

## Benchmarks y rendimiento

Precision (FLEURS, primeras 200 grabaciones por idioma, idioma indicado, WER tras normalizador de texto de Whisper, diferencia emparejada con intervalo bootstrap del 95 %):

| Idioma | WER BF16 (%) | WER NPU FLM (%) | Diferencia | Transcripciones identicas |
|---|---:|---:|---:|---:|
| Ingles | 5,17 | 5,22 | +0,05 (+0,00 … +0,14) | 198 / 200 |
| Frances | 5,90 | 5,96 | +0,06 (+0,00 … +0,16) | 195 / 200 |

Velocidad (AMD Ryzen AI MAX+ PRO 395, Linux, FLM v1.0.16, extremo a extremo via `v1/audio/transcriptions`):

| Audio | Tiempo | Factor de tiempo real |
|---|---:|---:|
| Grabacion de 4-8 s (FLEURS) | 0,27 s | 24x |
| Grabacion de 8-12 s | 0,32 s | 31x |
| Grabacion de 12-20 s | 0,38 s | 38x |
| 200 grabaciones FLEURS en ingles (32 min) | 63 s | 31x |
| Grabacion de 85 s | 1,1 s | 75x |
| Grabacion de 308 s | 4,0 s (4,3 s con marcas de tiempo) | 78x |

No se han publicado resultados de benchmarks para el resto de idiomas ni frente a otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- NPU AMD Ryzen AI con arquitectura XDNA2 (por ejemplo, Ryzen AI MAX+ PRO 395); no se ejecuta en GPU convencional segun la informacion disponible.
- Runtime FastFlowLM (FLM) version 1.0.16 o superior.
- Memoria residente: aproximadamente 2,3 GB tras la carga; hasta unos 2,5 GB para una grabacion de 5 minutos.
- No requiere cuantizacion de 4 bits; el computo se realiza en bfp16 a partir de pesos BF16.
- Despliegue mediante `flm pull cohere-transcribe2:nano` y `flm serve -a cohere-transcribe2:nano`, que expone la API `POST /v1/audio/transcriptions`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: factor de tiempo real de 24x a 78x segun la duracion del audio (ver tabla de rendimiento).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Hardware | Precision (WER EN) |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Nano-NPU2 | 456 M | 14 | Apache-2.0 | NPU AMD XDNA2 | 5,22 % (FLEURS) |
| CohereLabs/cohere-transcribe-2.0-nano (BF16) | 456 M | 14 | Apache-2.0 | CPU/GPU | 5,17 % (FLEURS) |
| Whisper large-v3 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | GPU/CPU | no disponible |

La comparativa con otros modelos ASR de la misma categoria (por ejemplo, la familia Whisper) no esta disponible en la informacion proporcionada; la unica comparacion documentada es frente al modelo base BF16, con diferencias de WER inferiores a 0,1 puntos.

## Limitaciones y advertencias

- Dependencia de hardware muy especifica: requiere NPU AMD Ryzen AI XDNA2 y FLM >= v1.0.16; no es desplegable en GPU o CPU convencionales segun la informacion disponible.
- Solo se han publicado resultados de precision para ingles y frances; el rendimiento en los otros 12 idiomas no esta documentado.
- El benchmark se realizo indicando el idioma de forma explicita; el comportamiento en deteccion automatica de idioma no se detalla.
- Riesgo de alucinacion inherente a los modelos ASR: posibles omisiones, repeticiones o sustituciones en audio con ruido, acentos marcados o solapamiento de hablantes.
- No se documentan sesgos especificos, pero al ser un modelo multilingue puede presentar diferencias de rendimiento entre variantes dialectales.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la model card del modelo base para condiciones adicionales.
- El consumo de memoria crece con la duracion del audio (hasta unos 2,5 GB para 5 minutos), lo que puede limitar grabaciones muy largas en equipos con poca memoria.
- No se documentan capacidades de diarizacion de hablantes ni de traduccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/Cohere-Transcribe-2.0-Nano-NPU2
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Benchmarks FLM: https://fastflowlm.com/docs/benchmarks/cohere-transcribe2_results/
