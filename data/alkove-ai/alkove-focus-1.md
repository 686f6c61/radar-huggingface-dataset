# alkove-ai/alkove-focus-1

## Resumen

alkove-focus-1 es un modelo de aislamiento de voz y supresion de ruido en tiempo real desarrollado por alkove-ai, pensado para ejecutarse en el dispositivo (navegador o telefono) sin enviar audio a un servidor. Dado un voiceprint (la representacion de una voz concreta obtenida con alkove-timbre-1) o una muestra de unos segundos de habla, el modelo conserva unicamente la voz objetivo y elimina las demas voces, el ruido y la musica, incluso cuando otra persona habla al mismo tiempo, a la misma distancia o con mayor volumen. Sin voiceprint, actua como supresor de ruido y musica conservando todas las voces.

El modelo forma parte del SDK de voz Alkove, que integra aislamiento, wake word, voiceprint, deteccion de actividad de voz, fin de turno y pronunciacion. Sustituye a alkove-focus-1-preview a partir de Alkove 0.5. Esta disenado para habla a 16 kHz mono y procesa en tramas de 256 muestras (16 ms), con una latencia de 16 ms y un tamano de pesos de solo 2,3 MB en int8 y 4 bits.

Su relevancia practica radica en la relacion tamano-calidad: con 2,3 MB de pesos alcanza un nivel de voz ajena de -33,45 dB en escenas de Common Voice, frente a los 51 MB de VoxLock (-28,6 dB) o los 8,7 MB de DeepFilterNet 3 (-1,0 dB), segun los datos declarados por el autor. La licencia Apache-2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio-to-audio para aislamiento de voz; incluye mecanismo de atencion con claves y valores por trama, segun los planes `sample` y `split`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa tramas de 256 muestras (16 ms) con estado persistente entre llamadas |
| Tipos de cuantizacion | int8 y 4-bit |
| Idiomas soportados | no especificado como lista; evaluado en 11 idiomas (Common Voice) y 7 idiomas en la comparativa de calidad |
| Licencia | Apache-2.0 |
| Formato de pesos | `.alk` (formato propietario del motor Alkove), junto con manifiesto `.json` |

## Arquitectura y entrenamiento

No se dispone de detalles publicados sobre la arquitectura interna (tipo de red, numero de capas o parametros totales). La model card describe el modelo como un sistema de aislamiento de voz para habla a 16 kHz que opera sobre tramas de 256 muestras con estado persistente entre llamadas, e incluye tres "planes" sobre los mismos pesos: `main` (aislamiento con voiceprint o supresion de ruido sin el), `sample` (extraccion de claves y valores de una muestra de voz) y `split` (aislamiento basado en la muestra). Este esquema de claves y valores por trama sugiere un mecanismo de atencion sobre la representacion de la voz objetivo. El NOTICE indica que incorpora codigo de GTCRN bajo licencia MIT, lo que apunta a una base de red de mejora de voz ligera del tipo GTCRN.

No se han publicado datos sobre el volumen o la composicion del dataset de entrenamiento, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion (no aplicables en un modelo de audio). La evaluacion declarada emplea Common Voice (CC0), el corpus AMI (CC BY 4.0), VoiceBank+DEMAND y el conjunto ciego del DNS Challenge 3.

## Capacidades

- Aislamiento de voz objetivo (target speaker extraction) a partir de un voiceprint de 192 dimensiones generado por alkove-timbre-1.
- Aislamiento a partir de una muestra de unos 3 segundos de habla del usuario, sin necesidad de voiceprint previo, mediante los planes `sample` y `split`.
- Supresion de ruido y musica conservando todas las voces cuando se pasa un voiceprint de ceros.
- Eliminacion de voces ajenas incluso cuando hablan simultaneamente, a la misma distancia o con mayor nivel que la voz objetivo.
- Procesamiento en tiempo real con tramas de 256 muestras (16 ms) y latencia de 16 ms.
- Ejecucion en el dispositivo: navegador (WebAssembly) y telefono, sin envio de audio a servidores.
- Integracion en el SDK Alkove junto con wake word, voiceprint, deteccion de actividad de voz, fin de turno y pronunciacion.
- No es un modelo de texto: no soporta generacion de lenguaje, tool calling ni razonamiento multi-paso.

## Casos de uso

