# kasimtmc/plyg-models

## Resumen

plyg-models es un repositorio de modelos ONNX publicado por el usuario kasimtmc que agrupa los pesos que las aplicaciones de plyGround (empezando por Gallery) descargan para ejecutar herramientas de IA de procesamiento de imagen completamente en el dispositivo. No es un modelo único ni un modelo de lenguaje: es una coleccion de 16 archivos ONNX que cubren tareas de vision por computador como eliminacion de fondo, segmentacion interactiva, eliminacion de objetos, superresolucion, colorizacion, estilizacion artistica, deteccion y restauracion de rostros y busqueda de contenido mediante embeddings multimodales.

El repositorio tiene un tamano de 1,4 GB y esta pensado para inferencia on-device con onnxruntime, sin enviar datos a ningun servidor. Cada archivo es una copia sin modificar de su fuente original, salvo los cinco modelos de estilo, a los que se les hicieron simbolicas las dimensiones de altura y anchura de entrada y salida para permitir tamanos arbitrarios sin tocar pesos ni operadores. Las aplicaciones verifican tamano y SHA-256 de cada archivo tras la descarga.

La relevancia actual del repositorio es practica: ofrece un conjunto curado y verificado de modelos de vision ligeros y de licencia permisiva (MIT, Apache-2.0, BSD-3-Clause) listos para produccion en aplicaciones moviles o de escritorio, con la particularidad de que la licencia es por archivo (per-file) y no uniforme para todo el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea de redes de vision: BiRefNet, MobileSAM/ViT, LaMa, Real-ESRGAN, DDColor, fast neural style, Informative Drawings, YuNet, GFPGAN, SigLIP 2 |
| Parametros totales | no disponible (varia por archivo; el repo completo ocupa 1,4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | FP32 en la mayoria de archivos; INT8 en los dos modelos SigLIP 2 (`siglip2_vision_int8.onnx`, `siglip2_text_int8.onnx`) |
| Idiomas soportados | no disponible (el unico componente con texto es el tokenizador de SigLIP 2, orientado a busqueda multimodal) |
| Licencia | per-file (MIT, Apache-2.0 y BSD-3-Clause segun el archivo; ver tabla de la model card) |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: redistribuye pesos ya entrenados por terceros. Las arquitecturas incluyen BiRefNet para segmentacion de primer plano (variante lite a 512 px, FP32), MobileSAM con encoder y decoder separados para seleccion por toque, LaMa (big-lama) para inpainting y eliminacion de objetos, Real-ESRGAN general x4v3 para superresolucion, DDColor tiny para colorizacion, cinco modelos de transferencia de estilo rapida (mosaic, candy, rain-princess, udnie, pointilism, todos a 9 capas segun el nombre `-9.onnx`), Informative Drawings para conversion a dibujo a lapiz, YuNet para deteccion de rostros, GFPGAN v1.4 para restauracion facial y SigLIP 2 base patch32-256 en version INT8 para busqueda de contenido por texto e imagen.

La unica modificacion tecnica destacable es la aplicada a los cinco modelos de estilo: sus grafos declaraban entrada de 224 x 224 fija aunque las capas aceptan cualquier tamano. Se hicieron simbolicas las dimensiones de altura y anchura de entradas y salidas y se eliminaron las formas intermedias inferidas mediante el script `scripts/free-onnx-dims.py`, sin alterar pesos ni operadores. No hay informacion sobre volumen de datos de entrenamiento, composicion de datasets ni procesos de RLHF o DPO, ya que son modelos de vision preentrenados por sus autores originales.

## Capacidades

- Eliminacion de fondo: BiRefNet lite 512 genera mascaras de primer plano de alta calidad a resolucion 512.
- Seleccion por toque: MobileSAM (encoder + decoder) permite segmentacion interactiva a partir de puntos o cajas.
- Eliminacion de objetos: LaMa (big-lama) rellena regiones enmascaradas de forma coherente con el contexto.
- Superresolucion: Real-ESRGAN general x4v3 escala imagenes por factor 4.
- Colorizacion: DDColor tiny colorea imagenes en escala de grises.
- Estilizacion artistica: cinco estilos (mosaico, caramelo, rain-princess, udnie, puntillismo) con entrada de tamano arbitrario tras la modificacion del grafo.
- Conversion a dibujo a lapiz: Informative Drawings genera line art.
- Deteccion de rostros: YuNet 2023mar localiza caras en imagen.
- Restauracion facial: GFPGAN v1.4 mejora rostros degradados.
- Busqueda de contenido: SigLIP 2 (vision + texto, INT8) genera embeddings para busqueda multimodal imagen-texto.
- Ejecucion on-device con onnxruntime, sin llamadas de red tras la descarga inicial.
- Verificacion de integridad mediante SHA-256 (`SHA256SUMS`).

## Casos de uso

- Aplicacion movil de retoque fotografico: integrar BiRefNet lite y MobileSAM para recortar sujetos y permitir seleccion por toque sin subir fotos a la nube, gracias a que todos los pesos se ejecutan localmente con onnxruntime.
- Edicion tipo "magic eraser": combinar YuNet (deteccion de caras), MobileSAM (mascara) y LaMa (inpainting) para eliminar objetos o personas de una foto en el dispositivo.
- Restauracion de fotos antiguas: encadenar Real-ESRGAN x4v3, DDColor tiny y GFPGAN v1.4 para escalar, colorear y restaurar rostros de fotografias escaneadas en un flujo por lotes local.
- Galeria con busqueda semantica: usar SigLIP 2 INT8 para indexar las fotos del usuario y permitir busquedas en lenguaje natural ("perro en la playa") sin salir del dispositivo.
- Filtros artisticos en apps de mensajeria o redes sociales: los cinco modelos de estilo con dimensiones simbolicas permiten aplicar estilos a cualquier resolucion de entrada sin reescalar a 224 x 224.
- Herramienta de dibujo o ilustracion: Informative Drawings convierte fotos en line art para usarlas como base de bocetos o coloreado.
- Pipelines de privacidad por diseno: cualquier producto que requiera procesamiento de imagenes personales sin cumplimiento de transferencia internacional de datos puede desplegar estos modelos en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; al ser modelos de vision ligeros y en su mayoria FP32, cada archivo individual requiere del orden de cientos de MB a un par de GB de memoria al ejecutarse, pero no se proporcionan cifras por archivo.
- GPU recomendadas: no disponible; el diseno esta orientado a on-device (movil y escritorio), no a GPUs de datacenter.
- Cabe en GPU consumer: previsiblemente si, dado el caracter on-device del repositorio, aunque no se detallan modelos concretos.
- Opciones de despliegue: onnxruntime (libreria declarada); compatible con cualquier runtime que acepte ONNX (ONNX Runtime Mobile, Web, etc.).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo / repositorio | Tipo | Tamano | Licencia | Enfoque |
|---|---|---|---|---|
| plyg-models (este) | Coleccion ONNX multi-tarea | 1,4 GB (repo) | per-file (MIT/Apache-2.0/BSD-3-Clause) | Vision on-device empaquetada |
| onnx/models (validated) | Coleccion ONNX de referencia | variable | BSD-3-Clause mayoritario | Modelos de referencia para validacion |
| BiRefNet original (ZhengPeng7) | Modelo unico de segmentacion | variable | MIT | Segmentacion de alta resolucion |
| MobileSAM (ChaoningZhang) | Modelo unico de segmentacion | ~40 MB aprox. | Apache-2.0 | Segmentacion movil |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; cualquier expectativa de chatbot o agente es erronea.
- La licencia es por archivo y heterogenea; hay que revisar cada entrada de la tabla antes de uso comercial.
- GFPGAN: los pesos son Apache-2.0, pero el dataset de entrenamiento (FFHQ) tiene terminos no comerciales propios, lo que puede condicionar el uso comercial del modelo de restauracion facial.
- Los modelos de estilo fueron modificados en sus grafos (dimensiones simbolicas); aunque los pesos no cambian, conviene validar el comportamiento en produccion.
- Riesgo de artefactos en tareas generativas (inpainting, superresolucion, colorizacion) en imagenes con contenido atipico o baja calidad.
- Sin datos publicados de sesgos, benchmarks ni evaluacion de robustez.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion limitado.
- Dependencia de onnxruntime y de la verificacion SHA-256 para garantizar integridad; sin ella, la cadena de confianza recae en el autor del repo.
- Idiomas soportados no documentados; el tokenizador de SigLIP 2 no esta descrito en cuanto a cobertura linguistica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kasimtmc/plyg-models
- BiRefNet lite 512 (fuente): https://huggingface.co/studioludens/birefnet-lite-512
- MobileSAM (fuente): https://huggingface.co/Acly/MobileSAM
- big-lama-onnx (fuente): https://huggingface.co/smile-forge/big-lama-onnx
- realesr-general-x4v3-onnx (fuente): https://huggingface.co/CoderViking/realesr-general-x4v3-onnx
- ddcolor-tiny-onnx (fuente): https://huggingface.co/animateoldphotosai/ddcolor-tiny-onnx
- onnx/models (estilos y referencia): https://github.com/onnx/models
- informative-drawings-line-art-onnx (fuente): https://huggingface.co/rocca/informative-drawings-line-art-onnx
- opencv_zoo (YuNet): https://github.com/opencv/opencv_zoo
- GFPGANv1.4.onnx (fuente): https://huggingface.co/neurobytemind/GFPGANv1.4.onnx
- siglip2-base-patch32-256-ONNX (fuente): https://huggingface.co/onnx-community/siglip2-base-patch32-256-ONNX
