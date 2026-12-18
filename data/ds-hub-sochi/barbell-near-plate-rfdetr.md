# ds-hub-sochi/barbell-near-plate-rfdetr

## Resumen

`barbell-near-plate-rfdetr` es un detector de objetos especializado desarrollado por ds-hub-sochi que localiza la cara frontal del disco de la barra más cercano a la cámara lateral durante un levantamiento de halterofilia. Se construye sobre RF-DETR (familia de detectores basados en DETR con backbone de visión moderno) y se distribuye como un paquete de tres exportaciones ONNX listas para inferencia, además de dos checkpoints PyTorch y sus configuraciones JSON.

El modelo resuelve un problema concreto de seguimiento visual en vídeo de entrenamiento: la detección fiable del disco cercano para alimentar un tracker con estimaciones del centro 2D de la barra. Emplea tres modos de inferencia complementarios (búsqueda a resolución completa 1280×1280, seguimiento sobre recorte 320×320 y reintento 576×576) que se combinan para reducir roturas de trayectoria y errores de centro.

Es relevante porque demuestra un flujo de trabajo completo de puesta a punto de un detector pequeño y específico de dominio (anotación asistida con VLM y SAM 3.1 de Meta, validación con métricas de tracking y exportación a ONNX/TensorRT) bajo licencia Apache 2.0, con pesos y checksums publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (transformer-based object detection, familia DETR); inicializado desde RF-DETR Medium |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 en TensorRT; exportaciones ONNX sin cuantizar documentadas |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`plate_1280.onnx`, `plate_320.onnx`, `plate_retry_576.onnx`), PyTorch `.pth` (`plate-full.pth`, `plate-tracking.pth`), configuraciones `.json`, `manifest.json` con checksums |

## Arquitectura y entrenamiento

El modelo pertenece a la familia RF-DETR, un detector de objetos basado en arquitectura transformer (estilo DETR) con backbone de visión. Se inicializó desde RF-DETR Medium y se especializó en una única clase: la cara frontal del disco de barra cercano a la cámara lateral. El checkpoint `plate-full.pth` tiene resolución nativa 576×576 y se exporta también a 1280×1280 para búsqueda en fotograma completo; `plate-tracking.pth` tiene resolución nativa 320×320 y se usa para seguimiento sobre recorte.

La generación de anotaciones se realizó de forma automática combinando marcos de referencia de un VLM con SAM 3.1 de Meta para segmentar la barra en movimiento. El conjunto de validación de regresión contiene 12 vídeos, 3101 fotogramas consecutivos y 583 fotogramas con etiqueta SAM. El autor indica que la evaluación del reintento se hizo sobre un test conocido tras analizar sus errores, y que un test independiente con 10 000 fotogramas nuevos está en fase piloto de anotación. No se publican detalles sobre número total de imágenes de entrenamiento, épocas ni función de pérdida.

## Capacidades

- Detección de objetos de una única clase (disco de barra cercano) con salida en coordenadas `xyxy` y puntuación de confianza en píxeles de la imagen de entrada.
- Tres modos operativos: búsqueda en fotograma completo a 1280×1280, seguimiento sobre recorte a 320×320 y reintento a 576×576 cuando el tracker rechaza una observación.
- Estimación del centro 2D del disco como punto medio de los límites de la caja, útil para actualizar un tracker.
- Inferencia en CPU vía ONNX Runtime y en GPU vía TensorRT 10 con FP16.
- Integración con OpenCV y Python 3.10+ mediante la librería `rfdetr==1.12.1`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente perceptivo.

## Casos de uso

- Seguimiento de barra en vídeo de halterofilia: el modo de seguimiento a 320×320 sobre recorte mantiene el disco cercano localizado fotograma a fotograma con latencia P95 de 2,22 ms en H100, lo que permite alimentar un tracker en tiempo real con estimaciones de centro subpíxel.
- Análisis de trayectoria y cinemática del levantamiento: a partir de la secuencia de centros 2D estimados se puede calcular desplazamiento vertical, velocidad y puntos de estancamiento de la barra durante el tirón y el envión.
- Control de calidad en pipelines de vídeo de gimnasio: el reintento a 576×576 recupera el disco cuando el tracker pierde la observación, reduciendo las roturas de trayectoria (8 frente a 14 de YOLO en el test de regresión).
- Detección en directo con GPU de consumo: las exportaciones ONNX con TensorRT FP16 caben en GPUs NVIDIA modernas y permiten procesar vídeo a 30 fps o más con margen amplio.
- Etiquetado asistido de nuevos conjuntos de datos: las cajas del modelo pueden servir como preanotación para entrenar variantes en otras cámaras o con otros discos, reduciendo el coste de anotación manual.
- Integración en aplicaciones de corrección técnica: el centro del disco y su trayectoria pueden alimentar avisos automáticos sobre desviaciones de la barra respecto a la vertical.
- Despliegue en entornos sin GPU: al exportarse a ONNX, puede ejecutarse con ONNX Runtime en CPU para procesado por lotes de vídeos archivados.

