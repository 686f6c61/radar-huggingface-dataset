# lansing/MegaDetector-V6-yolov10-e-ONNX-int8

## Resumen
MegaDetector V6 es un detector de objetos especializado en fauna, personas y vehiculos en imagenes de camaras trampa (camera traps), desarrollado originalmente por Microsoft en el repositorio `microsoft/megadetector`. Esta ficha corresponde a la variante YOLOv10-E exportada a ONNX y cuantizada a INT8 por el usuario `lansing`, pensada para despliegue en produccion con requisitos reducidos de memoria y latencia en CPU o edge.

El modelo resuelve la tarea de filtrado y localizacion automatica en grandes volumenes de imagenes de campo, un cuello de botella habitual en proyectos de ecologia y conservacion. La cuantizacion INT8 reduce el peso del repositorio a aproximadamente 0,5 GB e incluye 12 ficheros ONNX que cubren combinaciones de formato de entrada (uint8 NHWC y float32 NCHW), resolucion (320, 448 y 640 pixeles) y esquema de salida (`det` de 6 columnas y `v9` de 7x300).

La relevancia inmediata radica en que permite ejecutar inferencia sin GPU, con cuantizacion calibrada sobre una muestra del dataset original y con exclusiones explicitas en capas sensibles (`model.0`, `model.10`, `model.23`), lo que facilita integrar deteccion wildlife en pipelines de procesado por lotes y dispositivos de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de deteccion de objetos tipo YOLO (YOLOv10-E), exportada a ONNX; no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | INT8 QDQ con perfil blanket (Conv + Add + MaxPool), pesos simetricos per-channel, calibracion sobre una muestra del dataset original de camaras trampa |
| Idiomas soportados | no disponible (etiquetas de clase en ingles: animal, person, vehicle) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (12 variantes); tamano del repo 0,5 GB |

## Arquitectura y entrenamiento
El modelo base es YOLOv10-E, una red de deteccion en una sola pasada con cabeza de deteccion comun en este tipo de arquitecturas. Los pesos exportados a ONNX mantienen tres clases: `0=animal`, `1=person`, `2=vehicle`, y producen hasta 300 detecciones por imagen. Las variantes `det` devuelven un tensor `[1, 300, 6]` con coordenadas en pixeles de entrada, mientras que las variantes `v9` emplean el layout estilo YOLOv9 de `[1, 7, 300]`.

La cuantizacion INT8 QDQ se aplico con un perfil blanket sobre operaciones Conv, Add y MaxPool, con pesos simetricos por canal y exclusiones en `model.0`, `model.10` y `model.23`. La calibracion se realizo sobre una muestra del dataset original de camaras trampa. El modelo se exporto con la herramienta `megadetector-v6-engine` en la revision `f81148f`. No se detalla en la model card el numero de tokens ni la composicion completa del dataset de entrenamiento, ni si hubo fases de RLHF o DPO (no aplicables a un detector de objetos).

