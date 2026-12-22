# Dao-Dung/YOLOByteTrack-models

## Resumen

YOLOByteTrack-models es un repositorio de modelos ONNX publicado por el usuario Dao-Dung que contiene un detector de objetos YOLOX-S afinado para una tarea muy concreta: detectar latas de refresco (una unica clase `product`) sobre una cinta transportadora en escenas 3D sinteticas. El modelo principal, `yolox_conveyor.onnx`, deriva del YOLOX-S preentrenado en COCO de Megvii (licencia Apache-2.0) y se ha ajustado con 600 imagenes sinteticas generadas a partir de un modelo 3D (`soda_can.glb`).

El repositorio incluye tambien el `yolox_s.onnx` original de COCO (80 clases) como modelo base para reentrenamiento, y el propio `soda_can.glb` usado para renderizar el dataset. El modelo esta pensado como pieza de demostracion dentro de la aplicacion YOLOByteTrack (C# .NET 8 + ONNX Runtime + ByteTrack), que combina deteccion y seguimiento multiobjeto para contar latas que pasan por la cinta.

Es relevante como ejemplo reproducible de pipeline completo de vision por computador: generacion de dataset sintetico, fine-tuning de un detector ligero, exportacion a ONNX con salida raw (sin NMS) y consumo desde una aplicacion de escritorio. No es un modelo de proposito general ni un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX-S (depth=0.33, width=0.50), head raw sin NMS ni simOTA en inferencia |
| Parametros totales | no disponible (el fichero ONNX ocupa 35.774.808 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de imagen) |
| Tipos de cuantizacion | no disponible (solo se distribuye FP32 en ONNX) |
| Idiomas soportados | no aplica |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), exportado con PyTorch 2.15.0 en CPU |
| Entrada | tensor `images` de forma `[1, 3, 416, 416]` float32, BGR 0-255, letterbox con pad 114 |
| Salida | tensor `output` de forma `[1, 3549, 6]`: `cx, cy, w, h, objectness, class_score` |
| Numero de clases | 1 (`product`, lata de refresco) en el modelo afinado; 80 en el base COCO |
| Postprocesado | score = objectness x class_score; confianza 0.45, NMS IoU 0.45; strides 8/16/32 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLOX-S de Megvii: backbone CSPNet con factor de profundidad 0.33 y anchura 0.50, neck FPN y head desacoplada (decoupled head) que emite directamente las predicciones crudas en rejilla, sin capa NMS integrada ni asignacion dinamica de etiquetas en tiempo de inferencia. La salida tiene 3549 anclas repartidas en tres escalas (strides 8, 16 y 32) y seis valores por ancla. El postprocesado (decodificacion de rejilla y NMS) debe realizarlo la aplicacion consumidora.

El fine-tuning parte de `yolox_s.pth` (YOLOX-S preentrenado en COCO, 80 clases, Apache-2.0, copyright Megvii). El dataset es completamente sintetico: 600 imagenes renderizadas desde una escena 3D de cinta transportadora con el modelo `soda_can.glb`, divididas en 540 de entrenamiento y 60 de validacion, con una unica clase `product` y formato COCO. El entrenamiento se realizo durante 50 epocas, batch 16, en CPU, semilla 42, entrada 416x416, con mosaic 1.0 y mixup 0.5. La configuracion del experimento esta en `tools/YOLOX/exps/example/custom/yolox_conveyor.py`. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, al no tratarse de un modelo generativo.

## Capacidades

- Deteccion de objetos de una sola clase (`product`, latas de refresco) sobre imagenes de cinta transportadora.
- Salida en formato raw YOLOX compatible con decodificacion manual o con `cv2.dnn.NMSBoxes`.
- Integracion con ByteTrack para seguimiento multiobjeto y conteo de latas que cruzan una linea virtual.
- Inferencia en CPU con ONNX Runtime (proveedor `CPUExecutionProvider`).
- Consumo desde aplicaciones .NET 8 mediante configuracion JSON (`OnnxPath`, `InputSize`, `ConfidenceThreshold`, `IouThreshold`, `ClassNames`).
- Modelo base `yolox_s.onnx` incluido para reentrenamiento o fine-tuning adicional en 80 clases COCO.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni vision generativa: es exclusivamente un detector de objetos.

## Casos de uso

