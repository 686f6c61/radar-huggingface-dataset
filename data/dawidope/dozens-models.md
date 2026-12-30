# dawidope/dozens-models

## Resumen

`dawidope/dozens-models` es un repositorio agregador de modelos pequenos en formato ONNX que da soporte a [dozens.tools](https://dozens.tools), una coleccion de herramientas gratuitas de imagen, audio, PDF y texto que se ejecutan integramente en el navegador mediante ONNX Runtime Web. El autor, dawidope, no entrena ni modifica ningun modelo: empaqueta copias sin cambios de modelos publicos de terceros para que el sitio tenga una unica direccion estable de carga y evitar que un fichero desaparezca o cambie.

El repositorio agrupa ocho tareas distintas: eliminacion de fondo, escalado de imagen, deteccion de rostros, separacion de pistas musicales, reduccion de ruido en voz y reconocimiento automatico de voz (ASR). La parte de ASR usa los modelos TinyASR de Telegram, empaquetados en formato `.tzf.gz` con cuantizacion de 4 bits y repartidos por grupos de idiomas (ingles/ruso/ucraniano, espanol/italiano/portugues, polaco/checo/eslovaco, frances/aleman, neerlandes/sueco/noruego/danes/islandes/afrikaans). El tamano total del repositorio es de 0,8 GB, aunque cada modelo individual ocupa entre 0,2 MB y 44,3 MB.

La relevancia actual radica en su enfoque de inferencia local en el navegador: el usuario descarga el modelo a su dispositivo y ni las fotos ni las grabaciones se envian a ningun servidor. Es un ejemplo practico de despliegue de modelos ligeros con privacidad por diseno, aunque con limitaciones claras de precision frente a modelos grandes en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un unico modelo: mezcla de redes de segmentacion (U2-Netp, IS-Net/ormbg), superresolucion (Real-ESRGAN), deteccion de rostros (YuNet), separacion de fuentes (Spleeter) y ASR (TinyASR); arquitecturas internas concretas no disponibles |
| Parametros totales | No disponible (repositorio con 12+ ficheros; cada modelo individual pesa entre 0,2 MB y 44,3 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica / no disponible (modelos no generativos de texto) |
| Tipos de cuantizacion | ONNX float y cuantizacion: `ormbg-q8` (8 bits), Spleeter `fp16` (16 bits), TinyASR en 4 bits (`tzf.gz`) |
| Idiomas soportados | ASR: ingles, ruso, ucraniano, espanol, italiano, portugues, polaco, checo, eslovaco, frances, aleman, neerlandes, sueco, noruego, danes, islandes y afrikaans (el resto de modelos no son linguisticos) |
| Licencia | `other` / `per-folder`: cada carpeta hereda la licencia de su modelo original (Apache-2.0, BSD-3-Clause, MIT, MIT OR Apache-2.0) |
| Formato de pesos | ONNX (`.onnx`), salvo TinyASR en formato `.tzf.gz` (TinyASR) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura unica, sino que agrega modelos heterogeneos sin modificacion:

- **U²-Netp** (4,6 MB): red de segmentacion saliente para eliminacion de fondo, 4,6 MB, licencia Apache-2.0.
- **Open RMBG / ormbg q8** (44,3 MB): modelo de segmentacion basado en IS-Net, cuantizado a 8 bits, para eliminacion de fondo con bordes finos, Apache-2.0.
- **Real-ESRGAN general x4v3** (4,9 MB): superresolucion de imagen x4, BSD-3-Clause.
- **YuNet 2023mar** (0,2 MB): deteccion de rostros de OpenCV Zoo, MIT.
- **Spleeter 2 stems** (`vocals.fp16.onnx` y `accompaniment.fp16.onnx`, 19,7 MB cada uno): separacion de voz y acompanamiento musical, MIT.
- **DeepFilterNet3** (8,6 MB): reduccion de ruido en voz, MIT OR Apache-2.0.
- **TinyASR** (5 ficheros `.tzf.gz` de ~32-33 MB cada uno): reconocimiento automatico de voz de Telegram, cuantizacion 4 bits, Apache-2.0. Entrenado mayoritariamente sobre el dataset YODAS (CC BY 3.0).

No hay informacion sobre numero de tokens de entrenamiento, composicion exacta de datasets ni uso de tecnicas como RLHF o DPO: todos los modelos son copias de modelos publicos ya existentes cuyas fichas originales detallan esos datos. La innovacion practica del repositorio no es tecnica sobre los modelos, sino de empaquetado y distribucion: uso de ONNX Runtime Web para inferencia en el navegador y un formato propio (`.tzf.gz`) para los modelos de voz con motor TinyASR.

## Capacidades

- Eliminacion de fondo en imagenes: recorte del sujeto principal con dos niveles de calidad (rapido y preciso).
- Escalado de imagen x2 o x4 mediante superresolucion (inventando detalle no presente).
- Deteccion de rostros para anonimizacion (desenfoque), sin reconocimiento de identidades.
- Separacion de pistas de audio en voz y acompanamiento musical.
- Reduccion de ruido en grabaciones de voz.
- Reconocimiento automatico de voz multilingue por grupos de idiomas con TinyASR (4 bits).
- Deteccion de actividad de voz (VAD) en grabaciones (`speech-voice/`).
- Ejecucion local en navegador: las imagenes y grabaciones no se envian a ningun servidor.
- No soporta modelado de lenguaje generativo, razonamiento, codigo, matematicas ni tool calling.

## Casos de uso

- **Herramientas web de edicion de imagen sin servidor**: usar `background-fast/` u `background-best/` para eliminar fondos en un editor online; el modelo se carga en el navegador y la imagen no sale del dispositivo, lo que simplifica el cumplimiento del RGPD.
- **Anonimizacion de fotos antes de publicarlas**: aplicar `faces/yunet-2023mar.onnx` para detectar rostros y desenfocarlos en portfolios, formularios o fotos de prensa, con deteccion y difuminado 100 % locales.
- **Mejora de miniaturas y fotos de baja resolucion**: usar `upscale/realesr-general-x4v3.onnx` para ampliar x4 imagenes de usuario en herramientas de comercio electronico o avatares, asumiendo que la superresolucion inventa detalle.
- **Karaoke o separacion de pistas para musico amateur**: `stems/vocals.fp16.onnx` y `stems/accompaniment.fp16.onnx` permiten aislar la voz y el fondo de una cancion en el navegador para practicar o remezclar, sin subir audio a terceros.
- **Limpieza de notas de voz y entrevistas**: `speech-denoise/deepfilternet3.onnx` reduce ruido de fondo en grabaciones antes de transcribirlas o publicarlas.
- **Transcripcion local de audio en aplicaciones web**: usar el fichero TinyASR correspondiente al grupo de idiomas (por ejemplo `speech/en-es-it-pt.tzf.gz` para espanol) junto con el motor TinyASR para transcribir grabaciones dentro del navegador con modelos de ~32 MB y cuantizacion 4 bits.
- **Deteccion de turnos de voz**: `speech-voice/` identifica los segmentos donde hay voz para trocear clip largos antes de transcribir o editar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye metricas de WER, mIoU, PSNR ni comparativas numericas con otros modelos; solo advierte que los modelos cometen errores (rostros no detectados, palabras mal oidas, bordes mal cortados). Para cifras de calidad habria que consultar las fichas de los modelos originales enlazadas.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma agregada; al ser modelos ONNX muy ligeros (0,2 MB – 44,3 MB por fichero) la memoria necesaria es minima y cabe en equipos de consumo.
- **GPU recomendadas**: no aplica un unico modelo; por sus tamanos, corren razonablemente en CPU domestica, GPU integradas y cualquier GPU de consumo (RTX 3050 o superior sin problema). Para TinyASR, su enfoque es ejecucion web en el dispositivo.
- **Cabe en consumer GPU**: si, todos los modelos individuales caben en memoria de cualquier GPU de consumo (incluso <4 GB).
- **Opciones de despliegue**: ONNX Runtime Web para navegador (objetivo principal); ONNX Runtime en servidor/escritorio; para TinyASR es necesario el motor [TinyASR](https://github.com/dkaraush/tinyasr). Despliegue con vLLM, llama.cpp, Ollama o TGI no aplica (no son modelos de lenguaje).
- **Latencia y throughput estimados**: no disponibles; dependera del navegador, del dispositivo y del tamanodel fichero.

## Comparativa con modelos similares

Este repositorio no es un modelo unico, por lo que la comparativa correcta es contra las fuentes originales que copia o contra repositorios equivalentes de modelos ONNX para web:

| Aspecto | `dawidope/dozens-models` | Fuente original (p. ej. `TelegramMessenger/TinyASR`, `onnx-community/ormbg-ONNX`) | Repositorios propios de modelos ONNX |
|---|---|---|---|
| Naturaleza | Agregado de copias sin cambios | Modelos individuales con datos de entrenamiento | Modelos individuales |
| Tamano | 0,8 GB total; ficheros 0,2–44,3 MB | Similar por fichero | Variable |
| Contexto / tarea | 8 tareas multimedia, no generativas | Tarea especifica | Tarea especifica |
| Licencia | Per-folder (heredada) | Apache-2.0, BSD-3, MIT segun modelo | Segun modelo |
| Disponibilidad | Repo unico para un sitio web | Ampliamente disponible | Ampliamente disponible |
| Ventaja | Empaquetado y URL estable | Mantenimiento y actualizaciones oficiales | Actualizaciones oficiales |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no responde a prompts ni genera texto; el pipeline `automatic-speech-recognition` solo aplica a los ficheros TinyASR.
- Los modelos cometen errores reconocidos por el autor: rostros no detectados, palabras mal transcritas y bordes recortados incorrectamente.
- La superresolucion (`realesr-general-x4v3`) inventa detalle que no estaba en la imagen original; no debe usarse donde la fidelidad sea critica.
- La licencia es `other` / per-folder: cada carpeta tiene su propia licencia; es responsabilidad del usuario revisar la licencia del modelo original antes de uso comercial.
- Al ser copias de terceros, no recibe actualizaciones ni correcciones del autor original; si el modelo original cambia, este repositorio no lo refleja.
- TinyASR esta entrenado mayoritariamente sobre YODAS (CC BY 3.0), lo que implica condiciones de atribucion de ese dataset a considerar.
- El modelo de deteccion de rostros no reconoce identidades, solo localiza rostros; no debe usarse para biometria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un empaquetado reciente (creado y actualizado el 2026-12-29).
- Los ficheros TinyASR requieren el motor TinyASR; no funcionan con ONNX Runtime generico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dawidope/dozens-models
- Sitio que lo usa: https://dozens.tools
- ONNX Runtime Web: https://onnxruntime.ai/
- TinyASR (motor y modelos): https://github.com/dkaraush/tinyasr
- TinyASR en Hugging Face: https://huggingface.co/TelegramMessenger/TinyASR
- U²-Net: https://github.com/xuebinqin/U-2-Net
- U²-Netp (BritishWerewolf): https://huggingface.co/BritishWerewolf/U-2-Netp
- Open RMBG (ormbg): https://huggingface.co/schirrmacher/ormbg
- ormbg-ONNX: https://huggingface.co/onnx-community/ormbg-ONNX
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Real-ESRGAN general x4v3 (tamnvcc): https://huggingface.co/tamnvcc/Real-ESRGAN-General-x4v3_float
- YuNet (OpenCV Zoo): https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet
- YuNet en Hugging Face: https://huggingface.co/opencv/face_detection_yunet
- Spleeter: https://github.com/deezer/spleeter
- Spleeter 2 stems ONNX fp16: https://huggingface.co/csukuangfj/sherpa-onnx-spleeter-2stems-fp16
- DeepFilterNet: https://github.com/Rikorose/DeepFilterNet
- DeepFilterNet3 ONNX: https://huggingface.co/soniqo/DeepFilterNet3-ONNX
