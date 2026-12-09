# aitf-ub-b2-2026/ub-sr-04-cctv-pose-yolo26s-int8

## Resumen

UB-SR-04 CCTV Pose es un modelo de estimación de pose humana de 17 puntos clave (formato COCO) obtenido a partir de YOLO26s-pose y exportado a formato OpenVINO IR con cuantización INT8. Lo desarrolla el equipo `ub-sr-04` (Tim 4) en el marco del programa AITF Komdigi × Universitas Brawijaya Batch 2 (2026), con el objetivo de alimentar un sistema de analítica de vídeo CCTV desplegado en el contexto de las escuelas Sekolah Rakyat (Indonesia). El modelo actúa como componente intermedio de una cadena de inferencia: detecta personas y sus articulaciones, y sus salidas disparan clasificadores posteriores especializados (MoViNet-A0 para violencia y contenido sexual, MobileNetV4 para tabaquismo) junto con un motor de reglas.

El modelo no ha sido reentrenado: parte de los pesos COCO-17 preentrenados de Ultralytics y solo se ha sometido a un proceso de exportación y calibración de cuantización. Con 10,36 millones de parámetros y 30,8 GFLOPs a resolución 544×960, el artefacto OpenVINO INT8 ocupa aproximadamente 11,8 MB. Se ofrece como la variante "Accuracy Tier" de una frontera de Pareto que lo compara con una versión YOLO26n más ligera, ejecutándose a 3 FPS frente a los 5 FPS de esta última.

