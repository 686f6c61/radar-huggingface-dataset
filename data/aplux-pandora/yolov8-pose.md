# APLUX-Pandora/YOLOv8-Pose

## Resumen

YOLOv8-Pose es un modelo de estimación de pose humana multi-persona de una sola etapa, derivado de Ultralytics YOLOv8-Pose y empaquetado por APLUX-Pandora en formato AIDEM para su ejecución sobre la NPU Hexagon de Qualcomm (QNN HTP) con cuantización `w8a8`. Detecta cajas delimitadoras y 17 puntos clave COCO por persona en imágenes de 640x640, lo que lo convierte en una alternativa de despliegue en dispositivos edge con aceleración NPU en lugar de GPU o CPU.

El paquete incluye cinco variantes de escala (`yolov8n_pose`, `yolov8s_pose`, `yolov8m_pose`, `yolov8l_pose`, `yolov8x_pose`) y binarios precompilados para cuatro plataformas Qualcomm: QCS8550, QCS9075, QCS8625 y QCS8275. Se carga mediante el SDK `pandora_yolov8_pose` y requiere Aidlux LMS en el dispositivo, sin instalación separada de QNN.

Su relevancia radica en que elimina la conversión manual de pesos a QNN y ofrece un pipeline listo para producción en hardware Qualcomm concreto, algo poco habitual en el ecosistema open source de visión por computador. El repositorio ocupa 0,5 GB y la licencia es AGPL-3.0, heredada de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8-Pose (detector one-stage con cabeza de keypoints, 17 puntos COCO) |
| Parametros totales | no disponible (varía según variante n/s/m/l/x; no se publican cifras) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 640x640) |
| Tipos de cuantizacion | w8a8 (pesos y activaciones de 8 bits) para QNN HTP |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (o licencia enterprise de Ultralytics) |
| Formato de pesos | AIDEM (empaquetado propio con `model.json` y carpetas por dispositivo/precisión) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLOv8-Pose de Ultralytics: un backbone y neck tipo CSP/C2f con una cabeza que predice simultáneamente cajas delimitadoras, puntuaciones de confianza y 17 keypoints por persona en una única pasada. La resolución de entrada es 640x640 y el formato de salida incluye `det_score`, `box`, `keypoints` y `scores` por detección, según la API de Python del SDK.

APLUX-Pandora no entrena el modelo desde cero: convierte los pesos de Ultralytics YOLOv8-Pose a formato AIDEM y los compila para QNN HTP con cuantización `w8a8`. No se proporcionan datos sobre el dataset de entrenamiento original, número de tokens (no aplica), composición del dataset ni si hubo ajuste fino posterior. La innovación técnica destacable es el empaquetado y la compilación específica para NPU Hexagon en cuatro SoC Qualcomm, con carga mediante `PoseEstimationModel.from_pretrained` y precisión seleccionable.

## Capacidades

