# Maximilian228/Geode-STT-sensevoice

## Resumen

Geode-STT-sensevoice es un paquete de reconocimiento automatico del habla (ASR) en formato sherpa-onnx, derivado del modelo SenseVoiceSmall de Alibaba (FunAudioLLM). El autor, Maximilian228, publica una conversion int8 sin modificaciones del release oficial de sherpa-onnx, empaquetada junto con el fichero `tokens.txt` para su uso directo en la aplicacion Android Geode, que realiza la transcripcion en el propio dispositivo y sin conexion. El repositorio ocupa 0,2 GB y esta etiquetado con la libreria `sherpa-onnx` y el pipeline `automatic-speech-recognition`.

El modelo cubre cinco idiomas (chino mandarin, japones, coreano, ingles y cantonés) y esta pensado para inferencia en CPU de movil: en un Redmi Note 9 Pro (Snapdragon 720G) carga en 3,2 segundos, alcanza un RTF de 0,08 sobre un clip de 10 segundos y usa 348 MB de RSS pico con 4 hilos. No es un modelo nuevo entrenado por el autor, sino una distribucion empaquetada de un modelo existente con mediciones de error publicadas sobre FLEURS.

Su relevancia practica es la de un artefacto listo para produccion movil: formato ONNX int8, metadatos de idioma y metricas de error por idioma, lo que permite evaluar rapidamente su idoneidad para dictado offline en aplicaciones Android. La licencia es la FunASR Model Open Source License Agreement 1.1, que permite uso, copia, modificacion y distribucion manteniendo la atribucion y el nombre del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseVoice Small (encoder transformer no autorregresivo de ASR, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (unico fichero `model.int8.onnx`) |
| Idiomas soportados | zh, ja, ko, en, yue |
| Licencia | FunASR Model Open Source License Agreement 1.1 (other) |
| Formato de pesos | ONNX (`model.int8.onnx`) + `tokens.txt` |
| Tipo de modelo sherpa-onnx | `sense_voice` |
| Tamano del repositorio | 0,2 GB |
| Modelo base | FunAudioLLM/SenseVoiceSmall (revision 3847d57b6b) |
| Version de sherpa-onnx medida | v2.0.1 |

## Arquitectura y entrenamiento

El paquete no entrena nada nuevo: es la exportacion ONNX int8 oficial de sherpa-onnx del modelo SenseVoiceSmall de FunAudioLLM, sin cambios respecto al release del toolkit. SenseVoiceSmall es un modelo de reconocimiento de voz no autorregresivo (no emplea decodificacion autoregresiva token a token), lo que explica su baja latencia en CPU. La model card del paquete no detalla la composicion del dataset de entrenamiento original, el numero de horas de audio ni si hubo etapas de ajuste fino; esa informacion corresponde al modelo base y no se reproduce aqui.

La innovacion relevante en este artefacto es el empaquetado: cuantizacion int8 para reducir huella de memoria y acelerar inferencia en ARM, integracion con el runtime sherpa-onnx y publicacion de errores medidos sobre FLEURS con normalizacion de mayusculas y puntuacion. Las mediciones se realizaron con los propios ficheros del paquete en CPU, lo que hace las cifras directamente reproducibles por un tercero.

## Capacidades

- Transcripcion de voz a texto offline en cinco idiomas: chino mandarin (zh), japones (ja), coreano (ko), ingles (en) y cantonés (yue).
- Inferencia en dispositivo sin conexion a red, adecuada para aplicaciones moviles con requisitos de privacidad.
- Ejecucion en CPU con bajo consumo de memoria (348 MB de RSS pico medido en un Snapdragon 720G).
- Baja latencia: RTF de 0,08 sobre un clip de 10 segundos con 4 hilos, es decir, procesa audio unas 12 veces mas rapido que tiempo real.
- Integracion nativa con el runtime sherpa-onnx y su CLI.
- No se documentan en la informacion disponible capacidades de diarizacion de hablantes, deteccion de emociones, traduccion, tool calling ni modo de razonamiento.

## Casos de uso

- Dictado por voz en aplicaciones Android: el paquete se integra con sherpa-onnx y permite transcribir la entrada de microfono en el propio telefono, sin enviar audio a servidores, lo que simplifica el cumplimiento de privacidad.
- Asistentes conversacionales offline: Geode lo usa como uno de sus reconocedores para entrada de voz en el chat, conversacion manos libres y lectura de respuestas en voz alta; el RTF de 0,08 permite transcripcion casi instantanea de turnos cortos.
- Subtitulado local de notas de voz y reuniones: con 348 MB de RSS pico, cabe en telefonos de gama media y permite transcribir grabaciones sin coste de API.
- Aplicaciones de accesibilidad: dictado para usuarios con movilidad reducida en entornos sin conectividad, con soporte de cinco idiomas en un unico fichero.
- Procesamiento por lotes en servidores sin GPU: al ser ONNX int8 y ejecutarse en CPU, puede desplegarse en contenedores ligeros para transcribir grandes volumenes de audio corto.
- Filtrado y enrutado de audio multilingue: la cobertura de zh, ja, ko, en y yue permite clasificar o transcribir contenido de comunidades de Asia Oriental en una sola pasada.
- Prototipado rapido de pipelines ASR: el formato sherpa-onnx y la CLI v2.0.1 permiten validar una idea en minutos sin infraestructura de GPU.

## Benchmarks y rendimiento

Errores medidos sobre el conjunto de test FLEURS, con normalizacion (sin mayusculas ni puntuacion), usando los ficheros int8 del paquete en CPU:

| Idioma | Metrica | Error % | Enunciados |
|---|---|---|---|
| zh | CER | 7,79 | 30 |
| ja | CER | 8,69 | 30 |
| ko | CER | 9,19 | 30 |
| en | WER | 8,40 | 30 |

Rendimiento en dispositivo (Redmi Note 9 Pro, Snapdragon 720G, sherpa-onnx v2.0.1 CLI, 4 hilos):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 3,2 s |
| RTF (clip de 10 s) | 0,08 |
| RSS pico (VmHWM) | 348 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU. El fichero int8 completo ocupa una fraccion de los 0,2 GB del repositorio.
- Memoria RAM: 348 MB de RSS pico medidos en un Snapdragon 720G con 4 hilos.
- GPU: no se requiere GPU; no hay datos publicados sobre aceleracion por GPU para este paquete.
- Cabe en cualquier telefono Android de gama media contemporanea; el dispositivo de referencia es un Snapdragon 720G.
- Despliegue: runtime sherpa-onnx (CLI v2.0.1 y libreria), con soporte de los ficheros `model.int8.onnx` y `tokens.txt`.
- Latencia y throughput: RTF de 0,08 sobre un clip de 10 segundos con 4 hilos, es decir, aproximadamente 12,5 veces tiempo real en el dispositivo de referencia.
- Tiempo de carga: 3,2 s en el dispositivo de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode-STT-sensevoice (este paquete) | no disponible | zh, ja, ko, en, yue | ONNX int8 | FunASR Model License 1.1 | Hugging Face, 0 descargas |
| FunAudioLLM/SenseVoiceSmall (base) | no disponible | zh, ja, ko, en, yue | safetensors / ONNX | FunASR Model License 1.1 | Hugging Face |
| Whisper small (referencia de la misma categoria) | no disponible en la informacion | multilingue amplio | safetensors, GGUF, ONNX | MIT (segun el modelo original) | Hugging Face, ampliamente desplegado |
| Exportaciones sherpa-onnx de otros ASR | no disponible | variable | ONNX int8 | segun modelo base | Hugging Face |

Los datos de la comparativa se limitan a lo indicado; no se dispone de cifras de error comparables para el resto de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete incluye solo la cuantizacion int8; no se ofrecen variantes fp16 o fp32 para comparar precision.
- Las metricas de error se calcularon sobre solo 30 enunciados por idioma en FLEURS, una muestra pequena que limita la significancia estadistica.
- No hay mediciones publicadas para el cantonés (yue) en la tabla de errores, aunque el idioma figura como soportado.
- El modelo base SenseVoiceSmall puede presentar sesgos derivados de sus datos de entrenamiento, no documentados en esta ficha.
- Riesgo de alucinacion y de transcripciones incorrectas en audio con ruido, acentos no representados o vocabulario tecnico; no se han publicado estudios al respecto.
- Licencia FunASR Model Open Source License Agreement 1.1: permite uso, copia, modificacion y distribucion, pero exige mantener la atribucion y el nombre del modelo; conviene revisar el texto completo antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- No se documentan capacidades de diarizacion, deteccion de emociones ni marcas de tiempo por palabra.
- El rendimiento medido corresponde a un unico dispositivo Android; en hardware distinto las cifras pueden variar.

## Enlaces

- Repositorio del paquete: https://huggingface.co/Maximilian228/Geode-STT-sensevoice
- Modelo base SenseVoiceSmall: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Proyecto Geode: https://geode.tifu.xyz
- Aplicacion Geode en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
- Toolkit sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
