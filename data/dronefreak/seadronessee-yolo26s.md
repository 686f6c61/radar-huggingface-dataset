# dronefreak/seadronessee-yolo26s

## Resumen

SeaDronesSee YOLO26s es un detector de objetos de la familia YOLO26 de Ultralytics, afinado por el usuario dronefreak sobre el conjunto de datos SeaDronesSee, un benchmark marítimo de visión aérea orientado a la detección de personas y embarcaciones en mar abierto desde drones. El modelo resuelve la tarea de detección de objetos en escenarios de búsqueda y salvamento (search-and-rescue) marítimo, donde los objetivos son pequeños, de bajo contraste y capturados desde altitud.

Se trata de un fine-tune de Ultralytics/YOLO26 en su variante "s" (small), con aproximadamente 9,99 millones de parámetros, un coste de 22,8 GFLOPs a 640 px y una latencia de red de 0,85 ms en TensorRT bf16 sobre una RTX 4070 SUPER (unos 1180 FPS de red, sin NMS). Emplea la cabeza NMS-free propia de YOLO26 (`nms=False`) y pesos en formato safetensors/PyTorch, con soporte en la librería Ultralytics.

Es relevante porque ofrece un modelo compacto, desplegable en GPUs de consumo y con requisitos de latencia compatibles con vuelo en tiempo real, que ha sido entrenado siguiendo una receta reproducible (DetectionBench) y publicado con métricas por clase, matriz de confusión y comparativa frente a otras familias (RF-DETR, YOLO11, YOLOv8) en el mismo benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de una etapa, cabeza NMS-free), variante small |
| Parametros totales | 9.989.718 (~10,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen; 640 px en evaluacion) |
| Tipos de cuantizacion | no disponible (se cita motor TensorRT bf16 en la medicion de latencia) |
| Idiomas soportados | no aplica / no disponible (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (campo `safetensors` en tags) y `best.pt` para Ultralytics |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una sola etapa basado en YOLO26 de Ultralytics, en su variante small (YOLO26s). La arquitectura incorpora la cabeza NMS-free característica de YOLO26, de modo que la inferencia se realiza con `nms=False` en la evaluación de Ultralytics. Con 10,0 M de parámetros y 22,8 GFLOPs a 640 px, el coste computacional es bajo para un detector de esta clase.

El afinado se realizó sobre el dataset SeaDronesSee (dronefreak/SeaDronesSee) siguiendo la receta de DetectionBench, común a todos los modelos del zoo publicado. El entrenamiento se configuró con 500 épocas (detenido en la época 179), paciencia 100, batch 32, tamaño de imagen 640 px, optimizador automático, learning rate 0,001 y semilla 0. La evaluación se realizó en el split `valid` a 640 px mediante `val` de Ultralytics. El conjunto presenta un fuerte desequilibrio de clases (swimmer 64,22 %, boat 22,55 %, life_saving_appliances 1,60 %) y una alta proporción de objetos pequeños (aproximadamente el 79 % de las cajas ocupan menos del 0,1 % del área de la imagen).

## Capacidades

- Detección de objetos en imágenes aéreas marítimas con cinco clases: swimmer, boat, jetski, life_saving_appliances y buoy.
- Detección de objetivos pequeños y de bajo contraste sobre agua, con cajas que frecuentemente ocupan menos del 0,1 % del área de la imagen.
- Inferencia en tiempo real: 0,85 ms por imagen (red, sin NMS) en TensorRT bf16 sobre RTX 4070 SUPER, aproximadamente 1180 FPS.
- Cabeza NMS-free que evita el posprocesado NMS, simplificando el despliegue.
- Integración directa con la librería Ultralytics (carga vía `hf_hub_download` y `YOLO(...)`), con predicción mediante `model.predict(..., conf=0.25)`.
- Exportación a TensorRT en bf16 citada en las mediciones de latencia; disponibles los formatos estándar de Ultralytics.
- Soporte de evaluación y métricas por clase y matriz de confusión normalizada en la model card.
- No dispone de capacidades de generación de texto, razonamiento, tool calling, agentes ni multilingüismo; es un modelo puramente de visión.

## Casos de uso

- Búsqueda y salvamento marítimo con drones: el modelo detecta nadadores (swimmer) y embarcaciones (boat) en imágenes aéreas de mar abierto con 80,14 de mAP@50, permitiendo localizar personas en el agua desde un UAV en tiempo real.
- Vigilancia costera y control de fronteras marítimas: la detección de embarcaciones (96,2 mAP@50) y motos de agua (88,38 mAP@50) permite monitorizar tráfico marítimo no autorizado en flujos de vídeo de drones.
- Seguridad en competiciones y eventos acuáticos: con 0,85 ms de latencia de red, el modelo puede procesar vídeo en directo para alertar de nadadores fuera de zona o embarcaciones próximas.
- Monitorización de balizas y equipamiento marítimo: detecta boyas (83,74 mAP@50) y dispositivos de salvamento (life_saving_appliances), útil para inventario y mantenimiento de señalización náutica.
- Integración en pipelines de automatización de rescate: la cabeza NMS-free y la exportación a TensorRT facilitan desplegar el detector en la carga útil del dron con restricciones de cómputo y energía.
- Análisis offline de grabaciones de patrullas marítimas: el modelo puede procesar lotes de imágenes o vídeos almacenados para reconstruir trayectorias de embarcaciones y nadadores en informes posteriores.
- Benchmarking y comparación de detectores en visión aérea: al formar parte del zoo de DetectionBench con evaluación homogénea, sirve como referencia para evaluar nuevos detectores en el dominio marítimo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `valid` de SeaDronesSee, a 640 px, con `val` de Ultralytics (`nms=False`). Precisión y recall medidos en el mejor F1. La latencia corresponde a TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS). Los valores no están verificados (`verified: false`).

