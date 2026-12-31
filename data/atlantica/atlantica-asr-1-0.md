# atlantica/atlantica-asr-1.0

## Resumen

Atlantica ASR 1.0 es un sistema de reconocimiento automático del habla (ASR) desarrollado por el equipo de Atlantica (Marruecos) y publicado en Hugging Face bajo el identificador `atlantica/atlantica-asr-1.0`. Aborda un problema poco cubierto por los ASR multilingües generalistas: la transcripción fiable de dariya marroquí con alternancia de código (dariya, árabe y francés) y de las variedades del tamazight marroquí (tachelhit, tarifit, atlas central y amazigh estándar), incluyendo salida simultánea en tres sistemas de escritura (latino, neo-tifinagh IRCAM y árabe).

El sistema se distribuye principalmente como API gestionada (`api.atlantica.ma`), con endpoints compatibles con el SDK de OpenAI para transcripción por lotes y un canal WebSocket `WSS /v1/realtime` con streaming en vivo de 480 ms. La model card declara 0 % de alucinaciones en trampas de silencio, una mejora de 10,1 puntos de WER frente a Jais-ASR en dariya de Casablanca y un rendimiento de 7,6× tiempo real en NVIDIA L4 para la salida en tres escrituras.

La relevancia actual radica en que la dariya marroquí y el tamazight son lenguas de bajos recursos con escasa cobertura en los ASR comerciales, y este modelo ofrece además cumplimiento declarado de retención cero de datos y de la ley marroquí 09-08. La información pública no detalla arquitectura, tamaño de parámetros ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automatico del habla; no se detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de audio de hasta 25 MB por fichero; streaming en vivo por WebSocket con latencia de 480 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ary (dariya marroqui), zgh (amazigh estandar), tzm (atlas central), shi (tachelhit), rif (tarifit), ar (arabe), fr (frances), en (ingles) |
| Licencia | atlantica-terms (licencia propia; enlace: https://atlantica.ma/terms) |
| Formato de pesos | no disponible (distribucion como API gestionada; no se publican pesos) |

## Arquitectura y entrenamiento

La model card no publica detalles de arquitectura: no se indica si se trata de un transformer encoder-decoder, un modelo tipo CTC, attention encoder-decoder o una arquitectura hibrida, ni el numero de parametros o de tokens de entrenamiento. Tampoco se documenta si hubo ajuste con RLHF, DPO u otra tecnica de alineacion, aunque en ASR el ajuste supervisado con pares audio-transcripcion es el regimen habitual.

Los elementos tecnicos verificables en la documentacion son: soporte nativo de alternancia de codigo dariya-frances en la misma emision, modo de streaming en tiempo real con latencia de 480 ms, normalizacion automatica de audio mediante ffmpeg para formatos wav, mp3, ogg, m4a, webm y flac de hasta 25 MB, y salida determinista en tres escrituras para tamazight mediante la libreria `AtlanticaAI/Tifinagh` (latino, neo-tifinagh IRCAM y arabe marroqui). La card tambien declara entrenamiento sin retencion de datos de usuario y cumplimiento de CSA STAR Level 1, GDPR y la ley marroqui 09-08.

## Capacidades

- Transcripcion por lotes de dariya marroqui con alternancia de codigo dariya-frances-arabe, con endpoint compatible con `POST /v1/audio/transcriptions`.
- Streaming en tiempo real mediante `WSS /v1/realtime` con latencia declarada de 480 ms, limitado a dariya, arabe y frances con alternancia de codigo.
- Transcripcion de tamazight marroqui en las variedades `shi` (tachelhit), `rif` (tarifit), `tzm` (atlas central) y `zgh` (amazigh estandar), solo en modo por lotes.
- Salida simultanea en tres escrituras para tamazight: latino, neo-tifinagh IRCAM y arabe marroqui, de forma determinista.
- Acepta audio en wav, mp3, ogg, m4a, webm y flac hasta 25 MB, con normalizacion automatica via ffmpeg.
- Deteccion de voz frente a silencio con tasa declarada de 0 % de alucinaciones en trampas de no-habla (0/6 clips).
- Compatibilidad con el SDK de OpenAI para Python cambiando la `base_url` a `https://api.atlantica.ma/v1`.
- No se documentan capacidades de traduccion, diarizacion de hablantes, reconocimiento de emociones ni tool calling.

## Casos de uso

- Atencion al cliente telefonica en Marruecos: el modo de streaming de 480 ms permite transcribir llamadas en vivo con audio telefonico de 8 kHz, donde el modelo declara un WER del 51,4 % frente al 64,0 % de Jais-ASR, y alimentar un asistente posterior que responda en el mismo idioma del cliente.
- Subtitulado de contenido audiovisual marroqui: la transcripcion por lotes con alternancia de codigo preserva las mezclas naturales de dariya y frances sin segmentar manualmente por idioma, algo habitual en series, podcasts y videos de creadores marroquies.
- Archivo y digitalizacion de patrimonio oral amazigh: la salida en tres escrituras (latino, neo-tifinagh y arabe) permite generar corpus indexables y buscables en cualquiera de las tres convenciones sin pasar por transliteradores adicionales.
- Notas de voz en aplicaciones de mensajeria: con entradas de hasta 25 MB y compatibilidad con el SDK de OpenAI, se puede sustituir una integracion de transcripcion existente cambiando la URL base y el identificador del modelo.
- Servicios publicos y administracion: la declaracion de retencion cero de datos y el cumplimiento de la ley marroqui 09-08 encajan con procesos que manejan datos personales, como actas, denuncias o tramites grabados por telefono.
- Investigacion linguistica sobre dariya y tamazight: los benchmarks publicados sobre clips de Casablanca, telefonia a 8 kHz y arabe estandar permiten comparar resultados con Jais-ASR bajo un protocolo relativamente reproducible.

## Benchmarks y rendimiento

Resultados declarados en la model card para dariya y arabe (132 clips de audio, WER y CER mas bajos es mejor):

| Conjunto de evaluacion | Atlantica ASR | Jais-ASR | Diferencia |
|---|---:|---:|---:|
| Dariya marroqui, Casablanca (60 clips), WER | 44,9 % | 55,0 % | -10,1 puntos |
| Dariya marroqui, Casablanca (60 clips), CER | 16,2 % | 20,6 % | -4,4 puntos |
| Telefonia 8 kHz marroqui (12 clips), WER | 51,4 % | 64,0 % | -12,6 puntos |
| Arabe estandar moderno (20 clips), CER | 1,7 % | 3,0 % | -1,3 puntos |
| Trampas de alucinacion en no-habla (6 clips) | 0,0 % (0/6) | 16,7 % (1/6) | -16,7 puntos |

Para tamazight no se publican cifras de WER o CER: solo se declara salida simultanea en tres escrituras a 7,6× tiempo real sobre NVIDIA L4 y soporte de las variedades `shi`, `rif`, `tzm` y `zgh`.

## Requisitos de hardware

- Al no publicarse pesos, no es posible estimar VRAM para inferencia local del propio modelo; el acceso documentado es exclusivamente a traves de la API gestionada.
- El unico dato de hardware de la model card es el rendimiento de 7,6× tiempo real en NVIDIA L4 para la generacion simultanea de tres escrituras en tamazight.
- No se indica si el modelo cabe en GPU de consumo (RTX 4090, RTX 3090, etc.), ni existen datos sobre GPUs A100 o H100.
- Opciones de despliegue documentadas: API HTTP compatible con OpenAI (`POST /v1/audio/transcriptions`) y WebSocket para streaming (`WSS /v1/realtime`), mas un Space interactivo en Hugging Face (`atlantica/atlantica-voice`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia declarada: 480 ms en streaming en vivo para dariya, arabe y frances. El throughput por lotes no se especifica salvo el dato de 7,6× tiempo real en L4 para la ruta de tres escrituras.
- Tarifas declaradas: 8 MAD por 100 minutos en transcripcion por lotes y 12 MAD por 100 minutos en streaming en vivo, con pago prepagado en MAD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlantica ASR 1.0 | no disponible | hasta 25 MB por fichero; streaming 480 ms | WER 44,9 % en dariya de Casablanca; CER 16,2 % | atlantica-terms | API gestionada |
| Jais-ASR | no disponible | no disponible | WER 55,0 % y CER 20,6 % en el mismo conjunto de Casablanca | no disponible | no disponible |
| Otros ASR multilingues (Whisper y similares) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos numericos es con Jais-ASR, sobre los conjuntos de evaluacion declarados por Atlantica. No hay informacion publica en la documentacion proporcionada sobre otros ASR especializados en dariya o tamazight, ni cifras de Whisper u otros modelos multilingües en estos mismos conjuntos.

## Limitaciones y advertencias

- No se publican pesos ni arquitectura: no es posible inspeccionar, ajustar (fine-tuning), cuantizar ni desplegar el modelo en infraestructura propia; el uso esta atado a la API del proveedor.
- Las cifras de WER son altas en terminos absolutos: 44,9 % en dariya de Casablanca y 51,4 % en telefonia a 8 kHz. Son validas como comparativa frente a Jais-ASR, pero no implican calidad de transcripcion lista para produccion sin revision humana.
- Los conjuntos de evaluacion son pequenos (60, 12, 20 y 6 clips) y estan definidos por el propio autor; no hay evaluacion independiente ni resultados en tamazight (sin WER ni CER publicados).
- El streaming en tiempo real solo se documenta para dariya, arabe y frances; el tamazight queda limitado a modo por lotes.
- La licencia `atlantica-terms` es propia y no es una licencia abierta estandar; las condiciones de uso comercial deben revisarse en https://atlantica.ma/terms, no se detallan en la model card.
- El listado de idiomas incluye `en`, pero no se ofrecen resultados de evaluacion en ingles ni se describe su comportamiento.
- Las afirmaciones de retencion cero de datos, cumplimiento de CSA STAR Level 1, GDPR y ley marroqui 09-08 son declaraciones del proveedor en su model card; no se aportan auditorias ni informes enlazados.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que sugiere adopcion temprana y ausencia de validacion por parte de la comunidad.
- No se documentan riesgos especificos de sesgo, pero cualquier ASR entrenado sobre datos de una region concreta puede degradarse con acentos y variedades fuera de su distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atlantica/atlantica-asr-1.0
- Web del proyecto: https://atlantica.ma
- Terminos de uso: https://atlantica.ma/terms
- Centro de confianza: https://atlantica.ma/trust
- Documentacion de la API: https://atlantica.ma/api
- Catalogo de modelos: https://atlantica.ma/models
- Voice Playground: https://atlantica.ma/playground/voice
- Space interactivo: https://huggingface.co/spaces/atlantica/atlantica-voice
- Libreria de transliteracion Tifinagh: https://github.com/AtlanticaAI/Tifinagh
- Registro CSA STAR: https://cloudsecurityalliance.org/star/registry/atlantica
- Contacto: contact@atlantica.ma

Nota: los resultados de busqueda web devueltos corresponden a entidades homonimas sin relacion con este modelo (Salon Atlantica en Niort, Atlantica infraestructuras energeticas, Atlantica Agricola y Atlantica Bretagne) y se han descartado.
