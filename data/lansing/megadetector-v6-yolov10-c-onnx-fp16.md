# lansing/MegaDetector-V6-yolov10-c-ONNX-fp16

## Resumen

MegaDetector V6 en su variante YOLOv10-C es un detector de objetos especializado en fauna salvaje, personas y vehiculos, desarrollado originalmente por Microsoft dentro del proyecto MegaDetector y exportado a ONNX por el usuario lansing. Este repositorio concreto ofrece la conversion a precision FP16 de los ficheros ONNX en FP32 del modelo base, manteniendo los tipos de entrada y salida del grafo original.

El modelo resuelve el problema del filtrado automatico de imagenes de camaras trampa (camera traps) en estudios de ecologia y conservacion, donde el volumen de capturas hace inviable la revision manual. Detecta tres clases: animal (0), persona (1) y vehiculo (2), y devuelve hasta 300 detecciones por imagen en formato compatible con el layout estilo YOLOv9 o en formato `det` clasico.

La relevancia de esta variante radica en su empaquetado: doce ficheros ONNX que cubren tres resoluciones de entrada (320, 448 y 640 pixeles), dos formatos de tensor (uint8 NHWC y float32 NCHW) y dos layouts de salida (`det` y `v9`), lo que facilita el despliegue en motores de inferencia heterogeneos sin reexportar el grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10-C (detector de objetos de una etapa, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 (esta variante); el modelo base esta en FP32 |
| Idiomas soportados | no aplica (modelo de vision sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (12 grafos: 3 resoluciones x 2 formatos de entrada x 2 layouts de salida) |
| Entrada | uint8 [1, H, W, 3] NHWC o float32 [1, 3, H, W] NCHW, con H=W en {320, 448, 640} |
| Salida | float32 [1, 300, 6] (layout `det`) o float32 [1, 7, 300] (layout `v9`) |
| Clases | 0 = animal, 1 = person, 2 = vehicle |
| Tamano del repositorio | 0,1 GB |
| Exportador | megadetector-v6-engine (revision 2e1b79a) |
| Modelo base | lansing/MegaDetector-V6-yolov10-c-ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv10, un detector de objetos de una etapa de la familia YOLO, en su variante de escala C. La exportacion a ONNX conserva la estructura del grafo original, incluyendo la salida con hasta 300 detecciones por imagen. La informacion disponible no detalla el numero de parametros, la composicion exacta del dataset de entrenamiento ni si se aplicaron tecnicas de ajuste fino posteriores; el proyecto upstream MegaDetector de Microsoft es el responsable del entrenamiento original sobre imagenes de camaras trampa.

La innovacion tecnica de este repositorio concreto no esta en la arquitectura, sino en la matriz de exportaciones: doce grafos que combinan tres resoluciones de entrada (320, 448 y 640), dos tipos de tensor de entrada (uint8 en formato NHWC y float32 en formato NCHW) y dos layouts de salida (`det` clasico de forma [1, 300, 6] y `v9` de forma [1, 7, 300]). El fichero `manifest.json` incluye tamano, SHA-256 y resultados de validacion por fichero. Esta conversion a FP16 reduce el peso del modelo y acelera la inferencia en hardware con soporte de operaciones de media precision.

## Capacidades

- Deteccion de objetos en tres clases fijas: animal, persona y vehiculo.
- Salida de hasta 300 detecciones por imagen con coordenadas en pixeles de entrada.
- Dos layouts de salida: `det` (formato clasico) y `v9` (layout estilo YOLOv9).
- Tres resoluciones de inferencia seleccionables (320, 448, 640) para ajustar precision frente a coste computacional.
- Compatibilidad con entradas uint8 NHWC (adecuada para pipelines de imagen sin normalizacion previa) y float32 NCHW.
- Ejecucion portable mediante runtime ONNX (ONNX Runtime, TensorRT, OpenVINO y similares).
- No soporta tool calling, function calling, agentes ni capacidades linguisticas: es exclusivamente un modelo de vision.

## Casos de uso

- Triaje automatico de camaras trampa en proyectos de conservacion: el modelo clasifica cada imagen capturada por sensores de fauna en categorias animal, persona o vehiculo, permitiendo descartar las imagenes vacias y priorizar la revision humana sobre las que contienen detecciones.
- Monitorizacion de paso de fauna en infraestructuras lineales: instalado en camaras fijas junto a carreteras o vias de tren, permite contar eventos de vehiculos y personas frente a animales, util para estudios de fragmentacion de habitat.
- Deteccion de intrusion humana en reservas naturales: el modelo identifica la clase `person` en imagenes de camara trampa, lo que sirve como senal para alertas de vigilancia en zonas protegidas.
- Inventario de vehiculos en areas rurales o parques nacionales: la clase `vehicle` permite generar series temporales de trafico en caminos no asfaltados sin infraestructura de conteo dedicada.
- Despliegue en dispositivos de borde con presupuesto de computo limitado: la variante a 320 pixeles en FP16 con entrada uint8 NHWC reduce la carga de memoria y permite ejecutar inferencia en hardware modesto mediante ONNX Runtime.
- Integracion en pipelines de procesamiento por lotes en servidor: la variante a 640 pixeles con entrada float32 NCHW se adapta a pipelines de vision clasicos basados en PyTorch o frameworks que esperan tensores normalizados.
- Validacion reproducible de exportaciones ONNX: los doce ficheros y el `manifest.json` con checksums permiten verificar consistencia entre resoluciones y layouts en un proceso de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona en el repositorio la existencia de un `manifest.json` con resultados de validacion por fichero, pero no se incluyen metricas numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 0,1 GB, por lo que un unico grafo ONNX en FP16 cabe holgadamente en menos de 1 GB de VRAM. El dato exacto de memoria por grafo no esta disponible.
- GPU recomendadas: al tratarse de un detector YOLOv10 de escala C en FP16, es apto para cualquier GPU con soporte de media precision; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, dado el reducido tamano del repositorio (0,1 GB en doce grafos), cualquier GPU de consumo reciente puede ejecutarlo.
- Opciones de despliegue: cualquier runtime compatible con ONNX (ONNX Runtime, TensorRT, OpenVINO); no se mencionan integraciones especificas con vLLM, TGI, Ollama o llama.cpp, que no aplican a un modelo de vision.
- Latencia y throughput estimados: no disponible.
- CPU: no se indica rendimiento en CPU; las variantes a 320 pixeles con entrada uint8 son las mas adecuadas para entornos sin GPU.

## Comparativa con modelos similares

| Modelo | Tarea | Resoluciones | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| MegaDetector V6 YOLOv10-C ONNX FP16 (este) | Deteccion animal/persona/vehiculo | 320, 448, 640 | ONNX FP16, 12 grafos | AGPL-3.0 | Conversion FP16 del export FP32 |
| lansing/MegaDetector-V6-yolov10-c-ONNX | Deteccion animal/persona/vehiculo | 320, 448, 640 | ONNX FP32 | AGPL-3.0 | Modelo base del que deriva este |
| MegaDetector V5 (Microsoft) | Deteccion animal/persona/vehiculo | no disponible | PyTorch, ONNX | no disponible en la informacion | Generacion anterior del proyecto upstream |
| YOLOv10 generico (Ultralytics) | Deteccion de 80 clases COCO | 640 | PyTorch, ONNX | AGPL-3.0 | No especializado en fauna; requiere ajuste fino |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo detecta tres clases (animal, persona, vehiculo); no identifica especies ni atributos finos como edad, sexo o comportamiento.
- Riesgo de falsos positivos y negativos en condiciones de camara trampa dificiles (baja luz nocturna, vegetacion densa, movimiento); no se publican tasas de error en la informacion disponible.
- La licencia AGPL-3.0 impone obligaciones de copyleft: si se distribuye un servicio en red basado en el modelo, puede requerir la publicacion del codigo fuente derivado. Es un caveat relevante para uso comercial.
- Al ser una exportacion FP16, puede existir una perdida de precision numerica frente a los grafos FP32 del modelo base; el autor no cuantifica esta diferencia en la informacion disponible.
- El modelo es de vision pura: no procesa texto, no tiene ventana de contexto y no soporta interaccion conversacional ni agentes.
- La informacion sobre parametros totales, dataset de entrenamiento y metricas de evaluacion no esta disponible en la ficha del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lansing/MegaDetector-V6-yolov10-c-ONNX-fp16
- Modelo base: https://huggingface.co/lansing/MegaDetector-V6-yolov10-c-ONNX
- Proyecto upstream MegaDetector (Microsoft): https://github.com/microsoft/megadetector
- Exportador megadetector-v6-engine: https://github.com/lansing/megadetector-v6-engine
