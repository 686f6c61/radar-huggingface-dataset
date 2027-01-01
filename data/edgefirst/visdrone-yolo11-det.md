# EdgeFirst/visdrone-yolo11-det

## Resumen

EdgeFirst/visdrone-yolo11-det es un conjunto de detectores de objetos basados en la arquitectura YOLO11, desarrollado por EdgeFirst y entrenado sobre el conjunto de datos VisDrone2019-DET para deteccion de objetos pequenos en imagenes aereas capturadas desde drones. El modelo se distribuye en tres variantes de escala (Nano, Small y Medium) y en multiples formatos optimizados para inferencia en hardware de borde: ONNX en precision FP32 e INT8, y TFLite cuantizado en INT8, con soporte explicito para aceleradores NPU de NXP, Hailo, NVIDIA Jetson y Qualcomm.

El problema que resuelve es la deteccion de objetos de pequeno tamano en escenas aereas de gran resolucion, un escenario donde los detectores genericos rinden mal debido a la escala reducida de los objetos y la densidad de instancias. El modelo esta pensado para despliegue en dispositivos embebidos con recursos limitados, ofreciendo un equilibrio entre precision y eficiencia computacional.

Es relevante ahora porque el despliegue de vision por computador en drones y sistemas de vigilancia aerea requiere modelos compactos que aprovechen aceleradores NPU, y este repositorio proporciona artefactos listos para produccion en los formatos y cuantizaciones que demandan esas plataformas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | ONNX FP32 e INT8; TFLite INT8 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11, un detector de objetos de una etapa basado en red neuronal convolucional con cabeza de deteccion anclaje-libre y asignacion de etiquetas tipo task-aligned. Se ofrecen tres escalas: Nano, Small y Medium, que difieren en profundidad y anchura de las capas backbone y neck. El entrenamiento se realizo sobre el conjunto VisDrone2019-DET, orientado a deteccion de objetos en imagenes aereas de drones, con categorias como peatones, vehiculos y otros objetos de trafico.

Los artefactos se exportan y optimizan para plataformas de borde, incluyendo cuantizacion INT8 para TFLite y ONNX, y variantes con resoluciones de entrada de 640, 1280 y 1344x768, asi como una modalidad de inferencia por teselas (tiled) pensada para imagenes de gran resolucion. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento (no aplica), composicion exacta del dataset ni si se emplearon tecnicas de ajuste adicional como RLHF o DPO (no aplica a un detector).

## Capacidades

- Deteccion de objetos en imagenes aereas capturadas desde drones (pipeline object-detection).
- Especializacion en objetos pequenos, con metricas desglosadas por tamano (APs, APm, APl, ARs, ARm, ARl).
- Ejecucion en hardware de borde con soporte para NPU de NXP, Hailo, NVIDIA Jetson y Qualcomm.
- Formatos ONNX (FP32 e INT8) y TFLite (INT8) listos para despliegue.
- Inferencia a multiples resoluciones de entrada: 640, 1280 y 1344x768.
- Modalidad de inferencia por teselas (tiled) para imagenes de gran resolucion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision).
- No dispone de modo de razonamiento (thinking mode), vision generativa ni audio.

## Casos de uso

- Vigilancia aerea con drones: el modelo detecta peatones y vehiculos en imagenes capturadas por camaras aereas, usando las variantes de alta resolucion (1280 y 1344x768) para mejorar la deteccion de objetos pequenos en escenas densas.
- Monitorizacion de trafico urbano: las variantes Medium y Small con entrada 1280 ofrecen mayor precision (AP 36,42 en Medium 1280) para contar y clasificar vehiculos en imagenes aereas de calles.
- Sistemas embebidos con NPU: los artefactos TFLite INT8 y ONNX INT8 permiten desplegar el detector en plataformas NXP, Hailo o Qualcomm con bajo consumo energetico y latencia reducida.
- Inspeccion de infraestructuras: la modalidad tiled permite procesar imagenes de gran resolucion dividiendolas en teselas, util para detectar objetos pequenos en fotografias aereas de gran extension.
- Seguridad perimetral en Jetson: la variante Nano en ONNX FP32 o INT8 puede ejecutarse en NVIDIA Jetson para deteccion en tiempo real en dispositivos de borde.
- Analisis de imagenes satelitales o aereas de alta resolucion: las resoluciones 1280 y 1344x768 mejoran la sensibilidad a objetos pequenos (APs de 19,75 a 20,70 en Nano) frente a la entrada 640 (APs 9,99).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre VisDrone2019-DET val (no verificados):

