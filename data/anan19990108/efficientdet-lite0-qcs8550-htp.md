# anan19990108/efficientdet-lite0-qcs8550-htp

## Resumen

EfficientDet-Lite0 320 es un modelo de deteccion de objetos en imagenes desarrollado originalmente por Google dentro de la familia EfficientDet y empaquetado por el usuario anan19990108 en tres formatos: ONNX, TFLite y un contexto nativo QNN para el Neural Processing Unit (HTP) del SoC Qualcomm QCS8550. El modelo opera sobre entradas de 320 × 320 pixeles y detecta las 80 categorias de COCO, ejecutando el preprocesado de imagen, la decodificacion de cajas y la supresion de no maximos (NMS) en el host.

La relevancia de este paquete es su orientacion a edge AI: permite desplegar deteccion de objetos en dispositivos Android con aceleracion HTP mediante el QAIRT de Qualcomm (version 2.47), con pesos de apenas 4,56 MB en TFLite y 13,53 MB en ONNX. El modelo base EfficientDet-Lite0 es una arquitectura convolutional (EfficientNet-Lite0 como backbone con un biFPN y cabeceras de deteccion) disenada para inferencia de baja latencia en dispositivos con recursos limitados.

El paquete incluye scripts de inferencia, configuracion de entrada/salida, sumas SHA256 y mediciones de evaluacion sobre COCO val2017, lo que facilita su integracion en pipelines de vision por computador en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-Lite0 (backbone EfficientNet-Lite0 + biFPN + cabeceras de deteccion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 320 × 320 pixeles) |
| Tipos de cuantizacion | no disponible (los pesos liberados son los del checkpoint original en TFLite, ONNX y contexto QNN) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (4,56 MB), ONNX (13,53 MB), QNN context (9,45 MB) |

## Arquitectura y entrenamiento

EfficientDet-Lite0 es un detector de objetos de una etapa basado en EfficientNet-Lite0 como red troncal, seguido de un feature pyramid network bidireccional (biFPN) y cabeceras de clasificacion y regresion de cajas. El modelo original fue entrenado por Google sobre el dataset COCO y distribuido en formato TFLite; este paquete toma el checkpoint `1.tflite` de la version `lite0-detection-default` de Kaggle Models (revision 1) como fuente.

La innovacion principal del empaquetado es la exportacion a tres runtimes: ONNX Runtime CPU, TFLite CPU y un contexto nativo QNN compilado para el HTP v73 del QCS8550 con QAIRT 2.47. El preprocesado de imagen, la decodificacion de cajas y la NMS se ejecutan en el host, mientras que la red neuronal se ejecuta en el acelerador. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste fino adicionales.

## Capacidades

- Deteccion de objetos en imagenes para las 80 categorias de COCO.
- Entrada fija de 320 × 320 pixeles.
- Salida con identificadores de categoria COCO, puntuaciones de confianza y cajas en formato `[x, y, width, height]` sobre la imagen original.
- Ejecucion en CPU (ONNX Runtime y TFLite) y en HTP del QCS8550 mediante delegado QNN o contexto nativo.
- Script de inferencia de ejemplo (`examples/infer.py`) con seleccion de runtime por linea de comandos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas.

## Casos de uso

- Deteccion de objetos en tiempo real en dispositivos Android con QCS8550: el modelo se ejecuta en el HTP con latencias de red p50 de 3,1-3,4 ms, adecuado para camaras de vigilancia, robots moviles o aplicaciones de realidad aumentada que necesitan inferencia local sin nube.
- Analisis de video en el borde: al procesar fotogramas de 320 × 320 en el acelerador, se puede integrar en pipelines de conteo de personas, deteccion de vehiculos o control de aforo en entornos con conectividad limitada.
- Automatizacion industrial y control de calidad: deteccion de piezas o defectos visuales en lineas de produccion donde se requiere baja latencia y no se puede enviar imagen a un servidor externo.
- Sistemas de asistencia a la conduccion o robotica de bajo coste: deteccion de peatones, senales y obstaculos en plataformas embebidas con SoC Qualcomm, aprovechando el contexto QNN precompilado para reducir el tiempo de arranque.
- Prototipado rapido en CPU: el archivo ONNX de 13,53 MB permite validar el pipeline de deteccion en un portatil con ONNX Runtime CPU antes de portar la inferencia al HTP, gracias a la coincidencia de salidas entre runtimes.
- Aplicaciones moviles de accesibilidad: identificacion de objetos cotidianos para usuarios con discapacidad visual en telefonos o dispositivos Android, con inferencia local que preserva la privacidad de las imagenes.

## Benchmarks y rendimiento

