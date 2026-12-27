# lansing/MegaDetector-V6-apa-rtdetr-c-ONNX-fp16

## Resumen

MegaDetector V6 en la variante `apa-rtdetr-c` es un modelo de deteccion de objetos orientado a fauna salvaje, exportado a ONNX en precision FP16. Lo publica el usuario `lansing` como una conversion cuantizada del repositorio base `lansing/MegaDetector-V6-apa-rtdetr-c-ONNX` (que a su vez deriva del exportador `megadetector-v6-engine` y del framework RT-DETR de `lyuwenyu`). Detecta tres clases: animal (0), persona (1) y vehiculo (2).

El modelo resuelve el filtrado y clasificacion automatica de imagenes de camaras trampa (camera traps) en estudios de ecologia y conservacion, un caso de uso con volumenes muy altos de imagenes donde la inferencia debe ser barata y desplegable en hardware modesto. Su relevancia practica radica en que ofrece 18 grafos ONNX precompilados que cubren tres resoluciones de entrada (320, 448 y 640 px), dos formatos de entrada (uint8 NHWC y float32 NCHW) y tres contratos de salida (`native`, `det` y `v9`), lo que facilita la integracion con distintos pipelines de inferencia sin reexportar el modelo.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica, es un detector) ni los datos de entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR (detector transformer end-to-end, basado en `lyuwenyu/RT-DETR`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, deteccion de objetos) |
| Tipos de cuantizacion | FP16 (conversion desde FP32; tipos de E/S preservados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (18 variantes de grafo; repositorio de 0,7 GB) |
| Clases detectadas | 0=animal, 1=persona, 2=vehiculo |
| Resoluciones de entrada | 320x320, 448x448, 640x640 |
| Formato de entrada | uint8 NHWC [1, S, S, 3] o float32 NCHW [1, 3, S, S] |
| Salidas | `native` (pred_logits [1,300,3] + pred_boxes [1,300,4]), `det` ([1,300,6]), `v9` ([1,7,300]) |
| Número máximo de detecciones | 300 |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo emplea RT-DETR, un detector basado en transformer con asignacion end-to-end de predicciones que elimina la necesidad de supresion de no maximos (NMS) en la etapa de postprocesado. El exportador `megadetector-v6-engine` (revision `8497646`) genera los grafos ONNX a partir del modelo entrenado, y esta ficha corresponde a la conversion FP16 de dichos grafos manteniendo los tipos de entrada y salida originales.

La documentacion disponible no detalla el numero de parametros del backbone ni del decoder, la composicion del dataset de entrenamiento, el numero de imagenes o tokens de entrenamiento, ni si se aplicaron tecnicas de ajuste fino supervisado o preferencias. Tampoco se documentan innovaciones adicionales mas alla del propio contrato de exportacion multi-variante (tres resoluciones, dos layouts de entrada y tres formatos de salida), que es la contribucion practica principal de esta conversion.

## Capacidades

- Deteccion de objetos en imagenes con tres clases: animal, persona y vehiculo.
- Inferencia end-to-end sin NMS post-procesado (contrato RT-DETR `native`).
- Compatibilidad con tres layouts de salida: `native` (dos tensores), `det` (formato det compacto de 6 columnas) y `v9` (layout estilo YOLOv9).
- Acepta entrada uint8 NHWC sin normalizar (rango 0-255) o float32 NCHW normalizada en [0,1].
- Coordenadas `det` expresadas en pixeles de la imagen de entrada.
- Hasta 300 detecciones por imagen.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).

## Casos de uso

