# AutowareFoundation/meteor2

## Resumen

METEOR2 es una red neuronal multi-tarea de percepcion surround-view para conduccion autonoma, desarrollada por Autoware Foundation (con codigo y receta de entrenamiento en el repositorio tier4/METEOR). Toma como entrada 8 camaras a 1152 × 648 junto con velocidad del ego, aceleracion longitudinal e historial de ego-movimiento, y produce en una sola pasada: segmentacion BEV, cajas 3D orientadas con prediccion de trayectoria a 3 s, ocupacion semantica 3D, profundidad metrica, segmentacion y deteccion 2D, estado de semaforo, campo de riesgo y una trayectoria del ego a 6 s (tres candidatos, con puntos de ruta opcionales). No requiere mapa HD, LiDAR ni radar.

Es la segunda generacion de METEOR y se publica en dos formas de la misma red que solo difieren en el "lift" de camara a BEV: la forma Gather (lift geometrico exacto, calibracion como entrada en tiempo de ejecucion, 19,4 M de parametros) y la forma NPU (mapas de bajo rango aprendidos y destilados del lift geometrico, 370,3 M de parametros, sin operadores de remuestreo como Gather, ScatterND o GridSample). La red usa un backbone ResNet-18 con FPN-lite, un encoder BEV de 400 × 250 celdas a 0,4 m y cabezas por tarea. Se distribuye en ONNX (opset 17, formas estaticas, batch 1) y checkpoint PyTorch bajo licencia Apache-2.0, como modelo de referencia sin nodo ROS 2 de Autoware todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN-lite (stride 4) → features de columna ponderadas por profundidad → lift camara-BEV (geometrico o low-rank aprendido) + proyeccion al suelo → encoder BEV (400 × 250 @ 0,4 m, ±80 m × ±50 m) → cabezas por tarea |
| Parametros totales | Forma Gather: 19,4 M; forma NPU: 370,3 M (18,8 M de red + 351,5 M de mapas de lift) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (red de percepcion de un solo fotograma; sin memoria temporal) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos fp32; el script `build_trt_engine.py` permite construir motores TensorRT en fp32, fp16 o fp16 con la proyeccion de camara en fp32) |
| Idiomas soportados | No disponible (modelo de vision, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`.pt`) y ONNX opset 17 (sin operadores personalizados, formas estaticas, batch 1); motores TensorRT construidos localmente |

## Arquitectura y entrenamiento

METEOR2 procesa 8 vistas de camara en un orden fijo (`CAM_FRONT_WIDE`, `CAM_FRONT_LEFT`, `CAM_FRONT_RIGHT`, `CAM_BACK_WIDE`, `CAM_BACK_LEFT`, `CAM_BACK_RIGHT`, `CAM_FRONT_NARROW`, `CAM_BACK_NARROW`) a 1152 × 648 en RGB uint8, con la normalizacion dentro del grafo. Un backbone ResNet-18 con FPN-lite a stride 4 extrae caracteristicas de imagen que se agregan en features de columna ponderadas por profundidad; a continuacion se aplica el lift camara-BEV y una proyeccion al suelo para construir la rejilla BEV de 400 × 250 celdas a 0,4 m de resolucion (cobertura de ±80 m × ±50 m). Sobre esa rejilla actua un encoder BEV seguido de cabezas especificas por tarea. Es una red de un solo fotograma sin memoria temporal: la trayectoria del ego se apoya en la entrada de historial de ego-movimiento (4 s, 8 × 4 valores), no en un estado recurrente.

La diferencia entre las dos formas esta exclusivamente en el lift: la forma Gather usa un lift geometrico exacto con `K` y `T_cam_ego` como entradas en tiempo de ejecucion, por lo que el grafo no queda atado a una configuracion de camaras concreta; la forma NPU sustituye ese lift por mapas de bajo rango por bloques aprendidos mediante destilacion del lift geometrico, con la calibracion integrada en los pesos (referencia de 8 camaras), lo que elimina `Gather`, `ScatterND` y `GridSample` y permite desplegar en aceleradores sin operadores de remuestreo. No se dispone de datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO (no aplica en un modelo de percepcion); la receta de entrenamiento esta en `bevlane/train_meteorite.py` del repositorio tier4/METEOR.

