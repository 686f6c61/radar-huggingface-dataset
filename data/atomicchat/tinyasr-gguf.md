# AtomicChat/TinyASR-GGUF

## Resumen

TinyASR-GGUF es la conversion a formato GGUF del modelo de reconocimiento automatico del habla TinyASR, desarrollado originalmente por Telegram (TelegramMessenger/TinyASR) y cuantizado por AtomicChat. El paquete distribuye 28 "language packs" distintos, cada uno con variantes Q4_0 y Q8_0, pensados para inferencia offline mediante la libreria audio.cpp. El modelo base tiene 64.706.466 parametros (aproximadamente 64,7 millones) y esta orientado a transcripcion de voz en local, sin dependencia de servicios en la nube.

Su relevancia radica en que empaqueta en ficheros de entre 40 y 76 MB por pack un sistema completo de ASR con deteccion de actividad de voz (Silero VAD) integrada, cubriendo decenas de idiomas como ingles, ruso, ucraniano, espanol, italiano, portugues, bengali, kurdo, griego, hungaro, fines, estonio, lituano, letón, tamil, telugu, kannada, malayalam, yue (cantonés), entre otros. La licencia Apache 2.0 y el formato GGUF lo hacen directamente desplegable en entornos de escritorio y edge.

La comparativa interna de Word Error Rate (WER) del autor muestra que Q8_0 practicamente iguala al modelo FP32 original (14,11 % frente a 14,09 % de media no ponderada en 56 pares pack/idioma), mientras que Q4_0 degrada la precision hasta 14,83 % de media, con perdidas notables en idiomas concretos como yue (+3,66 pp) o ka (+2,74 pp).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de TinyASR; arquitectura concreta no detallada en la informacion proporcionada) |
| Parametros totales | 64.706.466 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 y Q8_0 (Q4_0 mantiene determinadas matrices a 8 bits; ambas conservan filas no alineadas y parametros pequenos en mayor precision) |
| Idiomas soportados | 28 language packs: am, be, bn, el, en-es-it-pt, en-fa, en-km, en-ru-uk, fa, gu-bn-pa-si-or-as, hu-fi-et, ka-hy, ku (ku-Kurmanji, ku-Sorani), lt-lv, ta-te-kn-ml, yue y otros listados en la tabla de descargas de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, inferencia con audio.cpp) |

## Arquitectura y entrenamiento

No se ha detallado en la informacion disponible la arquitectura interna del modelo base TinyASR (tipo de red, numero de capas, mecanismo de atencion o codificacion de audio). La model card solo indica que se trata de un modelo de reconocimiento automatico del habla con deteccion de actividad de voz (Silero VAD) embebida en cada fichero GGUF, y que AtomicChat convirtio los pesos originales FP32 de Telegram a GGUF.

El proceso de cuantizacion parte de los pesos FP32 de entrenamiento y produce dos variantes por language pack: Q4_0 (con algunas matrices a 8 bits) y Q8_0. No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas del modelo base.

## Capacidades

- Reconocimiento automatico del habla (ASR) offline en 28 language packs que cubren decenas de idiomas, incluyendo combinaciones multilingues como en-es-it-pt, en-ru-uk, en-fa, en-km, hu-fi-et, ka-hy, lt-lv, ta-te-kn-ml y gu-bn-pa-si-or-as.
- Deteccion de actividad de voz (Silero VAD) integrada en cada fichero GGUF, lo que permite segmentar audio sin un componente adicional.
- Ejecucion completamente local mediante audio.cpp, sin llamadas a servicios externos.
- Soporte de variantes dialectales explicitas en el pack kurdo (ku-Kurmanji y ku-Sorani) seleccionables al decodificar.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, modo thinking ni agentes; el modelo es exclusivamente de transcripcion de voz.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa audio capturado por el microfono, segmentado por el Silero VAD integrado, y devuelve texto sin salir del dispositivo. Adecuado para entornos con requisitos de privacidad que no pueden enviar audio a la nube.
- Subtitulado de video y podcasts en varios idiomas: usando los packs en-es-it-pt o en-ru-uk se pueden generar transcripciones de contenido multilingue con ficheros de menos de 75 MB, integrantes de pipelines de postproduccion en escritorio.
- Asistentes de voz para aplicaciones de escritorio: al ocupar decenas de MB y ejecutarse con audio.cpp, el modelo cabe en aplicaciones Electron o nativas sin GPU dedicada, ofreciendo dictado por voz y comandos hablados.
- Atencion al cliente con grabaciones almacenadas: transcripcion por lotes de llamadas para analitica y busqueda de palabras clave, con la ventaja de que el modelo no necesita conexion a Internet y puede procesar archivos en un servidor modesto.
- Accesibilidad y lectura de notas de voz: conversion automatica de mensajes de audio recibidos en aplicaciones de mensajeria a texto para usuarios con discapacidad auditiva, usando el pack del idioma correspondiente (por ejemplo, en-es-it-pt para espanol).
- Investigacion en ASR de bajos recursos: los packs como ku (Kurmanji y Sorani) o yue permiten evaluar y desplegar transcripcion en idiomas con menos cobertura en modelos comerciales, con la licencia Apache 2.0 facilitando estudios reproducibles.
- Sistemas embebidos y edge: con ficheros de 40 a 76 MB, el modelo es candidato para dispositivos Raspberry Pi o mini-PCs que necesiten transcripcion on-device de comandos y notas de voz.

