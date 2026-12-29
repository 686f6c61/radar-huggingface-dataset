# iamrlufe/tinyasr-kk-ru-en

## Resumen

tinyasr-kk-ru-en es un espejo no oficial de los modelos TinyASR, un conjunto de modelos de reconocimiento automático del habla (ASR) orientados a ejecución en dispositivo (on-device) y cuantizados en int4. El repositorio publica cuatro artefactos: dos modelos de reconocimiento (kazajo y kirguís; inglés, ruso y ucraniano), un identificador de idioma hablado (tinylid) y un detector de actividad de voz (Silero VAD). La autoría real corresponde a dkaraush (repositorio GitHub dkaraush/tinyasr, commit ded454fb8), y esta cuenta de Hugging Face solo replica los ficheros sin modificar.

El paquete resuelve la transcripción multilingüe de bajo coste computacional para lenguas de Asia Central y eslavas orientales, con un tamaño de repositorio de 0,1 GB que permite su despliegue en dispositivos con recursos limitados. Es relevante para desarrolladores que necesitan ASR embebido sin depender de servicios en la nube, aunque la ventana de idiomas está acotada a cinco lenguas y el modelo kazajo presenta un fallo conocido al transcribir cantidades numéricas grandes.

No se dispone de información sobre arquitectura interna, número de parámetros, longitud de contexto ni datos de evaluación más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no detalla la arquitectura de los modelos ASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (indicado en los tags) |
| Idiomas soportados | kk (kazajo), ky (kirguís), ru (ruso), en (inglés), uk (ucraniano) |
| Licencia | Apache 2.0 (modelos tinyasr); MIT para Silero VAD; MIT para Whisper (base de tinylid) |
| Formato de pesos | no disponible para los modelos ASR; ficheros comprimidos .tzf.gz; tinylid en .bin.gz; VAD en ONNX gzip (.onnx.gz) |

Distribución por fichero:

| Fichero | Función |
|---|---|
| kk-ky.tzf.gz | Reconocimiento de voz en kazajo y kirguís |
| en-ru-uk.tzf.gz | Reconocimiento de voz en inglés, ruso y ucraniano |
| tinylid.bin.gz | Identificación de idioma hablado |
| silero_vad.onnx.gz | Detección de actividad de voz (VAD) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de los dos modelos ASR ni de tinylid más allá de calificar a este último como un encoder de Whisper-tiny cuantizado a 4 bits. No se indican mecanismos de atención, número de capas, ni si emplean transformers convencionales o variantes híbridas.

En cuanto a datos, el autor indica que los modelos tinyasr se entrenaron principalmente sobre YODAS v3 (dataset de ESPnet, CC BY 3.0). No se detallan el número de tokens, la composición del conjunto de entrenamiento, ni si hubo etapas de ajuste supervisado, RLHF o DPO. Tampoco se documenta ninguna innovación técnica específica (decodificación especulativa, atención lineal u otros).

## Capacidades

- Reconocimiento automático del habla (transcripción) en kazajo, kirguís, inglés, ruso y ucraniano, repartido en dos modelos: kk-ky y en-ru-uk.
- Identificación de idioma hablado mediante tinylid (descrito como un encoder de Whisper-tiny en 4 bits).
- Detección de actividad de voz mediante Silero VAD (modelo ONNX).
- Inferencia a nivel de dispositivo gracias a la cuantización int4 y al tamaño reducido del paquete (0,1 GB).
- No se indica soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se indica soporte de visión, audio generativo ni modo de razonamiento (thinking).

## Casos de uso

