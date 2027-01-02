# dawidope/dozens-models

## Resumen

`dawidope/dozens-models` es un repositorio de agregacion que reune las copias de los modelos ONNX que alimentan [dozens.tools](https://dozens.tools), una coleccion de herramientas gratuitas de imagen, audio, PDF y texto que se ejecutan integramente en el navegador del usuario mediante ONNX Runtime Web. El repositorio ocupa 0,9 GB y no contiene entrenamiento propio: todos los pesos proceden de modelos publicos de terceros, copiados sin modificar salvo el caso de BEN2, cuyos pesos se empaquetaron de 16 a 8 bits.

Su relevancia es de infraestructura mas que de investigacion: agrupa en una unica direccion de Hugging Face los once ficheros que necesita un sitio web para carga de modelos, evitando dependencias externas que puedan desaparecer o cambiar. La pipeline declarada es `automatic-speech-recognition`, aunque el contenido real abarca segmentacion de imagenes, upscaling, deteccion de rostros, separacion de fuentes musicales, eliminacion de ruido y transcripcion de voz.

El repositorio no contiene un modelo unico con arquitectura y parametros propios: contiene artefactos heterogeneos (U²-Netp, ormbg, BEN2, Real-ESRGAN, YuNet, Spleeter y TinyASR) con licencias y tamanos distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (conjunto heterogeneo: U-Net para segmentacion, SRVGGNet para superresolucion, detectores de rostro, modelos de separacion de audio y modelos de reconocimiento de voz del tipo TinyASR) |
| Parametros totales | No disponible (no se declaran recuentos; los ficheros individuales van de 0,2 MB a 86,6 MB) |
| Parametros activos | No aplica (ningun componente es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP16 (Spleeter vocals y accompaniment), 4 bits (ficheros TinyASR en formato `.tzf.gz`), 8 bits (BEN2 Q8, ormbg Q8), float32/estandar (Yunet, Real-ESRGAN x4v3, DeepFilterNet3, U²-Netp) |
| Idiomas soportados | No disponibles en la metadata; segun la model card, la carpeta `speech/` cubre grupos de idiomas: en-ru-uk, en-es-it-pt, pl-cs-sk, fr-de |
| Licencia | `other` con `license_name: per-folder`; cada carpeta tiene la licencia de su modelo original (Apache-2.0, MIT, BSD-3-Clause, MIT OR Apache-2.0) |
| Formato de pesos | ONNX (`.onnx`, `.onnx.gz`); los ficheros de `speech/` usan el formato `.tzf.gz` de TinyASR y requieren su motor |
| Tamano del repositorio | 0,9 GB |
| Pipeline declarada | automatic-speech-recognition |
| Tags | onnx, onnxruntime-web, automatic-speech-recognition, license:other, region:us |
| Descargas | 0 |
| Likes | 1 |
| Fecha de creacion | 2026-12-29 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

No existe un entrenamiento propio en este repositorio: la model card indica explicitamente que son copias de modelos publicos y que el credito pertenece a sus autores originales. Los ficheros se guardan sin cambios, con la unica excepcion de `background-large/ben2-q8.onnx.gz`, cuyos pesos se empaquetaron de 16 a 8 bits para reducir el tamano de descarga, alterando muy poco el resultado.

El inventario de componentes, segun la tabla de la model card, es el siguiente:

| Fichero | Modelo origen | Autores | Licencia | Tamano |
|---|---|---|---|---|
| `background-fast/u2netp.onnx` | U²-Netp | Xuebin Qin y otros | Apache-2.0 | 4,6 MB |
| `background-best/ormbg-q8.onnx` | Open RMBG (ormbg), 8 bits | Marvin Schirrmacher, sobre IS-Net de Xuebin Qin y otros | Apache-2.0 | 44,3 MB |
| `background-large/ben2-q8.onnx.gz` | BEN2 Base, 8 bits | Prama LLC | MIT | 86,6 MB |
| `upscale/realesr-general-x4v3.onnx` | Real-ESRGAN general x4v3 | Xintao Wang y otros | BSD-3-Clause | 4,9 MB |
| `faces/yunet-2023mar.onnx` | YuNet (2023mar) | Shiqi Yu y otros, OpenCV Zoo | MIT | 0,2 MB |
| `stems/vocals.fp16.onnx` | Spleeter 2 stems, vocals, 16 bits | Deezer | MIT | 19,7 MB |
| `stems/accompaniment.fp16.onnx` | Spleeter 2 stems, accompaniment, 16 bits | Deezer | MIT | 19,7 MB |
| `speech-denoise/deepfilternet3.onnx` | DeepFilterNet3 | Hendrik Schröter y otros | MIT OR Apache-2.0 | 8,6 MB |
| `speech/en-ru-uk.tzf.gz` | TinyASR: ingles, ruso, ucraniano (4 bits) | Telegram (TinyASR), entrenado mayoritariamente sobre YODAS (CC BY 3.0) | Apache-2.0 | 33,4 MB |
| `speech/en-es-it-pt.tzf.gz` | TinyASR: espanol, italiano, portugues (4 bits) | Telegram (TinyASR) | Apache-2.0 | 32,2 MB |
| `speech/pl-cs-sk.tzf.gz` | TinyASR: polaco, checo, eslovaco (4 bits) | Telegram (TinyASR) | Apache-2.0 | 31,8 MB |
| `speech/fr-de.tzf.gz` | TinyASR: frances, aleman (4 bits) | Telegram (TinyASR) | Apache-2.0 | 32,2 MB (aproximado segun la fila) |

La model card menciona tambien un fichero `speech-voice/` para el detector de actividad de voz del transcriptor, pero la tabla de atribuciones visible no incluye una fila que identifique su modelo origen ni sus datos de entrenamiento.

## Capacidades

- Segmentacion de sujetos de imagen (eliminacion de fondo) con tres modelos de distinto coste: `background-fast`, `background-best` (para cualquier dispositivo) y `background-large` (requiere tarjeta grafica).
- Superresolucion de imagen con factor 2 o 4 mediante Real-ESRGAN x4v3, con generacion de detalle no presente en la imagen original.
- Deteccion de rostros para su posterior desenfoque mediante YuNet; la model card aclara que no realiza reconocimiento de personas.
- Separacion de fuentes de audio en voz y acompanamiento mediante Spleeter 2 stems.
- Eliminacion de ruido en grabaciones de voz mediante DeepFilterNet3.
- Transcripcion de voz a texto en varios grupos de idiomas con los modelos TinyASR en 4 bits.
- Deteccion de zonas de habla en una grabacion (`speech-voice/`), pendiente de atribucion en la tabla de la model card.
- Ejecucion local en navegador con ONNX Runtime Web, de modo que fotos y grabaciones no se envian a ningun servidor.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision generativa.

## Casos de uso

- Edicion de imagen en cliente sin salida de datos: la herramienta Remove Background carga `background-best/ormbg-q8.onnx` (44,3 MB) en el navegador y opera sobre la imagen local, de modo que no se sube el archivo a ningun servidor. Apropiado para aplicaciones de privacidad donde el usuario no permite subida a terceros.
- Retoque fotografico con hardware limitado: `background-fast/u2netp.onnx` (4,6 MB) permite segmentacion en movil o equipos sin GPU, con bordes mas bastos que los modelos de mayor tamano.
- Ampliacion de capturas y miniaturas: `upscale/realesr-general-x4v3.onnx` genera versiones x2 o x4 de imagenes pequenas para catalogos o miniaturas de e-commerce, aceptando que introduce detalle sintetico no presente en el original.
- Anonimizacion previa de material fotografico: `faces/yunet-2023mar.onnx` (0,2 MB) localiza caras antes de aplicar desenfoque en flujos de publicacion de imagenes en foros o formularios, sin identificar a las personas.
- Limpieza de entrevistas y notas de voz: `speech-denoise/deepfilternet3.onnx` (8,6 MB) elimina ruido de fondo antes de una transcripcion o de la publicacion del audio, reduciendo errores de reconocimiento rio abajo.
- Karaoke o extraccion de instrumental: `stems/vocals.fp16.onnx` y `stems/accompaniment.fp16.onnx` separan voz y acompanamiento de una pista estandarizada, util para versiones instrumentales en produccion musical aficionada.
- Subtitulado de audio multilingue en navegador: los ficheros de `speech/` (TinyASR en 4 bits, entre 31,8 y 33,4 MB por grupo) transcriben grabaciones de ingles, ruso, ucraniano, espanol, italiano, portugues, polaco, checo, eslovaco, frances y aleman sin enviar el audio a la nube.
- Preprocesado de grabaciones largas: el detector de actividad de voz de `speech-voice/` recorta silencios antes de pasar el audio al modelo de transcripcion, reduciendo el tiempo total de proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER, IoU, PSNR ni ninguna otra metrica de calidad de los componentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los ficheros, los modelos de segmentacion de mayor calidad (`background-large/ben2-q8.onnx.gz`, 86,6 MB) y las dos ramas de Spleeter (19,7 MB cada una) son los que mas memoria consumiran.
- GPU recomendadas: la model card solo indica que `background-large/` necesita tarjeta grafica y que `background-best/` funciona en cualquier dispositivo; no se nombran modelos concretos.
- Ejecucion en GPU de consumo: `background-fast`, `background-best`, `upscale`, `faces`, `speech-denoise` y los ficheros de `speech/` estan pensados para funcionar en el dispositivo del usuario, incluidos telefonos; `background-large/` es el unico marcado como dependiente de GPU.
- Opciones de despliegue: ONNX Runtime Web para los `.onnx`; los ficheros de `speech/` en formato `.tzf.gz` requieren el motor de TinyASR. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, ya que no son modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | `dawidope/dozens-models` | Repositorios originales (onnx-community/BEN2-ONNX, onnx-community/ormbg-ONNX, TelegramMessenger/TinyASR, etc.) | Modelos ASR grandes tipo Whisper |
|---|---|---|---|
| Tipo de contenido | Agregador de 11+ copias ONNX | Modelos individuales con su model card propia | Modelo unico con variantes de tamano |
| Entrenamiento propio | Ninguno | Si, por cada autor original | Si |
| Tamano | 0,9 GB total; ficheros de 0,2 a 86,6 MB | Variable segun modelo | Cientos de MB a varios GB |
| Licencia | Per-folder, heredada de cada autor | La de cada autor | Apache-2.0 / MIT segun version |
| Contexto / idiomas | No aplica; grupos de idiomas por fichero en `speech/` | Variable | Multilingue y de mayor cobertura |
| Licencia y disponibilidad para uso comercial | Depende del fichero elegido: Apache-2.0 (U²-Netp, ormbg, TinyASR), MIT (BEN2, YuNet, Spleeter), BSD-3-Clause (Real-ESRGAN), MIT OR Apache-2.0 (DeepFilterNet3) | Las mismas condiciones que aplica cada autor | Reglas propias de cada proyecto |
| Rendimiento | No disponible (no se publican metricas) | Metricas publicadas por cada autor | WER publicados; cobertura multilingue amplia |

## Limitaciones y advertencias

- La model card advierte explicitamente de que los modelos cometen errores: pueden dejar escapar una cara, transcribir mal una palabra o recortar mal un borde. Es obligatorio verificar el resultado antes de confiar en el.
- `upscale/` genera detalle que no existia en la imagen original; el resultado no es una reconstruccion fiel y puede inducir a error si se usa como prueba.
- `faces/` solo detecta rostros; no reconoce personas, por lo que no debe emplearse como sistema de identificacion.
- La licencia no es unica: el tag `other` con `license_name: per-folder` obliga a consultar el termino de cada carpeta antes de cualquier uso comercial (Apache-2.0, MIT, BSD-3-Clause y MIT OR Apache-2.0 aparecen mezclados).
- El fichero `speech/en-ru-uk.tzf.gz` usa TinyASR entrenado mayoritariamente sobre YODAS (CC BY 3.0); conviene respetar la atribucion.
- Los ficheros de `speech/` no son ONNX puro y no cargan en ONNX Runtime Web: exigen el motor de TinyASR, lo que limita la portabilidad hacia otros runners.
- La metadata no declara idiomas a nivel de repositorio, por lo que la cobertura linguistica real solo se deduce de la tabla de la model card, y no cubre los grupos de idiomas no listados.
- El repositorio no publica recuentos de parametros ni metricas de calidad, de modo que la evaluacion rapida de su rendimiento no es posible sin medir por cuenta propia.
- No hay garantia de mantenimiento: el autor indica que la copia existe para que un fichero no desaparezca ni cambie, y pide que los autores originales abran una discussion en la pestana Community si detectan fallos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dawidope/dozens-models
- Sitio que lo usa: https://dozens.tools
- ONNX Runtime Web: https://onnxruntime.ai/
- Motor TinyASR: https://github.com/dkaraush/tinyasr
- U²-Netp: https://github.com/xuebinqin/U-2-Net y https://huggingface.co/BritishWerewolf/U-2-Netp
- Open RMBG (ormbg): https://huggingface.co/schirrmacher/ormbg y https://huggingface.co/onnx-community/ormbg-ONNX
- BEN2: https://github.com/PramaLLC/BEN2 y https://huggingface.co/onnx-community/BEN2-ONNX
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN y https://huggingface.co/tamnvcc/Real-ESRGAN-General-x4v3_float
- YuNet (OpenCV Zoo): https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet y https://huggingface.co/opencv/face_detection_yunet
- Spleeter: https://github.com/deezer/spleeter y https://huggingface.co/csukuangfj/sherpa-onnx-spleeter-2stems-fp16
- DeepFilterNet: https://github.com/Rikorose/DeepFilterNet y https://huggingface.co/soniqo/DeepFilterNet3-ONNX
- TinyASR en Hugging Face: https://huggingface.co/TelegramMessenger/TinyASR