| Métrica | Valor |
|---|---:|
| mAP@50 (%) | 80,14 |
| mAP@50-95 (%) | 47,35 |
| Precision (%) | 88,5 |
| Recall (%) | 77,51 |
| Parámetros | 10,0 M |
| FLOPs | 22,8 B @ 640 px |
| Latencia | 0,85 ms (1180 FPS) |

Resultados por clase:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| swimmer | 79,08 | 32,91 |
| boat | 96,2 | 71,85 |
| jetski | 88,38 | 54,73 |
| life_saving_appliances | 53,32 | 25,75 |
| buoy | 83,74 | 51,53 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con aproximadamente 10 M de parámetros, el modelo es muy ligero y cabe holgadamente en GPUs de consumo; la cuantificación bf16 de los pesos ocupa del orden de decenas de MB, pero no se publica una cifra oficial de VRAM.
- GPU recomendadas: la medición oficial de latencia se realizó sobre una RTX 4070 SUPER con TensorRT bf16 (0,85 ms, batch 1). Por su tamaño, es apta para GPUs de consumo (RTX 4090, RTX 4070 SUPER) y para hardware embarcado en drones; no hay datos de despliegue en A100/H100 en la información disponible.
- Cabe en GPU de consumo: sí; el autor reporta latencia de red sobre RTX 4070 SUPER. No se especifican otras GPUs de consumo concretas.
- Opciones de despliegue: Ultralytics (PyTorch), exportación a TensorRT bf16 (usada en las mediciones), y en principio los backends estándar de Ultralytics; no se detallan opciones como vLLM, llama.cpp u Ollama (no aplicables a un detector de visión).
- Latencia y throughput: 0,85 ms por imagen de red en TensorRT bf16, batch 1, RTX 4070 SUPER, aproximadamente 1180 FPS, sin incluir NMS. No se proporcionan cifras de throughput en otras GPUs ni en PyTorch.

## Comparativa con modelos similares

El autor publica un zoo de modelos evaluados con la misma receta (DetectionBench) sobre el split `valid` de SeaDronesSee. Latencia en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 640 px, RF-DETR Nano/Small/Medium a 384/512/576 px. NMS no incluido.

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 83,47 | 47,49 | 87,01 | 83,33 | 2,20 |
| YOLO26m | 82,38 | 49,57 | 90,01 | 81,18 | 1,73 |
| RF-DETR Small | 80,97 | 45,31 | 85,68 | 80,16 | 1,63 |
| **YOLO26s (este modelo)** | **80,14** | **47,35** | **88,5** | **77,51** | **0,85** |
| YOLO11x | 74,82 | 45,56 | 87,37 | 72,46 | 4,32 |
| YOLOv8s | 72,94 | 43,05 | 84,52 | 71,25 | 0,79 |
| RF-DETR Nano | 72,38 | 39,83 | 81,37 | 74,08 | 1,20 |
| YOLO11n | 69,93 | 40,41 | 82,87 | 69,04 | 0,46 |
| YOLOv8n | 69,22 | 40,35 | 82,46 | 68,36 | 0,44 |
| YOLOv8m | 62,08 | 34,41 | 77,3 | 61,01 | 1,93 |

En términos de compromiso precisión-latencia, YOLO26s ofrece 80,14 de mAP@50 con 0,85 ms, superando a RF-DETR Small (80,97, 1,63 ms) y a YOLO11x (74,82, 4,32 ms) en eficiencia, y quedando por debajo de YOLO26m (82,38, 1,73 ms) en precisión global. Los modelos del zoo comparten licencia AGPL-3.0 y la misma receta de evaluación.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases en entrenamiento: swimmer (64,22 %) y boat (22,55 %) representan cerca del 87 % de las cajas anotadas, mientras que life_saving_appliances (1,60 %) es escasa; la precisión en clases minoritarias se mide sobre muy pocos ejemplos (life_saving_appliances obtiene 53,32 mAP@50 y 25,75 mAP@50-95).
- Sesgo hacia objetos pequeños y de bajo contraste: aproximadamente el 79 % de las cajas cubren menos del 0,1 % del área de la imagen; nadadores y boyas son objetivos pequeños y de bajo contraste frente al agua, lo que condiciona el rendimiento.
- Ausencia de etiquetas públicas en el split de test oficial: el conjunto `images/test/` es un conjunto reservado de competición sin ground truth público, por lo que los modelos se evalúan en `valid`. Las cifras no son directamente comparables con las del leaderboard oficial de SeaDronesSee, que puntúa contra el test reservado mediante su propio servidor.
- Dominio específico marítimo: generalización a escenas aéreas no marítimas, otras condiciones de agua o iluminación, o altitudes fuera del rango de captura del dataset no está probada.
- Licencia AGPL-3.0: impone obligaciones copyleft; el uso comercial o la integración en productos cerrados requiere revisar el cumplimiento de la licencia.
- Riesgo de falsos positivos y falsos negativos en condiciones de baja visibilidad o reflejos sobre el agua no cuantificado en la información disponible.
- Las métricas declaradas en el model-index están marcadas como `verified: false`, es decir, no han sido verificadas de forma independiente.
- No se proporcionan datos sobre VRAM, cuantizaciones alternativas ni rendimiento fuera de TensorRT bf16 en RTX 4070 SUPER.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/seadronessee-yolo26s
- Dataset SeaDronesSee: https://huggingface.co/datasets/dronefreak/SeaDronesSee
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper SeaDronesSee (arXiv): https://arxiv.org/abs/2105.01922
- Paper Ultralytics YOLO26 (arXiv): https://arxiv.org/abs/2606.03748
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
