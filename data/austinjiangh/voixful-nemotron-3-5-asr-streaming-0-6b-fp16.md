# AustinJiangH/voixful-nemotron-3.5-asr-streaming-0.6b-fp16

## Resumen

voixful-nemotron-3.5-asr-streaming-0.6b-fp16 es una conversion a formato Apple Core AI del modelo de reconocimiento automatico del habla (ASR) nvidia/nemotron-3.5-asr-streaming-0.6b de NVIDIA. La publica el desarrollador AustinJiangH como build de referencia de su motor Voixful, orientado a transcripcion en dispositivo (on-device) sobre Apple Silicon. Se distribuye sin cuantizar en fp16, con un tamano de repositorio de 2,7 GB, frente a la variante reducida de 1,1 GB que aplica cuantizacion de 4 bits a las capas feed-forward.

El modelo subyacente es un RNN-T (transducer) streaming con arquitectura cache-aware, disenado para transcripcion continua de baja latencia y multilingue: cubre 40 locales y permite fijar el idioma mediante un prompt o dejar que el modelo lo detecte automaticamente. La conversion mantiene esa arquitectura y la expone a traves de la libreria voixful, que requiere macOS 27 sobre Apple Silicon y la version 0.3.0 o superior del motor.

Su relevancia practica esta en ofrecer una ruta de inferencia local y privada para dictado y subtitulado en tiempo real, sin depender de servicios en la nube. Segun la model card, en clips cortos de prueba transcribe correctamente ingles, aleman, espanol y japones, mientras que la variante de 4 bits pierde palabras en aleman y espanol y degrada claramente el japones, lo que justifica esta build cuando prima la precision sobre el tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) streaming, cache-aware |
| Parametros totales | 0,6 mil millones (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento streaming por chunks) |
| Tipos de cuantizacion | fp16 sin cuantizar (referencia); existe variante separada de 4 bits en capas feed-forward |
| Idiomas soportados | 40 locales: en, es, fr, it, pt, nl, de, tr, ru, ar, hi, ja, ko, vi, uk, pl, sv, cs, nb, da, bg, fi, hr, sk, zh, hu, ro, et |
| Licencia | OpenMDW-1.1 (heredada del modelo base de NVIDIA); pipeline de conversion Apache-2.0 |
| Formato de pesos | Apple Core AI (.aimodel), con sidecars opcionales `*.aimodel.transducer.{json,bin}` para decodificacion rapida en CPU |

## Arquitectura y entrenamiento

El modelo es un RNN-T streaming cache-aware, una arquitectura transducer que combina encoder, predictor y una red de union para alinear audio y texto sin necesidad de segmentacion previa. El diseno cache-aware permite mantener estado entre chunks de audio, lo que habilita transcripcion continua con latencia baja y consumo de memoria acotado, adecuado para ejecucion on-device. El modelo base es nvidia/nemotron-3.5-asr-streaming-0.6b, con 0,6 mil millones de parametros, y la seleccion de idioma se realiza mediante prompt o deteccion automatica entre los 40 locales soportados.

Esta publicacion concreta no entrena el modelo desde cero: es una conversion de los pesos de NVIDIA al formato Apple Core AI en fp16, realizada con el pipeline de Voixful (Apache-2.0). La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste fino supervisado o por refuerzo en el modelo original; esa informacion corresponderia a la model card upstream de NVIDIA, que no se incluye en la informacion disponible. La innovacion tecnica destacable es la propia conversion a Core AI con soporte de decodificacion acelerada en CPU mediante sidecars, y la existencia de una variante cuantizada a 4 bits en capas feed-forward para reducir el tamano a 1,1 GB.

## Capacidades

- Reconocimiento automatico del habla en streaming, con estado cacheado entre fragmentos de audio.
- Transcripcion multilingue en 40 locales, con idioma fijado por prompt (`--language de-DE`) o deteccion automatica (`--language auto`).
- Decodificacion transducer (RNN-T) que alinea audio y texto de forma incremental.
- Ruta de decodificacion rapida en CPU mediante los sidecars `*.aimodel.transducer.{json,bin}` opcionales.
- Ejecucion on-device en Apple Silicon a traves del motor Voixful, sin envio de audio a servicios externos.
- No se documentan capacidades de traduccion, diarizacion de hablantes, tool calling ni razonamiento multi-paso; el modelo es exclusivamente ASR.

## Casos de uso