## Capacidades

- Segmentacion BEV con 9 clases a 0,2 m de resolucion.
- Deteccion 3D de cajas orientadas (vehiculo y peaton) con indicador de aparcado/detenido y prediccion de trayectoria por agente a 3 s.
- Ocupacion semantica 3D con 10 clases, cobertura de ±40 m, voxeles de 0,4 m y 16 bins de altura.
- Estimacion de profundidad metrica por vista.
- Segmentacion semantica 2D (21 clases) y deteccion 2D (10 clases).
- Prediccion de trayectoria del ego con 3 candidatos a 3 s y 6 s en pasos de 0,5 s, con puntos de ruta opcionales (vector de ceros = sin ruta).
- Estado de semaforo relevante para el ego y campo de riesgo por area.
- No requiere mapa HD, LiDAR ni radar; las entradas adicionales son velocidad del ego, aceleracion longitudinal e historial de ego-movimiento.
- No es un modelo de lenguaje: no tiene tool calling, agentes, capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Percepcion surround-view en vehiculos autonomos: la red sustituye a un conjunto de modelos separados (deteccion 3D, segmentacion BEV, ocupacion, profundidad) con una sola pasada sobre 8 camaras, lo que simplifica el pipeline de percepcion y reduce la latencia total al evitar inferencias encadenadas.
- Planificacion de trayectoria a corto plazo: la salida de trayectoria del ego a 6 s con tres candidatos y puntos de ruta opcionales alimenta directamente un planificador de movimiento en un stack tipo Autoware, sin necesidad de mapa HD.
- Deteccion de obstaculos y espacio libre para navegacion urbana: la ocupacion semantica 3D con 10 clases y voxeles de 0,4 m permite distinguir clases de obstaculo y estimar espacio transitable en un radio de ±40 m.
- Prediccion de comportamiento de agentes: las cajas 3D con indicador de aparcado/detenido y trayectoria a 3 s por agente sirven como entrada a modulos de prediccion de intenciones y evitacion de colisiones.
- Despliegue en plataformas con NPU: la forma NPU, con la calibracion integrada en los pesos y sin operadores de remuestreo, esta pensada para aceleradores que no soportan `Gather`, `ScatterND` o `GridSample`, manteniendo un rendimiento casi identico a la forma Gather (vehiculo AP 0,488 frente a 0,495).
- Validacion y simulacion offline: los checkpoints PyTorch y los ficheros ONNX con formas estaticas y batch 1 permiten reproducir las salidas en pipelines de evaluacion o en bucle abierto sobre datasets de conduccion.
- Investigacion en percepcion end-to-end: al publicarse como modelo de referencia con receta de entrenamiento y herramientas en el repositorio tier4/METEOR, sirve como base para experimentos de lift camara-BEV, destilacion de mapas de lift o nuevas cabezas de tarea.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de validacion interno (camaras + historial de ego-movimiento, sin mapa HD, LiDAR ni radar):

| Modelo | Vehicle AP | Pedestrian AP | BEV mIoU | OCC mIoU | ADE 3 s | ADE 6 s (con ruta) | ADE 6 s (sin ruta) |
|---|---|---|---|---|---|---|---|
| METEOR2, forma Gather | 0,495 | 0,213 | 0,186 | 0,197 | 0,554 m | 1,424 m | 1,529 m |
| METEOR2, forma NPU | 0,488 | 0,212 | 0,185 | 0,190 | 0,559 m | 1,431 m | 1,532 m |

