# mlboydaisuke/ssdlite320-mobilenetv3-openvino

## Resumen

ssdlite320-mobilenetv3-openvino es un modelo de deteccion de objetos SSDLite con backbone MobileNetV3, exportado en multiples formatos (ONNX, OpenVINO IR y blob precompilado para NPU Intel) por el usuario mlboydaisuke. El modelo base es una version LiteRT/TensorFlow Lite publicada por el mismo autor, y esta variante anade artefactos especificos para la aceleracion en hardware Intel: NPU (Intel AI Boost), GPU integrada y CPU.

El modelo resuelve la deteccion de objetos en tiempo real en dispositivos de borde y portatiles con hardware Intel, con latencias del orden de milisegundos. Su relevancia radica en el ecosistema de despliegue: incluye un blob NPU precompilado que evita la compilacion en tiempo de carga, lo que reduce el arranque a 0,01 s en la NPU del Core Ultra 9 386H.

Es un modelo compacto (el ONNX fp16 pesa unos 14,3 MB) orientado a pipelines de vision embebida. La ficha se centra en los artefactos publicados y en las mediciones de latencia y fidelidad de salida reportadas por el autor; no hay informacion sobre el dataset de entrenamiento original ni sobre las clases del detector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSDLite320 con backbone MobileNetV3 (detector de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 320x320) |
| Tipos de cuantizacion | fp16 (ONNX e IR), fp32 (pesos del IR OpenVINO), blob NPU precompilado |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (opset 17), OpenVINO IR (.xml/.bin), blob NPU Intel (.blob) |

## Arquitectura y entrenamiento

SSDLite es una variante ligera de Single Shot MultiBox Detector que sustituye las convoluciones estandar por convoluciones separables en profundidad, lo que reduce drasticamente el coste computacional. El backbone es MobileNetV3, una red disenada para eficiencia en dispositivos moviles, y la entrada es de 320x320 pixeles. El modelo base es `mlboydaisuke/ssdlite320-mobilenetv3-litert`, una implementacion en TensorFlow Lite; esta variante se obtiene convirtiendo el `.tflite` `ssdlite_mobilenetv3_320_fp16` a ONNX mediante tf2onnx 1.17.0 (opset 17), y de ahi a OpenVINO IR con pesos fp32 y a un blob NPU precompilado con OpenVINO 2026.4.1.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de imagenes, las clases detectadas ni si hubo ajuste fino o destilacion. La unica validacion de fidelidad reportada es la comparacion del ONNX contra el `.tflite` fuente con el interprete LiteRT en CPU: coseno >= 0,9999 en todas las salidas. No se mencionan tecnicas como decodificacion especulativa ni atencion lineal, por tratarse de un detector convolucional.

## Capacidades

- Deteccion de objetos en imagenes de entrada de 320x320 pixeles, con salidas de cajas y puntuaciones de clase.
- Inferencia en NPU Intel (Intel AI Boost), GPU integrada Intel y CPU, ademas de GPU NVIDIA via ONNX Runtime con CUDA EP.
- Despliegue mediante OpenVINO (importacion de blob precompilado o compilacion del IR) y mediante ONNX Runtime con el Execution Provider de OpenVINO.
- Compatibilidad con Qualcomm AI Hub: los mismos archivos ONNX se perfilan en NPU Snapdragon X2 Elite y Galaxy S26.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es exclusivamente un modelo de vision.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad generativa.

## Casos de uso

- Deteccion de objetos en tiempo real en portatiles con Intel Core Ultra: el blob NPU permite inferencias de 1,70 ms sin coste de compilacion, adecuado para aplicaciones de camara en directo con latencia inferior a 2 ms por fotograma.
- Vision embebida en dispositivos de borde con NPU Intel: el modelo cabe en 8,5 MB de blob y se ejecuta en la NPU liberando la CPU para otras tareas del sistema.
- Preprocesado en pipelines de video: deteccion de regiones de interes antes de un modelo mas pesado, aprovechando la GPU integrada (1,13 ms por inferencia) como etapa de filtrado.
- Prototipado rapido en escritorio: el ONNX de 14,3 MB se ejecuta en CPU en 3,06 ms, lo que permite validar un detector en cualquier maquina sin GPU dedicada.
- Despliegue en movil con Qualcomm: los mismos archivos ONNX se perfilan en NPU Snapdragon X2 Elite (0,74 ms) y Galaxy S26 (0,69 ms), lo que facilita portar la deteccion a telefonos de gama alta.
- Automatizacion industrial ligera: conteo o localizacion de objetos en cadenas de montaje con hardware Intel de bajo consumo, donde la latencia de milisegundos y el tamano reducido son criticos.
- Comparacion de rendimiento entre runtimes: el repositorio incluye mediciones de OpenVINO, ONNX Runtime y Qualcomm AI Hub sobre el mismo ONNX, util para elegir backend en un proyecto de vision.

## Benchmarks y rendimiento

El autor publica latencias por procesador y runtime (entrada numpy, salida numpy, mediana de 30 ejecuciones). No hay resultados de benchmarks de precision estandar (COCO mAP, etc.) en la informacion disponible.