- Reuniones y transcripcion selectiva: en una sala con varias personas hablando, el modelo aisla la voz del usuario a partir de su voiceprint, de modo que la transcripcion (por ejemplo con Whisper) recoge principalmente sus palabras. En AMI con microfono de diadema reduce las palabras de otras voces de 17 a 2,26 por minuto.
- Asistentes de voz en el navegador: integrado via WebAssembly, permite que un asistente capte solo al usuario aunque haya un televisor o musica de fondo, sin enviar audio a la nube.
- Llamadas y videoconferencias: mejora de la senal de entrada en tiempo real (16 ms de latencia) en telefonos y navegadores, eliminando ruido, musica y voces de fondo.
- Dictado y notas de voz en movil: aislamiento de la voz del hablante para mejorar la precision de motores de reconocimiento de voz en entornos ruidosos.
- Wake word y activacion por voz: el SDK aprende el voiceprint del usuario en sus primeros segundos de habla y lo usa para que solo esa persona active el asistente.
- Preprocesado para pipelines de ASR: reducir el WER en entornos con locutores multiples antes de pasar el audio a un modelo de reconocimiento.
- Dispositivos con recursos limitados: con 2,3 MB de pesos en int8 y 4 bits, encaja en telefonos y navegadores sin acelerador dedicado.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Tarea | Conjunto de evaluacion | Metrica | Valor |
|---|---|---|---|
| Aislamiento de voz | Common Voice, otra voz en la sala, 11 idiomas | SI-SDR de la voz objetivo con voiceprint (dB) | 10,64 |
| Aislamiento de voz | Common Voice, otra voz en la sala, 11 idiomas | Nivel de la otra voz hablando sola con voiceprint (dB) | -33,45 |
| Aislamiento de voz | AMI meetings, microfono de diadema, 134 ventanas (protocolo VoxLock) | WER con voiceprint (Whisper large-v3 turbo) | 16,38 |
| Aislamiento de voz | AMI meetings, microfono de diadema, 134 ventanas | Palabras de otras voces por minuto con voiceprint | 2,26 |
| Mejora de voz | VoiceBank+DEMAND test set, 824 clips | STOI | 0,893 |
| Mejora de voz | VoiceBank+DEMAND test set, 824 clips | SI-SDR (dB) | 13,45 |
| Mejora de voz | VoiceBank+DEMAND test set, 824 clips | DNSMOS P.835 overall | 3,07 |
| Mejora de voz | VoiceBank+DEMAND test set, 824 clips | DNSMOS P.808 | 3,43 |
| Mejora de voz | DNS Challenge 3 blind test set, 600 clips | DNSMOS P.808 | 3,34 |
| Mejora de voz | DNS Challenge 3 blind test set, 600 clips | DNSMOS P.835 overall | 2,71 |

Comparativa de nivel de voz ajena y tamano declarada por el autor (escenas de Common Voice en 7 idiomas): alkove-focus-1 -33,8 dB con 2,3 MB, VoxLock -28,6 dB con 51 MB, Hush -11,4 dB con 9,2 MB, DeepFilterNet 3 -1,0 dB con 8,7 MB y GTCRN -0,6 dB con 0,26 MB.

## Requisitos de hardware

- Pesos de 2,3 MB en int8 y 4 bits: cabe holgadamente en cualquier dispositivo.
- Inferencia en CPU movil y en navegador via WebAssembly; no requiere GPU.
- No se especifican GPU recomendadas porque el modelo esta disenado para ejecucion en el dispositivo sin acelerador.
- Despliegue mediante el motor Alkove (formato `.alk`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia declarada de 16 ms por trama de 256 muestras; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Nivel de voz ajena (dB) | Licencia | Enfoque |
|---|---|---|---|---|
| alkove-focus-1 | 2,3 MB | -33,8 | Apache-2.0 | Aislamiento de voz con voiceprint o muestra, tiempo real |
| VoxLock | 51 MB | -28,6 | no disponible | Aislamiento de voz |
| Hush | 9,2 MB | -11,4 | no disponible | Aislamiento de voz |
| DeepFilterNet 3 | 8,7 MB | -1,0 | no disponible | Mejora de voz / supresion de ruido |
| GTCRN | 0,26 MB | -0,6 | MIT (segun NOTICE) | Mejora de voz ligera |

Los valores de nivel de voz ajena y tamanos provienen de la grafica publicada por el autor en escenas de Common Voice en 7 idiomas. No se dispone de datos comparativos de parametros totales ni de contexto para estos modelos.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y no han sido verificados de forma independiente.
- El modelo esta disenado exclusivamente para habla a 16 kHz mono; no se especifica comportamiento con otras frecuencias de muestreo o canales.
- No se detalla la lista de idiomas soportados; la evaluacion cubre 11 idiomas, pero el rendimiento en idiomas no evaluados es desconocido.
- El aislamiento con voiceprint depende de la calidad del embedding de alkove-timbre-1; un voiceprint deficiente puede degradar la separacion.
- El formato de pesos `.alk` es propietario del motor Alkove, lo que limita su uso fuera de dicho ecosistema.
- No se han publicado datos sobre sesgos, robustness ante tipos de ruido no evaluados ni comportamiento en condiciones acusticas extremas.
- La licencia Apache-2.0 permite uso comercial, pero el NOTICE incluye codigo de GTCRN bajo MIT, cuyos terminos deben respetarse.
- Al ser un modelo de audio, no ofrece generacion de texto ni razonamiento; no debe evaluarse con criterios de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alkove-ai/alkove-focus-1
- Modelo de voiceprint alkove-timbre-1: https://huggingface.co/alkove-ai/alkove-timbre-1
- Version previa alkove-focus-1-preview: https://huggingface.co/alkove-ai/alkove-focus-1-preview
- Demo en el navegador: https://huggingface.co/spaces/alkove-ai/alkove
- Sitio de Alkove: https://alkove.ai
- Codigo del motor (focus.rs): https://github.com/alkove-ai/alkove/blob/main/crates/core/src/focus.rs
