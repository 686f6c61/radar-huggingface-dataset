# atlantica/atlantica-asr-1.0

## Resumen

Atlantica ASR 1.0 (`atlantica-asr-1.0`) es un sistema de reconocimiento automatico del habla (ASR) desarrollado por el Atlantica Team, orientado especificamente al dariya marroqui y a las lenguas amaziges de Marruecos (tachelhit, tarifit, tamazight del Atlas Central y amazige estandar). El modelo se distribuye principalmente como API gestionada con endpoints compatibles con la interfaz de OpenAI, e incluye modos de transcripcion por lotes y streaming en vivo con latencia declarada de 480 ms para dariya, arabe y frances con cambio de codigo.

Su rasgo diferencial es la salida simultanea en tres sistemas de escritura (latino, neo-tifinagh IRCAM y arabe) para las variedades amaziges, generada de forma determinista mediante la libreria Tifinagh del propio autor. Ademas, el autor declara una tasa de 0 % de alucinaciones en silencios (6/6 clips no-speech), un problema frecuente en modelos ASR multilingues sobre audio con ruido o pausas.

La informacion publica no detalla arquitectura interna, numero de parametros ni composicion del corpus de entrenamiento. La model card se centra en capacidades de producto, benchmarks de WER/CER y condiciones de licencia y cumplimiento (retencion cero de datos, GDPR y Ley marroqui 09-08).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR; detalles de red no publicados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (audio de hasta 25 MB por peticion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | ary (dariya), zgh, tzm, shi, rif (amazige), ar, fr, en |
| Licencia | atlantica-terms (licencia propia, enlazada a atlantica.ma/terms) |
| Formato de pesos | No disponible (distribucion principal via API; no se publican pesos) |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura del modelo (tipo de red, encoder/decoder, uso de transformers o modelos hibridos), el numero de parametros ni el volumen de datos de entrenamiento. La model card unicamente describe el comportamiento del sistema: soporte de audio en wav, mp3, ogg, m4a, webm y flac con normalizacion automatica via ffmpeg, y streaming en tiempo real sobre WebSocket (`WSS /v1/realtime`) con latencia de 480 ms.

El elemento tecnico mas destacable documentado es la conversion determinista a tres sistemas de escritura para amazige mediante la libreria [`AtlanticaAI/Tifinagh`](https://github.com/AtlanticaAI/Tifinagh), que genera las variantes latina, neo-tifinagh IRCAM y arabe a partir de una unica transcripcion. Tambien se declara un rendimiento de 7,6x tiempo real en NVIDIA L4 para la salida multi-escritura. No hay informacion sobre datos de entrenamiento, tecnicas de aumento de datos, RLHF ni fine-tuning.

## Capacidades

- Transcripcion por lotes de dariya marroqui, arabe y frances con cambio de codigo inline preservado.
- Streaming en vivo con latencia de 480 ms para dariya, arabe y frances.
- Transcripcion de amazige en cuatro variedades: tachelhit (`shi`), tarifit (`rif`), tamazight del Atlas Central (`tzm`) y amazige estandar (`zgh`).
- Salida simultanea en tres escrituras para amazige: latina, neo-tifinagh IRCAM y arabe, seleccionable mediante el parametro `script`.
- Manejo de audio telefónico de 8 kHz (evaluado en el benchmark de telefonia).
- Entrada de audio en multiples formatos (wav, mp3, ogg, m4a, webm, flac) con normalizacion automatica.
- Compatibilidad con el SDK de OpenAI para Python mediante `base_url` y `api_key` personalizados.
- No se documentan capacidades de diarizacion, traduccion, puntuacion automatica ni marcas de tiempo por palabra.

## Casos de uso

- Atencion al cliente en Marruecos: transcripcion de llamadas telefonicas en dariya y frances con cambio de codigo, usando el modo por lotes o el streaming de 480 ms para agentes en vivo. El benchmark de telefonia a 8 kHz (WER 51,4 %) indica que el modelo esta adaptado a ese canal, aunque con margen de error alto.
- Subtitulado y actas de reuniones: transcripcion de reuniones multilingues dariya/frances con audio de hasta 25 MB por peticion y salida de texto plano para actas o subtitulos.
- Digitalizacion de patrimonio oral amazige: conversion de grabaciones en tachelhit o tarifit a texto en tres escrituras simultaneas, util para archivos linguisticos y publicaciones bilingues.
- Accesibilidad y voz a texto en aplicaciones moviles: integracion via API compatible con OpenAI SDK en apps de mensajeria o notas de voz, con formatos de audio moviles (m4a, webm) ya soportados.
- Moderacion y analisis de contenido audiovisual: transcripcion masiva de contenido en dariya para busqueda, clasificacion o indexacion, con la ventaja declarada de 0 % de alucinaciones en silencios, que reduce falsos positivos en tramos sin habla.
- Asistentes de voz en tiempo real: el modo streaming por WebSocket permite construir asistentes conversacionales en dariya con turnos de baja latencia, encadenando el ASR con un LLM y un TTS.
- Investigacion linguistica sobre amazige: generacion determinista de las tres escrituras facilita corpus paralelos y estudios de normalizacion ortografica entre latino, tifinagh y arabe.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 132 clips de audio (WER/CER, menor es mejor):

| Benchmark | Atlantica ASR | Jais-ASR | Diferencia |
|---|---:|---:|---:|
| Dariya, Casablanca (60 clips), WER | 44,9 % | 55,0 % | -10,1 pts |
| Dariya, Casablanca (60 clips), CER | 16,2 % | 20,6 % | -4,4 pts |
| Telefonia 8 kHz (12 clips), WER | 51,4 % | 64,0 % | -12,6 pts |
| Arabe estandar (20 clips), CER | 1,7 % | 3,0 % | -1,3 pts |
| Trampas de alucinacion no-speech (6 clips) | 0,0 % (0/6) | 16,7 % (1/6) | -16,7 pts |

Para amazige no se publican cifras de WER/CER; solo se declara salida multi-escritura a 7,6x tiempo real en NVIDIA L4. No hay resultados de benchmarks independientes ni comparaciones con Whisper u otros modelos multilingues.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican pesos ni tamano del modelo).
- GPU recomendadas: NVIDIA L4 es la unica GPU mencionada por el autor (7,6x tiempo real en salida multi-escritura amazige).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: API gestionada en `api.atlantica.ma` (endpoints `/v1/audio/transcriptions` y `WSS /v1/realtime`), compatible con el SDK de OpenAI. No se documenta despliegue local con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 480 ms en streaming para dariya, arabe y frances. Throughput por lotes: no disponible salvo el dato de 7,6x tiempo real en L4 para amazige.

## Comparativa con modelos similares

| Modelo | Idiomas foco | Contexto/audio | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlantica ASR 1.0 | Dariya, amazige, ar, fr, en | Audio hasta 25 MB; streaming 480 ms | WER 44,9 % dariya Casablanca; CER 1,7 % arabe estandar | atlantica-terms | API gestionada |
| Jais-ASR | Arabe (incluye dariya) | No disponible | WER 55,0 % dariya Casablanca; CER 3,0 % arabe estandar | No disponible | No disponible |
| Whisper (OpenAI) | Multilingue amplio | Ventana de 30 s por segmento | No evaluado en la informacion proporcionada | MIT (pesos abiertos) | Pesos abiertos y API |

La comparacion con Whisper no puede cuantificarse porque el autor no incluye resultados frente a el. Jais-ASR es el unico comparador con cifras en la model card. No se dispone de datos de otros ASR especializados en amazige para comparar.

## Limitaciones y advertencias

- El WER en dariya (44,9 %) y en telefonia (51,4 %) sigue siendo alto en terminos absolutos: aproximadamente la mitad de las palabras pueden contener errores en audio telefónico, por lo que no es apto para transcripcion legal o medica sin revision humana.
- Las cifras de benchmarks son declaradas por el autor sobre conjuntos pequenos (6 a 60 clips por split) y sin validacion independiente; la muestra de telefonia (12 clips) y la de no-speech (6 clips) es muy reducida.
- No se publican arquitectura, parametros, datos de entrenamiento ni pesos, lo que impide auditar sesgos, reproducir resultados o desplegar el modelo en local.
- La licencia `atlantica-terms` es propia y remite a los terminos del sitio; no se detalla en la model card si permite uso comercial, redistribucion o modificacion. Es imprescindible revisar atlantica.ma/terms antes de integrarlo en produccion.
- El uso principal es mediante API de pago (6-10 MAD por 100 minutos) con retencion cero de datos declarada; no hay garantia de disponibilidad ni SLA publicada en la informacion disponible.
- La cobertura de idiomas se limita a dariya, variedades amaziges, arabe, frances e ingles; no se documenta rendimiento en otras variedades del arabe ni en dariya de otras regiones fuera de Casablanca.
- No se documentan capacidades de diarizacion ni marcas de tiempo, lo que limita su uso en actas con multiples hablantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atlantica/atlantica-asr-1.0
- Sitio del autor: https://atlantica.ma
- Terminos de uso: https://atlantica.ma/terms
- Centro de confianza: https://atlantica.ma/trust
- Playground de voz: https://atlantica.ma/playground/voice
- Catalogo de modelos: https://atlantica.ma/models
- Documentacion de API: https://atlantica.ma/api
- Space interactivo: https://huggingface.co/spaces/atlantica/atlantica-voice
- Libreria Tifinagh: https://github.com/AtlanticaAI/Tifinagh
- X del autor: https://x.com/atlanticaAI
- CSA STAR Registry: https://cloudsecurityalliance.org/star/registry/atlantica