- Dictado local en macOS: integracion del modelo en aplicaciones de escritura sobre Apple Silicon para transcribir voz a texto en tiempo real, aprovechando el streaming cache-aware y evitando enviar audio a la nube.
- Subtitulado en directo de reuniones o videollamadas: el modo streaming permite generar subtitulos incrementales con baja latencia en el propio equipo del usuario.
- Transcripcion de notas de voz y entrevistas: la ventana de procesamiento por chunks y el soporte de 40 idiomas facilitan transcribir grabaciones en distintos idiomas sin cambiar de modelo.
- Aplicaciones de privacidad reforzada (el tag `privovoice` lo sugiere): sectores como salud, legal o administracion donde el audio no puede salir del dispositivo se benefician de la inferencia 100 % local.
- Asistentes de voz embebidos: el modelo puede alimentar pipelines de comandos por voz en aplicaciones de escritorio, con deteccion automatica de idioma para usuarios multilingues.
- Investigacion en ASR on-device: sirve como referencia fp16 para comparar precision frente a la variante de 4 bits en experimentos de cuantizacion y despliegue en hardware Apple.
- Herramientas de accesibilidad: transcripcion en vivo para personas con dificultades auditivas en entornos macOS, sin dependencia de conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una comparacion cualitativa: en clips cortos de prueba transcribe correctamente ingles, aleman, espanol y japones, mientras que la variante de 4 bits (1,1 GB) pierde alguna palabra en aleman y espanol y degrada claramente el japones.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo corre sobre Apple Silicon con memoria unificada. El repositorio ocupa 2,7 GB y la build fp16 se describe como de 2,5 GB.
- GPU recomendadas: exclusivamente Apple Silicon (requiere macOS 27). No se documenta soporte para GPU NVIDIA, AMD ni para CPU x86.
- Cabe en hardware de consumo: si, en equipos Apple Silicon con macOS 27; no se especifica el minimo de memoria unificada.
- Opciones de despliegue: motor Voixful 0.3.0 o superior mediante el comando `voixful transcribe`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles. La model card menciona una "ruta de decodificacion rapida en CPU" mediante sidecars opcionales, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| voixful-nemotron-3.5-asr-streaming-0.6b-fp16 (este) | 0,6 B | streaming cache-aware | 40 locales | OpenMDW-1.1 | Apple Core AI, Voixful |
| voixful-nemotron-3.5-asr-streaming-0.6b (variante 4 bits) | 0,6 B | streaming cache-aware | 40 locales | OpenMDW-1.1 | Apple Core AI, Voixful; 1,1 GB, menor precision en de/es/ja |
| nvidia/nemotron-3.5-asr-streaming-0.6b (upstream) | 0,6 B | streaming cache-aware | 40 locales | OpenMDW-1.1 | pesos originales de NVIDIA; no disponible el detalle de formatos en la informacion proporcionada |

No se dispone de datos de rendimiento cuantitativos para establecer una comparacion numerica con alternativas de otros fabricantes; la informacion disponible solo permite comparar con la variante cuantizada y con el modelo upstream.

## Limitaciones y advertencias

- Dependencia de plataforma: requiere macOS 27 sobre Apple Silicon y Voixful 0.3.0 o superior; no es portable a otros sistemas sin conversion adicional.
- Precision variable por idioma: la propia model card reconoce degradacion en la variante de 4 bits para aleman, espanol y japones; no se detalla el comportamiento en los 40 locales.
- Riesgo de alucinacion y errores de transcripcion: como todo modelo ASR, puede producir palabras incorrectas en audio con ruido, acentos marcados o solapamiento de hablantes; no se documentan tasas de error.
- Sin datos de sesgo: la model card no describe sesgos conocidos por idioma, acento o demografia.
- Restricciones de licencia: los pesos derivan de NVIDIA bajo OpenMDW-1.1, con obligacion de atribucion; el pipeline de conversion es Apache-2.0. Conviene revisar los terminos de OpenMDW-1.1 antes de uso comercial.
- Alcance limitado: es exclusivamente un modelo ASR; no ofrece traduccion, diarizacion ni capacidades generativas generales.
- Informacion de entrenamiento ausente: no se detallan datos de entrenamiento, composicion del dataset ni procesos de ajuste, lo que dificulta evaluar su robustez en dominios especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AustinJiangH/voixful-nemotron-3.5-asr-streaming-0.6b-fp16
- Modelo base (NVIDIA): https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Variante cuantizada a 4 bits: https://huggingface.co/AustinJiangH/voixful-nemotron-3.5-asr-streaming-0.6b
- Repositorio del motor Voixful: https://github.com/AustinJiangH/voixful
- Licencia OpenMDW-1.1: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
