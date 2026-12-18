# alkove-ai/alkove-focus-1-preview

## Resumen

alkove-focus-1-preview es un modelo de audio-a-audio para aislamiento de voz en tiempo real sobre audio de 16 kHz, desarrollado por alkove-ai como parte del SDK de voz on-device Alkove. Su funcion es conservar la voz mas cercana al microfono y eliminar ruido, musica y otras voces; si se le proporciona un voiceprint generado por alkove-timbre-1-preview, conserva unicamente a esa persona aunque otra hable mas alto o mas cerca.

El modelo se distribuye en un unico fichero `.alk` de 1,1 MB con pesos int8, pensado para ejecutarse en el motor Alkove (Rust, Apache-2.0) de forma nativa o en WebAssembly, en un solo hilo, tanto en navegador como en movil. Procesa bloques de 256 muestras (16 ms) y devuelve audio con un retardo de un hop. Es una version preview: el autor advierte de que los pesos y la interfaz pueden cambiar antes de la version 1, y recomienda migrar a alkove-focus-1 para Alkove 0.5 o posterior.

Su relevancia radica en que ofrece aislamiento de voz con seleccion de hablante por voiceprint en un tamano y coste computacional muy reducidos (unos 39 ms de CPU por segundo de audio en un Galaxy Z Fold8 y unos 56 ms en un Apple M1 Max), lo que permite procesar audio localmente sin enviar nada a un servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor cita la licencia MIT de GTCRN en el fichero NOTICE, sin detallar la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio en streaming; procesa bloques de 256 muestras, 16 ms) |
| Tipos de cuantizacion | int8 (pesos cuantizados en el fichero `.alk`) |
| Idiomas soportados | no disponible (el modelo opera sobre senal de voz independientemente del idioma; los benchmarks cubren 7 idiomas de Common Voice) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.alk` (formato propio del motor Alkove, documentado en el repositorio); manifiesto JSON con sha256 y tamanos |
| Tamano del fichero | 1,1 MB |
| Frecuencia de muestreo | 16 kHz, mono, float32 en rango -1..1 |
| Entradas | `audio` float32 [1, 256]; `print` float32 [1, 192] (embedding de alkove-timbre; ceros para conservar la voz mas cercana) |
| Salida | `audio_out` float32 [1, 256], con un hop (16 ms) de retardo |
| Estado interno | 126848 floats, inicializados a cero; debe limpiarse al cambiar el print |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas). El unico indicio tecnico es la mencion en el fichero NOTICE a la licencia MIT de GTCRN, lo que sugiere que el modelo deriva o reutiliza componentes de esa arquitectura de mejora de voz, aunque el autor no lo confirma explicitamente.

El diseno operativo es el de un modelo de streaming con estado: cada llamada procesa 256 muestras (16 ms) y el motor conserva el estado entre llamadas (126848 floats), de modo que la salida es causal con un retardo de un hop. La seleccion de hablante se realiza mediante un vector de voiceprint de 192 dimensiones producido por alkove-timbre-1-preview; con el vector a ceros, el modelo aplica seleccion por proximidad al microfono. No se han publicado detalles sobre el dataset de entrenamiento, la funcion de perdida ni el procedimiento de optimizacion.

## Capacidades

- Aislamiento de voz en tiempo real sobre audio de 16 kHz, con procesamiento por bloques de 16 ms.
- Supresion de ruido, musica y otras voces distintas de la voz objetivo.
- Seleccion de hablante por voiceprint: con un embedding de 192 dimensiones de alkove-timbre-1-preview, conserva solo a esa persona aunque otra hable mas alto o mas cerca.
- Modo de seleccion por proximidad al microfono cuando el voiceprint se pasa a ceros.
- Ejecucion on-device en un solo hilo, nativa o en WebAssembly, sin envio de audio a servidor.
- Integracion con agentes de voz: plugin de LiveKit Agents (`livekit-plugins-alkove`), filtro de entrada de Pipecat (`pipecat-alkove`) y LiveKit en Android (`ai.alkove:alkove-livekit`).
- SDKs disponibles: motor Rust, SDK de navegador en npm (`alkove`), paquete Python (`alkove`), SDK de Android y paquete Swift para iOS.
- No es un modelo de generacion de texto ni de lenguaje: no tiene capacidades de razonamiento, codigo, matematicas ni vision.

## Casos de uso

- Llamadas y reuniones en entornos ruidosos: el modelo elimina ruido de fondo y musica antes de enviar el audio al codificador o al servicio de transcripcion, con 16 ms de latencia adicional y sin salir del dispositivo.
- Agentes de voz en navegador: mediante el SDK de Alkove en npm, se integra como etapa de preprocesado en una aplicacion web de atencion al cliente para que el reconocimiento de voz reciba solo la voz del usuario.
- Seleccion de hablante en cabinas compartidas: con un voiceprint registrado por alkove-timbre, el modelo aisla al operador aunque un companero hable mas alto o este mas cerca del microfono.
- Pipelines de transcripcion con Whisper: segun los datos del autor, el aislamiento reduce la tasa de error de palabras en reuniones AMI a 16,1 con print y 16,7 sin print (Whisper large-v3 turbo), lo que lo hace util como preprocesado previo a la transcripcion.
- Telefonia VoIP y grabacion de llamadas: el modelo cabe en 1,1 MB y consume unos 39 ms de CPU por segundo de audio en un movil, por lo que puede ejecutarse en el propio terminal durante la llamada.
- Integracion en agentes conversacionales con LiveKit o Pipecat: se usa como cancelacion de ruido de entrada en el pipeline del agente, sin modificar el resto de la arquitectura.
- Aplicaciones de accesibilidad y grabacion personal: mejora de voz en grabadoras o apps de notas en movil, con procesamiento local y sin dependencia de la nube.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false` en el model-index):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Voice isolation | AMI meetings, microfono de diadema, 134 ventanas (protocolo VoxLock) | WER con print (Whisper large-v3 turbo) | 16,1 |
| Voice isolation | AMI meetings, microfono de diadema, 134 ventanas (protocolo VoxLock) | WER sin print (Whisper large-v3 turbo) | 16,7 |
| Voice isolation | AMI meetings, microfono de diadema, 134 ventanas (protocolo VoxLock) | Palabras de otras voces por minuto, con print | 0,5 |
| Voice isolation | Common Voice, otra voz en la sala, 7 idiomas | SI-SDR del objetivo, con print (dB) | 7,1 |
| Voice isolation | Common Voice, otra voz en la sala, 7 idiomas | Nivel de la otra voz hablando sola, con print (dB) | -22,6 |
| Speech enhancement | VoiceBank+DEMAND, 824 clips | STOI | 0,895 |
| Speech enhancement | VoiceBank+DEMAND, 824 clips | SI-SDR (dB) | 12,1 |
| Speech enhancement | VoiceBank+DEMAND, 824 clips | DNSMOS P.835 overall | 3,04 |
| Speech enhancement | VoiceBank+DEMAND, 824 clips | DNSMOS P.808 | 3,47 |
| Speech enhancement | DNS Challenge 3 blind test set, 600 clips | DNSMOS P.808 | 3,36 |
| Speech enhancement | DNS Challenge 3 blind test set, 600 clips | DNSMOS P.835 overall | 2,7 |