Notas de medida: Vehicle/Pedestrian AP es AP de cajas en BEV; OCC mIoU es la media sobre las clases ocupadas (excluyendo espacio libre); ADE es el error L2 medio de los waypoints a pasos de 0,5 s, medido con `METEOR_KIN_STOP_GATE=0.3`. La fila de la forma Gather usa la cabeza OCC de dos bloques (`--occ-deep 2`). Las cifras se midieron con los checkpoints PyTorch en precision mixta; los ficheros ONNX reproducen las salidas fp32 de PyTorch dentro de las tolerancias indicadas en la seccion Provenance de la model card, pero la tabla no se volvio a medir a traves de los ONNX.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia de tamano de artefacto, la forma Gather ocupa 82 MB en ONNX (78 MB en `.pt`) y la forma NPU 1,48 GB en ONNX (1,48 GB en `.pt`).
- GPU recomendadas: no se especifican modelos concretos; la forma Gather esta orientada a GPUs y la forma NPU a aceleradores sin operadores de remuestreo. El repositorio incluye `build_trt_engine.py` para construir motores TensorRT en fp32, fp16 o fp16 con la proyeccion de camara en fp32, lo que sugiere despliegue en GPUs NVIDIA.
- Cabe en GPU de consumo: no disponible (no se indica si la forma Gather cabe en GPUs consumer; por tamano de pesos de 19,4 M de parametros es plausible, pero no hay dato publicado).
- Opciones de despliegue: ONNX Runtime (opset 17, formas estaticas, batch 1) y TensorRT mediante `build_trt_engine.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision). No existe todavia nodo ROS 2 de Autoware.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. La model card solo referencia a su predecesor, METEOR (primera generacion), sin tabla comparativa de metricas.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| METEOR2 (forma Gather) | 19,4 M | 8 camaras 1152 × 648 + ego-motion | Apache-2.0 | ONNX + PyTorch en Hugging Face |
| METEOR2 (forma NPU) | 370,3 M | 8 camaras 1152 × 648 + ego-motion (calibracion en pesos) | Apache-2.0 | ONNX + PyTorch en Hugging Face |
| METEOR (1.ª generacion) | No disponible | No disponible | No disponible | Hugging Face (AutowareFoundation/meteor) |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo de referencia: no existe todavia un nodo ROS 2 de Autoware para integrarlo en produccion.
- Sin memoria temporal: es una red de un solo fotograma; la trayectoria del ego depende del historial de ego-movimiento como entrada, no de un estado recurrente.
- La forma NPU tiene la calibracion integrada en los pesos para una configuracion de referencia de 8 camaras; no es adaptable a otra calibracion sin reentrenar o redestilar.
- Las metricas publicadas corresponden a un conjunto de validacion interno, no a benchmarks publicos estandar, y se midieron en PyTorch en precision mixta, no a traves de los ficheros ONNX.
- Los videos de demostracion se renderizaron con checkpoints de desarrollo; los pesos v1.0 liberados se entrenaron mas (cabeza de ocupacion), por lo que sus salidas difieren ligeramente.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (no aplica en sentido estricto a un modelo de percepcion) ni limitaciones de idioma.
- No se distribuyen motores TensorRT: deben construirse localmente con `build_trt_engine.py`.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no se indican restricciones adicionales en la informacion disponible.
- El repositorio ocupa 3,2 GB, principalmente por los checkpoints y ONNX de la forma NPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutowareFoundation/meteor2
- METEOR (primera generacion): https://huggingface.co/AutowareFoundation/meteor
- Dataset de escenas de demo: https://huggingface.co/datasets/AutowareFoundation/meteor-demo-scenes
- Codigo, receta de entrenamiento y herramientas: https://github.com/tier4/METEOR
- Demo forma Gather: https://huggingface.co/AutowareFoundation/meteor2/resolve/main/media/meteor2_gather_demo.mp4
- Demo forma NPU: https://huggingface.co/AutowareFoundation/meteor2/resolve/main/media/meteor2_npu_demo.mp4
