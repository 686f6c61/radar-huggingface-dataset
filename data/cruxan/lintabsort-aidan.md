# cruxan/lintabsort-aidan

## Resumen

`cruxan/lintabsort-aidan` no es un modelo de lenguaje: es un repositorio espejo (mirror) de pesos ONNX que utiliza la aplicacion de escritorio LinTabSort, una herramienta gratuita para Windows de organizacion de fotografias. El autor, cruxan, declara explicitamente que no ha entrenado ninguno de los pesos alojados; cada archivo es una re-subida directa de su fuente original o, en un caso concreto, una re-exportacion desde PyTorch a ONNX realizada para este proyecto. El repositorio existe para dar a la aplicacion una URL estable de descarga, ya que algunas fuentes upstream son espejos personales de investigacion, organizaciones comunitarias o assets de releases de GitHub sin garantia de permanencia.

El contenido es, por tanto, un conjunto heterogeneo de modelos de vision por computador de proposito especifico: transferencia de estilo (AdaIN), malla facial e iris (MediaPipe), blendshapes faciales, superresolucion (Real-ESRGAN), colorizacion (DDColor), denoising (SCUNet), estimacion de profundidad monocular (Depth Anything V2 Small), segmentacion (MobileSAM, U2-Net-P), inpainting (LaMa), deteccion y reconocimiento facial (YuNet, SFace), evaluacion de calidad facial (eDifFIQA-Tiny), deteccion de objetos (YOLOX int8) y correspondencia de caracteristicas locales (DISK + LightGlue).

La relevancia de este repositorio es practica y de empaquetado, no cientifica: ilustra un patron de distribucion de modelos para aplicaciones de escritorio donde conviven licencias MIT, Apache-2.0, CC-BY-4.0 y CC-BY-NC-4.0 en un mismo paquete, con la particularidad de que la licencia declarada en los metadatos es `mixed-per-file`. El tamano total del repositorio es de 3,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | multiple: CNN (AdaIN, U2-Net, SCUNet, DDColor, Real-ESRGAN), transformer (Depth Anything V2, MobileSAM, LightGlue), redes ligeras de landmarks (MediaPipe Face Mesh, Iris, Blendshapes), detectores tipo anchor-free (YOLOX, YuNet), descriptores (SFace, DISK), red de calidad facial (eDifFIQA-Tiny) |
| Parametros totales | no disponible (el repositorio agrupa 17 archivos de modelos independientes; no se publica el recuento por archivo) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | int8 en `object_detection_yolox_2022nov_int8.onnx`; el resto en precision original del export (mayoritariamente FP32, sin cuantizacion declarada) |
| Idiomas soportados | no aplica (procesamiento de imagen; sin capacidades linguisticas) |
| Licencia | `mixed-per-file`: MIT (AdaIN, YuNet), Apache-2.0 (MediaPipe, Real-ESRGAN, DDColor, SCUNet, Depth Anything V2 Small, MobileSAM, U2-Net-P, LaMa, SFace, YOLOX, DISK, LightGlue), CC-BY-4.0 (eDifFIQA-Tiny) |
| Formato de pesos | ONNX; `scunet_color_real_psnr.onnx` usa formato de datos externos (requiere el fichero `.onnx.data` junto al `.onnx`) |

## Arquitectura y entrenamiento

No hay entrenamiento propio en este repositorio. Cada archivo corresponde a un trabajo publicado por terceros, y la model card documenta la cadena de custodia de cada uno. AdaIN implementa transferencia de estilo arbitraria en tiempo real mediante normalizacion de instancia adaptativa (Huang y Belongie, ICCV 2017), con un codificador VGG y un decodificador separados en dos ficheros ONNX. Face Mesh, Iris y Face Blendshapes proceden de MediaPipe (Google), convertidos de TFLite a ONNX por PINTO0309; el de blendshapes es el unico caso de exportacion desde cero, realizada a partir de la arquitectura y constantes publicadas en el paquete `py-feat`, ya que no existia ningun ONNX preconverted disponible.

El resto son re-subidas directas: Real-ESRGAN general x4v3 y SCUNet desde los exports de Heliosoph, DDColor desde `facefusion/models-3.0.0`, Depth Anything V2 Small desde `onnx-community`, MobileSAM desde `Acly/MobileSAM`, U2-Net-P desde `martintomov/comfy`, LaMa desde el OpenCV Zoo, y YuNet, SFace, YOLOX y eDifFIQA-Tiny directamente desde el OpenCV Zoo. DISK y LightGlue se emplean conjuntamente para matching de imagenes de linea base amplia. Destaca una decision de curaduria: la variante Base de Depth Anything V2 no se espeja porque su licencia es CC-BY-NC-4.0 (no comercial), y la aplicacion la descarga directamente de `onnx-community` solo si el usuario activa la opcion de mayor calidad.

