# apptrio/md-label-maker-models

## Resumen

`apptrio/md-label-maker-models` no es un modelo de lenguaje ni un modelo entrenado por su autor, sino un repositorio de empaquetado con copias sin modificar de cinco modelos ONNX de terceros que utiliza la aplicacion web MD Label Maker. El objetivo es que la aplicacion pueda ejecutar modelos de vision por computador directamente en el navegador del usuario mediante ONNX Runtime Web, sin enviar imagenes a ningun servidor.

El paquete cubre tres tareas concretas: inpainting de imagenes (LaMa y MI-GAN), deteccion y reconocimiento de texto en imagenes (dos modulos de PP-OCRv5 mobile, con reconocedor especifico para coreano) y deteccion de rostros (YuNet de OpenCV). Los archivos se renombran con prefijo y los primeros ocho caracteres de su hash SHA-256, pero no se altera su contenido; el repositorio declara explicitamente que el merito corresponde a los autores originales y que no existe afiliacion con ellos.

Es relevante en el contexto de aplicaciones de privacidad por diseno y procesamiento en el dispositivo: demuestra un patron de distribucion de modelos ligeros (el repositorio completo ocupa 0,3 GB) para inferencia en cliente con ONNX, sin GPU ni backend propio. No incluye pesos de modelos generativos de texto, y las licencias son mixtas (Apache-2.0, MIT y una licencia personalizada que agrupa ambas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un unico modelo: incluye una red de inpainting (LaMa, tipo FFC) y una red generativa de inpainting (MI-GAN), dos modulos CNN de OCR (deteccion y reconocimiento PP-OCRv5 mobile), una red de deteccion de rostros (YuNet) y un diccionario YAML de caracteres |
| Parametros totales | No disponible (los repositorios originales no publican cifras; se puede acotar por tamano de los pesos: LaMa 208 MB en fp32, MI-GAN 28 MB, reconocedor coreano 13,4 MB, detector OCR 4,8 MB, YuNet 0,23 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | Los archivos distribuidos son ONNX: `lama_fp32.onnx` en float32 (208.044.816 bytes); el resto se distribuye como ONNX en el formato del repositorio original, sin cuantizaciones adicionales publicadas |
| Idiomas soportados | El reconocedor de texto incluido es especifico para coreano (diccionario de caracteres en el `.yml`); no se declaran idiomas soportados mas alla de ese modulo |
| Licencia | Mixta, declarada como `other` con nombre `mit-and-apache-2.0`: Apache-2.0 (LaMa, PP-OCRv5), MIT (MI-GAN, YuNet) |
| Formato de pesos | ONNX (`.onnx`) mas un fichero de configuracion/diccionario `.yml` para el reconocedor coreano |

Listado de archivos y licencia por archivo:

| Archivo | Tamano (bytes) | Modelo origen | Licencia |
|---|---:|---|---|
| `lama_fp32.1faef530.onnx` | 208.044.816 | Carve/LaMa-ONNX (port de big-lama) | Apache-2.0 |
| `migan_pipeline_v2.6f1f3530.onnx` | 28.079.181 | andraniksargsyan/migan (Picsart MI-GAN) | MIT |
| `ppocrv5_mobile_det.a4319856.onnx` | 4.826.518 | PaddlePaddle PP-OCRv5 mobile det | Apache-2.0 |
| `korean_ppocrv5_mobile_rec.92f0b778.onnx` | 13.418.787 | PaddlePaddle korean PP-OCRv5 mobile rec | Apache-2.0 |
| `korean_ppocrv5_mobile_rec.f757fa1c.yml` | 96.039 | Diccionario de caracteres de PP-OCRv5 coreano | Apache-2.0 |
| `face_detection_yunet_2023mar.8f2383e4.onnx` | 232.589 | OpenCV YuNet (OpenCV Zoo) | MIT |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo ni documenta datos de entrenamiento. Agrupa artefactos de inferencia ya entrenados por terceros:

- **LaMa (big-lama)**: red de inpainting basada en *fast Fourier convolutions*, capaz de rellenar regiones ocultas de una imagen usando el contexto circundante. El archivo incluido es el port a ONNX en precision float32 (`lama_fp32.onnx`), derivado del port de Carve y del repositorio original `advimman/lama`.
- **MI-GAN**: generador de inpainting basado en GAN, orientado a imagenes de alta resolucion y pensado para despliegue en dispositivos. El archivo `migan_pipeline_v2.onnx` procede de Picsart AI Research y se usa como pipeline completo.
- **PP-OCRv5 mobile (det + rec coreano)**: dos modulos CNN ligeros, uno de deteccion de lineas de texto y otro de reconocimiento secuencial con diccionario de caracteres. La variante mobile esta disenada para recursos limitados, lo que encaja con inferencia en navegador.
- **YuNet (`face_detection_yunet_2023mar`)**: detector de rostros ligeros del OpenCV Zoo, con salida de cajas y puntos clave faciales.

No se documentan tokens de entrenamiento, composicion de dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones propias del autor del repositorio. Los ficheros se renombran como `<nombre>.<primeros 8 caracteres de sha256>.<extension>` y se acompanan de una tabla de hashes para verificar integridad.

## Capacidades

- Inpainting de imagenes para eliminar texto, etiquetas u objetos y reconstruir la zona afectada (LaMa y MI-GAN).
- Deteccion de lineas de texto en imagenes (PP-OCRv5 mobile det).
- Reconocimiento de texto coreano (PP-OCRv5 mobile rec + diccionario `.yml`).
- Deteccion de rostros con puntos clave (YuNet 2023mar).
- Ejecucion 100 % en el navegador del cliente mediante ONNX Runtime Web, segun declara la model card: ninguna imagen sale del dispositivo.
- Empaquetado reproducible: hashes SHA-256 publicados por archivo y referencia exacta al commit de cada repositorio original.
- No incluye generacion de texto, razonamiento, tool calling, agentes, capacidades multilingues generales ni modos de pensamiento.

## Casos de uso

- **Edicion de etiquetas o marcas en imagenes desde el navegador**: aplicar LaMa o MI-GAN sobre la region seleccionada por el usuario para eliminar texto o logotipos, sin subir la imagen a un servidor; es adecuado porque el paquete incluye inpainting en ONNX ejecutable con ONNX Runtime Web y no requiere backend.
- **Digitalizacion de documentos coreanos en cliente**: encadenar el detector PP-OCRv5 mobile y el reconocedor coreano para extraer texto de capturas o fotos directamente en la pestana del navegador, manteniendo la privacidad del documento.
- **Aplicaciones de privacidad por diseno**: como la propia MD Label Maker, permite procesar documentos sensibles (etiquetas de producto, formularios) donde no esta permitido enviar imagenes a servidores externos por cumplimiento normativo.
- **Anonimizacion previa de imagenes**: detectar rostros con YuNet y aplicar inpainting con MI-GAN o LaMa sobre las caras detectadas antes de compartir una captura, todo en un unico cliente.
- **Herramientas de anotacion en el navegador**: usar la deteccion de texto y de rostros para proponer cajas y puntos clave iniciales en un editor de etiquetado web sin infraestructura de GPU.
- **Arquitectura de distribucion reproducible de modelos front-end**: el patron de copias con hash renombrado y licencias separadas sirve a equipos que quieren fijar versiones de modelos ONNX de terceros para evitar depender de la disponibilidad de los repositorios originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo proporciona tamanos de archivo y hashes SHA-256, sin metricas de calidad, latencia o throughput.

## Requisitos de hardware

- Inferencia pensada para CPU del cliente via ONNX Runtime Web; no se requiere GPU para el caso de uso previsto, aunque no se publican mediciones de latencia.
- El peso mas grande es `lama_fp32.onnx` (208 MB en float32); MI-GAN ocupa 28 MB, el reconocedor coreano 13,4 MB, el detector OCR 4,8 MB y YuNet 0,23 MB. El repositorio completo suma 0,3 GB.
- No cabe planteamiento de VRAM en servidor: los modelos se ejecutan en el navegador; un dispositivo con varios GB de RAM puede cargarlos, aunque el consumo concreto no esta documentado.
- Opciones de despliegue: el mencionado ONNX Runtime Web en navegador; al ser ONNX estandar podrian ejecutarse tambien con ONNX Runtime en servidor o con conversores a otros runtimes, pero el autor solo documenta el uso web.
- La ficha de Hugging Face marca `inference: false`, por lo que no hay inferencia gestionada disponible en la plataforma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `apptrio/md-label-maker-models` (este repo) | Paquete de 5 modelos ONNX (inpainting, OCR, deteccion facial) | 0,3 GB en total | MIT + Apache-2.0 | Hugging Face, 0 descargas | Copias sin modificar de terceros con hashes publicados |
| `Carve/LaMa-ONNX` | Inpainting ONNX | 208 MB (fp32) | Apache-2.0 | Hugging Face | Fuente original del archivo LaMa |
| `andraniksargsyan/migan` | Inpainting ONNX | 28 MB | MIT | Hugging Face | Fuente original de MI-GAN pipeline v2 |
| `PaddlePaddle/korean_PP-OCRv5_mobile_rec_onnx` | Reconocimiento de texto coreano ONNX | 13,4 MB | Apache-2.0 | Hugging Face | Fuente original del reconocedor y su `.yml` |
| `opencv/face_detection_yunet` | Deteccion facial ONNX | 0,23 MB | MIT | Hugging Face / OpenCV Zoo | Fuente original del detector YuNet |

Los modelos comparables de la misma categoria son, en la practica, los repositorios originales de los que se copian los archivos; la unica diferencia relevante es el agrupamiento, el renombrado con hash y la inclusion del diccionario coreano en un mismo repositorio.

## Limitaciones y advertencias

- No es un modelo propio: cualquier bug, sesgo o limitacion de calidad de los componentes corresponde a los autores originales (Carve, Picsart AI Research, PaddlePaddle, OpenCV), y el repositorio no ofrece soporte ni afiliacion.
- El reconocimiento de texto solo cubre coreano con los archivos incluidos; no hay reconocedor para castellano u otros idiomas en el paquete.
- La deteccion facial con YuNet puede fallar en rostros muy pequenos, ocluidos o con angulos extremos; no se documentan umbrales recomendados ni evaluaciones.
- El inpainting produce rellenos plausibles, no recuperacion real de la informacion oculta; puede generar artefactos o texto inventado en zonas reconstruidas.
- Licencia mixta: el campo `license: other` debe revisarse archivo a archivo (`LICENSE-LaMa`, `LICENSE-MI-GAN`, `LICENSE-PaddleOCR`, `LICENSE-YuNet`). El uso comercial esta permitido por Apache-2.0 y MIT, pero obliga a conservar avisos de copyright y atribucion.
- El ejecutable de LaMa en float32 pesa 208 MB, lo que puede penalizar la carga inicial en navegadores y redes lentas; no se ofrecen variantes cuantizadas en este repositorio.
- No hay versionado semantico ni releases; la referencia es el commit de cada repositorio original, por lo que conviene fijar los archivos por su hash SHA-256.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026: no existe evidencia publica de uso en produccion ni de incidencias reportadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/apptrio/md-label-maker-models
- Licencia y avisos del repositorio: https://huggingface.co/apptrio/md-label-maker-models/blob/main/README.md
- Carve/LaMa-ONNX: https://huggingface.co/Carve/LaMa-ONNX
- advimman/lama (repositorio original de LaMa): https://github.com/advimman/lama
- andraniksargsyan/migan: https://huggingface.co/andraniksargsyan/migan
- Picsart-AI-Research/MI-GAN: https://github.com/Picsart-AI-Research/MI-GAN
- PaddlePaddle/PP-OCRv5_mobile_det_onnx: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det_onnx
- PaddlePaddle/korean_PP-OCRv5_mobile_rec_onnx: https://huggingface.co/PaddlePaddle/korean_PP-OCRv5_mobile_rec_onnx
- opencv/face_detection_yunet: https://huggingface.co/opencv/face_detection_yunet
- OpenCV Zoo (YuNet): https://github.com/opencv/opencv_zoo