## Capacidades
- Deteccion de objetos en imagenes de camaras trampa con tres clases: animal, persona y vehiculo.
- Salida de hasta 300 detecciones por imagen con cajas y puntuaciones en coordenadas de pixel.
- Dos contratos de entrada: uint8 `0-255` en formato NHWC `[1, S, S, 3]` y float32 normalizado `[0, 1]` en formato NCHW `[1, 3, S, S]`.
- Tres resoluciones de entrada preexportadas: 320, 448 y 640 pixeles.
- Dos esquemas de salida: `det` (`[1, 300, 6]`) y `v9` (`[1, 7, 300]`).
- Inferencia cuantizada en INT8 adecuada para CPU y dispositivos edge.
- No dispone de generacion de texto, razonamiento, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso
- Filtrado de imagenes en proyectos de conservacion: procesar lotes masivos de fotografias de camaras trampa y descartar las imagenes sin animal, persona ni vehiculo antes de la revision manual.
- Analisis de fauna con modelos de clasificacion de especies: usar las cajas de la clase `animal` como regiones de interes para alimentar clasificadores de especie y modelos de reidentificacion.
- Deteccion de intrusion humana en areas protegidas: identificar la clase `person` en imagenes de campo para alertas de vigilancia o estudios de uso humano del territorio.
- Monitorizacion de trafico de vehiculos en zonas rurales o reservas: detectar la clase `vehicle` para registrar accesos no autorizados.
- Despliegue en edge sin GPU: ejecutar las variantes INT8 de 320 o 448 pixeles en mini-ordenadores o dispositivos embebidos en campo para preprocesado local.
- Integracion en pipelines de investigacion reproducibles: consumir los ONNX directamente con ONNX Runtime en scripts de Python que recorren miles de imagenes con consistencia de entradas y salidas.
- Servicios de anotacion asistida: acelerar el etiquetado previo de imagenes de vida silvestre generando detecciones automaticas que el anotador revisa y corrige.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia un `manifest.json` con tamano, SHA-256 y resultados de validacion por fichero, pero los valores no se han facilitado en el material proporcionado.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. El repositorio completo ocupa 0,5 GB, por lo que cada fichero ONNX individual es de menor tamano; la inferencia en INT8 a 320-640 pixeles es viable en CPU y en GPU modesta.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tipo de modelo y la cuantizacion INT8, caben en GPU consumer (por ejemplo, RTX 3060 o superiores) y en GPUs de centro de datos (A100, H100) sin recurrir a modelos tensor de gran memoria.
- `Specs`: no se indican requisitos especificos de arquitectura de GPU.
- Cabe en consumer GPU: si, al tratarse de un detector YOLO cuantizado a INT8; no se especifican modelos concretos validados.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), TensorRT, OpenVINO o cualquier runtime compatible con ONNX; no se documentan recetas para vLLM, llama.cpp u Ollama, que no son adecuados para este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MegaDetector V6 YOLOv10-E ONNX INT8 (este) | no disponible | imagen 320/448/640 px | no disponible | AGPL-3.0 | ONNX en HF |
| MegaDetector V6 YOLOv10-E ONNX (fp32) | no disponible | imagen 320/448/640 px | no disponible | AGPL-3.0 | ONNX en HF (modelo base) |
| MegaDetector V6 original (microsoft/megadetector) | no disponible | imagen segun pipeline original | no disponible | no disponible en la informacion | Repositorio GitHub |

La comparativa con otras variantes de MegaDetector V6 o con otros detectores de fauna no esta disponible con datos numericos en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos: no disponibles en la informacion proporcionada; al entrenarse con imagenes de camaras trampa, el rendimiento puede degradarse en escenas muy distintas (interiores, vision aerea, camaras de trafico).
- Riesgo de alucinacion: no es un modelo generativo, pero puede producir falsos positivos en clasificaciones de animal, persona o vehiculo cuando la imagen presenta oclusiones o mala calidad nocturna.
- Limitaciones de contexto: solo procesa una imagen por invocacion y en una de las tres resoluciones preexportadas (320, 448 o 640); no admite entradas fuera de estos contratos sin reexportar.
- Restriccion de licencia: AGPL-3.0; el uso comercial y en red requiere cumplir las obligaciones de la AGPL, lo que puede ser relevante para servicios en produccion.
- Caveat de cuantizacion: la cuantizacion INT8 QDQ con exclusiones especificas puede reducir precision frente al modelo fp32 en escenas dificiles; la model card no incluye niveles de mAP comparativos.
- Caveat de formato: la salida `v9` usa layout `[1, 7, 300]` y las coordenadas de `det` estan en pixeles de entrada; integrar sin tener en cuenta esto produce errores de postprocesado.
- No hay informacion sobre el rendimiento en condiciones de baja visibilidad, oclusion, camuflaje o especies poco representadas en el dataset de calibracion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lansing/MegaDetector-V6-yolov10-e-ONNX-int8
- Modelo base en Hugging Face: https://huggingface.co/lansing/MegaDetector-V6-yolov10-e-ONNX
- Repositorio upstream de MegaDetector: https://github.com/microsoft/megadetector
- Herramienta de exportacion: https://github.com/lansing/megadetector-v6-engine