## Capacidades

- Transferencia de estilo fotografico arbitrario en tiempo real (AdaIN), con estilo y contenido como entradas separadas.
- Malla facial densa de 468 puntos y malla de iris, para analisis facial y seguimiento ocular.
- Prediccion de blendshapes faciales (coeficientes de expresion tipo ARKit) a partir de imagen.
- Superresolucion de imagen x4 con modelo general (Real-ESRGAN x4v3).
- Colorizacion automatica de imagenes en escala de grises (DDColor).
- Eliminacion de ruido en imagenes en color (SCUNet, variante real PSNR).
- Estimacion de profundidad monocula (Depth Anything V2 Small).
- Segmentacion de objetos por prompt (MobileSAM: codificador de imagen y decodificador de mascara separados) y segmentacion de objeto saliente sin prompt (U2-Net-P).
- Inpainting de regiones enmascaradas (LaMa).
- Deteccion de rostros (YuNet) y reconocimiento/embedding facial (SFace).
- Evaluacion de calidad de imagen facial, util para descartar fotos borrosas o deficientemente expuestas (eDifFIQA-Tiny).
- Deteccion de objetos generica cuantizada a int8 (YOLOX).
- Extraccion de caracteristicas locales y matching entre imagenes (DISK + LightGlue).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo linguistico.

## Casos de uso

- Organizacion automatica de una fototeca en Windows: LinTabSort combina deteccion facial (YuNet), embeddings (SFace) y agrupacion por persona para etiquetar y separar carpetas por individuo sin subir imagenes a la nube.
- Descarte de fotos defectuosas en lote: eDifFIQA-Tiny puntua la calidad facial y permite filtrar tomas desenfocadas o mal expuestas antes de archivarlas.
- Reencuadre y recorte inteligente: U2-Net-P o MobileSAM generan la mascara del sujeto principal, que se usa para recortes centrados en el sujeto o para fondos virtuales.
- Restauracion de escaneos antiguos: Real-ESRGAN x4v3 amplia resolucion y SCUNet reduce ruido de compresion o grano, en cadena sobre el mismo pipeline de imagen.
- Recuperacion de fotos danadas: LaMa rellena rayones, marcas de agua o regiones enmascaradas por el usuario sobre la imagen original.
- Colorizacion de archivo historico: DDColor convierte fotografias en blanco y negro a color como paso previo a la revision manual.
- Analisis de expresion para investigacion o prototipos de UX: Face Mesh + Blendshapes permiten medir apertura de ojos, sonrisa o cejas fotograma a fotograma en local.
- Estimacion de profundidad para efectos de desenfoque o parallax: Depth Anything V2 Small genera mapas de profundidad relativa que alimentan un efecto bokeh sintetico en el editor.
- Deduplicacion y emparejamiento de imagenes: DISK + LightGlue permiten verificar si dos fotos con encuadres distintos muestran la misma escena, util para detectar duplicados con recorte o rotacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de PSNR, mIoU, latencia ni comparativas numericas para ninguno de los archivos alojados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. Los modelos son ligeros por diseno (MobileSAM, U2-Net-P, YuNet, SFace, Depth Anything V2 Small, eDifFIQA-Tiny), por lo que el conjunto cabe holgadamente en GPUs de consumo; los de mayor coste son Real-ESRGAN x4v3 y SCUNet sobre imagenes de alta resolucion, cuyo consumo escala con el tamano de entrada.
- GPU recomendadas: cualquier GPU con soporte DirectML en Windows (la aplicacion usa ese backend) o CUDA si se ejecuta via ONNX Runtime con GPU. No se documentan modelos concretos de A100/H100 porque el caso de uso es de escritorio.
- Cabe en GPU de consumo: si, el diseno apunta a equipos de usuario final; no se publican requisitos minimos explicitos.
- Nota critica de despliegue: SCUNet se ejecuta solo en CPU en LinTabSort, porque provoca un fallo de violacion de acceso nativo en el proveedor de ejecucion DirectML, reproducido con dos versiones de DirectML y cuatro variantes de opciones de sesion.
- Opciones de despliegue: ONNX Runtime (CPU y DirectML), con posibilidad de CUDA o TensorRT EP; no aplican vLLM, llama.cpp, Ollama ni TGI al no ser modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cruxan/lintabsort-aidan | Paquete ONNX de vision (17 ficheros) | no disponible | no aplica | mixed-per-file (MIT, Apache-2.0, CC-BY-4.0) | Hugging Face, 3,1 GB |
| onnx-community/depth-anything-v2-small | Profundidad monocular | no disponible en la informacion | no aplica | Apache-2.0 | Hugging Face |
| facefusion/models-3.0.0 | Coleccion ONNX (incluye DDColor) | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| opencv/opencv_zoo | Coleccion ONNX (YuNet, SFace, LaMa, eDifFIQA) | no disponible | no aplica | mixta por modelo (MIT, Apache-2.0, CC-BY-4.0) | GitHub y Hugging Face |

