# ghostwriter-app/parakeet-tdt-0.6b-v3-gguf

## Resumen

Parakeet-tdt-0.6b-v3 es un modelo de reconocimiento automatico del habla (ASR) multilingue de 600 millones de parametros desarrollado por NVIDIA. Esta ficha concreta, publicada por ghostwriter-app, es una conversion a formato GGUF del modelo original para su uso con transcribe.cpp, una implementacion en C++ pensada para inferencia local y offline.

El modelo resuelve el problema de la transcripcion de voz a texto en 25 lenguas europeas (incluido el espanol) con una unica arquitectura, combinando un encoder Conformer con un decodificador transducer TDT/RNNT. Frente a la version v2, que solo cubria ingles, la v3 amplia la cobertura linguistica manteniendo un tamano compacto que permite ejecucion en hardware de consumo.

La relevancia de esta ficha GGUF radica en que empaqueta los pesos en cuantizaciones desde F32 hasta Q4_K_M (485 MB en el caso mas agresivo), con perdida de precision practicamente nula en LibriSpeech test-clean (1,92 % a 1,98 % de WER frente al 1,95 % de referencia F32). Esto habilita transcripcion offline en portatiles y equipos sin GPU dedicada mediante transcribe.cpp, con soporte de CPU, Metal y Vulkan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder + TDT/RNNT transducer decoder (FastConformer-TDT) |
| Parametros totales | 627.052.166 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo offline, no streaming; ventana de audio no especificada en la informacion) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 25 lenguas europeas: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (transcribe.cpp) |
| Entrada | WAV mono a 16 kHz |
| Timestamps | a nivel de token (opcional) |
| Deteccion de idioma | si |
| Traduccion | no |
| Streaming | no |

## Arquitectura y entrenamiento

El modelo sigue la familia FastConformer-TDT de NVIDIA: un encoder Conformer (convoluciones mas atencion) acoplado a un decodificador transducer de tipo Token-and-Duration Transducer (TDT), una variante de RNNT que predice conjuntamente tokens y duraciones. La decodificacion es greedy, sin modelo de lenguaje externo, lo que simplifica el despliegue y reduce la latencia.

Esta ficha es una conversion de pesos, no un reentrenamiento. Se genero a partir del commit 6d590f7 del modelo original (fijado el 2026-04-16) y se valido contra la referencia NeMo en el commit bf0d0b7 de transcribe.cpp el 2026-04-18. La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino especifico; esos datos corresponden a la model card upstream de NVIDIA.

## Capacidades

- Transcripcion de voz a texto offline en 25 lenguas europeas, incluido el espanol.
- Salida con timestamps opcionales a nivel de token.
- Deteccion automatica de idioma (lang_detect: true).
- Entrada estandarizada: WAV mono a 16 kHz.
- Decodificacion greedy sin modelo de lenguaje externo.
- No soporta streaming (streaming: false).
- No realiza traduccion (translate: false).
- No es un modelo de texto: no genera lenguaje, codigo ni razonamiento; su unica funcion es ASR.

## Casos de uso

- Subtitulado de video en espanol y otras lenguas europeas: el modelo transcribe audio de 16 kHz y puede emitir timestamps a nivel de token, utiles para alinear subtitulos en herramientas de postproduccion.
- Transcripcion de reuniones y notas de voz en local: al ejecutarse con transcribe.cpp en CPU o GPU integrada, permite procesar grabaciones sin enviar audio a servicios en la nube, lo que ayuda a cumplir requisitos de privacidad.
- Generacion de actas para investigacion cualitativa: la cobertura de 25 idiomas facilita transcribir entrevistas multilingues con un unico modelo y flujo de trabajo.
- Indexacion y busqueda de archivos de audio: los timestamps por token permiten segmentar transcripciones y construir indices de busqueda sobre archivos de audio de archivo.
- Accesibilidad: conversion de contenido hablado a texto para personas con discapacidad auditiva, con despliegue en equipos de consumo gracias a las cuantizaciones de 485-740 MB.
- Preprocesado de datasets de voz: transcripcion masiva por lotes en pipelines de datos, donde la cuantizacion Q8_0 mantiene el WER de LibriSpeech en 1,94 % con solo 740 MB.
- Aplicaciones de escritorio y moviles: la integracion via transcribe.cpp (C++) y el soporte Metal/Vulkan permiten embeber el modelo en apps nativas sin dependencias de Python.

## Benchmarks y rendimiento

WER en LibriSpeech test-clean (2.620 enunciados, batch 1, sin timestamps), comparando cuantizaciones:

| Cuantizacion | Tamano | WER LibriSpeech test-clean |
|---|---:|---:|
| F32 | 2,51 GB | 1,95 % |
| F16 | 1,26 GB | 1,95 % |
| Q8_0 | 740 MB | 1,94 % |
| Q6_K | 610 MB | 1,93 % |
| Q5_K_M | 549 MB | 1,92 % |
| Q4_K_M | 485 MB | 1,98 % |

