# AutowareFoundation/meteor2

## Resumen

METEOR2 es una red neuronal multi-tarea para conducción autónoma desarrollada por Autoware Foundation, segunda generación del modelo METEOR. Toma como entrada ocho cámaras a 1152 × 648 píxeles junto con la velocidad del ego y un historial de movimiento propio, y produce en una sola pasada hacia delante un conjunto amplio de salidas: segmentación BEV (9 clases a 0,2 m), cajas 3D orientadas con predicción de trayectoria a 3 s, ocupación semántica 3D (10 clases en un volumen de ±40 m con celdas de 0,4 m y 16 niveles de altura), profundidad métrica, segmentación y detección 2D, estado de semáforo y una trayectoria del ego a 6 s con tres candidatos.

El modelo se distribuye en dos formas de la misma red que solo difieren en el mecanismo de proyección de cámara a BEV: una forma "Gather" con elevación geométrica exacta que recibe la calibración como entrada en tiempo de ejecución, y una forma "NPU" con mapas de bajo rango aprendidos y destilados de la elevación geométrica, pensada para aceleradores sin operadores de remuestreo. La forma Gather tiene 19,4 M de parámetros y la NPU 370,3 M (18,8 M de red más 351,5 M de mapas de elevación).

Es relevante porque demuestra que una red de tamaño contenido (backbone ResNet-18) puede resolver simultáneamente percepción, ocupación y planificación de trayectoria sin HD map, LiDAR ni radar, y porque ofrece una variante compatible con ONNX estándar (opset 17, sin operadores personalizados) lista para desplegar en GPU o en aceleradores NPU. Se publica como modelo de referencia; todavía no existe un nodo de Autoware (ROS 2) que lo integre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN-lite (stride 4) → columnas ponderadas por profundidad → elevación cámara-BEV (geométrica o aprendida de bajo rango) + proyección al suelo → encoder BEV (400 × 250 a 0,4 m, ±80 m × ±50 m) → cabezas de tarea |
| Parámetros totales | Forma Gather: 19,4 M; forma NPU: 370,3 M (18,8 M de red + 351,5 M de mapas de elevación) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión de fotograma único; historial de movimiento del ego de 4 s, 8 × 4 valores) |
| Tipos de cuantización | No disponible (se distribuyen pesos fp32 en PyTorch y ONNX; los motores TensorRT se construyen localmente) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (.pt) y ONNX (opset 17, sin operadores personalizados, formas estáticas, batch 1); TensorRT se compila localmente |

## Arquitectura y entrenamiento

La red procesa ocho vistas de cámara en un orden fijo (CAM_FRONT_WIDE, CAM_FRONT_LEFT, CAM_FRONT_RIGHT, CAM_BACK_WIDE, CAM_BACK_LEFT, CAM_BACK_RIGHT, CAM_FRONT_NARROW, CAM_BACK_NARROW) a 1152 × 648 por cámara en RGB uint8, con la normalización dentro del grafo. Un backbone ResNet-18 con FPN-lite a stride 4 genera características que se convierten en columnas ponderadas por profundidad; estas se elevan al plano BEV mediante una de dos estrategias: elevación geométrica exacta usando las matrices intrínsecas y extrínsecas como entradas en tiempo de ejecución (forma Gather), o mapas de bajo rango aprendidos y destilados de la elevación geométrica, con la calibración incorporada en los pesos para una configuración de referencia de ocho cámaras (forma NPU). El encoder BEV opera sobre una rejilla de 400 × 250 celdas de 0,4 m que cubre ±80 m × ±50 m, y de él cuelgan las cabezas de segmentación BEV, cajas 3D, ocupación, profundidad, 2D, semáforo y trayectoria del ego.