| Procesador | Runtime | Archivo | Latencia (ms) | Carga (s) | Verificacion de salida |
|---|---|---|---|---|---|
| Intel AI Boost NPU | OpenVINO 2026.4.1 | blob NPU (import_model) | 1,70 | 0,01 | FAIL: output_6_output, coincidencia argmax 53/54 |
| Intel AI Boost NPU | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | .onnx | 1,65 | 2,45 | FAIL: output_4_output 148/150; output_6_output 53/54 |
| Intel Graphics (iGPU) | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | .onnx | 1,13 | 1,85 | PASS (cos >= 0,9999) |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | .onnx fp16 (no incluido) | 9,14 | 1,17 | FAIL: output_4_output 147/150 |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | .onnx | 3,67 | 1,15 | PASS (cos >= 0,9999) |
| Core Ultra 9 386H CPU | ONNX Runtime 1.31.1, CPU EP | .onnx | 3,06 | 0,06 | referencia |
| Snapdragon X2 Elite NPU | Qualcomm AI Hub, QNN ONNX precompilado | .onnx | 0,74 | 0,34 | no comparado |
| Snapdragon X2 Elite NPU | Qualcomm AI Hub, ONNX Runtime QNN EP | .onnx | 0,74 | 1,27 | no comparado |
| Galaxy S26 NPU | Qualcomm AI Hub, QNN ONNX precompilado | .onnx | 0,69 | 0,15 | no comparado |

La verificacion de salida compara cada resultado contra la salida fp32 en CPU de ONNX Runtime sobre la misma entrada: PASS exige coseno >= 0,99, ausencia de NaN/Inf y coincidencia de top-1 >= 0,99 en puntuaciones de clase. El ONNX contra el `.tflite` fuente obtiene PASS con coseno >= 0,9999.

## Requisitos de hardware

- VRAM/espacio en disco: el ONNX ocupa 14,3 MB; el IR OpenVINO 1,3 MB (.xml) + 13,7 MB (.bin); el blob NPU 8,6 MB. La huella en memoria es minima.
- GPU recomendadas: NPU Intel AI Boost (Core Ultra), GPU integrada Intel, CPU Intel, GPU NVIDIA (RTX 5080 Laptop probada), NPU Qualcomm Snapdragon X2 Elite y Galaxy S26.
- Cabe en cualquier GPU de consumo: el modelo es tan pequeno que la limitacion no es la VRAM sino el soporte del runtime.
- Opciones de despliegue: OpenVINO (import_model del blob o compile_model del IR), ONNX Runtime con OpenVINO EP, ONNX Runtime con CUDA EP, ONNX Runtime con QNN EP, Qualcomm AI Hub.
- Latencia: 0,69-1,70 ms en NPU; 1,13 ms en iGPU Intel; 3,06 ms en CPU Core Ultra 9 386H; 3,67 ms en RTX 5080 Laptop con el ONNX fp32 (9,14 ms con la copia fp16).
- Nota: el blob NPU se compilo con OpenVINO 2026.4.1 y driver NPU 32.0.100.4841; en otra version o driver puede rechazarse la importacion y hay que compilar el IR.

## Comparativa con modelos similares

No se dispone de datos de otros detectores comparables en la informacion proporcionada (por ejemplo, YOLO nano o MobileNet-SSD en sus variantes OpenVINO). La comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ssdlite320-mobilenetv3-openvino | no disponible | imagen 320x320 | BSD-3-Clause | Hugging Face (este repo) |
| Alternativas de deteccion ligera | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La verificacion de salida en NPU Intel falla parcialmente: coincidencia de argmax 53/54 y 148/150 en algunas salidas, lo que indica divergencias numericas respecto a la referencia fp32. Para produccion conviene validar la precision real del detector con el blob NPU.
- El blob NPU esta atado a OpenVINO 2026.4.1 y al driver NPU 32.0.100.4841; en otras versiones puede no importarse y requerir recompilacion del IR.
- No se documentan las clases detectadas, el dataset de entrenamiento ni metricas de precision (mAP), lo que impide evaluar su calidad real como detector.
- El modelo es exclusivamente de vision: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- La licencia BSD-3-Clause permite uso comercial con atribucion, pero se desconoce la licencia y procedencia del `.tflite` base y del dataset original.
- La copia fp16 del ONNX para CUDA EP no esta incluida en el repositorio y su verificacion falla (147/150), por lo que no se recomienda su uso sin validacion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos o detecciones erroneas en escenas no representadas en el entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/ssdlite320-mobilenetv3-openvino
- Modelo base LiteRT: https://huggingface.co/mlboydaisuke/ssdlite320-mobilenetv3-litert
- Repositorio con scripts y mediciones (52 grafos LiteRT-Models): https://github.com/john-rocky/windows-zoo
- Metodologia de medicion (METHOD.md): https://github.com/john-rocky/windows-zoo (archivo METHOD.md en el repositorio)
- OpenVINO: https://docs.openvino.ai
- ONNX Runtime: https://onnxruntime.ai
- Qualcomm AI Hub: https://aihub.qualcomm.com
