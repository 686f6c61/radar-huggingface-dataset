# aitf-ub-b2-2026/ub-sr-04-cctv-pose-yolo26n-int8

## Resumen

UB-SR-04 CCTV Pose (YOLO26n-pose, OpenVINO INT8) es un modelo de estimación de pose humana desarrollado por el equipo 4 (`ub-sr-04`) del programa AITF Komdigi × Universitas Brawijaya Batch 2 (2026) para el sistema de analítica de CCTV del proyecto Sekolah Rakyat. Detecta cada persona en un fotograma de CCTV y estima 17 puntos corporales COCO (cabeza, hombros, codos, muñecas, etc.), con salida de cajas de persona y keypoints con confianza.

No es un modelo entrenado desde cero: parte de los pesos COCO-17 preentrenados de Ultralytics YOLO26n-pose y solo aplica exportación a OpenVINO 2026.5 y cuantización INT8 con NNCF 3.5, calibrada con 300 imágenes sintéticas del fold 0. Su función en el sistema es actuar como filtro de activación: la pose se ejecuta de forma continua a 3 FPS y solo dispara los modelos MoViNet-A0 (violencia y contenido sexual) y MobileNetV4 (tabaquismo) cuando se cumplen reglas geométricas concretas.

Es relevante por su eficiencia: con 2,93 M de parámetros y 9,7 GFLOPs a 544×960, reduce el tiempo de inferencia en CPU de 113,9 ms (PyTorch FP32) a 59,1 ms (OpenVINO INT8), una mejora de 1,93×, y el sistema completo consume unos 172 ms de CPU por cámara, lo que permite estimar el despliegue de hasta 96 cámaras en un solo servidor de 64 núcleos / 128 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n-pose (Ultralytics), exportado a OpenVINO IR y cuantizado a INT8 con NNCF 3.5 |
| Parametros totales | 2,93 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen 544×960) |
| Tipos de cuantizacion | INT8 (OpenVINO IR); el modelo base se distribuye en FP32 antes de la conversion |
| Idiomas soportados | No aplica (vision); la model card declara `id` como idioma del proyecto |
| Licencia | other (arquitectura upstream AGPL-3.0 de Ultralytics) |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin` + `metadata.yaml`), ~3,7 MB |

## Arquitectura y entrenamiento

El modelo es un detector de pose de la familia YOLO26n-pose de Ultralytics, una arquitectura de detección de objetos de una sola etapa con cabeza de keypoints que predice simultáneamente cajas de persona `(x0, y0, x1, y1, conf)` y 17 puntos corporales COCO `(x, y, conf)`. La entrada es un fotograma BGR redimensionado a 544×960 píxeles, con umbral de confianza 0,20 y coste computacional de 9,7 GFLOPs por inferencia.

No hubo entrenamiento adicional: los pesos COCO-17 preentrenados de Ultralytics se exportaron a OpenVINO 2026.5 y se cuantizaron a INT8 con NNCF 3.5 usando 300 imágenes sintéticas del fold 0 como conjunto de calibración. El repositorio incluye un `manifest.json` con checksums SHA-256, recomendaciones de FPS y metadatos de calibración. La versión INT8 presenta más cajas de persona duplicadas que FP32, por lo que el backend debe aplicar NMS con IoU ≥ 0,5 (conservando la confianza más alta) antes de emparejar personas para MoViNet o de pasar datos al RuleEngine.

## Capacidades

- Estimación de pose multi-persona en fotogramas de CCTV con 17 keypoints COCO por persona.
- Detección de cajas de persona con puntuación de confianza asociada.
- Funciona como disparador geométrico de otros modelos: activa MoViNet-A0 cuando dos personas tienen centros de caja a distancia < 0,6 × altura (máximo 0,5 ventanas por segundo) y MobileNetV4 cuando una muñeca (punto 9 o 10, conf > 0,5) está a < 0,18 × altura de la nariz (punto 0, conf > 0,5).
- Ejecución en CPU Intel mediante OpenVINO a 3 FPS, pensada para despliegues de bajo coste y alta densidad de cámaras.
- Contrato de entrada y salida idéntico al de `ub-sr-04-cctv-pose-yolo26s-int8`, lo que permite seleccionar backend por cámara mediante configuración.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente perceptivo de visión.

## Casos de uso

- Analítica de CCTV escolar en tiempo real: el modelo procesa cada fotograma a 3 FPS y extrae las poses de todas las personas presentes, sirviendo como capa base de percepción para el sistema Sekolah Rakyat.
- Activación selectiva de modelos pesados: al ejecutarse de forma continua, solo dispara MoViNet-A0 (violencia y contenido sexual) cuando detecta dos personas próximas según la regla de distancia entre centros de caja, ahorrando cómputo frente a ejecutar esos modelos en todos los fotogramas.
- Detección de tabaquismo: la regla de proximidad muñeca-nariz (puntos 9/10 a menos de 0,18 × altura del punto 0) permite invocar MobileNetV4 únicamente en los fotogramas candidatos, reduciendo el coste total del sistema.
- Alimentación del RuleEngine: las cajas y keypoints con NMS aplicado se envían al motor de reglas para generar alertas y eventos estructurados a partir de la geometría corporal.
- Despliegue masivo en infraestructura CPU: con ~172 ms de CPU por cámara (detector a 1 FPS y pose a 3 FPS), un único servidor de 64 núcleos / 128 hilos puede cubrir hasta 96 cámaras, lo que hace viable el proyecto en centros escolares sin GPU.
- Selección dinámica de backend por cámara: al compartir contrato de E/S con la variante YOLO26s, el sistema puede asignar el modelo `n` a cámaras densas o no prioritarias y el `s` a cámaras críticas mediante configuración, sin cambiar el código del backend.
- Monitorización de aforo y presencia: aunque la model card advierte de que para contar personas debe usarse el detector dedicado, las cajas de persona con NMS pueden emplearse como señal auxiliar de presencia en zonas concretas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de pose en CPU (PyTorch FP32 → OpenVINO INT8) | 113,9 ms → 59,1 ms (1,93×) |
| F1 medio en 4 tareas (con NMS 0,5) | 0,76 |
| Violencia en CCTV real (22+18) | 0,78 (0,80 con cabeza FP32) |
| Violencia sintética (17+155) | 0,77 |
| Contenido sexual sintético (31+138) | 0,68 |
| Tabaquismo sintético (24+145) | 0,82 |
| CPU total del sistema por cámara (detector 1 FPS, pose 3 FPS) | ~172 ms (~1,4 hilos/cámara) |
| Estimación de límite superior para 96 cámaras | ~1 servidor (64c/128t), sin incluir decodificación H.264 ni RAM |

Las mediciones de velocidad se realizaron en un Intel i7-13650HX con 8 hilos, batch 1 y entrada 544×960. Los scores F1 provienen del sistema WS4 completo (detector a 1 FPS, pose a 3 FPS, NMS 0,5, 1 semilla, etiquetas en borrador).

## Requisitos de hardware

- Inferencia en CPU: el modelo está optimizado para CPU Intel mediante OpenVINO, con 59,1 ms por llamada en un i7-13650HX (8 hilos, batch 1, 544×960).
- VRAM: no disponible; el modelo está diseñado para ejecución en CPU y su tamaño (~3,7 MB en INT8) permitiría caber en cualquier GPU consumer, aunque no se publican requisitos de VRAM.
- GPU recomendadas: no disponibles en la documentación; el runtime objetivo es OpenVINO sobre CPU Intel.
- Cabe en GPU consumer: sí por tamaño, pero no es el escenario de despliegue previsto ni hay datos de rendimiento en GPU.
- Opciones de despliegue: OpenVINO 2026.5 (formato IR nativo) y, a través de la API de Ultralytics (`YOLO(..., task="pose")`), carga del directorio `int8_openvino_model` con `device="intel:cpu"`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: 59,1 ms por inferencia de pose en CPU (i7-13650HX, 8 hilos), equivalente a 3 FPS por cámara; ~172 ms de CPU por cámara para el sistema completo (detector + pose).
- Nota de escalado: la estimación de ~1 servidor de 64c/128t para 96 cámaras no incluye la decodificación H.264 ni el consumo de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UB-SR-04 CCTV Pose YOLO26n INT8 | 2,93 M | Imagen 544×960 | 59,1 ms CPU, F1 medio 0,76 | other (upstream AGPL-3.0) | Hugging Face |
| UB-SR-04 CCTV Pose YOLO26s INT8 | No disponible | Misma entrada 544×960 | No disponible (variante de mayor precisión y mayor coste CPU) | other (upstream AGPL-3.0) | Hugging Face |
| YOLO26n-pose (Ultralytics, FP32) | No disponible | Imagen (entrada configurable) | 113,9 ms CPU en PyTorch FP32 según la model card | AGPL-3.0 | Ultralytics |

La comparativa se limita a las variantes del mismo proyecto y al modelo base de Ultralytics, únicos datos presentes en la información disponible. No se han publicado comparaciones frente a otros estimadores de pose (MediaPipe, OpenPose, RTMPose, etc.).

## Limitaciones y advertencias

- Los pesos base son COCO-17 preentrenados de Ultralytics y no se han reentrenado; no hay ajuste específico al dominio CCTV escolar.
- La cuantización INT8 genera más cajas de persona duplicadas que FP32; es obligatorio aplicar NMS (IoU ≥ 0,5, conservar la confianza más alta) antes de emparejar personas para MoViNet o de alimentar el RuleEngine, ya que las cajas duplicadas pueden apropiarse de la selección de pareja.
- Para contar el número de personas en una sala debe usarse el detector dedicado (`ub-sr-04-cctv-detector-yolo26n-int8`), no el modelo de pose.
- La evaluación es offline por clip, con 1 semilla y etiquetas en borrador; el flujo en directo con tracker no se ha probado de extremo a extremo.
- El F1 más bajo se da en contenido sexual sintético (0,68), lo que indica menor fiabilidad en esa categoría.
- La licencia es `other` con arquitectura upstream AGPL-3.0: el uso comercial y la redistribución están sujetos a las condiciones AGPL-3.0 de Ultralytics, que exigen compartir el código derivado en determinados escenarios.
- El modelo está orientado exclusivamente a visión; no procesa texto ni otros idiomas, y no dispone de capacidades de razonamiento, tool calling ni agentes.
- La estimación de escalado a 96 cámaras no incluye decodificación H.264 ni RAM, por lo que el dimensionamiento real del servidor será mayor.
- No se publican requisitos de VRAM ni rendimiento en GPU; el despliegue está pensado para CPU Intel con OpenVINO.

## Enlaces

- Hugging Face: https://huggingface.co/aitf-ub-b2-2026/ub-sr-04-cctv-pose-yolo26n-int8
- Variante YOLO26s del mismo proyecto: https://huggingface.co/aitf-ub-b2-2026/ub-sr-04-cctv-pose-yolo26s-int8
- Ultralytics (arquitectura base, licencia AGPL-3.0): no disponible en la informacion proporcionada
- Intel OpenVINO 2026.5 y NNCF 3.5 (runtimes citados): no disponible en la informacion proporcionada
- Articulo o blog del proyecto Sekolah Rakyat / AITF Komdigi × Universitas Brawijaya: no disponible en la informacion proporcionada
