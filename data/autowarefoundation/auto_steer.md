# AutowareFoundation/auto_steer

## Resumen

AutoSteer 2.0 es un modelo de vision por computador para conduccion autonoma desarrollado por la Autoware Foundation dentro del proyecto VisionPilot. Su tarea es predecir la trayectoria futura del ego-vehiculo (ego-path) directamente en coordenadas de imagen a partir de un unico fotograma RGB de la camara frontal, sin depender de la extraccion explicita de marcas viales. Esto lo hace robusto en carreteras con marcas borrosas, ausentes u ocultas, asi como en curvas cerradas, intersecciones urbanas, lluvia y conduccion nocturna.

El modelo tiene 8,22 millones de parametros y un coste computacional de aproximadamente 8,37 GFLOPs, con una entrada fija de 1024x512 pixeles (relacion 2:1). Su arquitectura parte de un backbone inspirado en YOLO11n con bloques de contexto de escena personalizados, un cuello de piramide de caracteristicas top-down y una cabeza de percepcion que predice 64 waypoints equidistantes en filas verticales de la imagen, junto con una mascara de validez por fila.

Es relevante ahora porque cubre la rama de percepcion lateral del stack VisionPilot (junto a AutoSpeed para deteccion longitudinal y AutoDrive para conduccion end-to-end), ofreciendo una alternativa ligera y cuantizable a INT8 que mantiene precision casi identica a FP32, adecuada para despliegue en vehiculos con recursos computacionales limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional inspirada en YOLO11n con bloques CTX de contexto de escena, SPPF, atencion espacial C2PSA, cuello FPN top-down y cabeza de percepcion de waypoints |
| Parametros totales | 8,22 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de un unico fotograma 1024x512) |
| Tipos de cuantizacion | FP32, INT8 |
| Idiomas soportados | no aplica (modelo de vision sin salida textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth), ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

AutoSteer 2.0 procesa un fotograma RGB de 1024x512 con valores de pixel escalados a [0, 1]. El backbone (AutoSteerBackbone) sustituye los bloques C3K2 estandar de YOLO11n por bloques CTX de contexto de escena en las etapas P2/4 a P5/32, e incorpora SPPF y atencion espacial C2PSA. Sobre el backbone se monta un cuello de piramide de caracteristicas top-down (AutoSteerNeck) y una cabeza de percepcion (AutoSteerPerceptHead) que predice la linea central del ego-path en 64 filas verticales uniformemente espaciadas (y = linspace(0, 511, 64)).

Las salidas son dos tensores de forma (1, 1, 64, 1): los waypoints laterales (lane_value / xp), obtenidos mediante soft-argmax diferenciable y normalizados a [0, 1] (x_px = xp * 1024), y la mascara de validez vertical (height / h_vector), que indica la confianza de cada fila (tipicamente umbralizada en h_vector >= 0.5). El entrenamiento se realizo sobre un benchmark combinado de TuSimple, OpenLane y CurveLanes con particion 90:10 de entrenamiento y validacion. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO, que no aplican a un modelo de vision de este tipo.

## Capacidades