## Benchmarks y rendimiento

El autor publica una evaluacion de Word Error Rate (WER) sobre 100 grabaciones por idioma (56 pares pack/idioma), con intervalos de confianza bootstrap al 95 %:

| Modelo / variante | WER medio no ponderado (56 pares) |
|---|---:|
| FP32 (original) | 14,09 % |
| Q8_0 | 14,11 % |
| Q4_0 | 14,83 % |
| INT4 repacked de Telegram (referencia) | 13,76 % |

Perdidas destacadas de Q4_0 frente a FP32 (aumento de WER >= 0,5 pp con intervalo 95 % enteramente por encima de cero):

| Pack | Idioma | Q4_0 vs FP32 (pp) | Intervalo 95 % (pp) | Q8_0 vs FP32 (pp) |
|---|---|---:|---:|---:|
| el | el | +1,89 | [+1,16; +2,70] | +0,04 |
| gu-bn-pa-si-or-as | bn | +1,61 | [+0,52; +2,77] | +0,00 |
| gu-bn-pa-si-or-as | gu | +1,79 | [+0,82; +2,73] | +0,00 |
| gu-bn-pa-si-or-as | pa | +2,20 | [+1,26; +3,24] | +0,08 |
| hu-fi-et | et | +1,73 | [+0,50; +3,12] | -0,18 |
| hu-fi-et | fi | +2,00 | [+0,94; +3,01] | -0,12 |
| hu-fi-et | hu | +2,23 | [+0,94; +3,57] | +0,26 |
| ka-hy | hy | +1,96 | [+1,09; +2,84] | -0,15 |
| ka-hy | ka | +2,74 | [+1,62; +3,87] | +0,34 |
| ku | ku-Kurmanji | +2,24 | [+0,80; +3,93] | +0,42 |
| ku | ku-Sorani | +2,63 | [+1,27; +3,97] | +0,05 |
| lt-lv | lt | +1,89 | [+0,89; +2,97] | -0,23 |
| lt-lv | lv | +0,98 | [+0,10; +1,90] | -0,05 |
| ta-te-kn-ml | te | +0,97 | [+0,12; +1,89] | -0,29 |
| yue | yue | +3,66 | [+2,21; +5,12] | +0,00 |

No hay otros benchmarks (MMLU, HumanEval, GSM8K u otros) disponibles para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano de los ficheros (40-76 MB) y el numero de parametros (64,7 M) es previsible un uso de memoria del orden de cientos de MB a 1 GB, aunque este dato no se ha publicado.
- GPU recomendadas: no disponible; el modelo esta pensado para inferencia con audio.cpp, que habitualmente se ejecuta en CPU, sin que se especifiquen GPU concretas.
- Compatibilidad con GPU de consumo: no disponible; no hay datos que confirmen o descarten compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: audio.cpp mediante los ficheros GGUF. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | ASR offline | Idiomas |
|---|---:|---|---|---|---|
| AtomicChat/TinyASR-GGUF | 64,7 M | GGUF (Q4_0, Q8_0) | Apache 2.0 | Si (audio.cpp) | 28 language packs |
| TelegramMessenger/TinyASR (FP32) | 64,7 M | Original (FP32) | Apache 2.0 | Depende del entorno | Mismos packs |
| Whisper (variantes base) | no disponible en la informacion | no disponible en la informacion | MIT | Si | no disponible en la informacion |
| wav2vec2 (variantes base) | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Si | no disponible en la informacion |

No se dispone de datos de rendimiento comparativos con estos modelos en la informacion proporcionada; la unica comparativa publicada es la del propio autor dentro de TinyASR-GGUF (Q4_0, Q8_0, FP32 e INT4 repacked de Telegram, ver tabla de WER).

## Limitaciones y advertencias

- La cuantizacion Q4_0 introduce perdidas claras de precision en varios idiomas (hasta +3,66 pp de WER en yue y +2,74 pp en ka); el autor recomienda usar Q8_0 si se busca el mayor parecido con FP32.
- Los intervalos de confianza publicados son exploratorios y no estan ajustados para comparaciones multiples, por lo que la significancia estadistica individual debe interpretarse con cautela.
- Cada evaluacion por idioma usa 100 grabaciones; el tamaño muestral es limitado y los resultados por idioma pueden variar en dominios distintos al del dataset de evaluacion.
- La media de 14,09 % (FP32) incluye idiomas repetidos en distintos packs y la ortografia uzbeka sin ajustar, lo que introduce sesgo en el agregado.
- No se documentan sesgos demograficos, legales o culturales especificos.
- No se especifica la arquitectura interna ni el contexto de audio maximo por segmento, lo que limita el calculo previo de requisitos en produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento de la licencia del modelo base TelegramMessenger/TinyASR al redistribuir derivados.
- Los modelos no han sido validados por el autor de esta ficha en entornos de produccion; la model card incluye avisos sobre la variabilidad de resultados por idioma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/TinyASR-GGUF
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de evaluacion de metricas: https://huggingface.co/datasets/AtomicChat/TinyASR-GGUF-metrics
- Guia de inferencia local con audio.cpp: referencia incluida en la model card en la seccion "Local inference" (URL concreta no disponible)
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- Sitio de Atomic Chat: https://atomic.chat/
- Cuenta de X: https://x.com/atomic_chat_hq