El modelo no tiene memoria temporal: es de fotograma único, y la trayectoria del ego lee el historial de movimiento propio como entrada. Entre las entradas adicionales figuran la velocidad del ego, la aceleración longitudinal, el historial de movimiento (4 s, 8 × 4 valores) y puntos de ruta opcionales (ceros indican ausencia de ruta). La forma NPU evita operadores como Gather, ScatterND y GridSample, usando solo Conv, MatMul constante, Slice y Add, lo que la hace apta para aceleradores sin operadores de remuestreo. La model card no detalla el número de tokens ni la composición del dataset de entrenamiento; solo indica que las métricas se midieron sobre un conjunto de validación interno y que los vídeos de demostración se renderizaron con checkpoints de desarrollo, mientras que los pesos v1.0 publicados se entrenaron más (cabeza de ocupación).

## Capacidades

- Segmentación BEV con 9 clases a resolución de 0,2 m.
- Detección de cajas 3D orientadas (vehículo y peatón) con indicador de aparcado/detenido y predicción de trayectoria por agente a 3 s.
- Ocupación semántica 3D con 10 clases en un volumen de ±40 m, celdas de 0,4 m y 16 niveles de altura.
- Estimación de profundidad métrica por cámara.
- Segmentación semántica 2D con 21 clases y detección 2D con 10 clases.
- Predicción de trayectoria del ego con tres candidatos a 3 s y 6 s en pasos de 0,5 s, con puntos de ruta opcionales.
- Clasificación del estado de semáforo relevante para el ego.
- Campo de riesgo de área.
- Funcionamiento sin HD map, LiDAR ni radar; solo cámaras y datos de movimiento propio.
- Inferencia en una sola pasada hacia delante por fotograma; sin memoria temporal entre fotogramas.
- No soporta tool calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Percepción surround para conducción autónoma urbana: el modelo consume las ocho cámaras y entrega simultáneamente cajas 3D, segmentación BEV y ocupación, de modo que un stack de planificación puede razonar sobre el entorno sin depender de LiDAR ni de un mapa de alta definición.
- Planificación de trayectoria integrada: la salida de trayectoria del ego a 6 s con tres candidatos permite alimentar directamente un módulo de control o de selección de maniobra, usando los puntos de ruta opcionales para condicionar la ruta hacia un destino.
- Detección de obstáculos y peatones en vehículos de reparto o robots de baja velocidad: la combinación de cajas 3D con indicador de aparcado/detenido y predicción de trayectoria por agente a 3 s resulta adecuada para entornos de logística urbana.
- Evaluación de ocupación para navegación en espacios libres: la rejilla de ocupación semántica de ±40 m con 16 niveles de altura permite distinguir obstáculos elevados (ramas, señales) de obstáculos a nivel del suelo en robots móviles.
- Despliegue en aceleradores NPU embebidos: la forma NPU, con solo Conv, MatMul constante, Slice y Add, permite ejecutar percepción y planificación en plataformas sin operadores de remuestreo, reduciendo el coste energético frente a una GPU.
- Investigación y reproducción de referencia: al publicarse pesos PyTorch y ONNX con receta de entrenamiento en el repositorio de tier4/METEOR, sirve como base reproducible para experimentar con elevación cámara-BEV geométrica frente a aprendida.
- Validación de stacks de autonomía en simulación: las salidas multi-tarea permiten comparar la percepción y la planificación del modelo contra un ground truth en escenarios sintéticos, sin necesidad de sensores adicionales.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validación interno (cámaras e historial de movimiento del ego, sin HD map, LiDAR ni radar). AP = BEV box AP; OCC mIoU = media sobre las clases ocupadas (espacio libre excluido); ADE = error L2 medio de los waypoints en pasos de 0,5 s, medido con `METEOR_KIN_STOP_GATE=0.3`.