Su relevancia es acotada y muy específica: no es un modelo de propósito general, sino un componente de un pipeline vertical de videovigilancia con contrato de entrada/salida fijado (frame BGR redimensionado a 960 px de ancho, confianza 0,20) e idéntico al de su variante `yolo26n`, lo que permite intercambiarlos por cámara mediante configuración. La licencia es "other" y hereda la restricción AGPL-3.0 de la arquitectura base Ultralytics.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26s-pose (detector de pose de una etapa, familia Ultralytics), exportado a OpenVINO IR |
| Parámetros totales | 10,36 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | INT8 (post-entrenamiento, NNCF 3.5, calibrado con 300 imágenes sintéticas fold 0) |
| Idiomas soportados | no aplica (visión); etiqueta de idioma `id` en el repo |
| Licencia | other (arquitectura base bajo AGPL-3.0) |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin` + `metadata.yaml`), ~11,8 MB |
| Resolución de entrada | 544×960 (ancho 960 px), confianza 0,20 |
| Puntos clave | 17 keypoints COCO `(x, y, conf)` |
| Cómputo | 30,8 GFLOPs @ 544×960 |
| Salida | Cajas de persona `(x0, y0, x1, y1, conf)` + 17 keypoints |

## Arquitectura y entrenamiento

Se trata de un detector de pose de una sola etapa de la familia YOLO26 (Ultralytics), que predice simultáneamente cajas delimitadoras de persona y 17 puntos clave COCO. El modelo no fue entrenado desde cero ni ajustado: los pesos corresponden al checkpoint COCO-17 preentrenado de Ultralytics y el trabajo del equipo consistió en la exportación a OpenVINO 2026.5 y la cuantización INT8 mediante NNCF 3.5, usando un conjunto de calibración de 300 imágenes sintéticas del fold 0.

La innovación técnica principal no está en el modelo en sí, sino en el proceso de optimización y en su integración en un sistema mayor. La cuantización INT8 reduce el tiempo de inferencia en CPU de 256,7 ms (PyTorch FP32) a 146,1 ms (OpenVINO INT8), una aceleración de 1,76× sobre un i7-13650HX con 8 hilos y batch 1. El autor advierte explícitamente de que la cuantización INT8 produce más cajas de persona duplicadas que FP32, por lo que exige aplicar un NMS de cajas de persona con IoU ≥ 0,5 (conservando la confianza más alta) antes de emparejar personas o alimentar el motor de reglas. Las salidas del modelo disparan dos clasificadores: MoViNet-A0 cuando dos personas tienen sus centros de caja a menos de 0,6 × la altura de la persona, y MobileNetV4 cuando una muñeca (keypoint 9/10, conf > 0,5) está a menos de 0,18 × la altura de la persona de la nariz (keypoint 0, conf > 0,5).

## Capacidades

- Estimación de pose humana multijugador con 17 puntos clave COCO por persona.
- Detección de cajas de persona con puntuación de confianza.
- Salida calibrada para disparar clasificadores de acción (violencia, contenido sexual, tabaquismo) mediante reglas geométricas.
- Inferencia optimizada en CPU Intel mediante OpenVINO INT8 (no requiere GPU).
- Contrato de entrada/salida idéntico al de la variante `yolo26n`, lo que permite sustitución por configuración.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es exclusivamente un modelo de visión.
- No soporta visión general (clasificación, detección de objetos genéricos): solo pose y cajas de persona.

## Casos de uso

- **Videovigilancia escolar con detección de violencia:** el modelo extrae poses a 3 FPS por cámara y, cuando dos personas están a menos de 0,6 × la altura de persona entre centros de caja, dispara MoViNet-A0 para clasificar el clip como violento o no. Es adecuado por su bajo coste en CPU y su contrato de salida pensado para este encadenamiento.
- **Detección de tabaquismo en zonas vigiladas:** la proximidad entre muñeca y nariz (umbral 0,18 × altura) activa MobileNetV4 para confirmar el gesto de fumar. El modelo de pose actúa como filtro barato que evita ejecutar el clasificador en cada frame.
- **Análisis de proximidad interpersonal:** el emparejamiento de personas por distancia de centros de caja permite generar alertas de aglomeración o contacto físico en pasillos y patios, con reglas configurables en el motor de reglas.
- **Despliegue masivo en servidores CPU sin GPU:** con un coste estimado de ~335 ms de CPU por cámara (detector a 1 FPS + pose a 3 FPS) y ~2,7 hilos por cámara, el modelo permite planificar el escalado a 96 cámaras con aproximadamente 2 servidores de 64c/128t, sin aceleradores dedicados.
- **Sustitución selectiva por cámara:** al compartir contrato con la variante `yolo26n`, un operador puede asignar la variante de precisión a cámaras críticas y la ligera a cámaras de menor prioridad, ajustando el equilibrio precisión/coste desde configuración.
- **Generación de datasets de pose anotados:** las salidas de keypoints y cajas pueden registrarse para auditoría, revisión humana o reentrenamiento de clasificadores posteriores, aprovechando el formato COCO estándar.
- **Prototipado de pipelines de analítica de vídeo:** al ser un artefacto OpenVINO de ~11,8 MB, sirve como bloque de construcción para validar cadenas detector → pose → clasificador → reglas en entornos de laboratorio antes de un despliegue en producción.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Tiempo de pose en CPU (PyTorch FP32 → OpenVINO INT8) | 256,7 ms → 146,1 ms (1,76×) |
| F1 medio en 4 tareas (con NMS 0,5) | 0,81 |
| F1 violencia, CCTV real (22+18) | 0,88 |
| F1 violencia, sintético (17+155) | 0,79 |
| F1 contenido sexual, sintético (31+138) | 0,78 |
| F1 tabaquismo, sintético (24+145) | 0,79 |
| CPU total del sistema por cámara (detector 1 FPS, pose 3 FPS) | ~335 ms (~2,7 hilos/cámara) |
| Estimación de límite superior para 96 cámaras | ~2 servidores (64c/128t), sin decodificación H.264 ni RAM |

Las mediciones de latencia se realizaron en un Intel i7-13650HX con 8 hilos, batch 1 y resolución 544×960. Los F1 corresponden al sistema completo (detector + pose + NMS 0,5), con una sola semilla y etiquetas en estado de borrador. No se han publicado resultados de benchmarks estándar de pose (AP COCO, PCK) en la información disponible.

## Requisitos de hardware

- **VRAM:** no aplica; el modelo está diseñado para inferencia en CPU (OpenVINO). No se proporcionan requisitos de VRAM para GPU.
- **CPU:** medida sobre Intel i7-13650HX con 8 hilos; 146,1 ms por llamada a 544×960.
- **GPU:** no se documentan GPU recomendadas; el artefacto es OpenVINO IR orientado a CPU Intel. No se indica compatibilidad con A100, H100 o RTX 4090.
- **Consumer GPU:** no disponible en la información proporcionada.
- **Despliegue:** OpenVINO Runtime 2026.5 y NNCF 3.5; el ejemplo de uso emplea Ultralytics `YOLO` con `device="intel:cpu"`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- **Latencia y throughput:** 146,1 ms por inferencia de pose; el sistema completo a 3 FPS de pose y 1 FPS de detector consume ~335 ms de CPU por cámara y ~2,7 hilos por cámara. El límite superior estimado para 96 cámaras es de ~2 servidores de 64c/128t, sin contar decodificación H.264 ni RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Formato / cuantización | Coste CPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UB-SR-04 CCTV Pose YOLO26s INT8 (este) | 10,36 M | 544×960 | OpenVINO IR INT8 | 146,1 ms | other (base AGPL-3.0) | Hugging Face |
| UB-SR-04 CCTV Pose YOLO26n INT8 | no disponible | 544×960 (contrato idéntico) | OpenVINO IR INT8 | no disponible (variante ligera, 5 FPS) | other (base AGPL-3.0) | Hugging Face |
| YOLO26s-pose (Ultralytics, FP32) | 10,36 M (mismo checkpoint) | 544×960 | PyTorch FP32 | 256,7 ms | AGPL-3.0 | Ultralytics |

La única comparación documentada es con la variante `yolo26n` del mismo equipo, que ocupa el punto de menor coste de la frontera de Pareto (5 FPS) y comparte contrato de entrada/salida. No se dispone de datos de benchmarks frente a otros modelos de estimación de pose (MediaPipe, RTMPose, etc.) en la información proporcionada.

## Limitaciones y advertencias

- **No reentrenado:** los pesos son COCO-17 preentrenados de Ultralytics; el dominio objetivo (CCTV escolar) no ha guiado el entrenamiento, solo la calibración de cuantización.
- **Cajas duplicadas por INT8:** la cuantización genera más cajas de persona duplicadas que FP32; es obligatorio aplicar NMS IoU ≥ 0,5 antes de emparejar personas o alimentar el motor de reglas. Omitirlo degrada la precisión del sistema.
- **Uso incorrecto para conteo:** el autor indica explícitamente que para contar personas en una sala debe usarse el detector (`ub-sr-04-cctv-detector-yolo26n-int8`), no el modelo de pose.
- **Evaluación limitada:** la evaluación del sistema es offline por clip, con una sola semilla y etiquetas en estado de borrador; la integración con streaming en vivo y tracker no se ha probado de extremo a extremo.
- **Licencia:** licencia "other" con arquitectura base AGPL-3.0; el uso comercial requiere revisar las obligaciones de la AGPL-3.0 heredada de Ultralytics.
- **Alcance restringido:** no es un modelo de lenguaje ni de visión general; solo produce cajas de persona y 17 keypoints. No admite tool calling, agentes ni razonamiento.
- **Idioma:** la etiqueta de idioma `id` no implica capacidades lingüísticas; el modelo no procesa texto.
- **Riesgo de falsos positivos/negativos en las reglas geométricas:** los umbrales (0,6 × altura para proximidad, 0,18 × altura para tabaquismo) son heurísticas fijas que pueden fallar con oclusiones, perspectivas de cámara o personas de distinta estatura.
- **Sin datos de sesgo:** no se documentan análisis de sesgo por género, edad, etnia o condiciones de iluminación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-ub-b2-2026/ub-sr-04-cctv-pose-yolo26s-int8
- Variante ligera (contrato idéntico): https://huggingface.co/aitf-ub-b2-2026/ub-sr-04-cctv-pose-yolo26n-int8
- Detector de personas del mismo equipo: `aitf-ub-b2-2026/ub-sr-04-cctv-detector-yolo26n-int8` (referenciado en la model card, sin URL directa en la información disponible)
- Ultralytics YOLO26 (arquitectura base): no disponible en la información proporcionada
- Intel OpenVINO: no disponible en la información proporcionada
- Intel NNCF: no disponible en la información proporcionada