La comparacion relevante no es de rendimiento sino de empaquetado: frente a las colecciones upstream, este repositorio congela versiones concretas y garantiza disponibilidad, a costa de mezclar licencias en un unico artefacto.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: no debe citarse como trabajo original ni atribuirse a cruxan la autoria de la arquitectura o los pesos.
- La licencia agregada es `mixed-per-file`; el uso comercial del paquete completo exige revisar cada fichero. En particular, eDifFIQA-Tiny es CC-BY-4.0 y requiere atribucion, y la variante Base de Depth Anything V2 (CC-BY-NC-4.0) queda deliberadamente fuera del espejo.
- `scunet_color_real_psnr.onnx` necesita su fichero `.onnx.data` en la misma ruta; copiar solo el `.onnx` produce un fallo de carga.
- SCUNet no es fiable con el proveedor DirectML: usar CPU o validar el backend antes de desplegar.
- YOLOX esta cuantizado a int8, con la perdida de precision habitual en esa modalidad.
- Los modelos faciales (MediaPipe, SFace, eDifFIQA) procesan datos biometricos; su uso en produccion exige base legal conforme al RGPD y evaluacion de impacto, y no deben emplearse para identificacion encubierta.
- Riesgo de sesgo en los modelos faciales y de reconocimiento: el rendimiento puede degradarse en tonos de piel, edades o condiciones de iluminacion subrepresentados en los datasets originales.
- Sin capacidades de texto, razonamiento ni agentes: cualquier expectativa en ese sentido es un error de catalogacion.
- No hay garantia de mantenimiento ni de actualizacion de los pesos; el repositorio depende de que el autor mantenga el espejo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cruxan/lintabsort-aidan
- Aplicacion LinTabSort: https://github.com/cruxan/LinTabSort
- AdaIN (naoto0804/pytorch-AdaIN): https://github.com/naoto0804/pytorch-AdaIN
- ailia-models (conversion ONNX de AdaIN): https://github.com/axinc-ai/ailia-models
- MediaPipe: https://github.com/google-ai-edge/mediapipe
- PINTO_model_zoo: https://github.com/PINTO0309/PINTO_model_zoo
- py-feat/mp_blendshapes: https://huggingface.co/py-feat/mp_blendshapes
- py-feat: https://github.com/cosanlab/py-feat
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Heliosoph/realesrgan-onnx: https://huggingface.co/Heliosoph/realesrgan-onnx
- DDColor: https://github.com/piddnad/DDColor
- facefusion/models-3.0.0: https://huggingface.co/facefusion/models-3.0.0
- SCUNet: https://github.com/cszn/SCUNet
- Heliosoph/scunet-onnx: https://huggingface.co/Heliosoph/scunet-onnx
- Depth Anything V2: https://github.com/DepthAnything/Depth-Anything-V2
- onnx-community/depth-anything-v2-small: https://huggingface.co/onnx-community/depth-anything-v2-small
- MobileSAM: https://github.com/ChaoningZhang/MobileSAM
- Acly/MobileSAM: https://huggingface.co/Acly/MobileSAM
- U-2-Net: https://github.com/xuebinqin/U-2-Net
- martintomov/comfy: https://huggingface.co/martintomov/comfy
- LaMa: https://github.com/advimman/lama
- opencv/inpainting_lama: https://huggingface.co/opencv/inpainting_lama
- OpenCV Zoo: https://github.com/opencv/opencv_zoo
- YOLOX: https://github.com/Megvii-BaseDetection/YOLOX
- eDifFIQA: https://github.com/LSIbabnikz/eDifFIQA
