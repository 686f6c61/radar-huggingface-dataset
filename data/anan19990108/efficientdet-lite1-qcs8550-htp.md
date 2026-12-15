# anan19990108/efficientdet-lite1-qcs8550-htp

## Resumen

EfficientDet-Lite1 384 es un modelo de deteccion de objetos derivado del checkpoint oficial `1.tflite` de EfficientDet-Lite1 (familia EfficientDet de Google Research, publicada bajo licencia Apache-2.0). El autor del repositorio, `anan19990108`, lo redistribuye en tres formatos: ONNX (17,85 MB), TFLite (6,08 MB) y un contexto QNN compilado (12,20 MB) especifico para el HTP v73 del SoC Qualcomm QCS8550 con QAIRT 2.47.

El modelo detecta las 80 categorias de COCO sobre imagenes de 384 x 384 pixeles. El preprocesado de imagen, la decodificacion de cajas y la supresion de no maximos (NMS) se ejecutan en el host, no dentro del grafo acelerado. Su relevancia practica radica en que ofrece un pipeline reproducible y verificado (con hashes SHA-256 y resultados medidos) para desplegar deteccion en tiempo real en hardware edge Android con aceleracion NPU/HTP.

No es un modelo de lenguaje ni un transformer generativo: es un detector convolucional compacto orientado a inferencia en dispositivo, sin capacidades de texto, razonamiento ni generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-Lite1 (detector convolucional con feature pyramid y compound scaling) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 384 x 384) |
| Tipos de cuantizacion | TFLite cuantizado (6,08 MB, precision exacta no disponible); ONNX (17,85 MB); contexto QNN HTP (12,20 MB) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, QNN context (.bin) |

## Arquitectura y entrenamiento

EfficientDet-Lite1 pertenece a la familia EfficientDet, que combina un backbone convolucional tipo EfficientNet con una red de fusion de caracteristicas bidireccional (BiFPN) y cabezas de deteccion ancladas. La variante "Lite1" es la version optimizada para movil dentro de la escala de EfficientDet-Lite, con resolucion de entrada de 384 x 384 pixeles y salida de detecciones sobre las 80 clases de COCO.

Los datos de entrenamiento, el numero de imagenes y el esquema de aumento de datos no estan documentados en la informacion disponible; el modelo se limita a redistribuir el checkpoint oficial de Kaggle (`1.tflite`, revision 1). El aporte tecnico del repositorio no es el entrenamiento, sino la conversion y compilacion a ONNX y a contexto QNN para el HTP v73 del QCS8550, junto con la verificacion de precision y latencia en dispositivo. El preprocesado, la decodificacion de cajas y la NMS permanecen en el host.

## Capacidades

- Deteccion de objetos en imagenes sobre las 80 categorias de COCO (persona, vehiculo, animal, objetos cotidianos, etc.).
- Salida de cajas en coordenadas de la imagen original en formato `[x, y, width, height]`, con categoria COCO y puntuacion de confianza.
- Inferencia en CPU mediante TFLite y ONNX Runtime.
- Inferencia acelerada en NPU/HTP en Android sobre QCS8550 (HTP v73) mediante el delegado QNN de TFLite, el EP QNN de ONNX Runtime o el contexto QNN nativo.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, audio, tool calling ni agentes.

## Casos de uso

- Deteccion en tiempo real en dispositivos Android edge con QCS8550: el contexto QNN compilado se ejecuta en el HTP v73 con latencias p50/p95 de 2,562 / 6,315 ms en TFLite `Invoke` y de 8,104 / 20,739 ms en ONNX `Session.Run`, lo que permite procesar video a alta tasa de fotogramas sin cargar la CPU.
- Vigilancia y analitica de aforo en camaras IP: el modelo detecta personas y vehiculos en 384 x 384 con AP bbox de 0,356 en el subconjunto HTP, suficiente para conteo y presencia en escenas controladas.
- Automatizacion de inventario o control de calidad en linea de produccion: la deteccion de categorias COCO cubre objetos comunes y el formato ONNX permite integrarlo en un pipeline de servidor con ONNX Runtime CPU.
- Prototipado rapido en Raspberry Pi o mini-PC: el TFLite de 6,08 MB se ejecuta en CPU con el ejemplo `examples/infer.py` y requiere pocos recursos de memoria.
- Sistemas de asistencia a la conduccion de bajo coste: deteccion de peatones, vehiculos y senales dentro de las clases COCO sobre hardware empotrado.
- Filtrado previo en pipelines de vision mayores: usar el detector como etapa de regiones de interes antes de un modelo mas pesado (OCR, reconocimiento facial o clasificacion fina), reduciendo el coste computacional.