- Transcripción de audio en kazajo o kirguís para aplicaciones móviles y de mensajería: el paquete kk-ky permite pasar voz a texto en local sin depender de servicios externos, con un modelo cuantizado int4.
- Transcripción multilingüe en ruso, inglés y ucraniano en una sola pasada: el fichero en-ru-uk cubre las tres lenguas, adecuado para foros, notas de voz y grabaciones con mezcla de idiomas.
- Enrutamiento previo por idioma: usar tinylid para detectar el idioma hablado y seleccionar después el modelo ASR correspondiente (kk-ky o en-ru-uk) junto con Silero VAD para segmentar los turnos de habla.
- Segmentación de audio antes de transcribir: Silero VAD en ONNX permite dividir grabaciones largas y eliminar silencios, lo que reduce el coste de inferencia antes de pasar el audio a los modelos ASR.
- Aplicaciones de accesibilidad sin conexión: subtitulado o dictado en dispositivo para usuarios de habla kazaja, kirguís, rusa, ucraniana o inglesa, evitando enviar audio a terceros.
- Integración en librerías de ASR del propio ecosistema: al cargar los ficheros .tzf.gz con la librería `tinyasr` (indicada en la model card), el paquete funciona como conjunto de modelos listo para scripts de transcripción por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El paquete ocupa 0,1 GB en el repositorio de Hugging Face, lo que sugiere un consumo de memoria muy reducido, apto para inferencia en dispositivo.
- No se proporcionan cifras de VRAM ni de memoria RAM necesarias para la inferencia.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras).
- Por el tamaño del paquete y la etiqueta "on-device", es razonable esperar su ejecución en GPUs de consumo o incluso en CPU, si bien no hay datos publicados que lo confirmen.
- No se documentan servidores de inferencia compatibles (vLLM, llama.cpp, Ollama, TGI) ni si los ficheros .tzf.gz se cargan desde dichos servidores.
- No hay datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Idiomas | Cuantizacion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tinyasr (este paquete) | kk, ky, ru, en, uk | int4 | Apache 2.0 (tinyasr), MIT (Silero VAD y Whisper) | Espejo en iamrlufe/tinyasr-kk-ru-en; original en TelegramMessenger/TinyASR y dkaraush/tinyasr | Paquete de 0,1 GB, orientado a dispositivo |
| Whisper-tiny | Multilingüe | No aplica en el modelo original (tinylid es encoder Whisper-tiny en 4 bits) | MIT | OpenAI/Hugging Face | Solo se menciona como base de tinylid; no hay comparación de resultados |
| Silero VAD | No aplica (es VAD, no ASR) | No disponible | MIT | Repositorio de Silero | Componente incluido en el paquete, no un modelo ASR competidor |

No se dispone de información sobre otros modelos ASR kazajos o kirguís para establecer comparativas adicionales.

## Limitaciones y advertencias

- El modelo de kazajo pierde ceros en cantidades grandes: 400 000 se transcribe como 4000 (issue 48 de dkaraush/tinyasr).
- Es un espejo no oficial: la authoría corresponde a dkaraush y a la cuenta oficial TelegramMessenger/TinyASR, no al propietario de iamrlufe/tinyasr-kk-ru-en.
- Los ficheros están comprimidos con gzip (.tzf.gz, .bin.gz, .onnx.gz) y deben descomprimirse antes de cargarlos con la librería tinyasr; los checksums están en SHA256SUMS.
- La model card no documenta parámetros, arquitectura, ventana de contexto ni evaluaciones, por lo que no es posible justificar el rendimiento esperado a priori.
- La cobertura lingüística está limitada a kk, ky, ru, en, uk; no hay soporte de otras lenguas.
- La licencia Apache 2.0 permite uso comercial de los modelos tinyasr, pero las dependencias Silero VAD (MIT) y Whisper (MIT) tienen sus propias condiciones que deben respetarse.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento en condiciones de ruido, por lo que conviene realizar pruebas propias antes de un despliegue en producción.
- No se indica estabilidad del formato .tzf ni compatibilidad con software distinto de la librería tinyasr.

## Enlaces

- Hugging Face: https://huggingface.co/iamrlufe/tinyasr-kk-ru-en
- Repositorio de origen: https://github.com/dkaraush/tinyasr
- Commit de referencia: https://github.com/dkaraush/tinyasr/tree/ded454fb883c967cbb970a866170ada4b7f85fc9/models
- Página oficial: https://huggingface.co/TelegramMessenger/TinyASR
- Issue 48 (pérdida de ceros en kazajo): https://github.com/dkaraush/tinyasr/issues/48
- Dataset de entrenamiento (YODAS v3): https://huggingface.co/datasets/espnet/yodas3