- Prediccion de trayectoria ego-path en coordenadas de imagen: 64 waypoints continuos (xp, h_vector) sobre filas verticales equidistantes.
- Mascara de validez por fila para filtrar waypoints fuera de la carretera transitable.
- Procesamiento holistico del fotograma: no requiere extraccion previa de marcas viales.
- Robusto ante marcas viales ausentes, borrosas u ocultas, curvas cerradas, intersecciones urbanas, lluvia y noche.
- Soporte de cuantizacion INT8 con perdida minima de precision (mAP@50 de 0,966 frente a 0,969 en FP32).
- Exportacion a ONNX para inferencia standalone con ONNX Runtime.
- Integracion en el stack VisionPilot como rama de percepcion lateral.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Lane Keeping Assist (LKAS): el modelo predice la trayectoria lateral futura a partir de un unico fotograma, permitiendo correcciones de direccion suaves incluso cuando las marcas viales son intermitentes o inexistentes.
- Highway pilot: con 64 waypoints sobre el campo visual completo, alimenta el modulo de control lateral para mantener el vehiculo centrado en autopistas durante trayectos largos.
- Control lateral sin mapa (mapless): al no depender de HD maps ni de la extraccion de carriles, es adecuado para despliegue en carreteras no cartografiadas.
- Fusion con el Safety Guardian: sus salidas (xp, h_vector) se integran en el modulo de fusion lateral de VisionPilot junto a AutoSpeed y AutoDrive para validacion de seguridad.
- Despliegue embebido en vehiculo: con 8,22 M de parametros y 8,37 GFLOPs, la variante INT8 en ONNX Runtime puede ejecutarse en plataformas de computo automotriz de bajo consumo.
- Analisis offline de grabaciones: procesar videos de camara frontal para reconstruir trayectorias de referencia y evaluar el comportamiento de un sistema de conduccion.
- Conduccion nocturna y con mal tiempo: la prediccion holistico del fotograma mantiene el rendimiento en condiciones donde la deteccion clasica de carriles falla.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de validacion (particion 10% de TuSimple, OpenLane y CurveLanes):

| Precision | mAP@50 | mAP |
|---|---|---|
| FP32 | 0,969 | 0,955 |
| INT8 | 0,966 | 0,952 |

No se han publicado resultados de benchmarks adicionales (como comparativas con otros modelos de path prediction) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 8,22 M de parametros, el modelo FP32 ocupa aproximadamente 33 MB en pesos y la variante INT8 alrededor de 8 MB, mas el buffer de activaciones para una entrada de 1024x512.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el modelo esta disenado para plataformas automotrices embebidas y GPUs de gama media.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores), asi como en hardware embebido tipo Jetson.
- Opciones de despliegue: PyTorch (AutoSteerNetworkInfer), ONNX Runtime (FP32 e INT8), integracion en VisionPilot.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el coste de 8,37 GFLOPs sugiere inferencia en tiempo real en hardware automotriz, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoSteer 2.0 | 8,22 M | 1024x512 RGB | 64 waypoints (xp, h_vector) | Apache 2.0 | Hugging Face, PyTorch y ONNX |
| AutoSteer 1.0 (legacy) | no disponible | 6x80x160 mascaras EgoLanes (t-1, t) | Angulo de direccion en 61 bins | Apache 2.0 | Hugging Face, PyTorch y ONNX FP32 |
| EgoLanes (AutowareFoundation) | no disponible | no disponible | Mascaras de carril | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre AutoSteer 2.0 y otros modelos de path prediction en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision sin capacidades de lenguaje: no genera texto, no razona y no soporta instrucciones.
- Depende de una unica camara frontal monocular; no utiliza informacion de otras camaras ni de sensores como LiDAR.
- La precision se ha evaluado sobre un benchmark combinado de TuSimple, OpenLane y CurveLanes; el rendimiento en dominios no representados (por ejemplo, carreteras no asfaltadas o condiciones extremas) no esta documentado.
- No se especifican sesgos conocidos ni analisis de fallos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales de seguridad para uso en vehiculos reales.
- Para produccion en conduccion autonoma se recomienda validacion exhaustiva y el uso conjunto con los modulos de seguridad de VisionPilot (Safety Guardian).
- La variante INT8 presenta una perdida minima de precision (mAP@50 de 0,966 frente a 0,969), pero debe verificarse en el dominio de despliegue concreto.

## Enlaces

- Hugging Face: https://huggingface.co/AutowareFoundation/auto_steer
- Repositorio GitHub de AutoSteer: https://github.com/autowarefoundation/auto_steer
- VisionPilot: https://github.com/autowarefoundation/vision_pilot
- AutoSpeed: https://huggingface.co/AutowareFoundation/auto_speed
- AutoDrive: https://huggingface.co/AutowareFoundation/auto_drive
- EgoLanes: https://huggingface.co/AutowareFoundation/ego_lanes
- Dataset TuSimple: https://www.kaggle.com/datasets/manideep1108/tusimple
- Dataset OpenLane: https://github.com/OpenDriveLab/OpenLane
- Dataset CurveLanes: https://github.com/SoulmateB/CurveLanes
