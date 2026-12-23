# dronefreak/gc10det-yolo26n

## Resumen

`dronefreak/gc10det-yolo26n` es un modelo de deteccion de objetos YOLO26n afinado por el usuario dronefreak sobre el dataset GC10-DET, un conjunto de imagenes industriales en escala de grises de superficies de acero laminado con diez tipos de defectos superficiales. El modelo parte del checkpoint base `Ultralytics/YOLO26` y se entrena mediante el framework DetectionBench, un proyecto del mismo autor que unifica receta y evaluacion para comparar familias de detectores sobre distintos datasets.

Con 2,5 millones de parametros y 6,1 GFLOPs a 640 px, es un detector muy ligero orientado a inspeccion industrial en tiempo real: control de calidad en lineas de produccion, deteccion de defectos en bobinas y chapa metalica. Su relevancia practica radica en que ofrece un punto de partida listo para usar en un dominio industrial concreto, con metricas publicadas y comparativa frente a otros detectores (RF-DETR, YOLOv8, YOLO11) bajo la misma receta de evaluacion.

El modelo se distribuye como pesos PyTorch (`best.pt`) para la libreria Ultralytics y bajo licencia AGPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (detector de objetos de una etapa, familia Ultralytics YOLO26) |
| Parametros totales | 2.526.692 (2,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `best.pt`; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`); el repositorio declara safetensors como formato de la libreria |
| Resolucion de entrenamiento | 640 px |
| Computo por imagen | 6,1 GFLOPs @ 640 px |
| Tarea | Object detection (pipeline `object-detection`) |
| Libreria | ultralytics |
| Dataset de ajuste | dronefreak/GC10-DET (10 clases, 2.300 imagenes) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26n de la familia Ultralytics YOLO26, descrita en el articulo arXiv:2606.03748 ("Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models"). Se trata de un detector de una etapa, disenado para inferencia en tiempo real, con 2,6 M de parametros y 6,1 GFLOPs a 640 px. No se dispone de detalles adicionales de la arquitectura interna (backbone, neck, cabeza) en la informacion proporcionada.

El ajuste fino se realizo con DetectionBench sobre GC10-DET durante 180 epocas (detenido en la epoca 85 con paciencia 25), batch automatico, resolucion 640 px, optimizador AdamW con learning rate 0,001 y semilla 0. El dataset contiene 2.300 imagenes en total (1.840 de entrenamiento) repartidas en 10 clases de defectos de superficie metalica. El autor indica que GC10-DET no define una particion oficial train/valid/test, por lo que DetectionBench crea una particion determinista 80/10/10 sobre la lista de imagenes ordenada y barajada con semilla fija. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, al no ser aplicables a un detector.

## Capacidades

- Deteccion de objetos en imagenes industriales en escala de grises de superficies de acero laminado.
- Localizacion y clasificacion de 10 clases de defectos: `crease`, `crescent_gap`, `inclusion`, `oil_spot`, `punching_hole`, `rolled_pit`, `silk_spot`, `waist_folding`, `water_spot` y `welding_line`.
- Inferencia en tiempo real gracias a su tamano reducido (2,6 M de parametros, 6,1 GFLOPs a 640 px).
- Integracion directa con la libreria Ultralytics (`YOLO.predict`), con umbral de confianza configurable.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por computador.
- No dispone de modo de razonamiento ni de capacidades de vision-lenguaje; solo salida de cajas y etiquetas de clase.

## Casos de uso

- Control de calidad en linea de produccion de acero laminado: el modelo detecta defectos superficiales (`rolled_pit`, `crescent_gap`, `welding_line`, etc.) sobre imagenes de linea de escaneo en escala de grises, con 2,6 M de parametros y 6,1 GFLOPs, lo que permite ejecutarlo en hardware de borde junto a la camara.
- Inspeccion automatizada de bobinas y chapa metalica: clasificacion y localizacion de defectos como `oil_spot` o `water_spot` en imagenes capturadas por camaras industriales, sustituyendo la revision manual.
- Clasificacion de defectos en imagenes de produccion con clases bien separadas: las clases con mejor rendimiento (`rolled_pit` con 99,5 mAP@50, `crescent_gap` con 98,26, `water_spot` con 93,72, `welding_line` con 93,39 y `waist_folding` con 93,67) son adecuadas para alertas automaticas de defectos graves.
- Prototipado rapido de sistemas de inspeccion: al ser un checkpoint YOLO26n con pesos listos para Ultralytics, se puede integrar en un pipeline de vision existente en pocas lineas de codigo (`YOLO(...).predict(...)`) para validar un caso de uso industrial antes de invertir en un modelo mayor.
- Analisis de imagenes historicas de inspeccion: el modelo puede procesar lotes de imagenes de archivo para etiquetar defectos y construir un inventario de calidad retrospectivo.
- Base para ajuste fino adicional: al ser un checkpoint pequeno y de dominio especifico, sirve como punto de partida para reentrenar sobre nuevas lineas de produccion o nuevas clases de defectos con DetectionBench.
- Despliegue en dispositivos de borde: su tamano (2,6 M de parametros) permite ejecutarlo en GPUs de consumo o incluso en hardware embebido, algo relevante en plantas industriales donde no hay centro de datos cerca.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de GC10-DET a 640 px, evaluados con Ultralytics `val` (conf 0,001, IoU 0,7). Precision y recall se reportan en la confianza de mejor F1. Los resultados no estan verificados (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 | 74,25 % |
| mAP@50-95 | 38,31 % |
| Precision | 80,5 % |
| Recall | 67,99 % |

Resultados por clase del mismo modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 28,1 | 9,79 |
| crescent_gap | 98,26 | 62,42 |
| inclusion | 34,08 | 9,78 |
| oil_spot | 49,98 | 21,25 |
| punching_hole | 90,71 | 47,01 |
| rolled_pit | 99,5 | 59,7 |
| silk_spot | 61,07 | 24,27 |
| waist_folding | 93,67 | 46,43 |
| water_spot | 93,72 | 55,46 |
| welding_line | 93,39 | 46,96 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,6 M de parametros y 6,1 GFLOPs a 640 px, el modelo es muy ligero y cabe holgadamente en cualquier GPU de consumo (estimacion orientativa por debajo de 1 GB en FP32, sin dato oficial).
- GPU recomendadas: cualquier GPU NVIDIA moderna (RTX 4090, RTX 3060, A100, H100) es sobrada; tambien es viable en GPUs de gama baja y en hardware de borde.
- Cabe en GPU de consumo: si, con amplio margen; tambien es candidato a despliegue en dispositivos embebidos.
- Opciones de despliegue: Ultralytics (`YOLO.predict`), exportacion a formatos soportados por Ultralytics (ONNX, TensorRT, etc., no documentada en la ficha); no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa del zoo de GC10-DET publicado por el autor, todos con la misma receta de DetectionBench y evaluados en el mismo split de test a 640 px:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 |
| **YOLO26n (este modelo)** | **74,25** | **38,31** | **80,5** | **67,99** |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

En mAP@50, este YOLO26n queda por detras de RF-DETR Small/Medium y de YOLO26s, y por delante de YOLO26m, YOLOv8n y YOLO11. En mAP@50-95, RF-DETR Small lidera (42,51) y YOLO11n obtiene 40,09, ligeramente por encima de este modelo (38,31). La comparativa de licencias y disponibilidad de los modelos alternativos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sin split oficial: GC10-DET no define particion train/valid/test, por lo que los resultados no son directamente comparables con articulos que usen otra particion.
- Dataset pequeno: solo 1.840 imagenes de entrenamiento (2.300 en total) y 10 clases; las puntuaciones absolutas son sensibles al split concreto y las clases raras son ruidosas.
- Desequilibrio severo de clases: `silk_spot` representa el 24,8 % de las cajas, mientras que `crease` solo tiene 74 instancias (2,1 %); su mAP@50 de 28,1 debe leerse con cautela.
- Imagenes dispersas: 1,55 instancias por imagen de media (mediana 1, maximo 11), con cajas grandes (mediana 3,48 % del area de la imagen); no es un problema de deteccion de objetos pequenos o escenas densas.
- Dominio visual especifico: GC10-DET son imagenes industriales en escala de grises de linea de escaneo de acero laminado; los resultados no dicen nada sobre su rendimiento en escenas naturales o al reves.
- Licencia AGPL-3.0: impone obligaciones de copyleft en uso en red y puede restringir el uso en productos propietarios; revisar antes de produccion.
- Riesgo de alucinacion: al ser un detector, el riesgo se manifiesta como falsos positivos y falsos negativos en defectos; el recall de 67,99 % implica que una fraccion relevante de defectos puede pasar desapercibida.
- Metricas no verificadas: los resultados del model-index tienen `verified: false` y proceden del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo26n
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo de YOLO26: https://arxiv.org/abs/2606.03748
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Articulo del dataset GC10-DET (Lv et al., 2020): https://doi.org/10.3390/s20061562