## Benchmarks y rendimiento

| Runtime y conjunto COCO val2017 | bbox AP | AP50 |
|---|---|---|
| TFLite CPU original, 5.000 imagenes | 0,302 | 0,471 |
| TFLite + delegado QNN HTP, 100 imagenes fijas | 0,347 | 0,539 |
| ONNX Runtime QNN EP HTP, 100 imagenes fijas | 0,356 | 0,544 |
| Contexto QNN nativo HTP, 100 imagenes fijas | 0,356 | 0,544 |

El subconjunto de 100 imagenes HTP corresponde a los primeros 100 IDs de COCO val2017. La latencia p50/p95 en Android HTP fue de 2,562 / 6,315 ms para TFLite `Invoke` (un warmup por inicializacion) y de 8,104 / 20,739 ms para ONNX `Session.Run` (10 warmups). La estimacion del log nativo es provisional.

## Requisitos de hardware

- VRAM/RAM: el TFLite ocupa 6,08 MB, el ONNX 17,85 MB y el contexto QNN 12,20 MB; el consumo de memoria en inferencia es bajo y cabe en cualquier dispositivo edge.
- GPU/NPU recomendadas: Qualcomm QCS8550 con HTP v73 y QAIRT 2.47 para la ruta acelerada; para CPU, cualquier ARM64 o x86 con TFLite u ONNX Runtime.
- Cabe en GPU de consumo y en dispositivos moviles; no requiere GPU dedicada.
- Opciones de despliegue: TFLite (CPU o delegado QNN), ONNX Runtime (CPU o EP QNN), contexto QNN nativo en Android.
- Latencia: p50/p95 de 2,562 / 6,315 ms (TFLite HTP) y 8,104 / 20,739 ms (ONNX HTP) segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Notas |
|---|---|---|---|---|
| EfficientDet-Lite1 384 (este) | no disponible | 384 x 384 | Apache-2.0 | ONNX, TFLite y QNN HTP para QCS8550 |
| EfficientDet-Lite0 | no disponible | 320 x 320 | Apache-2.0 | Mas ligero, menor precision; checkpoint oficial de Kaggle |
| EfficientDet-Lite2 | no disponible | 448 x 448 | Apache-2.0 | Mayor precision y coste; checkpoint oficial de Kaggle |
| YOLOv8n / YOLO11n | no disponible | 640 x 640 | AGPL-3.0 (Ultralytics) | Detector movil popular; licencia mas restrictiva para uso comercial |

Los datos de parametros y precision de los modelos comparables no estan disponibles en la informacion proporcionada; la comparativa se limita a tamano de entrada, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo detecta las 80 clases de COCO; no cubre categorias personalizadas sin reentrenamiento.
- La resolucion de entrada fija de 384 x 384 limita la deteccion de objetos pequenos y lejanos.
- El AP bbox medido (0,302 en CPU sobre 5.000 imagenes; 0,356 en HTP sobre 100 imagenes) es moderado y puede producir falsos positivos y negativos en escenas densas u oclusivas.
- El contexto QNN esta compilado especificamente para QCS8550 HTP v73 y QAIRT 2.47; no es portable a otros SoC ni versiones de QAIRT sin recompilacion.
- El preprocesado, la decodificacion y la NMS se ejecutan en el host, por lo que el rendimiento extremo a extremo depende tambien de la CPU.
- La estimacion de latencia del log nativo es provisional segun el propio autor.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion del NOTICE; el checkpoint upstream de Kaggle tambien es Apache-2.0.
- No hay datos de sesgo ni de robustez frente a dominios distintos de COCO.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anan19990108/efficientdet-lite1-qcs8550-htp
- Repositorio de ficheros (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/efficientdet-lite1-htp-onnx-tflite-qnn
- Checkpoint upstream EfficientDet-Lite1 en Kaggle: https://www.kaggle.com/models/tensorflow/efficientdet/TfLite/lite1-detection-default/1
- Resultados de evaluacion: https://huggingface.co/anan19990108/efficientdet-lite1-htp-onnx-tflite-qnn/blob/665f06f8bae7223df07fc2b80b1c03ad22e56b31/evaluation/results.json
- README detallado con comandos HTP: https://huggingface.co/anan19990108/efficientdet-lite1-htp-onnx-tflite-qnn/blob/665f06f8bae7223df07fc2b80b1c03ad22e56b31/README.md
