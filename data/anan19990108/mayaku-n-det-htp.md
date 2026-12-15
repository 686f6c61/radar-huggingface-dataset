# anan19990108/mayaku-n-det-htp

## Resumen

Mayaku Nano Detection (HTP) es un modelo de deteccion de objetos desarrollado por el usuario anan19990108, derivado del checkpoint `mayaku-n-det.pth` del zoo de modelos Datamarkin Mayaku (revision 2026-11-03). El modelo detecta 365 categorias del conjunto Objects365 a partir de una entrada RGB de 640 x 640 pixeles, y se distribuye empaquetado en multiples formatos pensados para despliegue en el borde: ONNX FP32, TFLite FP16, TFLite INT8 y un contexto QNN compilado para el HTP (Hexagon Tensor Processor) de Qualcomm.

Su relevancia radica en que ofrece un pipeline de deteccion listo para produccion en dispositivos con aceleracion NPU de Qualcomm (QCS8550, HTP v73), con artefactos cuantizados en W8A8 y mediciones de latencia publicadas. El preprocesado y el NMS se ejecutan en el host, no dentro del grafo del modelo. El paquete incluye ejemplos de inferencia en ONNX Runtime CPU, Linux TFLite INT8 y Android.

No se dispone de datos sobre arquitectura interna, numero de parametros ni longitud de contexto, ya que se trata de un modelo de vision por computador y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de deteccion de objetos; arquitectura interna no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen 640 x 640 RGB) |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (TFLite), W8A8 INT8 (TFLite) |
| Idiomas soportados | en (etiquetas de clase en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, QNN context binary (`.bin`) |
| Entrada | Imagen RGB 640 x 640 |
| Clases detectadas | 365 categorias de Objects365 |
| Tamano de artefactos | ONNX FP32: 21,10 MB; TFLite FP16: 10,59 MB; QNN context: 11,84 MB; TFLite INT8: 5,74 MB |
| Pipeline | object-detection |
| Preprocesado y NMS | En el host (no embebidos en el grafo) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (no se indica si es una CNN, un detector basado en transformer o una arquitectura hibrida). El checkpoint original es `mayaku-n-det.pth`, procedente del zoo de modelos Datamarkin Mayaku, revision 2026-11-03, bajo licencia Apache-2.0. El autor del paquete Hugging Face ha realizado la conversion y cuantizacion a los formatos ONNX, TFLite y QNN, pero no se documentan detalles sobre el dataset de entrenamiento, el numero de imagenes, el proceso de anotacion ni si hubo tecnicas de aumento de datos o destilacion.

La innovacion tecnica destacable de este paquete es la cadena de despliegue en el borde: se proporciona un contexto QNN compilado especificamente para el HTP v73 de Qualcomm (QCS8550) con QAIRT 2.47, junto con una build TFLite INT8 W8A8 para Linux aarch64 que requiere el delegado QNN de TFLite C 2.11.1. El modelo TFLite de referencia usa pesos FP16 con entradas y salidas FP32, y necesita el delegado QNN correspondiente para ejecutarse en el HTP. El repositorio incluye manifiesto SHA256SUMS y archivo de verificacion en `evaluation/results.json`.

## Capacidades

- Deteccion de objetos en 365 categorias del conjunto Objects365 sobre imagenes RGB de 640 x 640.
- Inferencia en CPU mediante ONNX Runtime (build FP32).
- Inferencia acelerada en NPU Qualcomm HTP v73 (QCS8550) mediante QNN context o TFLite con delegado QNN.
- Ejecucion en Linux aarch64 (build TFLite INT8) y en Android (ejemplos flotantes).
- Salida de cajas delimitadoras, puntuaciones de confianza e identificadores de clase (el ejemplo ONNX escribe `detections.json`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni procesamiento de audio.
- No es un modelo multimodal ni de lenguaje; su unica modalidad de entrada es imagen y su salida son detecciones.

## Casos de uso

- Vigilancia y analitica de video en el borde: el modelo puede ejecutarse en dispositivos con SoC Qualcomm QCS8550 para detectar objetos en tiempo real sin enviar video a la nube, gracias a su contexto QNN compilado para el HTP v73 y a una latencia p50 de 2,747 ms en la build INT8.
- Automocion y robots moviles: la deteccion de 365 categorias de Objects365 permite reconocer una amplia variedad de objetos del entorno (vehiculos, mobiliario urbano, personas, senalizacion) en plataformas embebidas con presupuesto de computo limitado.
- Aplicaciones Android de realidad aumentada o asistencia visual: los ejemplos flotantes para Android permiten integrar la deteccion en apps moviles usando el delegado QNN para descargar el calculo en la NPU.
- Control de calidad industrial: el modelo puede inspeccionar lineas de produccion y detectar piezas o defectos pertenecientes a las categorias de Objects365, ejecutandose en Linux aarch64 con la build TFLite INT8 de 5,74 MB.
- Sistemas de conteo y analitica de aforo: al detectar personas y vehiculos con cajas y puntuaciones, puede alimentar pipelines de conteo en camaras fijas con procesamiento local.
- Prototipado rapido en CPU: la build ONNX FP32 de 21,10 MB permite validar el pipeline completo (preprocesado, inferencia, NMS en host) en un portatil antes de desplegar en hardware Qualcomm.
- Clasificacion y filtrado previo en pipelines de vision: el modelo puede actuar como etapa de deteccion para recortar regiones de interes que alimenten modelos mas especializados, reduciendo el coste computacional global.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un subconjunto de 100 imagenes de COCO val2017, evaluando las 69 clases compartidas con Objects365, con la build TFLite INT8 en Linux HTP (10 warmups):

| Build | AP | AP50 | AP75 | Invoke p50 (ms) | Invoke p95 (ms) |
|---|---|---|---|---|---|
| Baseline flotante | 0,3667 | 0,5022 | 0,3877 | 4,217 | 4,330 |
| Full INT8 | 0,3710 | 0,5137 | 0,3914 | 2,747 | 2,935 |

La cuantizacion INT8 no solo reduce el tamano del artefacto (de 10,59 MB a 5,74 MB) sino que mejora ligeramente las metricas de precision y reduce la latencia de invocacion en aproximadamente un 35 % en p50. Las mediciones completas, incluyendo las rutas ONNX flotante y nativa, estan archivadas en `evaluation/results.json` del repositorio. No se han publicado resultados de benchmarks adicionales (por ejemplo, mAP sobre el conjunto completo de Objects365) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: no se especifica un requisito de VRAM porque el modelo esta orientado a CPU y NPU. Los artefactos ocupan entre 5,74 MB (TFLite INT8) y 21,10 MB (ONNX FP32), por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no aplica; el modelo no esta pensado para GPU de escritorio. El objetivo es el HTP de Qualcomm (QCS8550, HTP v73) y CPU.
- Consumer GPU: no procede; el modelo cabe en cualquier dispositivo con unos pocos cientos de MB de RAM libre, incluidos moviles y placas embebidas.
- Opciones de despliegue: ONNX Runtime (CPU), TFLite C 2.11.1 con delegado QNN (Linux aarch64), QAIRT 2.47 con contexto QNN (Android, QCS8550), y ejemplos para Android.
- Latencia y throughput: en Linux HTP con la build INT8, p50 de 2,747 ms y p95 de 2,935 ms por invocacion (10 warmups, 100 imagenes). En la build flotante, p50 de 4,217 ms y p95 de 4,330 ms. No se publica throughput agregado ni latencias para ONNX CPU.
- Dependencias: el contexto QNN esta compilado para QAIRT 2.47 y HTP v73; la build TFLite INT8 requiere TFLite C 2.11.1 con delegado QNN y Linux aarch64. El ejemplo ONNX funciona en CPU con ONNX Runtime.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El autor no publica comparativas frente a otros detectores (por ejemplo, variantes de YOLO o DETR) ni se dispone de metricas de esos modelos en el mismo subconjunto de evaluacion. Por tanto, la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mayaku Nano Detection (HTP) | no disponible | no aplica (imagen 640 x 640) | AP 0,3710 / AP50 0,5137 en subconjunto de 100 imagenes (INT8, HTP) | Apache-2.0 | Hugging Face, ONNX/TFLite/QNN |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documenta la arquitectura interna ni el proceso de entrenamiento, lo que dificulta evaluar sesgos y comportamiento fuera de distribucion.
- Las metricas publicadas corresponden a un subconjunto de 100 imagenes de COCO val2017 y a 69 clases compartidas con Objects365; no hay evaluacion sobre el conjunto completo de Objects365 ni sobre datos propios del usuario.
- El modelo esta entrenado para las 365 categorias de Objects365; no detecta clases fuera de ese vocabulario.
- El preprocesado y el NMS se ejecutan en el host, por lo que el rendimiento extremo a extremo depende tambien de esas etapas y no solo de la latencia de invocacion publicada.
- El contexto QNN esta compilado especificamente para QCS8550 con HTP v73 y QAIRT 2.47; no es portable a otras versiones de QAIRT ni a otros SoC sin recompilacion.
- La build TFLite INT8 requiere TFLite C 2.11.1 con delegado QNN y Linux aarch64; fuera de ese entorno hay que usar la build flotante o el ONNX.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio incluye un archivo NOTICE y THIRD_PARTY_LICENSES.txt que conviene revisar por obligaciones de atribucion.
- El checkpoint original (`mayaku-n-det.pth`) no estaba disponible en descarga directa en el momento de la verificacion segun la model card; la procedencia se documenta mediante SHA-256 en `evaluation/results.json`.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existen falsos positivos y falsos negativos propios de cualquier detector; no se publican curvas precision-recall por clase.
- El modelo solo soporta etiquetas en ingles (`en`) y no procesa texto ni otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/mayaku-n-det-htp
- Repositorio de artefactos (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/mayaku-n-det-htp-onnx-tflite-qnn
- Checkpoint upstream (Datamarkin Mayaku model zoo): https://github.com/emrahnazif/mayaku#models
- Resultados de evaluacion archivados: https://huggingface.co/anan19990108/mayaku-n-det-htp-onnx-tflite-qnn/blob/05ea60ad7433b752ed7963f5e1ea756266ce9b01/README.md
- Licencia: https://huggingface.co/anan19990108/mayaku-n-det-htp-onnx-tflite-qnn/blob/main/LICENSE
- Aviso legal: https://huggingface.co/anan19990108/mayaku-n-det-htp-onnx-tflite-qnn/blob/main/NOTICE
- Licencias de terceros: https://huggingface.co/anan19990108/mayaku-n-det-htp-onnx-tflite-qnn/blob/main/THIRD_PARTY_LICENSES.txt