## Benchmarks y rendimiento

Resultados del test de regresión del autor (12 vídeos, 3101 fotogramas, 583 con etiqueta SAM), medidos en una H100 con batch=1 y TensorRT FP16:

| Metrica | YOLO | RF-DETR con reintento |
|---|---:|---:|
| Fallos en fotogramas etiquetados | 6 | 6 |
| Roturas de trayectoria | 14 | 8 |
| Error medio del centro (px) | 1,71 | 1,05 |
| Error P95 del centro (px) | 4,41 | 3,87 |
| P95 búsqueda en fotograma completo (ms) | 11,59 | 8,78 |
| P95 seguimiento (ms) | 2,42 | 2,22 |

El autor advierte que el reintento se evaluó sobre un test conocido tras analizar sus errores y que falta un test independiente con 10 000 fotogramas nuevos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,6 GB y las exportaciones ONNX son ligeras, por lo que la inferencia cabe holgadamente en GPUs de consumo (estimación orientativa: menos de 2 GB en FP16).
- GPU recomendadas: NVIDIA con soporte CUDA y TensorRT 10 para el modo GPU; el autor midió latencias en H100. Cualquier RTX con TensorRT 10 debería funcionar.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 o superiores; no se han publicado mediciones específicas.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), TensorRT 10 (con caché por dispositivo), librería `rfdetr==1.12.1` para PyTorch, OpenCV para lectura de vídeo.
- Latencia y throughput: P95 de 8,78 ms en búsqueda completa y 2,22 ms en seguimiento sobre H100 con batch=1 y TensorRT FP16.

## Comparativa con modelos similares

| Modelo | Tipo | Clase | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| barbell-near-plate-rfdetr | RF-DETR especializado | Disco de barra cercano | 320/576/1280 | Apache 2.0 | Hugging Face |
| YOLO (línea base del autor) | Detector CNN | Disco de barra cercano | no disponible | no disponible | comparado en el test del autor |
| RF-DETR Medium (base) | RF-DETR genérico | COCO u otras clases | no disponible | no disponible | Roboflow / comunidad |

En el test de regresión del autor, RF-DETR con reintento reduce las roturas de trayectoria (8 frente a 14) y el error medio de centro (1,05 frente a 1,71 px) respecto a YOLO, con latencias P95 ligeramente menores en ambos modos. No se dispone de comparativas con otros detectores especializados en halterofilia.

## Limitaciones y advertencias

- Entrenado para una única clase y una única vista (cámara lateral, disco cercano); no generaliza a otros ángulos, discos o ejercicios sin reentrenamiento.
- El reintento se evaluó sobre un test conocido tras analizar sus errores; falta validación en un conjunto independiente de 10 000 fotogramas (en fase piloto de anotación).
- Las métricas se midieron en una H100 con TensorRT FP16; el rendimiento en GPUs de consumo o en CPU no está documentado.
- La anotación automática con VLM y SAM 3.1 puede introducir sesgos o errores sistemáticos en las etiquetas de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre precisión en producción.
- El modelo no incluye componente lingüístico ni de razonamiento; cualquier lógica de negocio debe añadirse externamente.
- No se publican detalles de composición del dataset, número de imágenes ni proceso de entrenamiento, lo que dificulta auditar sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ds-hub-sochi/barbell-near-plate-rfdetr
- Guía de entrenamiento (referenciada en la model card): `TRAINING.md` dentro del repositorio
- Configuraciones: `configs/plate-full.json`, `configs/plate-tracking.json`
- Checkpoints: `checkpoints/plate-full.pth`, `checkpoints/plate-tracking.pth`
- Checksums: `manifest.json`
- Librería RF-DETR: `pip install "rfdetr==1.12.1"` (repositorio oficial de RF-DETR no enlazado en la información disponible)