- Conteo de latas en linea de produccion: el modelo detecta cada lata en el fotograma y ByteTrack asigna un Track ID estable; combinado con una linea virtual de conteo se obtiene el total de unidades que pasan por la cinta. Es adecuado porque el fine-tuning sobre escenas sinteticas de cinta transportadora alcanza un recall del 96,6 % en el video de demostracion.
- Prototipado de sistemas de control de calidad en fabrica: sirve como base para detectar presencia o ausencia de producto en una cinta antes de desplegar un modelo entrenado con imagenes reales.
- Demostracion de pipelines ONNX Runtime en C# .NET 8: el repositorio incluye la configuracion y el flujo de carga del modelo, util para validar integraciones de vision en aplicaciones de escritorio.
- Generacion de datasets sinteticos: el `soda_can.glb` y la escena 3D asociada permiten renderizar nuevas imagenes con distintas poses, iluminaciones y numero de latas para ampliar el entrenamiento.
- Seguimiento multiobjeto en cintas con varios productos simultaneos: ByteTrack mantiene identidades entre fotogramas, lo que permite contar y rastrear latas aunque se solapen parcialmente.
- Educacion y experimentacion con YOLOX: el par de ficheros (`yolox_s.onnx` base y `yolox_conveyor.onnx` afinado) permite comparar el efecto del fine-tuning sobre un detector preentrenado en COCO.
- Integracion con camaras RTSP simuladas: el repositorio incluye un flujo `make up` que levanta una camara RTSP falsa, la aplicacion de conteo y un dashboard, util para pruebas de extremo a extremo.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| AP50 | 98,9 % | Validacion sintetica, 60 imagenes |
| AP50:95 | 87,7 % | Validacion sintetica, 60 imagenes |
| AR@100 | 89,8 % | Validacion sintetica, 60 imagenes |
| Recall en video demo | 96,6 % | 292 cajas ground-truth, conf 0,45 |
| Recall YOLOX-S COCO base | 43,6 % | Mismo video demo, conf 0,45 |
| Latencia CPU | ~48-52 ms por inferencia | Intel i7-11800H, ~11 FPS en la app |

No se han publicado resultados de benchmarks estandar (COCO, MMLU, HumanEval, etc.) en la informacion disponible; las metricas anteriores corresponden al conjunto de validacion sintetico propio y al video de demostracion del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo ONNX ocupa ~35,8 MB en FP32 y la inferencia se ha validado en CPU, por lo que la huella de memoria es muy reducida (del orden de decenas de MB en CPU).
- GPU recomendadas: no se especifican; el proyecto usa `CPUExecutionProvider` de ONNX Runtime. Cualquier GPU con soporte CUDA o DirectML puede ejecutar el modelo mediante `CUDAExecutionProvider` o `DmlExecutionProvider`, aunque no hay datos de rendimiento publicados.
- Cabe en cualquier GPU consumer (RTX 3050, RTX 4090, etc.) e incluso en CPU, dado el tamano del fichero (35,8 MB) y la entrada de 416x416.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), aplicacion C# .NET 8 incluida en el proyecto YOLOByteTrack. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: ~48-52 ms por inferencia en CPU Intel i7-11800H, ~11 FPS en la aplicacion de demostracion. No hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Contexto de uso |
|---|---|---|---|---|---|
| YOLOByteTrack `yolox_conveyor.onnx` | no disponible (~35,8 MB ONNX) | 416x416 | 1 (`product`) | Apache-2.0 | Deteccion de latas en cinta transportadora |
| YOLOX-S COCO (`yolox_s.onnx`) | no disponible (~35,9 MB ONNX) | 416x416 | 80 | Apache-2.0 | Detector generico COCO, base para fine-tuning |
| YOLO11n COCO (mencionado como modelo de prueba antiguo) | no disponible | no disponible | 80 | no disponible | Detector generico, retirado del repositorio |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas como YOLOv8n o YOLO11n, ya que el repositorio solo publica metricas del modelo afinado sobre su propio conjunto sintetico. La comparativa relevante es interna: el modelo afinado mejora el recall del 43,6 % (YOLOX-S COCO) al 96,6 % en el video de demostracion.

## Limitaciones y advertencias

- Es un modelo de demostracion para un caso muy concreto (latas de refresco sobre cinta transportadora); no es un detector de proposito general.
- El entrenamiento se ha realizado exclusivamente con imagenes sinteticas (600 imagenes), por lo que el rendimiento en imagenes reales de fabrica no esta validado y puede degradarse por diferencias de dominio (iluminacion, camaras, oclusiones reales).
- Solo detecta una clase (`product`); no distingue tipos de lata, marcas ni otros objetos.
- La salida es raw YOLOX sin NMS integrado: la aplicacion debe aplicar decodificacion de rejilla y NMS (confianza 0,45, IoU 0,45) o los resultados seran incorrectos.
- La entrada debe prepararse exactamente como indica la model card: BGR 0-255 sin normalizar, letterbox con pad 114 en la esquina superior izquierda; cualquier desviacion (RGB, division por 255, otro pad) degrada la deteccion.
- No se han publicado datos de sesgo, alucinacion ni comportamiento en dominios distintos al sintetico.
- Licencia Apache-2.0: permite uso comercial, pero se debe mantener el aviso de copyright de Megvii para el modelo base YOLOX-S.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-22), por lo que no hay validacion externa de la comunidad.
- No se incluyen pesos en otros formatos (PyTorch, GGUF, TensorRT) ni versiones cuantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/Dao-Dung/YOLOByteTrack-models
- Repositorio YOLOX de Megvii: https://github.com/Megvii-BaseDetection/YOLOX
- Release oficial de YOLOX con `yolox_s.onnx`: https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_s.onnx
