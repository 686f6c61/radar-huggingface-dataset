# aitf-ub-b2-2026/ub-sr-04-cctv-pose-yolo26n-int8

## Resumen

UB-SR-04 CCTV Pose es un modelo de estimación de pose humana de 17 puntos COCO derivado de YOLO26n-pose de Ultralytics, exportado y calibrado en formato OpenVINO INT8 por el equipo 4 (`ub-sr-04`) del programa AITF Komdigi × Universitas Brawijaya Batch 2 (2026). Forma parte del sistema de analítica de CCTV para escuelas Sekolah Rakyat y actúa como el eslabón de percepción de posturas que dispara clasificadores de vídeo posteriores: MoViNet-A0 para detección de violencia y contenido sexual, MobileNetV4 para detección de tabaquismo y un motor de reglas (`RuleEngine`).

El modelo ocupa el nivel "Budget / High-Density Tier" de la frontera de Pareto del sistema, ejecutándose a 3 FPS por cámara con un coste de CPU de 59,1 ms por inferencia en un Intel i7-13650HX. Con 2,93 millones de parámetros y 9,7 GFLOPs a resolución 544×960, está pensado para desplegarse en un único servidor de 64 núcleos cubriendo hasta 96 cámaras. Su contrato de entrada y salida es idéntico al de la variante `yolo26s-int8` del mismo equipo, de modo que el backend puede intercambiar modelos por cámara mediante configuración.

La relevancia actual del modelo reside en su enfoque de ingeniería de despliegue: no entrena pesos nuevos, sino que cuantiza a INT8 un modelo COCO preentrenado con 300 imágenes sintéticas y lo integra en un pipeline de analítica de vídeo con reglas geométricas explícitas (distancia entre cajas para violencia, proximidad muñeca-nariz para tabaquismo). Es un ejemplo de cómo un modelo pequeño y cuantizado puede sostener cargas de decenas de cámaras en CPU sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n-pose (Ultralytics), detector de pose de una etapa con cabeza de keypoints COCO-17 |
| Parametros totales | 2,93 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | INT8 (OpenVINO NNCF 3.5, calibrado con 300 imágenes sintéticas fold 0) |
| Idiomas soportados | `id` (indonesio; relevante para etiquetas y documentación del sistema) |
| Licencia | other (arquitectura base Ultralytics YOLO26n-pose bajo AGPL-3.0) |
| Formato de pesos | OpenVINO IR INT8 (`.xml` + `.bin` + `metadata.yaml`); pesos base Ultralytics en PyTorch |

## Arquitectura y entrenamiento

El modelo es un detector de pose de una sola etapa basado en la arquitectura YOLO26n-pose de Ultralytics, con una cabeza que predice 17 keypoints COCO por persona además de las cajas delimitadoras. La entrada se compone de fotogramas BGR redimensionados a 544×960 píxeles y el umbral de confianza configurado es 0,20. La salida incluye cajas de persona `(x0, y0, x1, y1, conf)` y los 17 keypoints `(x, y, conf)`.

No hubo reentrenamiento: los pesos base son el modelo COCO-17 preentrenado de Ultralytics. El trabajo del equipo consistió en la exportación a OpenVINO 2026.5 y la calibración INT8 con NNCF 3.5 usando 300 imágenes sintéticas del fold 0. La cuantización reduce el tiempo de inferencia en CPU de 113,9 ms (PyTorch FP32) a 59,1 ms (OpenVINO INT8), una mejora de 1,93×. La model card advierte explícitamente que la cuantización INT8 genera más cajas de persona duplicadas que FP32, por lo que el backend debe aplicar NMS sobre las cajas de persona (IoU ≥ 0,5, conservando la confianza más alta) antes de emparejar crops o alimentar el motor de reglas.

## Capacidades

- Estimación de pose humana con 17 keypoints COCO por persona detectada.
- Detección de cajas de persona con puntuación de confianza asociada.
- Disparo de clasificadores de vídeo posteriores mediante reglas geométricas: proximidad entre dos personas (distancia entre centros < 0,6 × altura de la persona) para activar MoViNet-A0, y proximidad muñeca-nariz (keypoints 9/10 a menos de 0,18 × altura de la persona del keypoint 0) para activar MobileNetV4.
- Ejecución en CPU Intel mediante OpenVINO, sin necesidad de GPU.
- Interoperabilidad de contrato de E/S con la variante `yolo26s-int8` del mismo equipo, lo que permite sustitución por configuración.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de lenguaje; es un modelo puramente visual.

## Casos de uso