| Modelo | Vehicle AP | Pedestrian AP | BEV mIoU | OCC mIoU | ADE 3 s | ADE 6 s (con ruta) | ADE 6 s (sin ruta) |
|---|---|---|---|---|---|---|---|
| METEOR2, forma Gather | 0,495 | 0,213 | 0,186 | 0,197 | 0,554 m | 1,424 m | 1,529 m |
| METEOR2, forma NPU | 0,488 | 0,212 | 0,185 | 0,190 | 0,559 m | 1,431 m | 1,532 m |

Las cifras se midieron con los checkpoints PyTorch en precisión mixta; los ficheros ONNX reproducen las salidas fp32 de PyTorch dentro de las tolerancias indicadas en la model card, pero la tabla no se volvió a medir a través de los ONNX. La fila de la forma Gather usa la cabeza OCC de dos bloques (`--occ-deep 2`). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia de tamaño de artefacto, la forma Gather ocupa 82 MB en ONNX y 78 MB en PyTorch; la forma NPU ocupa 1,48 GB en ambos formatos, dominada por los mapas de elevación.
- GPU recomendadas: no especificadas en la model card. La forma Gather usa GridSample y está orientada a GPU; la forma NPU está pensada para aceleradores sin operadores de remuestreo.
- ¿Cabe en GPU de consumo? No confirmado. Por tamaño de pesos, la forma Gather (19,4 M de parámetros) es claramente candidata a GPU de consumo, pero la información proporcionada no lo verifica.
- Opciones de despliegue: ONNX Runtime y TensorRT (los motores se compilan localmente a partir de los ONNX, ya que no se distribuyen). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La demostración se reproduce a 5 Hz y se presenta a doble velocidad, pero no se publican medidas de latencia ni de throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de conducción autónoma multi-tarea (por ejemplo, variantes de BEVFormer, BEVDet o la primera generación METEOR), ni datos de parámetros, contexto o rendimiento de alternativas que permitan una tabla rigurosa.

## Limitaciones y advertencias

- Es un modelo de referencia: no existe todavía un nodo de Autoware (ROS 2) que lo integre, por lo que su uso en producción requiere trabajo de integración propio.
- Sin memoria temporal: es una red de fotograma único; la coherencia entre fotogramas depende solo de las entradas de historial de movimiento del ego.
- Depende de una configuración de cámara concreta: la forma NPU incorpora la calibración en los pesos para una configuración de referencia de ocho cámaras, por lo que no es portable a otro rig sin reentrenamiento o destilación; la forma Gather sí acepta calibración en tiempo de ejecución.
- No usa HD map, LiDAR ni radar: el rendimiento puede degradarse en condiciones en las que esos sensores aportarían información (oclusiones, mala iluminación, mal tiempo).
- Las métricas publicadas provienen de un conjunto de validación interno, no de un benchmark público independiente, y no se han vuelto a medir a través de los ficheros ONNX.
- Los vídeos de demostración se generaron con checkpoints de desarrollo y los pesos v1.0 entrenaron más la cabeza de ocupación, por lo que las salidas pueden diferir ligeramente de lo mostrado.
- Los motores TensorRT no se distribuyen: deben compilarse localmente según la arquitectura de GPU y la versión de TensorRT, lo que añade un paso de despliegue y posibles diferencias numéricas.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en un producto final.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; al tratarse de un modelo perceptivo, los errores se manifiestan como detecciones falsas o trayectorias incorrectas, con implicaciones de seguridad en un vehículo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutowareFoundation/meteor2
- Modelo predecesor METEOR: https://huggingface.co/AutowareFoundation/meteor
- Código, receta de entrenamiento y herramientas: https://github.com/tier4/METEOR
- Dataset de escenas de demostración: https://huggingface.co/datasets/AutowareFoundation/meteor-demo-scenes
- Vídeo de demostración, forma Gather: https://huggingface.co/AutowareFoundation/meteor2/resolve/main/media/meteor2_gather_demo.mp4
- Vídeo de demostración, forma NPU: https://huggingface.co/AutowareFoundation/meteor2/resolve/main/media/meteor2_npu_demo.mp4
