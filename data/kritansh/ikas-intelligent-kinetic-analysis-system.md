# kritansh/IKAS-Intelligent-Kinetic-Analysis-System

## Resumen

IKAS (Intelligent Kinetic Analysis System) es un conjunto de pesos de visión por computador basados en YOLOv8m, publicados por el usuario kritansh en Hugging Face. Incluye dos variantes: un modelo de segmentación de instancias (YOLOv8m-seg) y un modelo de detección de cajas delimitadoras (YOLOv8m), ambos ajustados para una única clase denominada `rock_fragment`. El objetivo del sistema es la detección no invasiva y la medición de velocidad de fragmentos de roca en vídeos de alta velocidad, sustituyendo la instrumentación física por análisis visual de fotogramas.

El modelo no es un modelo de lenguaje: es un detector/segmentador convolucional pensado para pipelines de visión artificial. Se apoya en la librería Ultralytics y en el formato ONNX para despliegue. El repositorio ocupa 0,6 GB e incluye checkpoints base (YOLOv8m, YOLOv8m-seg, YOLOv8x-seg, YOLO11n y YOLO26n) junto con los pesos ajustados y material de demostración.

Su relevancia es acotada y de nicho: sirve como referencia para aplicaciones de cinemática experimental (ensayos balísticos, caída de rocas, dispersión de escombros) donde se requiere convertir desplazamiento en píxeles a velocidad real en m/s mediante calibración de cámara pin-hole u homografía planar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m y YOLOv8m-seg (CNN, familia Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye `best.pt` y `best.onnx`; sin variantes GGUF/INT8 documentadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), ONNX (`.onnx`) |

## Arquitectura y entrenamiento

Ambos modelos pertenecen a la familia YOLOv8 de Ultralytics, una arquitectura CNN de una sola etapa con cabeza desacoplada para clasificación y regresión de cajas; la variante `-seg` añade una rama de prototipos de máscara para segmentación de instancias. Se parte de checkpoints preentrenados (`yolov8m-seg.pt` y `yolov8m.pt`) y se realiza un ajuste fino sobre un dataset de un solo clase (`rock_fragment`) orientado a fragmentos de roca en movimiento.

No se documenta en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de aumento específicas, aunque el dataset asociado está publicado en Hugging Face. Tampoco se detallan procesos de RLHF/DPO (no aplicables a este tipo de modelo). La innovación práctica del proyecto no reside en la arquitectura, sino en el pipeline de calibración que acompaña a los pesos: escalado pin-hole (`meters_per_px`), homografía planar con cuatro puntos de control y escalado temporal mediante `dt = 1 / Capture_FPS`, que permiten obtener velocidades en m/s a partir de las detecciones.

## Capacidades

- Detección de objetos de una única clase (`rock_fragment`) mediante cajas delimitadoras (YOLOv8m).
- Segmentación de instancias de la misma clase, con máscaras por objeto (YOLOv8m-seg).
- Seguimiento temporal de fragmentos entre fotogramas para estimar trayectorias y velocidades.
- Procesamiento de vídeo de alta velocidad (el material de demostración incluye capturas a 50 000 FPS).
- Conversión de desplazamiento en píxeles a unidades físicas mediante calibración de cámara (pin-hole u homografía).
- Exportación a ONNX para inferencia optimizada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Ensayos balísticos y de proyectiles: el modelo detecta y sigue fragmentos en vídeo de alta velocidad, y el pipeline de calibración convierte el desplazamiento en píxeles a velocidad en m/s, evitando sensores de contacto.
- Análisis de caída de rocas en minería o ingeniería civil: se usa la variante de segmentación para aislar fragmentos individuales en escenas con solapamiento y estimar su cinemática.
- Estudio de dispersión de escombros tras explosiones controladas: la detección multiobjeto con `imgsz=1280` permite rastrear múltiples fragmentos simultáneamente en cada fotograma.
- Investigación en mecánica de materiales: caracterización de la fragmentación de probetas (por ejemplo, huevos o rocas) en ensayos de impacto, usando las máscaras para medir áreas y formas.
- Monitorización de transporte de grava o áridos: la detección densa en exteriores (según los ejemplos de la model card) permite cuantificar partículas en cintas o vertidos.
- Automatización de laboratorio de cinética: integración en un dashboard (el proyecto incluye UI y despliegue con Docker) para resumir velocidades y trayectorias por ensayo de forma reproducible.

## Benchmarks y rendimiento

Métricas de validación en la época 100, según la model card:

| Variante | Tarea | imgsz | Box P | Box R | Box mAP@50 | Box mAP@50-95 | Mask mAP@50 | Mask mAP@50-95 |
|---|---|---|---|---|---|---|---|---|
| YOLOv8m-seg (`best.pt`) | Segmentación de instancias | 640 | 0,883 | 0,754 | 0,852 | 0,576 | 0,837 | 0,499 |
| YOLOv8m (`detection/best.pt`) | Detección de cajas | 800 | 0,821 | 0,679 | 0,772 | 0,535 | — | — |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor recomienda un preset para GPU de 8 GB o más (`imgsz=1280`, `conf=0.30–0.40`).
- GPU recomendadas: no se especifican modelos concretos; por el tamaño de YOLOv8m, cabría esperar funcionamiento en GPUs consumer de gama media-alta (RTX 3060/4060 en adelante), aunque no se confirma en la documentación.
- ¿Cabe en GPU consumer? No confirmado por el autor; el umbral indicado de 8 GB de VRAM sugiere que sí en tarjetas de 8 GB o más.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime (se incluye `best.onnx`); el proyecto menciona despliegue con Docker en el material de demostración. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IKAS YOLOv8m-seg (este) | Segmentación de instancias, 1 clase | no disponible | no aplica | Mask mAP@50 0,837 | MIT | Hugging Face |
| YOLOv8m-seg base (Ultralytics) | Segmentación de instancias, 80 clases (COCO) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 / comercial | Ultralytics |
| YOLOv8m base (Ultralytics) | Detección, 80 clases (COCO) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 / comercial | Ultralytics |

No se dispone de datos de benchmarks de los modelos base en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo de una sola clase (`rock_fragment`): no detecta otras categorías y no debe reutilizarse fuera de su dominio sin reentrenamiento.
- Riesgo de falsos positivos y negativos en escenas con brillos, oclusión o clutter; el autor recomienda activar `trial_mode` con `diff=6–10` en esos casos.
- La precisión de la velocidad depende críticamente de la calibración de la cámara (distancia, focal, zoom, homografía); errores de calibración se propagan directamente a las medidas en m/s.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling, agentes ni razonamiento.
- Licencia MIT: permite uso comercial, pero se recomienda verificar las licencias de los checkpoints base de Ultralytics (AGPL-3.0 o licencia comercial) si se redistribuyen derivados.
- Sin métricas publicadas de latencia ni de rendimiento en producción; el repositorio tiene 0 descargas y 0 likes, lo que indica escasa validación por la comunidad.
- No se documentan sesgos específicos del dataset ni su composición, lo que limita la evaluación de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kritansh/IKAS-Intelligent-Kinetic-Analysis-System
- Dataset en Hugging Face: https://huggingface.co/datasets/kritansh/IKAS-Intelligent-Kinetic-Analysis-System
- Repositorio GitHub: https://github.com/kirat11X/IKAS-Intelligent-Kinetic-Analysis-System
- Ultralytics (librería base): https://github.com/ultralytics/ultralytics