WER en FLEURS por idioma (cuantizacion Q8_0):

| Idioma | WER | Idioma | WER |
|---|---:|---|---:|
| it | 3,02 % | pl | 7,37 % |
| es | 3,65 % | nl | 7,66 % |
| en | 4,83 % | sk | 10,19 % |
| pt | 4,96 % | cs | 12,31 % |
| de | 5,24 % | hr | 12,59 % |
| fr | 5,30 % | ro | 12,62 % |
| ru | 6,54 % | bg | 12,81 % |
| uk | 6,84 % | fi | 13,30 % |
| hu | 16,06 % | sv | 15,25 % |
| et | 17,96 % | da | 18,64 % |
| mt | 20,63 % | lt | 22,20 % |
| lv | 23,77 % | sl | 24,30 % |
| el | 35,33 % | | |

Rendimiento (RTF, real-time factor):

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 36,82 |
| Apple M4 Max | Metal | 198,59 |
| AMD Ryzen 4750U | CPU | 13,66 |
| AMD Ryzen 4750U | Vulkan | 25,06 |

La referencia F32 del propio transcribe.cpp es 1,95 %; NVIDIA reporta 1,93 % en la misma particion.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 485 MB (Q4_K_M) y 2,51 GB (F32); Q8_0 requiere unos 740 MB.
- Cabe en cualquier GPU de consumo moderna e incluso en equipos sin GPU dedicada, gracias a los backends CPU, Metal y Vulkan.
- GPU recomendadas: no se especifican modelos concretos; los datos de RTF proceden de Apple M4 Max (Metal) y AMD Ryzen 4750U (Vulkan/CPU).
- Despliegue: exclusivamente mediante transcribe.cpp (compilacion con CMake y CLI `transcribe-cli`); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput: el RTF de 198,59 en Metal del M4 Max indica procesamiento muy superior al tiempo real; en CPU del Ryzen 4750U el RTF es 13,66, tambien por encima de tiempo real.
- Conversion de audio previa necesaria: `ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav`.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| parakeet-tdt-0.6b-v3 (esta ficha, GGUF) | 627 M | 25 europeos | GGUF / transcribe.cpp | CC-BY-4.0 | Offline, no streaming, timestamps por token |
| nvidia/parakeet-tdt-0.6b-v3 (original) | 627 M | 25 europeos | NeMo | CC-BY-4.0 | Referencia upstream; requiere NeMo |
| parakeet-tdt-0.6b-v2 | 600 M aprox. | solo ingles | NeMo | no disponible en la informacion | Version previa, cobertura limitada al ingles |

No se dispone en la informacion proporcionada de datos comparativos de WER frente a otros modelos ASR (Whisper, etc.), por lo que la comparativa se limita a variantes de la misma familia.

## Limitaciones y advertencias

- No es un modelo de streaming: requiere audio completo y no admite transcripcion incremental en tiempo real.
- No traduce: solo transcribe en el idioma hablado; la salida no se convierte a otro idioma.
- Rendimiento muy desigual por idioma: el WER en FLEURS va del 3,02 % en italiano al 35,33 % en griego, con varios idiomas por encima del 20 % (letón, lituano, esloveno, maltes). El espanol se situa en 3,65 %.
- Requiere audio en WAV mono a 16 kHz; es necesario remuestrear y convertir canales previamente.
- Riesgo de alucinacion y errores en audio con ruido, acentos marcados o solapamiento de hablantes, comun en modelos transducer; no se documentan mitigaciones especificas.
- Sesgos: no se documentan en la informacion disponible; al ser un modelo entrenado por NVIDIA, puede heredar sesgos de sus datasets.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario conservar el aviso de licencia y el NOTICE de derivacion.
- Dependencia de transcribe.cpp: no hay soporte indicado para otros runtimes, lo que limita la portabilidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; conviene validar la conversion en el propio entorno antes de usarla en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/parakeet-tdt-0.6b-v3-gguf
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Commit del modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3/commit/6d590f7
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion: https://github.com/handy-computer/transcribe.cpp/tree/bf0d0b7
- Documentacion del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/parakeet-tdt-0.6b-v3.md
- Licencia: https://huggingface.co/handy-computer/parakeet-tdt-0.6b-v3-gguf/blob/main/LICENSE
- NOTICE: https://huggingface.co/handy-computer/parakeet-tdt-0.6b-v3-gguf/blob/main/NOTICE
- Articulos referenciados en los tags: arXiv 2509.14128, 2505.13404, 2305.05084, 2304.06795, 2410.01036, 2406.00899, 2205.12446, 2012.03411, 2007.10310, 1510.08484 (disponibles en https://arxiv.org/abs/<id>)