| Runtime | Imagenes | AP / AP50 |
|---|---|---|
| TFLite CPU original de TensorFlow, NMS integrada | 5.000 | 0,260 / 0,421 |
| ONNX CPU liberado | 5.000 | 0,262 / 0,423 |
| TFLite + delegado QNN, HTP | 100 | 0,296 / 0,468 |
| ONNX Runtime + QNN EP, HTP | 100 | 0,308 / 0,472 |
| Contexto nativo QNN, HTP | 100 | 0,308 / 0,472 |

Las 100 imagenes del subconjunto HTP corresponden a los primeros 100 identificadores de imagen de COCO val2017. La latencia de red en Android HTP fue de 3,387 / 11,504 ms (p50 / p95) para `Invoke` de TFLite con un calentamiento por inicializacion, y de 3,131 / 3,439 ms para `Session.Run` de ONNX tras 10 calentamientos. La estimacion del log nativo es provisional.

## Requisitos de hardware

- VRAM/hardware: el modelo es de vision y no requiere GPU dedicada; los archivos pesan entre 4,56 MB (TFLite) y 13,53 MB (ONNX), por lo que cabe en memoria de cualquier dispositivo movil.
- GPU recomendadas: no aplica; el objetivo es CPU o el HTP del QCS8550 (HTP v73) con QAIRT 2.47.
- Cabe en consumer GPU: si, aunque no es su escenario principal; puede ejecutarse en CPU en portatiles y en GPU via ONNX Runtime si se configura el proveedor CUDA.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), TFLite con delegado QNN, y contexto nativo QNN sobre Android.
- Latencia y throughput estimados: p50 de 3,1-3,4 ms y p95 de 3,4-11,5 ms en HTP segun runtime y calentamiento; no se proporcionan cifras de throughput para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientDet-Lite0 320 (este paquete) | no disponible | 320 × 320 | no aplica | Apache-2.0 | Hugging Face, Kaggle Models |
| EfficientDet-Lite1 | no disponible | 320 × 320 (variante lite) | no aplica | Apache-2.0 | Kaggle Models |
| EfficientDet-Lite2 | no disponible | 448 × 448 | no aplica | Apache-2.0 | Kaggle Models |
| SSD MobileNet V2 | no disponible | 300 × 300 | no aplica | Apache-2.0 | TensorFlow Model Zoo |

No se han publicado en la informacion disponible datos comparativos de rendimiento entre estas alternativas; las cifras de AP/AP50 de la tabla de benchmarks corresponden unicamente a este paquete.

## Limitaciones y advertencias

- El modelo esta entrenado sobre COCO y solo detecta las 80 categorias de ese dataset; no generaliza a clases fuera de ese conjunto.
- La resolucion de entrada fija de 320 × 320 limita la deteccion de objetos pequenos o muy alejados.
- El contexto QNN esta compilado especificamente para el HTP v73 del QCS8550 con QAIRT 2.47; no es portable a otros SoC ni a versiones distintas del runtime sin recompilacion.
- La evaluacion en HTP se realizo sobre solo 100 imagenes, por lo que las cifras de AP tienen mayor incertidumbre que las de CPU (5.000 imagenes).
- La estimacion de latencia del log nativo es provisional segun el propio autor.
- El preprocesado, la decodificacion de cajas y la NMS se ejecutan en el host, lo que anade coste de CPU no incluido en las latencias de red reportadas.
- Riesgo de falsos positivos y falsos negativos inherente a un detector de una etapa con backbone lite; se recomienda umbral de confianza ajustado por caso de uso.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento mas alla de lo publicado para COCO.
- La licencia Apache-2.0 permite uso comercial, pero se deben conservar los avisos de licencia y NOTICE del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/efficientdet-lite0-qcs8550-htp
- Repositorio del paquete (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/efficientdet-lite0-htp-onnx-tflite-qnn
- Checkpoint original en Kaggle Models: https://www.kaggle.com/models/tensorflow/efficientdet/TfLite/lite0-detection-default/1
- Configuracion de entrada/salida y postprocesado: https://huggingface.co/anan19990108/efficientdet-lite0-htp-onnx-tflite-qnn/blob/main/config.json
- Mediciones completas: https://huggingface.co/anan19990108/efficientdet-lite0-htp-onnx-tflite-qnn/blob/main/evaluation/results.json
- Sumas SHA256: https://huggingface.co/anan19990108/efficientdet-lite0-htp-onnx-tflite-qnn/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/anan19990108/efficientdet-lite0-htp-onnx-tflite-qnn/blob/main/LICENSE
- NOTICE: https://huggingface.co/anan19990108/efficientdet-lite0-htp-onnx-tflite-qnn/blob/main/NOTICE
