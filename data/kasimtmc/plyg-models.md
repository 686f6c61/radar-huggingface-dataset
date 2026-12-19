# kasimtmc/plyg-models

## Resumen

`kasimtmc/plyg-models` no es un unico modelo de lenguaje, sino un repositorio de modelos ONNX empaquetados para inferencia en dispositivo (on-device) dentro de las aplicaciones del autor (Sergi y otras del ecosistema plyGround). El repositorio agrupa una coleccion heterogenea de modelos de vision por computador orientados al procesado de fotos local: segmentacion de fondo, inpainting, superresolucion, colorizacion, restauracion de caras, OCR, busqueda semantica imagen-texto y deteccion/reconocimiento facial. Todos los archivos se ejecutan con `onnxruntime` y ninguna imagen sale del dispositivo del usuario.

El valor del repositorio es de integracion y trazabilidad mas que de investigacion: cada archivo es una copia sin modificar de su fuente original (con la excepcion de cinco modelos de estilo, a los que se hicieron simbolicas las dimensiones de entrada/salida), con licencias verificadas para permitir uso comercial y verificacion de integridad mediante `SHA256SUMS`. El tamano total del repositorio es de 1,6 GB.

No hay informacion sobre arquitecturas de lenguaje, parametros, contexto o benchmarks: se trata de un catalogo de modelos de vision preentrenados de terceros redistribuidos en formato ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de modelos de vision: BiRefNet, MobileSAM, LaMa, Real-ESRGAN, DDColor, Fast Neural Style, Informative Drawings, YuNet, GFPGAN, SigLIP 2, PP-OCRv5, SFace, U²-Net (skyseg) |
| Parametros totales | No disponible (varia por archivo; no se publican recuentos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP32 (mayoria de archivos), INT8 (componentes vision y text de SigLIP 2) |
| Idiomas soportados | No disponible; el reconocimiento de texto cubre alfabeto latino (`ppocrv5_latin_rec.onnx` + `ppocrv5_latin_dict.txt`) |
| Licencia | Per-file: MIT, Apache-2.0 y BSD-3-Clause segun el archivo (ver README y `LICENSE.md`) |
| Formato de pesos | ONNX (ejecucion via `onnxruntime`) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye pesos preentrenados de terceros convertidos a ONNX. Cada archivo corresponde a una arquitectura distinta segun su tarea: BiRefNet (segmentacion binaria de primer plano), MobileSAM (encoder/decoder de segmentacion interactiva derivado de Segment Anything), LaMa (inpainting con redes de Fourier), Real-ESRGAN (superresolucion x4), DDColor (colorizacion de imagenes), Fast Neural Style (transferencia de estilo), Informative Drawings (generacion de line art), YuNet (deteccion facial), GFPGAN v1.4 (restauracion facial), SigLIP 2 base patch32-256 (vision-language contrastivo), PP-OCRv5 mobile (deteccion y reconocimiento de texto), SFace (reconocimiento facial) y U²-Net para segmentacion de cielo.

La unica modificacion tecnica declarada afecta a los cinco modelos de estilo (`style_mosaic`, `style_candy`, `style_rain-princess`, `style_udnie`, `style_pointilism`): sus entradas declaraban 224x224 fijos aunque las capas aceptan cualquier resolucion, por lo que se hicieron simbolicas las dimensiones de altura y anchura en entradas y salidas y se eliminaron las formas intermedias inferidas (script `scripts/free-onnx-dims.py`). Los pesos y operadores no se tocaron. No se documentan datos de entrenamiento, token counts, RLHF ni tecnicas de optimizacion adicionales.

## Capacidades

- Eliminacion de fondo: segmentacion de primer plano con BiRefNet lite a 512 px (`birefnet_lite_512_fp32.onnx`).
- Seleccion interactiva por toque: segmentacion guiada con MobileSAM (encoder + decoder separados).
- Eliminacion de objetos: inpainting con LaMa (`big_lama.onnx`).
- Mejora de resolucion: superresolucion x4 con Real-ESRGAN (`realesr_general_x4v3.onnx`).
- Colorizacion: colorizacion automatica con DDColor tiny (`ddcolor_tiny.onnx`).
- Estilos artisticos: cinco modelos de transferencia de estilo (mosaic, candy, rain-princess, udnie, pointilism).
- Dibujo a lapiz: conversion a line art con Informative Drawings.
- Deteccion y restauracion facial: YuNet para localizar caras y GFPGAN v1.4 para restaurarlas.
- Busqueda de contenido: recuperacion imagen-texto con SigLIP 2 base patch32-256 en INT8 (encoder de vision y de texto + tokenizer).
- Reconocimiento de texto (OCR): deteccion con PP-OCRv5 mobile det y lectura con PP-OCRv5 Latin mobile rec.
- Albumes de personas: agrupacion por identidad con SFace.
- Reemplazo de cielo: segmentacion de cielo con U²-Net entrenado para cielos (`skyseg.onnx`).
- Ejecucion 100% local: inferencia on-device via `onnxruntime`, sin envio de datos a servidores.
- Verificacion de integridad: comprobacion de tamano y SHA-256 de cada archivo tras la descarga.

## Casos de uso

- Edicion de fotos en aplicaciones moviles: eliminar fondos, borrar objetos y mejorar resolucion sin subir imagenes a la nube, usando BiRefNet, LaMa y Real-ESRGAN en local.
- Restauracion de fotos antiguas: combinar colorizacion (DDColor), restauracion facial (GFPGAN), superresolucion (Real-ESRGAN) y eliminacion de ruido/objetos (LaMa) en un pipeline offline.
- Organizacion de albumes por personas: deteccion con YuNet y agrupacion por identidad con SFace para clasificar fotos sin exponer datos biometricos a terceros.
- Digitalizacion de documentos: extraccion de texto en imagenes con PP-OCRv5 det + rec para escanear recibos, cartas o carteles en el dispositivo.
- Busqueda semantica en galerias: indexar fotos con el encoder de vision de SigLIP 2 y consultar en lenguaje natural con el encoder de texto, todo en local.
- Creacion de contenido artistico: aplicar estilos (mosaic, candy, udnie, etc.) o conversion a lapiz (Informative Drawings) para avatares, filtros o ilustraciones.
- Reemplazo de cielo en fotografia de paisaje: segmentar el cielo con `skyseg.onnx` y componer un cielo nuevo en el flujo de edicion.
- Seleccion precisa de objetos en apps de retoque: usar MobileSAM para segmentar regiones a partir de un toque del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma agregada; el repositorio completo ocupa 1,6 GB en disco y los modelos se cargan bajo demanda. Los modelos de vision de este tipo suelen ejecutarse en CPU con consumo de cientos de MB a pocos GB de RAM, pero no se publican cifras por archivo.
- GPU recomendadas: no disponible; el diseno es on-device y compatible con CPU via `onnxruntime`.
- Compatibilidad con GPU de consumo: no disponible; no se especifican requisitos de CUDA ni de aceleradores concretos.
- Opciones de despliegue: `onnxruntime` (libreria declarada), con variantes para movil, escritorio y web; no se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplica a modelos de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | plyg-models | onnx/models (ONNX Model Zoo) | onnx-community (modelos ONNX) |
|---|---|---|---|
| Tipo | Coleccion empaquetada para una app | Catalogo general de referencia | Conversiones individuales por modelo |
| Formatos | ONNX | ONNX | ONNX |
| Licencias | Per-file (MIT, Apache-2.0, BSD-3-Clause) | Variables por modelo | Variables por modelo |
| Verificacion de integridad | SHA256SUMS incluido | No documentado | No documentado |
| Uso comercial | Filtrado explicitamente por el autor | Depende de cada modelo | Depende de cada modelo |

No se dispone de comparativas de rendimiento con alternativas porque no hay benchmarks publicados.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling; cualquier expectativa de ese tipo es incorrecta.
- La licencia es "per-file": cada archivo tiene su propia licencia (MIT, Apache-2.0 o BSD-3-Clause) y debe revisarse individualmente antes de su uso.
- GFPGAN: los pesos son Apache-2.0, pero el dataset de caras con el que se entreno (FFHQ) tiene terminos no comerciales propios; el autor lo advierte explicitamente.
- Los modelos de estilo fueron modificados en sus dimensiones de entrada/salida (no en pesos); conviene validar su comportamiento en produccion.
- Riesgo de alucinacion: no aplica a modelos de vision, pero si existen limitaciones propias de cada tarea (por ejemplo, errores de OCR en texto manuscrito o de baja calidad, o artefactos en restauracion facial).
- No se publican metricas de calidad, latencia ni consumo de memoria por archivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del empaquetado.
- No se especifican idiomas soportados mas alla del alfabeto latino en OCR.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kasimtmc/plyg-models
- BiRefNet lite 512: https://huggingface.co/studioludens/birefnet-lite-512
- MobileSAM: https://huggingface.co/Acly/MobileSAM
- Big LaMa ONNX: https://huggingface.co/smile-forge/big-lama-onnx
- Real-ESRGAN ONNX: https://huggingface.co/CoderViking/realesr-general-x4v3-onnx
- DDColor tiny ONNX: https://huggingface.co/animateoldphotosai/ddcolor-tiny-onnx
- ONNX Model Zoo (estilos): https://github.com/onnx/models
- Informative Drawings ONNX: https://huggingface.co/rocca/informative-drawings-line-art-onnx
- OpenCV Zoo (YuNet, SFace): https://github.com/opencv/opencv_zoo
- GFPGAN v1.4 ONNX: https://huggingface.co/neurobytemind/GFPGANv1.4.onnx
- SigLIP 2 base patch32-256 ONNX: https://huggingface.co/onnx-community/siglip2-base-patch32-256-ONNX
- PP-OCRv5 mobile ONNX: https://huggingface.co/ilaylow/PP_OCRv5_mobile_onnx
- PaddleOCR ONNX: https://huggingface.co/monkt/paddleocr-onnx
- Skyseg: https://huggingface.co/JianyuanWang/skyseg
- Sky Segmentation and Post-processing: https://github.com/xiongzhu666/Sky-Segmentation-and-Post-processing
