# dronefreak/kitti-yolo26x

## Resumen

kitti-yolo26x es un detector de objetos YOLO26x afinado sobre el conjunto de datos KITTI, publicado por el usuario dronefreak en Hugging Face. Forma parte de DetectionBench, un marco de trabajo orientado a comparar detectores modernos con recetas de entrenamiento y métricas de evaluación idénticas, de modo que las diferencias de rendimiento reflejen el modelo y no variaciones en el pipeline. El checkpoint deriva del modelo base Ultralytics/YOLO26 y está pensado para escenas de calle, conducción autónoma y sistemas avanzados de asistencia al conductor (ADAS).

El modelo resuelve la detección de objetos en imágenes de tráfico urbano y rural con ocho clases propias de KITTI: coche, ciclista, misc, peatón, persona sentada, tranvía, camión y furgoneta. Con 58,93 millones de parámetros y 209,5 GFLOPs a 640 píxeles, se sitúa en el rango de detectores de una etapa de tamaño medio-grande, adecuado para inferencia en tiempo real sobre GPU. Su relevancia actual radica en que ofrece una referencia reproducible y abierta para comparar la familia YOLO26 con YOLO11, YOLOv8 y YOLOv9 sobre un mismo benchmark, algo poco habitual en el ecosistema de detección.

