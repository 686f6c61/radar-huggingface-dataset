# dronefreak/seadronessee-rfdetr-small

## Resumen

`dronefreak/seadronessee-rfdetr-small` es un detector de objetos basado en RF-DETR Small (Roboflow) ajustado con el conjunto de datos marítimo SeaDronesSee. Lo publica el usuario dronefreak y está pensado para detección de personas en agua abierta, embarcaciones, motos de agua, boyas y equipos de salvamento desde drones aéreos. Es un modelo de visión por computador de 32,1 M de parámetros, con licencia Apache 2.0 y librería `rfdetr`.

El modelo resuelve el problema de la detección de objetivos pequeños y de bajo contraste sobre superficie de agua en escenarios de búsqueda y rescate (SAR) con UAV. Su relevancia actual radica en que ofrece una alternativa de código abierto y pesos abiertos a detectores propietarios tipo YOLO, con un rendimiento declarado de 80,97 mAP@50 y 45,31 mAP@50-95 sobre el split de validación de SeaDronesSee, y una latencia de 1,63 ms (612 FPS) con TensorRT bf16 sobre una RTX 4070 SUPER.

El repositorio ocupa 0,3 GB y se distribuye como pesos PyTorch (`checkpoint_best_total.pth`), no como safetensors, pese a la etiqueta del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), transformer de detección con backbone DINOv2 |
| Parametros totales | 32,1 M (según model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 512 px) |
| Tipos de cuantizacion | bf16 (motor TensorRT evaluado); no se documentan otras |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoint_best_total.pth`); no se ofrecen GGUF ni ONNX en el repo |

## Arquitectura y entrenamiento

RF-DETR es un detector transformer en tiempo real que combina un backbone preentrenado DINOv2 con un decoder de detección tipo DETR, eliminando la necesidad de NMS (Non-Maximum Suppression) en postprocesado. El modelo base es `Roboflow/rf-detr-small`, y esta versión ha sido ajustada (finetune) sobre el conjunto SeaDronesSee con la receta y evaluación de DetectionBench.

El ajuste se realizó durante 500 épocas planificadas, detenidas en la época 149 con paciencia 100, batch 6, resolución 512 px, optimizador AdamW con lr 0,0001 y semilla 42. El conjunto de datos presenta un desequilibrio severo de clases: `swimmer` (64,22 %) y `boat` (22,55 %) concentran aproximadamente el 87 % de las cajas anotadas, mientras que `life_saving_appliances` (1,60 %) es muy raro. Además, aproximadamente el 79 % de las cajas cubren menos del 0,1 % del área de la imagen, lo que convierte el problema en un caso extremo de detección de objetos pequeños sobre agua. No se documenta RLHF, DPO ni técnicas de decodificación especulativa (no aplican a un detector).

## Capacidades

- Detección de objetos en imágenes aéreas marítimas: nadadores, embarcaciones, motos de agua, boyas y equipos de salvamento.
- Detección de objetos pequeños y de bajo contraste sobre superficie de agua.
- Inferencia en tiempo real: 1,63 ms por imagen (612 FPS) con TensorRT bf16 en RTX 4070 SUPER, sin NMS.
- Salida directa de cajas y clases mediante `model.predict(image, threshold=...)`.
- Integración con la librería `rfdetr` de Python.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües, por ser un modelo exclusivamente de visión.

## Casos de uso

- **Búsqueda y rescate marítimo con drones**: el modelo detecta nadadores y embarcaciones en imágenes capturadas desde altitud sobre agua abierta, con 80,16 % de recall a 512 px, lo que permite priorizar zonas de búsqueda en operaciones SAR.
- **Vigilancia costera automatizada**: procesado de flujos de vídeo de UAV para identificar embarcaciones (95,32 mAP@50) y motos de agua (91,65 mAP@50) en tiempo real gracias a los 612 FPS del motor TensorRT.
- **Monitorización de boyas y señalización náutica**: detección de boyas (78,44 mAP@50) para cartografía automática o alertas de navegación.
- **Detección de equipos de salvamento**: localización de `life_saving_appliances` (66,46 mAP@50) en escenas de rescate, aunque con menor fiabilidad por la escasez de ejemplos.
- **Análisis offline de grabaciones de competiciones o patrullas**: procesado por lotes de vídeo aéreo para generar inventarios de objetos detectados por fotograma.
- **Integración en pipelines de visión embarcados**: al ocupar 0,3 GB el repo y requerir 32,1 M de parámetros, puede desplegarse en GPUs de consumo para inferencia en el borde (edge) junto al dron o en estaciones locales.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validación de SeaDronesSee (evaluación en PyTorch, no sobre el motor bf16):

| Metrica | Valor |
|---|---:|
| mAP@50 (val split) | 80,97 % |
| mAP@50-95 (val split) | 45,31 % |
| Precision (val split) | 85,68 % |
| Recall (val split) | 80,16 % |
| Parametros | 32,1 M |
| FLOPs | no disponible |
| Latencia | 1,63 ms (612 FPS) |

Precisión y recall se miden en la confianza que maximiza F1 (IoU 0,5). Latencia: TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS).

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| swimmer | 72,98 | 28,46 |
| boat | 95,32 | 68,10 |
| jetski | 91,65 | 58,78 |
| life_saving_appliances | 66,46 | 24,96 |
| buoy | 78,44 | 46,23 |

Comparativa del zoo SeaDronesSee del autor (todos con la misma receta y evaluación en val):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 83,47 | 47,49 | 87,01 | 83,33 | 2,20 |
| YOLO26m | 82,38 | 49,57 | 90,01 | 81,18 | 1,73 |
| **RF-DETR Small** | **80,97** | **45,31** | **85,68** | **80,16** | **1,63** |
| YOLO26s | 80,14 | 47,35 | 88,5 | 77,51 | 0,85 |
| YOLO11x | 74,82 | 45,56 | 87,37 | 72,46 | 4,32 |
| YOLOv8s | 72,94 | 43,05 | 84,52 | 71,25 | 0,79 |
| RF-DETR Nano | 72,38 | 39,83 | 81,37 | 74,08 | 1,20 |
| YOLO11n | 69,93 | 40,41 | 82,87 | 69,04 | 0,46 |
| YOLOv8n | 69,22 | 40,35 | 82,46 | 68,36 | 0,44 |
| YOLOv8m | 62,08 | 34,41 | 77,3 | 61,01 | 1,93 |

Las latencias de los YOLO no incluyen NMS; los YOLO se evalúan a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 32,1 M de parámetros y pesos en bf16, el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor mide latencia sobre una RTX 4070 SUPER (1,63 ms con TensorRT bf16). Por tamaño, debería ejecutarse en cualquier GPU consumer moderna (RTX 3060 en adelante) y en GPUs de datacenter como A100 o H100, aunque no hay mediciones publicadas para estas.
- Cabe en GPU consumer: sí, confirmado por la RTX 4070 SUPER del autor; el tamaño de repo de 0,3 GB indica que también cabe en GPUs de gama baja.
- Opciones de despliegue: librería `rfdetr` (PyTorch), pesos vía `huggingface_hub`; el autor valida un motor TensorRT bf16. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: 1,63 ms por imagen (612 FPS), batch 1, TensorRT bf16, RTX 4070 SUPER, solo red. La latencia de PyTorch no está publicada.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (val) | mAP@50-95 (val) | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| RF-DETR Small (este) | 32,1 M | 80,97 | 45,31 | 1,63 | Apache 2.0 | HF, `dronefreak/seadronessee-rfdetr-small` |
| RF-DETR Medium | no disponible | 83,47 | 47,49 | 2,20 | Apache 2.0 (base) | zoo SeaDronesSee del autor |
| YOLO26s | no disponible | 80,14 | 47,35 | 0,85 | no disponible | zoo SeaDronesSee del autor |
| YOLO26m | no disponible | 82,38 | 49,57 | 1,73 | no disponible | zoo SeaDronesSee del autor |
| YOLOv8s | no disponible | 72,94 | 43,05 | 0,79 | no disponible | zoo SeaDronesSee del autor |

Frente a YOLO26s, RF-DETR Small obtiene mejor mAP@50 (80,97 frente a 80,14) pero peor mAP@50-95 (45,31 frente a 47,35) y una latencia mayor (1,63 frente a 0,85 ms, aunque YOLO no incluye NMS). Frente a YOLOv8s, RF-DETR Small gana en ambas métricas de precisión (80,97 frente a 72,94 mAP@50). No se dispone de datos de parámetros ni licencia de las variantes YOLO del zoo.

## Limitaciones y advertencias

- **Desequilibrio de clases severo**: `swimmer` (64,22 %) y `boat` (22,55 %) dominan el dataset; las métricas de clases minoritarias como `life_saving_appliances` (1,60 %) se miden sobre pocos ejemplos y son menos fiables.
- **Objetos pequeños**: aproximadamente el 79 % de las cajas cubren menos del 0,1 % del área de la imagen; nadadores y boyas son objetivos pequeños y de bajo contraste, lo que explica el mAP@50-95 moderado de `swimmer` (28,46).
- **Sin split de test público**: las etiquetas oficiales de `images/test/` no están disponibles, por lo que se evalúa sobre `valid`. Los números no son directamente comparables con el leaderboard oficial de SeaDronesSee.
- **Generalización no verificada**: no se ha probado en escenas aéreas no marítimas, condiciones de agua o iluminación distintas, o altitudes fuera del rango del dataset.
- **Riesgo de alucinación**: como todo detector, puede generar falsos positivos sobre reflejos o espuma de agua; no se publica análisis de tasa de falsos positivos.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `Roboflow/rf-detr-small` y del dataset SeaDronesSee antes de un despliegue comercial.
- **Modelo de un solo dominio**: no es un modelo generalista; fuera de detección marítima aérea su utilidad es impredecible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/seadronessee-rfdetr-small
- Dataset SeaDronesSee: https://huggingface.co/datasets/dronefreak/SeaDronesSee
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper SeaDronesSee (arXiv:2105.01922): https://arxiv.org/abs/2105.01922
- Paper RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
- Modelo base RF-DETR Small: https://huggingface.co/Roboflow/rf-detr-small
