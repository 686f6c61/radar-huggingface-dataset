# AutowareFoundation/auto_drive

## Resumen

AutoDrive es un modelo de vision por computador para conduccion autonoma desarrollado por AutowareFoundation, disenado para estimar de forma end-to-end la distancia al objeto mas cercano en la trayectoria (CIPO, Closest In-Path Object) y la curvatura de la carretera a partir de dos fotogramas consecutivos de camara frontal monoculo. Forma parte de la arquitectura hibrida VisionPilot, donde actua como rama de conduccion end-to-end junto a los modelos modulares de percepcion AutoSpeed y AutoSteer, alimentando la capa de fusion Safety Guardian sin depender de mapas HD.

Se trata de una red temporal compacta de dos fotogramas con 10,58 millones de parametros y aproximadamente 15,75 GFLOPs, que procesa pares de imagenes RGB a 1024x512 pixeles (relacion 2:1, campo de vision horizontal de 50 grados). Su relevancia radica en que cubre funciones ADAS L2/L2+ como control de crucero adaptativo (ACC), asistencia de mantenimiento de carril (LKAS), aviso de colision frontal (FCW) y frenado autonomo de emergencia (AEB), con un coste computacional bajo y versiones cuantizadas en INT8 para despliegue en vehiculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional temporal de dos fotogramas con bloques CTX, SPPF y C2PSA (self-attention espacial); backbone compartido AutoDriveBackbone + cabeza AutoDriveHead con fusion temporal y tronco MLP |
| Parametros totales | 10,58 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 2 fotogramas de 1024x512) |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX), INT8 (ONNX) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth), PyTorch trazado (.pt), ONNX FP32, ONNX INT8 |

## Arquitectura y entrenamiento

AutoDrive emplea un backbone compartido, AutoDriveBackbone, inicializado a partir de AutoSpeed (warm-start), que extrae caracteristicas P5 de dimension 256x16x32 para cada fotograma. La cabeza AutoDriveHead concatena las caracteristicas de los fotogramas (t-1, t) para capturar indicios de movimiento a corto plazo, las comprime mediante tres capas Conv 3x3 con activacion SiLU (512 a 256 a 64 a 2) y un tronco MLP compartido de 1024 a 768 a 512. El modelo predice tres salidas por par de fotogramas: distancia normalizada al CIPO (escalar ReLU en [0,1], mapeado a 0-150 m), curvatura de la carretera (escalar Tanh en (-1,1), escalado por CURV_SCALE = 0,21 para obtener curvatura en 1/m) y un logit de presencia de CIPO convertido a probabilidad mediante sigmoide (umbral por defecto 0,65).

El entrenamiento se realizo como modelo multitarea de regresion y clasificacion sobre datos secuenciales de camara frontal, radar y control del vehiculo extraidos del Zenseact Open Dataset (ZOD), con una particion a nivel de secuencia de 85/10/5 para evitar fuga temporal. La funcion de perdida combina L1 para curvatura, L1 enmascarada por CIPO para distancia y BCEWithLogitsLoss ponderada por clase para la presencia de CIPO.

## Capacidades

