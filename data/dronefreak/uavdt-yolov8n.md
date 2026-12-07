# dronefreak/uavdt-yolov8n

## Resumen

uavdt-yolov8n es un detector de objetos YOLOv8n afinado por el usuario dronefreak sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de imágenes aéreas capturadas por drones en entornos de tráfico urbano. El modelo parte de los pesos preentrenados de Ultralytics YOLOv8 y se ha reentrenado para la detección de vehículos en vista cenital, una tarea con características muy distintas a la detección en imágenes naturales: objetos de pocos píxeles, gran densidad de instancias y fuerte desbalance de escalas.

El modelo forma parte de DetectionBench, un framework del mismo autor orientado a reproducir recetas de entrenamiento y evaluación idénticas entre distintos detectores sobre varios datasets reales. Esto lo convierte en una pieza de referencia dentro de una comparativa homogénea, más que en un checkpoint aislado. Con 3,02 millones de parámetros y 8,7 GFLOPs a 640 px, es el miembro más ligero del zoo de modelos publicado para UAVDT.

Su relevancia práctica reside en el tamaño: cabe en cualquier GPU consumer e incluso en dispositivos embebidos, lo que lo hace útil como línea base de bajo coste para vigilancia de tráfico aéreo, aunque sus métricas absolutas son modestas (27,8 % de mAP@50 en el split de test) y quedan por debajo de alternativas como RF-DETR Nano o YOLO26n en el mismo benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo YOLOv8 (backbone CSPDarknet con cuello PAN-FPN y cabeza de detección desacoplada) |
| Parametros totales | 3.021.833 (3,02 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen, 640 px en la receta de referencia) |
| Tipos de cuantizacion | No disponible en la información proporcionada (formato PyTorch nativo; cuantización INT8/FP16 no documentada por el autor) |
| Idiomas soportados | No aplica (modelo de visión sin componente lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | best.pt (PyTorch vía Ultralytics); el repo declara safetensors en los tags, aunque el uso documentado carga best.pt |
| Carga computacional | 8,7 GFLOPs a 640 px |
| Tarea | Detección de objetos (object-detection) |
| Dataset de entrenamiento | dronefreak/UAVDT |
| Modelo base | Ultralytics/YOLOv8 (fine-tune) |

## Arquitectura y entrenamiento

La arquitectura es la de YOLOv8n estándar de Ultralytics: un backbone convolucional con bloques C2f y conexiones residuales, un cuello PAN-FPN para fusionar características multi-escala y una cabeza de detección anclada libre (anchor-free) con ramas separadas de clasificación y regresión. El modelo se inicializa desde los pesos preentrenados de YOLOv8 y se afina sobre UAVDT, un dataset de vídeo aéreo con anotaciones de vehículos (coches, camiones y autobuses) en escenas de tráfico urbano capturadas desde dron.

No se detallan en la información disponible el número de épocas, la composición exacta del split de entrenamiento, el tamaño de imagen usado durante el fine-tune ni si se aplicaron técnicas de aumento específicas para objetos pequeños (mosaic, copypaste, multi-escala). Tampoco se documenta el uso de destilación, poda o decodificación especulativa. La evaluación se realizó con el pipeline `detectionbench-evaluate` del proyecto DetectionBench, lo que garantiza que las métricas son comparables con el resto de modelos del zoo publicado por el autor.

## Capacidades

- Detección de objetos en imágenes aéreas: localiza y clasifica vehículos en vista cenital capturados por dron.
- Detección de objetos pequeños: el fine-tune sobre UAVDT está orientado a instancias de pocos píxeles, típicas de la imagery aérea.
- Detección multi-clase dentro de la taxonomía de UAVDT (categorías de vehículos del dataset).
- Inferencia sobre imágenes individuales y sobre flujos de vídeo mediante `model.predict` de Ultralytics.
- Exportación a otros formatos de despliegue a través de Ultralytics (ONNX, TensorRT, OpenVINO, CoreML), aunque el autor no documenta exportaciones verificadas.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un detector puro, sin componente generativo.
- No tiene capacidades multilingües, de visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Vigilancia de tráfico urbano con drones: el modelo detecta vehículos en tomas cenitales y puede alimentar un contador de ocupación por carril; su bajo coste computacional (8,7 GFLOPs) permite procesar vídeo en tiempo real en hardware modesto.
- Línea base para investigación en detección aérea: sirve como referencia reproducible dentro de DetectionBench para comparar nuevos detectores con una receta de entrenamiento idéntica.
- Despliegue en dispositivos embebidos o edge: con 3,02 M de parámetros, es viable en placas como Jetson Nano o Raspberry Pi con acelerador, donde modelos de decenas de millones de parámetros no caben con latencia aceptable.
- Monitorización de aparcamiento aéreo: detección de vehículos estacionados en imágenes de dron para estimar ocupación de plazas en recintos grandes.
- Análisis de densidad de tráfico en estudios de movilidad: el modelo puede preprocesar secuencias aéreas para extraer cajas de vehículos que después alimenten un pipeline de tracking.
- Prototipado rápido de sistemas de visión aérea: al cargarse con `hf_hub_download` y `YOLO(weights)` en pocas líneas, es adecuado para validar hipótesis antes de invertir en un detector mayor.
- Filtrado previo en pipelines de anotación: generar preanotaciones automáticas sobre nuevo material aéreo para que anotadores humanos solo revisen, reduciendo coste de etiquetado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT, evaluados con `detectionbench-evaluate` (no verificados de forma independiente):

| Métrica | Valor (%) |
|---|---|
| mAP@50 | 27,8 |
| mAP@50-95 | 15,34 |
| Precision | 35,42 |
| Recall | 33,61 |
| F1 | 34,49 |
| Parámetros | 3,2 M |
| FLOPs | 8,7 B (a 640 px) |

Comparativa dentro del zoo de UAVDT publicado por el autor (mAP@50 / mAP@50-95):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLOv8n (este modelo) | 27,80 | 15,34 | 35,42 | 33,61 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 para el modelo (3,02 M de parámetros, unos 12 MB de pesos); el consumo real depende del tamaño de lote y de la resolución de entrada.
- GPU recomendadas: cualquier GPU moderna sirve; para producción en servidor, T4, L4, A10 o A100 sobran para este tamaño. En consumer, RTX 3060, RTX 4060 o superiores ofrecen latencias de milisegundos.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, incluidas GTX 1650 o RTX 3050 portátiles.
- Opciones de despliegue: Ultralytics (PyTorch nativo), exportación a ONNX Runtime, TensorRT, OpenVINO, CoreML o TFLite mediante la API de exportación de Ultralytics; también es posible servirlo con TorchServe o como microservicio FastAPI. No se documenta integración con vLLM ni llama.cpp, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia cualitativa, 8,7 GFLOPs a 640 px es una carga muy baja para GPUs modernas, pero el autor no publica mediciones de latencia ni FPS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | mAP@50 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uavdt-yolov8n (este) | 3,02 M | Imagen 640 px | 27,80 | AGPL-3.0 | Hugging Face |
| YOLO26n | No disponible | No disponible | 28,88 | No disponible en la información | Zoo DetectionBench |
| YOLO11n | No disponible | No disponible | 28,56 | No disponible en la información | Zoo DetectionBench |
| RF-DETR Nano | No disponible | No disponible | 32,78 | No disponible en la información | Zoo DetectionBench |

Dentro de la categoría de detectores ligeros evaluados sobre UAVDT, este checkpoint es el de menor mAP@50 de la comparativa publicada, aunque también el de menor coste computacional declarado. RF-DETR Nano obtiene 5 puntos más de mAP@50 y precisiones muy superiores (73,6 % frente a 35,42 %), a costa de una arquitectura transformer con mayor complejidad de despliegue. YOLO26n y YOLO11n superan ligeramente a este modelo con recetas de entrenamiento más recientes.

## Limitaciones y advertencias

- Rendimiento modesto: 27,8 % de mAP@50 y 15,34 % de mAP@50-95 indican que el detector falla en una fracción importante de objetos, especialmente en escenas densas o con oclusiones.
- Precision y recall bajos (35,42 % y 33,61 %): produce muchos falsos positivos y omite aproximadamente dos tercios de los objetos reales en el split de test; no es adecuado para aplicaciones críticas sin un paso de verificación posterior.
- Especialización estrecha: entrenado exclusivamente sobre UAVDT, con su taxonomía de vehículos y sus condiciones de captura; el rendimiento fuera de ese dominio (otra altitud, otro sensor, otras clases) no está caracterizado y probablemente se degrade.
- Sesgos de dataset: UAVDT procede de escenas de tráfico urbano en localizaciones concretas; el modelo puede heredar sesgos de iluminación, clima y geografía presentes en el conjunto.
- Riesgo de alucinación en sentido amplio: como todo detector, puede generar cajas espurias sobre texturas o estructuras que se parecen a vehículos (sombras, tejados, marcas viales).
- Licencia AGPL-3.0: el uso comercial en servicios en red obliga a liberar el código fuente derivado bajo la misma licencia; para productos propietarios conviene evaluar una licencia comercial de Ultralytics o sustituir el modelo.
- Sin verificación independiente: las métricas del model-index están marcadas como no verificadas y provienen del propio autor.
- Documentación incompleta: no se detallan épocas, aumentos de datos, resolución de entrenamiento ni protocolo de selección del checkpoint, lo que dificulta la reproducibilidad fuera de DetectionBench.
- Formato de pesos ambiguo: los tags declaran safetensors pero el ejemplo de uso carga `best.pt`; conviene verificar qué artefactos están realmente disponibles en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov8n
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Paper de referencia UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Repositorio oficial de Ultralytics: https://github.com/ultralytics/ultralytics