| Variante / Entrada | AP | AP50 | AP75 | APs | APm | APl | AR@100 | ARs |
|---|---|---|---|---|---|---|---|---|
| Nano 640 ONNX FP32 | 18,46 | 32,19 | 18,08 | 9,99 | 27,82 | 44,26 | 30,99 | 21,28 |
| Small 640 ONNX FP32 | 22,23 | 38,04 | no disponible | 13,28 | no disponible | no disponible | no disponible | no disponible |
| Medium 640 ONNX FP32 | 26,38 | 43,90 | no disponible | 17,02 | no disponible | no disponible | no disponible | no disponible |
| Nano 1280 ONNX FP32 | 28,44 | 46,70 | 28,73 | 19,75 | 39,68 | 49,07 | 43,78 | 34,94 |
| Small 1280 ONNX FP32 | 32,86 | 52,89 | no disponible | 23,91 | no disponible | no disponible | no disponible | no disponible |
| Medium 1280 ONNX FP32 | 36,42 | 57,89 | no disponible | 27,73 | no disponible | no disponible | no disponible | no disponible |
| Nano 1344x768 ONNX FP32 | 29,95 | 48,59 | 30,68 | 20,70 | 41,50 | 50,94 | 45,03 | 35,84 |
| Small 1344x768 ONNX FP32 | 34,62 | 55,38 | no disponible | 25,45 | no disponible | no disponible | no disponible | no disponible |
| Medium 1344x768 ONNX FP32 | 37,81 | 59,76 | no disponible | 29,36 | no disponible | no disponible | no disponible | no disponible |
| Nano tiled ONNX FP32 | no disponible | no disponible | no disponible | 19,46 | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un detector YOLO11 en escalas Nano, Small y Medium con cuantizacion INT8, el consumo de memoria es reducido y apto para dispositivos embebidos.
- GPU recomendadas: no disponibles de forma especifica; el modelo esta orientado a plataformas de borde con NPU de NXP, Hailo, NVIDIA Jetson y Qualcomm.
- Cabe en GPU de consumo: si, al tratarse de variantes compactas (Nano/Small/Medium) en formatos ONNX y TFLite; no se especifican modelos concretos de GPU de consumo.
- Opciones de despliegue: ONNX Runtime, TFLite (con delegados de NPU para NXP, Hailo, Qualcomm y Jetson), y el runtime edgefirst. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Escalas | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeFirst/visdrone-yolo11-det | YOLO11 | Nano, Small, Medium | 640, 1280, 1344x768, tiled | AGPL-3.0 | Hugging Face (ONNX, TFLite) |
| YOLO11 estandar (Ultralytics) sobre COCO | YOLO11 | Nano, Small, Medium, Large, XLarge | 640 | AGPL-3.0 | Disponible en Ultralytics |
| Detectores especializados en VisDrone (otros repositorios) | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos comparativos concretos con modelos alternativos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre VisDrone2019-DET, el modelo puede estar sesgado hacia las condiciones y categorias de ese conjunto (escenas aereas urbanas y de trafico).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero puede producir falsos positivos y falsos negativos, especialmente con objetos pequenos (APs inferior a APm/APl en todas las variantes).
- Limitaciones de contexto o idioma: no aplica; es un modelo de vision sin capacidad linguistica.
- Restricciones de licencia: licencia AGPL-3.0, que impone obligaciones de copyleft y puede restringir el uso comercial en productos propietarios sin cumplir las condiciones de la licencia.
- Caveats para produccion: los resultados de benchmarks son declarados por el autor y no estan verificados; la precision en objetos pequenos es limitada (APs de 9,99 en Nano 640), por lo que se recomienda usar resoluciones de entrada mayores (1280 o 1344x768) cuando el hardware lo permita. No se dispone de datos de latencia ni de consumo energetico.

## Enlaces

- Hugging Face: https://huggingface.co/EdgeFirst/visdrone-yolo11-det
- Dataset VisDrone2019-DET: no disponible en la informacion proporcionada (referenciado en la model card como dataset de entrenamiento)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