Rendimiento de ejecucion declarado por el autor:

| Entorno | Consumo |
|---|---|
| CPU nativa, 1 hilo, Galaxy Z Fold8 (Android 17) | ~39 ms por segundo de audio |
| CPU nativa, 1 hilo, Apple M1 Max (macOS) | ~56 ms por segundo de audio |
| Latencia | 16 ms (un hop) adicionales sobre el hop de 16 ms |

El autor indica que las cifras se midieron con el fichero publicado frente a modelos abiertos ejecutados de la misma forma sobre el mismo audio, y menciona a VoxLock (27 M de parametros, Apache-2.0) y Deep como referencias; no se incluyen en la informacion disponible los valores completos de esa comparacion.

## Requisitos de hardware

- VRAM: no aplica; el modelo pesa 1,1 MB en int8 y esta disenado para ejecutarse en CPU.
- GPU: no requiere GPU. Funciona en CPU de un solo hilo, tanto en movil (Galaxy Z Fold8) como en escritorio (Apple M1 Max).
- Cabe en cualquier dispositivo con CPU moderna, incluidos navegadores via WebAssembly y telefonos Android e iOS.
- Opciones de despliegue: motor Alkove en Rust (nativo o WebAssembly), SDK de navegador en npm (`alkove`), paquete Python (`alkove`), SDK de Android, paquete Swift para iOS, y plugins para LiveKit Agents y Pipecat.
- Latencia: 16 ms de retardo adicional (un hop) sobre el hop de 16 ms; el procesamiento consume aproximadamente un 4-6 % de un nucleo de CPU en los dispositivos medidos.
- Estado interno: 126848 floats (unos 507 KB en float32) por sesion, que deben limpiarse al cambiar el voiceprint.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|
| alkove-focus-1-preview | no disponible (1,1 MB en int8) | Apache-2.0 | Aislamiento de voz con seleccion por voiceprint, streaming 16 ms, on-device | Hugging Face, motor Alkove, SDKs web/Python/Android/iOS |
| VoxLock | 27 M | Apache-2.0 | Aislamiento de voz, referencia del autor en los benchmarks | citado en la model card; no se detalla disponibilidad |
| Deep | no disponible | no disponible | Referencia del autor en los benchmarks | citado en la model card; no se detalla disponibilidad |
| alkove-focus-1 | no disponible | no disponible | Version sucesora para Alkove 0.5 | Hugging Face (alkove-ai/alkove-focus-1) |