- Filtrado de imagenes de camaras trampa en proyectos de conservacion: el modelo puede descartar imagenes sin animales (falsos disparos por vegetacion o cambios de luz) y priorizar las que contienen fauna para revision humana, reduciendo el volumen de datos a anotar.
- Censos de fauna automaticos: procesar lotes masivos de fotografias nocturnas y diurnas para contar detecciones de animales, personas y vehiculos por zona y periodo, alimentando estudios de ocupacion.
- Monitorizacion de intrusiones en areas protegidas: la clase `persona` permite alertar sobre presencia humana no autorizada en zonas de reserva, y la clase `vehiculo` detecta acceso motorizado.
- Auditoria de actividad de cazadores furtivos: combinar detecciones de personas y vehiculos con marcas de tiempo para construir lineas temporales de actividad en puntos de paso.
- Inferencia en dispositivo periferico o borde: las variantes FP16 de 320 px reducen requisitos de memoria y latencia, lo que permite ejecutar el modelo en mini-PC, Raspberry Pi con acelerador o portatiles sin GPU dedicada cerca del lugar de captura.
- Integracion en pipelines de servidor con TensorRT o ONNX Runtime: las variantes a 640 px optimizan precision en animales pequenos o lejanos, mientras las variantes `native` y `v9` simplifican el encaje con servidores L4/Triton que esperan salidas especificas de RT-DETR o YOLO.
- Control de aforo y trafico en reservas naturales: la clase `vehiculo` permite contar accesos por hora usando camaras fijas, con salida `det` directamente consumible por scripts de conteo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que `manifest.json` contiene resultados de validacion por archivo, pero los valores concretos (mAP, precision por clase, latencias) no aparecen en la documentacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio pesa 0,7 GB y contiene 18 grafos; cada variante individual ocupa una fraccion de ese total. Como referencia orientativa de un RT-DETR en FP16 de clase compacta (sin confirmacion en la documentacion), la inferencia cabria en 1-2 GB de VRAM, pero debe verificarse midiendo el grafo concreto.
- GPU recomendadas: no disponibles en la informacion. Por el formato ONNX FP16, son compatibles GPU NVIDIA con Tensor Cores (A100, H100, L4, T4, RTX 4090, RTX 3090, RTX 4070) via TensorRT u ONNX Runtime con proveedor CUDA.
- GPU de consumo: previsiblemente cabe en cualquier GPU de consumo moderna (por debajo de 4 GB de VRAM, segun el tamano del grafo a 640 px). No hay mediciones publicadas.
- Despliegue: ONNX Runtime (CPU, CUDA, DirectML, OpenVINO), TensorRT, Triton Inference Server, OpenCV DNN. No aplican vLLM, llama.cpp ni Ollama (no es un LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MegaDetector V6 apa-rtdetr-c (esta ficha, FP16 ONNX) | RT-DETR | 3 (animal, persona, vehiculo) | 320/448/640 px | Apache-2.0 | Hugging Face |
| MegaDetector V6 apa-rtdetr-c ONNX (FP32, repo base) | RT-DETR | 3 | 320/448/640 px | Apache-2.0 | Hugging Face (`lansing/MegaDetector-V6-apa-rtdetr-c-ONNX`) |
| MegaDetector V6 (versiones oficiales de Microsoft) | Detector (varias familias) | 3 | segun version | MIT/otros (verificar) | GitHub `microsoft/MegaDetector` |
| RT-DETR original (`lyuwenyu/RT-DETR`) | RT-DETR | 80 (COCO) | 640 px | Apache-2.0 | GitHub |

La informacion proporcionada no incluye cifras comparativas de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Solo detecta tres clases; no distingue especies de animales ni tipos de vehiculo.
- Riesgo de falsos positivos y negativos en escenas con oclusion, baja iluminacion, animales pequenos o lejanos; no hay metricas publicadas en esta ficha para cuantificarlo.
- La conversion a FP16 puede introducir pequenas perdidas de precision frente a las variantes FP32 del repositorio base; deben validarse contra el conjunto de validacion antes de produccion.
- Los graficos ONNX tienen entrada de tamano fijo (320, 448 o 640 px); las imagenes deben redimensionarse previamente.
- No se documentan sesgos especificos del modelo, pero al estar entrenado presumiblemente con camaras trampa de una distribucion concreta de regiones y especies, su generalizacion a otras zonas o condiciones de captura no esta garantizada por la documentacion.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; validar estabilidad y mantenimiento antes de depender de el en produccion.
- Los enlaces de busqueda web proporcionados no son relevantes (apuntan a la ciudad de Lansing, Michigan); no aportan informacion tecnica sobre el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/lansing/MegaDetector-V6-apa-rtdetr-c-ONNX-fp16
- Repositorio base (FP32): https://huggingface.co/lansing/MegaDetector-V6-apa-rtdetr-c-ONNX
- Framework RT-DETR: https://github.com/lyuwenyu/RT-DETR
- Exportador megadetector-v6-engine: https://github.com/lansing/megadetector-v6-engine (revision `8497646`)
- Manifest con tamanos, SHA-256 y validacion: `manifest.json` dentro del repositorio de Hugging Face