- Analítica de CCTV escolar en tiempo real: el modelo procesa fotogramas a 3 FPS por cámara y extrae poses que alimentan el motor de reglas para detectar situaciones de riesgo en las escuelas Sekolah Rakyat.
- Detección de violencia entre alumnos: cuando dos personas aparecen con centros de caja a menos de 0,6 × la altura de la persona, el sistema recorta el par y lo envía a MoViNet-A0 para clasificación de violencia.
- Detección de tabaquismo: la proximidad entre muñeca (keypoints 9/10 con confianza > 0,5) y nariz (keypoint 0 con confianza > 0,5) a menos de 0,18 × la altura de la persona dispara MobileNetV4 para confirmar el gesto de fumar.
- Despliegue de alta densidad en un solo servidor: con ~172 ms de CPU por cámara (detector a 1 FPS + pose a 3 FPS), un servidor de 64 núcleos/128 hilos puede cubrir hasta 96 cámaras, lo que lo hace adecuado para despliegues masivos en centros educativos.
- Monitorización de posturas en espacios comunes: el modelo permite identificar personas sentadas, de pie o agachadas a partir de los keypoints, útil para analítica de ocupación y comportamiento en pasillos y patios.
- Integración en pipelines de vídeo existentes: al compartir contrato de E/S con la variante `yolo26s-int8`, un operador puede degradar o mejorar la calidad de pose por cámara según la carga de CPU disponible, sin cambios en el backend.
- Prototipado en hardware de consumo: al ejecutarse en CPU Intel con OpenVINO, permite validar reglas de negocio y umbrales en portátiles antes de desplegar en servidores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia CPU (PyTorch FP32 → OpenVINO INT8) | 113,9 ms → 59,1 ms (1,93×) |
| F1 medio en 4 tareas (con NMS 0,5) | 0,76 |
| — Violencia CCTV real (22+18) | 0,78 (0,80 con cabeza FP32) |
| — Violencia sintética (17+155) | 0,77 |
| — Contenido sexual sintético (31+138) | 0,68 |
| — Tabaquismo sintético (24+145) | 0,82 |
| CPU total del sistema por cámara (detector 1 FPS, pose 3 FPS) | ~172 ms (~1,4 hilos/cámara) |
| Estimación de límite superior para 96 cámaras | ~1 servidor (64c/128t), sin incluir decodificación H.264 ni RAM |

Mediciones realizadas en CPU Intel i7-13650HX, 8 hilos, batch 1, resolución 544×960. La evaluación del sistema completo es offline por clip, con 1 semilla y etiquetas en borrador.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU mediante OpenVINO.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo no está optimizado para GPU.
- Cabe en GPU de consumo: no aplica en su formato actual (OpenVINO INT8 para CPU); los pesos base en PyTorch podrían ejecutarse en GPU, pero no se documentan requisitos.
- CPU de referencia: Intel i7-13650HX, 8 hilos, batch 1, 544×960 → 59,1 ms por inferencia de pose.
- Opciones de despliegue: OpenVINO Runtime 2026.5 con el runtime de Ultralytics (`YOLO(..., task="pose")`, `device="intel:cpu"`); no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 59,1 ms por llamada de pose; el sistema completo (detector a 1 FPS + pose a 3 FPS + NMS 0,5) consume ~172 ms de CPU por cámara, lo que permite estimar hasta 96 cámaras en un servidor de 64 núcleos/128 hilos, sin contar decodificación H.264 ni RAM.
- El repositorio ocupa 0,0 GB y el artefacto OpenVINO pesa ~3,7 MB, por lo que el almacenamiento no es un factor limitante.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UB-SR-04 CCTV Pose YOLO26n INT8 | 2,93 M | OpenVINO IR INT8 | 544×960 | 59,1 ms/call; F1 medio 0,76 | other (base AGPL-3.0) | Hugging Face |
| UB-SR-04 CCTV Pose YOLO26s INT8 (`ub-sr-04-cctv-pose-yolo26s-int8`) | no disponible | OpenVINO IR INT8 | contrato de E/S idéntico | no disponible en esta ficha | other | Hugging Face |
| YOLO26n-pose Ultralytics (base) | 2,93 M (aprox.) | PyTorch | configurable | 113,9 ms en FP32 en la misma CPU | AGPL-3.0 | Ultralytics |

No se dispone de datos de benchmarks de terceros (por ejemplo, MediaPipe Pose o MoveNet) en la información proporcionada para una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Los pesos base no fueron reentrenados: son COCO-17 preentrenados de Ultralytics, por lo que el dominio escolar indonesio no está específicamente adaptado.
- La cuantización INT8 produce más cajas de persona duplicadas que FP32; es obligatorio aplicar NMS (IoU ≥ 0,5, conservar la confianza más alta) antes del emparejamiento de crops y del motor de reglas.
- El modelo no debe usarse para contar personas en una sala; para ello el sistema proporciona un detector específico (`ub-sr-04-cctv-detector-yolo26n-int8`).
- La evaluación del sistema completo es offline por clip, con una sola semilla y etiquetas en borrador; la integración con streaming en vivo y tracker no se ha probado de extremo a extremo.
- El rendimiento en contenido sexual sintético es el más bajo de las cuatro tareas (F1 0,68), lo que indica mayor fragilidad en esa clase.
- La licencia es "other" y la arquitectura base es AGPL-3.0, lo que impone obligaciones de copyleft para uso comercial o distribución; debe revisarse antes de un despliegue en producción.
- El modelo está etiquetado para indonesio (`id`), aunque al ser un modelo visual el idioma afecta principalmente a la documentación y a las etiquetas del sistema, no a la inferencia.
- Riesgo de sesgos y alucinaciones propio de los detectores de pose: oclusiones, poses atípicas, iluminación pobre o resoluciones bajas pueden producir keypoints erróneos que disparen falsos positivos en las reglas de violencia o tabaquismo.
- No se documentan resultados de benchmarks con modelos comparables de terceros, por lo que la comparación de rendimiento con alternativas queda limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-ub-b2-2026/ub-sr-04-cctv-pose-yolo26n-int8
- Variante YOLO26s INT8 del mismo equipo: https://huggingface.co/aitf-ub-b2-2026/ub-sr-04-cctv-pose-yolo26s-int8
- Detector del sistema: `aitf-ub-b2-2026/ub-sr-04-cctv-detector-yolo26n-int8` (referenciado en la model card, sin URL directa en la información proporcionada)
- Ultralytics YOLO26: no disponible en la información proporcionada
- OpenVINO: no disponible en la información proporcionada
- NNCF: no disponible en la información proporcionada
