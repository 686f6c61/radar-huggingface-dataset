# Intel/license-plate-recognition

## Resumen

License Plate Recognition es un pipeline de vision por computador publicado por Intel en Hugging Face bajo el identificador `Intel/license-plate-recognition`. No es un modelo generativo de lenguaje, sino una solucion de analitica de video (categoria Metro Analytics) que combina dos modelos especializados: un detector YOLOv8 ajustado para localizar matriculas como cajas orientadas y un reconocedor OCR PaddleOCR PP-OCRv4 que transcribe el texto de cada region recortada. El conjunto se distribuye en formato OpenVINO IR (FP32) y esta pensado para ejecutarse sobre CPU, GPU o NPU de Intel mediante el framework DLStreamer y GStreamer.

El pipeline resuelve un problema concreto de vision industrial: detectar y leer matriculas de vehiculos en flujos de video en tiempo real, devolviendo la cadena de texto reconocida como metadatos `GstAnalytics` asociados a cada deteccion. Es relevante ahora porque Intel lo integra en su stack Edge AI (OpenVINO 2026 y DLStreamer 2026.0+), que auto-deriva el decodificador CTC del reconocedor PaddleOCR sin necesidad de ficheros `model-proc` externos, lo que simplifica el despliegue en entornos de borde.

El repositorio tiene un tamano declarado de 0.0 GB (los pesos se descargan mediante un script `export_and_quantize.sh` desde el proyecto Intel Edge AI Resources), 159 descargas y 12 likes en el momento de la consulta. La licencia es MIT y el idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector YOLOv8 (deteccion de objetos con cajas orientadas) + reconocedor PaddleOCR PP-OCRv4 (modelo de secuencia CTC) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen/video) |
| Tipos de cuantizacion | FP32 (se distribuye sin cuantizar; el script de descarga no realiza cuantizacion) |
| Idiomas soportados | en (el reconocedor PP-OCRv4 es multilingue segun PaddleOCR, pero la model card declara solo ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`); modelos fuente en PyTorch (Ultralytics YOLOv8) y PaddlePaddle (PP-OCRv4) |
| Framework de inferencia | OpenVINO |
| Hardware soportado | CPU, GPU, NPU |
| Libreria | openvino |
| Pipeline tag | object-detection |

## Arquitectura y entrenamiento

El sistema se compone de dos modelos encadenados. El primero es `yolov8_license_plate_detector`, un YOLOv8 (variante `yolov8n_retrained`) ajustado para localizar matriculas como cajas delimitadoras orientadas; devuelve una caja por matricula. El segundo es `ch_PP-OCRv4_rec_infer`, el reconocedor de texto multilingue de PaddleOCR PP-OCRv4, que actua como clasificador aguas abajo sobre la region recortada de cada matricula y convierte el recorte en una cadena de texto. La salida se adjunta como metadatos de inferencia (`GstAnalytics.ClsMtd` con relacion `CONTAIN` respecto a la deteccion) sobre el fotograma.

La model card no proporciona detalles sobre el numero de tokens, composicion del dataset de entrenamiento ni si hubo RLHF o DPO (no aplica, al no ser un modelo de lenguaje). Si se indica que el detector incluido fue entrenado principalmente con matriculas europeas y estadounidenses, y que para otras regiones es necesario reentrenar el detector YOLOv8 con un dataset representativo. La integracion con DLStreamer 2026.0+ auto-deriva el decodificador CTC del reconocedor PaddleOCR, de modo que no se requiere un `model-proc` externo para el ejemplo incluido; para otras variantes de PaddleOCR o conjuntos de caracteres no latinos hay que suministrar un `model-proc` personalizado con el diccionario de caracteres correspondiente.

## Capacidades

- Deteccion de matriculas de vehiculos en flujos de video mediante cajas delimitadoras orientadas (YOLOv8).
- Reconocimiento optico de caracteres (OCR) sobre cada region de matricula detectada, con transcripcion a cadena de texto.
- Ejecucion como pipeline de GStreamer/DLStreamer con los elementos `gvadetect` (deteccion) y `gvaclassify` (OCR).
- Adjuncion de la cadena reconocida como metadatos `GstAnalytics` sobre el fotograma, accesibles mediante una sonda de buffer.
- Soporte de aceleracion por hardware en CPU, GPU y NPU de Intel a traves de OpenVINO.
- Salida de video anotado con marca de agua (`gvawatermark`) y multiplexado a H.264 (OpenH264).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multimodales generativas.

## Casos de uso

- Peajes y control de acceso: lectura automatica de matriculas en puertas, garajes y accesos de parking; el pipeline detecta la matricula y transcribe el texto en tiempo real sobre el flujo de video, lo que permite abrir barreras o registrar entradas sin intervencion humana.
- Busqueda de vehiculos y forense: indexacion de las matriculas observadas en una estacion para consultas de investigacion posteriores; la cadena reconocida se adjunta como metadato por fotograma y puede persistirse en una base de datos.
- Monitorizacion de flotas y autobuses: correlacion de matriculas detectadas con horarios operativos para verificar que los vehiculos cumplen sus rutas.
- Analitica de trafico en el borde: despliegue en dispositivos Intel con NPU o GPU integrada para contar y clasificar vehiculos por matricula en camaras de calle, aprovechando la ejecucion en OpenVINO sin depender de la nube.
- Control de aparcamiento y ocupacion: identificacion de vehiculos en parkings para calcular tiempos de estancia y ocupacion por matricula.
- Integracion en pipelines de videovigilancia existentes: al construirse sobre GStreamer y DLStreamer, el pipeline se inserta en cadenas `decodebin3 ! gvadetect ! gvaclassify ! gvawatermark` ya desplegadas en entornos de borde de Intel.
- Pruebas de concepto de analitica de video: el script `export_and_quantize.sh` descarga el video de ejemplo `ParkingVideo.mp4` y los modelos, lo que permite validar el pipeline completo en local con `python3 dlstreamer_sample.py`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible en la model card; los modelos se distribuyen en FP32 y el detector es la variante `yolov8n` (la mas ligera de la familia YOLOv8), pero no se indica el consumo de memoria.
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte para CPU, GPU y NPU, lo que en la practica corresponde a hardware Intel con OpenVINO (GPU integrada o Arc, NPU de Intel Core Ultra).
- Cabe en GPU de consumo: si, al ejecutarse en CPU, GPU integrada o NPU de Intel mediante OpenVINO, aunque no se detallan requisitos minimos.
- Opciones de despliegue: OpenVINO (runtime), DLStreamer 2026.0+ sobre GStreamer, Python 3.11+ con bindings de GStreamer; el ejemplo se ejecuta con `python3 dlstreamer_sample.py`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Intel/license-plate-recognition | Pipeline deteccion + OCR (YOLOv8 + PP-OCRv4) | no disponible | no aplica | MIT | Hugging Face (OpenVINO IR) |
| YOLOv8 (Ultralytics) | Detector de objetos generico | no disponible en esta ficha | no aplica | AGPL-3.0 / comercial Ultralytics | Repositorio Ultralytics |
| PaddleOCR PP-OCRv4 | Reconocedor OCR | no disponible en esta ficha | no aplica | Apache 2.0 (PaddleOCR) | Repositorio PaddlePaddle |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; la comparativa se limita a tipo de tarea, licencia y disponibilidad.

## Limitaciones y advertencias

- La precision del detector depende de la distribucion regional de los datos de entrenamiento: el detector incluido se entreno principalmente con matriculas europeas y estadounidenses; para otras regiones hay que reentrenar el YOLOv8 con un dataset representativo.
- El reconocedor PP-OCRv4 es un modelo de secuencia CTC; para variantes distintas o conjuntos de caracteres no latinos es necesario suministrar un `model-proc` personalizado con el diccionario de caracteres correspondiente.
- Los modelos se distribuyen en FP32 sin cuantizar; no se ofrecen variantes cuantizadas en el repositorio, lo que puede afectar al rendimiento en hardware limitado.
- La model card declara unicamente el idioma ingles, aunque el reconocedor PP-OCRv4 de PaddleOCR es multilingue; el soporte real de otros idiomas no esta verificado en esta ficha.
- Requiere el stack OpenVINO 2026 y DLStreamer 2026.0+ con sus drivers y dependencias de Python; la validacion previa se realizo con la pila de desarrollo RC1.
- El modulo Python de DLStreamer no esta en `sys.path` por defecto, por lo que hay que exportar `PYTHONPATH` manualmente.
- No se proporcionan datos de benchmarks, latencia ni consumo de memoria, por lo que no es posible evaluar su rendimiento en produccion a partir de la informacion disponible.
- La licencia MIT del repositorio no exime de revisar las licencias de los modelos fuente subyacentes (Ultralytics YOLOv8 y PaddleOCR) antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/license-plate-recognition
- Script de descarga y exportacion: https://huggingface.co/Intel/license-plate-recognition/resolve/main/export_and_quantize.sh
- Intel Edge AI Resources (detector YOLOv8 de matriculas): https://github.com/open-edge-platform/edge-ai-resources
- PaddleOCR (PP-OCRv4): https://github.com/PaddlePaddle/PaddleOCR
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Referencia de `model_proc` de DLStreamer: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/dev_guide/model_proc_file.html
- Ejemplo DLStreamer de reconocimiento de matriculas: https://github.com/open-edge-platform/dlstreamer/blob/main/samples/gstreamer/gst_launch/license_plate_recognition/license_plate_recognition.sh
- Pagina principal de Intel: https://www.intel.com/content/www/us/en/homepage.html
- Centro de descargas de drivers de Intel: https://www.intel.fr/content/www/fr/fr/download-center/home.html