- Estimacion de distancia al objeto mas cercano en trayectoria (CIPO) en un rango de 0 a 150 m.
- Estimacion de curvatura de la carretera en unidades fisicas (1/m) y conversion a angulo de volante mediante batalla y relacion de direccion.
- Clasificacion binaria de presencia de CIPO con probabilidad calibrada.
- Fusion temporal de dos fotogramas consecutivos para capturar indicios de movimiento.
- Procesamiento de imagen monoculo sin mapas HD.
- Inferencia en PyTorch, PyTorch trazado y ONNX Runtime (FP32 e INT8).
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Control de crucero adaptativo (ACC): el modelo estima la distancia al vehiculo lider en cada par de fotogramas y permite regular la velocidad de forma continua en un rango de 0 a 150 m, con precision del 90% entre 5 y 40 m.
- Asistencia de mantenimiento de carril (LKAS): la curvatura estimada se convierte en angulo de volante mediante `degrees(atan(curvature_1pm * wheelbase_m) * steer_ratio)`, con un error medio de 4 grados en el angulo de volante.
- Aviso de colision frontal (FCW): la probabilidad de CIPO (umbral 0,65) y la distancia estimada alimentan la logica de aviso cuando el objeto en trayectoria se aproxima por debajo de un umbral de seguridad.
- Frenado autonomo de emergencia (AEB): la combinacion de distancia al CIPO y su probabilidad de presencia permite disparar la frenada de emergencia con latencia baja gracias a las versiones ONNX INT8.
- Integracion en la arquitectura VisionPilot: AutoDrive actua como rama end-to-end que alimenta la capa Safety Guardian junto a AutoSpeed y AutoSteer, lo que permite validar la fusion de percepcion modular y conduccion end-to-end.
- Despliegue embebido en vehiculo: con 10,58 M de parametros y ~15,75 GFLOPs, las variantes ONNX FP32 e INT8 son adecuadas para plataformas con recursos limitados y requisitos de tiempo real.
- Evaluacion y benchmarking de conduccion autonoma: el modelo sirve como referencia reproducible sobre el dataset ZOD para comparar enfoques de estimacion de curvatura y distancia.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado |
|---|---|---|
| Curvatura de carretera | Error medio de angulo de volante | 4 grados |
| Presencia de CIPO | Precision de clasificacion binaria | 88% |

| Rango de distancia | Precision de medicion de distancia al CIPO |
|---|---|
| 5 m - 40 m | 90% |
| 40 m - 70 m | 91% |
| 80 m - 100 m | 86% |
| 100 m - 150 m | 72% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 10,58 M de parametros, mas el coste de dos imagenes de 1024x512; en INT8 el peso del modelo ocupa aproximadamente la cuarta parte.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el modelo cabe holgadamente en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, asi como en A100 o H100 para despliegues de servidor.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: PyTorch nativo, PyTorch trazado, ONNX Runtime (FP32 e INT8); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia interna del mismo ecosistema, AutoDrive se apoya en el backbone de AutoSpeed y convive con AutoSteer dentro de VisionPilot, pero no se han publicado comparativas numericas frente a ellos en la model card.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| AutoDrive | 10,58 M | 2 x 1024x512 | Apache 2.0 | Hugging Face (AutowareFoundation/auto_drive) |
| AutoSpeed | no disponible | no disponible | no disponible | Hugging Face (AutowareFoundation/auto_speed) |
| AutoSteer | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de vision especializado en conduccion: no genera texto ni soporta tareas de lenguaje, tool calling o agentes.
- Las metricas de distancia degradan con el rango: la precision baja al 72% entre 100 y 150 m, por lo que no es fiable para decisiones criticas a larga distancia.
- Depende de una unica camara frontal monoculo con campo de vision horizontal de 50 grados; condiciones de iluminacion adversa, oclusiones o climatologia no estan documentadas.
- Entrenado sobre el Zenseact Open Dataset (ZOD), lo que puede introducir sesgos de dominio geografico y de condiciones de captura del dataset.
- Requiere calibracion de parametros fisicos del vehiculo (batalla y relacion de direccion) para convertir curvatura en angulo de volante.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el modelo se distribuye tal cual.
- No se documentan resultados de latencia ni de robustez en produccion; conviene validar en el vehiculo objetivo antes de desplegar.
- El umbral de clasificacion de CIPO (0,65) es un valor por defecto y puede requerir ajuste segun la aplicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutowareFoundation/auto_drive
- Repositorio GitHub de AutoDrive: https://github.com/autowarefoundation/auto_drive
- Repositorio GitHub de VisionPilot: https://github.com/autowarefoundation/vision_pilot
- Modelo base AutoSpeed: https://huggingface.co/AutowareFoundation/auto_speed
- Zenseact Open Dataset (ZOD): https://zod.zenseact.com/