La licencia AGPL-3.0 y el formato de pesos safetensors y PyTorch (best.pt) condicionan su uso: es apropiado para investigación, prototipado y proyectos de código abierto, pero requiere revisión legal antes de integrarlo en productos propietarios. No se dispone de información sobre idiomas soportados ni sobre datos de entrenamiento más allá del conjunto KITTI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26x (detector de objetos de una etapa, familia Ultralytics YOLO) |
| Parametros totales | 58.932.840 (59,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas de clase están en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (best.pt) |
| Tarea | Detección de objetos (pipeline object-detection) |
| Cómputo | 209,5 GFLOPs a 640 px |
| Framework | Ultralytics |
| Dataset de entrenamiento | KITTI (dronefreak/KITTI) |
| Modelo base | Ultralytics/YOLO26 |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLO26x, un detector de una etapa de la familia Ultralytics YOLO, con backbone y cabeza de detección convolucionales y predicción directa de cajas y clases en una sola pasada. El checkpoint se obtiene por ajuste fino (fine-tuning) del modelo base Ultralytics/YOLO26 sobre el conjunto KITTI, dentro del marco DetectionBench, que impone una receta de entrenamiento y una pipeline de evaluación comunes (`detectionbench-evaluate`) para todos los modelos comparados. El modelo tiene 58,93 M de parámetros y consume 209,5 GFLOPs por imagen a 640 píxeles.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición exacta del dataset más allá de KITTI, ni sobre el uso de técnicas como RLHF, DPO o decodificación especulativa, que no aplican a un detector de objetos. Tampoco se detallan innovaciones arquitectónicas específicas de YOLO26x más allá de las propias de la familia. La model card incluye una matriz de confusión normalizada y un vídeo de demostración con detecciones sobre dos clips de test de KITTI.

## Capacidades

- Detección de objetos en imágenes de escenas de calle con ocho clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Localización de cajas delimitadoras y clasificación con puntuaciones de confianza ajustables (por ejemplo, `conf=0.25`).
- Inferencia sobre imágenes individuales mediante la API de Ultralytics (`model.predict(source=...)`).
- Evaluación reproducible con la pipeline DetectionBench (`detectionbench-evaluate`).
- Integración con el ecosistema Ultralytics: carga desde Hugging Face con `hf_hub_download` y `YOLO(weights)`.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingües, por tratarse de un modelo de visión.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la detección sobre imagen.

## Casos de uso

- Sistemas ADAS de detección de peatones y ciclistas: el modelo identifica estas clases con mAP@50 de 65,83 y 61,15 respectivamente, lo que permite generar alertas de colisión en tiempo real sobre flujos de cámara de vehículo.
- Conteo y clasificación de tráfico urbano: las clases Car, Truck, Van y Tram permiten construir paneles de aforo vehicular a partir de imágenes de cámaras fijas, con la clase Car como la más fiable (mAP@50 de 90,97).
- Análisis de escenas para conducción autónoma en investigación: sirve como bloque de percepción en pipelines académicos que necesitan un detector reproducible y comparable con otros modelos del zoo de KITTI.
- Prototipado rápido de aplicaciones de visión: la carga en dos líneas con Ultralytics y la disponibilidad de `best.pt` facilitan demos y pruebas de concepto sin entrenamiento adicional.
- Benchmarking de detectores: al formar parte de DetectionBench, se usa para comparar recetas y arquitecturas bajo métricas idénticas, por ejemplo frente a YOLO11x o YOLOv8m.
- Etiquetado asistido y preanotación de datasets: las detecciones con confianza moderada pueden servir como propuestas iniciales para revisión humana en nuevas imágenes de tráfico.
- Vigilancia de aparcamiento o de vías reservadas: la detección de Van, Truck y Person_sitting permite filtrar eventos de interés en imágenes estáticas o secuencias.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validación de KITTI, con la pipeline de evaluación de DetectionBench. No están verificados de forma independiente (`verified: false`).

| Métrica | Valor (%) |
|---|---|
| mAP@50 | 43,73 |
| mAP@50-95 | 25,96 |
| Precision | 64,17 |
| Recall | 41,28 |
| F1 Score | 50,24 |

Comparativa dentro del zoo de KITTI de DetectionBench (mismos datos y pipeline):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26x (este modelo) | 43,73 | 25,96 | 64,17 | 41,28 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 |
| YOLO11s | 42,00 | 25,10 | 47,27 | 43,71 |
| YOLOv8s | 41,99 | 25,20 | 49,02 | 43,66 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 |
| YOLOv9t | 41,60 | 25,73 | 48,30 | 44,20 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 |
| YOLO11x | 39,18 | 23,60 | 46,28 | 41,69 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 |

Rendimiento por clase (mAP@50 / mAP@50-95, en %):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| Car | 90,97 | 66,22 |
| Pedestrian | 65,83 | 29,83 |
| Cyclist | 61,15 | 33,96 |
| Van | 43,48 | 27,53 |
| Truck | 37,73 | 26,21 |
| Tram | 20,35 | 10,03 |
| Person_sitting | 17,08 | 5,87 |
| Misc | 13,24 | 8,05 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 59 M de parámetros, los pesos en FP32 ocupan aproximadamente 236 MB; en FP16, unos 118 MB, a lo que hay que sumar activaciones y buffers según el tamaño de lote y la resolución de entrada.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño y cómputo (209,5 GFLOPs a 640 px), es razonable esperar buen rendimiento en GPU de datacenter (A100, H100) y en GPU de consumo de gama media-alta (RTX 4090, RTX 3090, RTX 4070), aunque el autor no aporta cifras.
- Cabe en GPU de consumo: probablemente sí, dado el reducido tamaño del modelo, pero no hay confirmación ni requisitos mínimos publicados.
- Opciones de despliegue: Ultralytics (carga directa de `best.pt`), exportación a formatos propios de Ultralytics (no detallados), y descarga desde Hugging Face con `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparación con alternativas del mismo zoo de KITTI y pipeline de evaluación:

| Modelo | Parámetros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26x (este modelo) | 59,0 M | 43,73 | 25,96 | AGPL-3.0 | Hugging Face |
| YOLO26s | no disponible | 41,79 | 26,54 | AGPL-3.0 (según familia Ultralytics) | Hugging Face |
| YOLO11x | no disponible | 39,18 | 23,60 | AGPL-3.0 (según familia Ultralytics) | Hugging Face |
| YOLOv8m | no disponible | 40,48 | 25,37 | AGPL-3.0 (según familia Ultralytics) | Hugging Face |

En mAP@50, YOLO26x lidera el zoo con 43,73, por delante de YOLO26n (42,54) y YOLO11s (42,00). En mAP@50-95, en cambio, YOLO26s obtiene 26,54 frente a 25,96 de este checkpoint, lo que indica que el modelo más grande no domina en todas las métricas de localización estricta. La licencia AGPL-3.0 es común a la familia Ultralytics, lo que limita su uso en productos propietarios sin cumplir las obligaciones de la licencia.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos propietarios exige cumplir las obligaciones de copyleft de la licencia; conviene revisión legal antes de integrarlo.
- Resultados no verificados de forma independiente: las métricas proceden del autor (`verified: false`) y de un único split de validación de KITTI.
- Clases con rendimiento muy bajo: Misc (13,24 mAP@50), Person_sitting (17,08) y Tram (20,35) son poco fiables; su uso en producción requiere umbrales y validación específicos.
- Recall moderado (41,28 %): el modelo tiende a omitir objetos, especialmente en clases minoritarias; para seguridad (peatones, ciclistas) debe combinarse con otras señales.
- Dominio restringido: entrenado sobre KITTI, con condiciones de cámara, iluminación y geografía específicas; el rendimiento puede degradarse en otros dominios sin reentrenamiento.
- Riesgo de alucinación en sentido de falsos positivos: como todo detector, puede generar cajas espurias, especialmente con umbrales de confianza bajos.
- Sin información sobre sesgos demográficos o de escena, ni sobre composición detallada del dataset de entrenamiento.
- No apto para tareas de lenguaje, razonamiento o agentes; es exclusivamente un detector de objetos.
- Idiomas soportados no disponibles; las etiquetas de clase están en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolo26x
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Vídeo de demostración: https://huggingface.co/dronefreak/kitti-yolo26x/resolve/main/assets/demo_banner.mp4
- Póster del vídeo: https://huggingface.co/dronefreak/kitti-yolo26x/resolve/main/assets/demo_banner_poster.jpg
- Paper referenciado (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