El autor no publica una tabla comparativa completa con los valores de los modelos de referencia, por lo que no se dispone de datos numericos de comparacion mas alla de la mencion a VoxLock y Deep.

## Limitaciones y advertencias

- Version preview: el autor advierte de que los pesos y la interfaz pueden cambiar antes de la version 1; para Alkove 0.5 o posterior se recomienda usar alkove-focus-1.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- La seleccion por voiceprint depende de la calidad del embedding de alkove-timbre-1-preview; el autor no documenta el comportamiento ante voiceprints degradados o fuera de dominio.
- El modelo esta disenado para voz a 16 kHz; no se documenta su comportamiento con otras frecuencias de muestreo, musica como senal objetivo o audio multicanal.
- No se detalla la arquitectura interna ni los datos de entrenamiento, lo que limita la evaluacion independiente de sesgos y de generalizacion a idiomas o acentos no cubiertos por los benchmarks.
- El estado interno debe limpiarse al cambiar el voiceprint; no hacerlo puede producir artefactos en la salida.
- No se documentan sesgos conocidos ni tasas de alucinacion (no aplica al ser un modelo de audio-a-audio, no generativo de texto).
- Licencia Apache-2.0: permite uso comercial, pero el fichero NOTICE incluye la licencia MIT de GTCRN, cuyos terminos deben conservarse en la redistribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alkove-ai/alkove-focus-1-preview
- Version sucesora: https://huggingface.co/alkove-ai/alkove-focus-1
- Modelo de voiceprint: https://huggingface.co/alkove-ai/alkove-timbre-1-preview
- Demo en navegador (Space): https://huggingface.co/spaces/alkove-ai/voice-isolation-wake-word
- Sitio del proyecto: https://alkove.ai
- Motor y repositorio: https://github.com/alkove-ai/alkove
- Documentacion del formato `.alk`: https://github.com/alkove-ai/alkove/blob/main/crates/engine/FORMAT.md
- SDK de Android: https://github.com/alkove-ai/alkove/tree/main/android
- SDK de iOS: https://github.com/alkove-ai/alkove/tree/main/ios
- Plugin de LiveKit en Android: https://github.com/alkove-ai/alkove/tree/main/android/livekit
- SDK de navegador (npm): https://www.npmjs.com/package/alkove
- Paquete Python: https://pypi.org/project/alkove/
- Plugin de LiveKit Agents: https://pypi.org/project/livekit-plugins-alkove/
- Plugin de Pipecat: https://pypi.org/project/pipecat-alkove/