- Estimación de pose humana multi-persona con 17 keypoints COCO en imágenes de 640x640.
- Detección de cajas delimitadoras junto con los keypoints en una sola inferencia.
- Parámetros de inferencia configurables: `score_threshold` y `max_detections` (por ejemplo, 0.3 y 32 en el ejemplo de la model card).
- Medición de latencia por inferencia (`inference_ms`).
- Ejecución acelerada en NPU Hexagon mediante QNN HTP con cuantización `w8a8`.
- Soporte de cuatro plataformas: QCS8550, QCS9075, QCS8625 y QCS8275.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Análisis de aforo y comportamiento en comercio minorista: el modelo detecta múltiples personas y sus keypoints en 640x640, permitiendo contar clientes y estimar posturas en tiempo real sobre un SoC Qualcomm integrado en cámaras o pasarelas edge.
- Monitorización de ergonomía en puestos de trabajo: los 17 keypoints permiten calcular ángulos de hombros, codos y rodillas para alertar de posturas de riesgo, ejecutando la inferencia en la NPU del dispositivo sin enviar vídeo a la nube.
- Seguridad industrial y detección de caídas: la combinación de caja y keypoints permite identificar personas en el suelo o posturas anómalas con umbral de confianza ajustable (`score_threshold`) y un máximo de detecciones por fotograma.
- Rehabilitación y seguimiento físico en dispositivos portátiles: al ejecutarse en QCS8550/QCS9075 con cuantización `w8a8`, es adecuado para equipos de bajo consumo que registran ejercicios y comparan ángulos articulares entre sesiones.
- Control de calidad en líneas de montaje: la detección de pose permite verificar que los operarios realizan gestos concretos o manipulan piezas en zonas definidas, con latencia medida por `inference_ms` para integrarse en bucles de control.
- Robótica y sistemas de interacción humano-máquina: los keypoints sirven como entrada para gestos o seguimiento de operarios en robots móviles equipados con SoC Qualcomm, evitando dependencias de GPU dedicada.
- Análisis deportivo en edge: extracción de poses de varios jugadores por fotograma para métricas de movimiento, con despliegue en cámaras inteligentes que ejecutan el modelo localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica GPU; el modelo se ejecuta en NPU Hexagon (QNN HTP) con cuantización `w8a8`. No se publica el consumo de memoria exacto por variante.
- GPU recomendadas: no aplica; el empaquetado AIDEM está orientado a NPU Qualcomm. No se indica soporte para CUDA, ROCm ni CPU.
- Cabe en consumer GPU: no disponible; el despliegue documentado es exclusivamente en SoC Qualcomm (QCS8550, QCS9075, QCS8625, QCS8275).
- Opciones de despliegue: SDK `pandora_yolov8_pose` con `PoseEstimationModel.from_pretrained`, más Aidlux LMS en el dispositivo (`sudo lms check`). No se documenta vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión).
- Latencia y throughput estimados: no se publican cifras; la API expone `inference_ms` para medirla en el dispositivo. El repositorio ocupa 0,5 GB e incluye cinco variantes y cuatro carpetas de dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora/YOLOv8-Pose | no disponible (variantes n/s/m/l/x) | imagen 640x640, 17 keypoints COCO | sin benchmarks publicados | AGPL-3.0 | Hugging Face + repo demo |
| Ultralytics YOLOv8-Pose (upstream) | no disponible en la información | imagen 640x640, 17 keypoints COCO | benchmarks públicos en Ultralytics (no incluidos aquí) | AGPL-3.0 / Enterprise | GitHub Ultralytics |
| Otros estimadores de pose (p. ej. MediaPipe Pose, OpenPose) | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa se limita al modelo upstream de Ultralytics, del que deriva directamente; no se dispone de datos de benchmarks ni de parámetros para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos propietarios requiere licencia enterprise de Ultralytics o cumplir las obligaciones de copyleft del AGPL.
- Dependencia de hardware: solo se documenta ejecución en NPU Hexagon de Qualcomm con Aidlux LMS; no hay soporte declarado para GPU, CPU u otras plataformas.
- Sin benchmarks publicados: no hay métricas de precisión (AP, OKS) ni de latencia verificables en la información proporcionada.
- Riesgo de alucinación no aplica (modelo de visión), pero sí errores de detección en oclusiones, poses atípicas o imágenes de baja resolución, propios de estimadores de pose.
- No se especifican sesgos del dataset de entrenamiento ni cobertura de condiciones demográficas o de iluminación.
- El aviso de la model card indica que la grabación de demo está reservada para una publicación posterior; no hay demo pública verificable en el momento de la ficha.
- El repositorio tiene 0 descargas y 0 likes, lo que indica un lanzamiento muy reciente o sin adopción documentada.
- No se detalla el proceso de conversión ni la pérdida de precisión introducida por la cuantización `w8a8`.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/YOLOv8-Pose
- Repositorio demo en GitHub: https://github.com/APLUX-Pandora/yolov8-pose-demo
- API de Python del SDK: https://github.com/APLUX-Pandora/yolov8-pose-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/yolov8-pose-demo/blob/main/examples/README.md
- Licencia AGPL-3.0 en el repo: https://github.com/APLUX-Pandora/yolov8-pose-demo/blob/main/LICENSES/AGPL-3.0.txt
- Ultralytics (proyecto upstream): https://github.com/ultralytics/ultralytics
