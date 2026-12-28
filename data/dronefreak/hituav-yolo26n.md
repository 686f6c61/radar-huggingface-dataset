# dronefreak/hituav-yolo26n

## Resumen

`dronefreak/hituav-yolo26n` es un modelo de detección de objetos YOLO26n afinado con el conjunto de datos HIT-UAV, un corpus de imágenes térmicas infrarrojas de alta altitud capturadas por vehículos aéreos no tripulados (UAV) entre 60 y 130 m. Lo publica el usuario `dronefreak` sobre la arquitectura base `Ultralytics/YOLO26`, y su tarea es localizar personas, coches, bicicletas y otros vehículos en imagen térmica aérea.

El modelo tiene unos 2,52 millones de parámetros y 6,1 GFLOPs por inferencia a 640 px, lo que lo sitúa en el segmento "nano" de detección en tiempo real. Con 87,13 % de mAP@50 y 56,5 % de mAP@50-95 sobre el split de test de HIT-UAV, ofrece un equilibrio entre precisión y coste computacional: el autor reporta 0,53 ms por imagen (1888 FPS) con TensorRT bf16 en una RTX 4070 SUPER, midiendo solo la red y sin NMS.

Su relevancia radica en que proporciona un punto de partida ligero y reproducible para tareas de vigilancia aérea, búsqueda y rescate o monitorización con sensores térmicos, con benchmarks públicos, receta de entrenamiento y comparativa dentro de un zoo de modelos sobre el mismo dataset. La licencia AGPL-3.0 y las advertencias sobre generalización a nuevos vuelos son factores clave a considerar antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (familia Ultralytics YOLO26), red de detección de objetos de una sola etapa |
| Parametros totales | 2.524.352 (2,6 M; 2,52 M según metadatos del Hub) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no especificados por el autor; el benchmark de latencia usa TensorRT bf16 |
| Idiomas soportados | no aplica (modelo de visión); el Hub marca "no disponibles" |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors en el Hub; el ejemplo de uso carga `best.pt` (PyTorch) |
| Pipeline | object-detection |
| Librería | ultralytics |
| Dataset de entrenamiento | HIT-UAV (`dronefreak/HIT-UAV`) |
| Modelo base | Ultralytics/YOLO26 |
| Descargas / likes | 0 descargas, 0 likes en el momento de la consulta |
| Fecha de creación | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo parte de YOLO26, presentado en el artículo *Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models* (Jocher et al., arXiv:2606.03748). Se trata de un detector de una sola etapa con cabeza NMS-free opcional. En esta ficha, los resultados principales se obtienen con NMS activado por defecto (Ultralytics 8.4.153); con la cabeza sin NMS (`nms=False`) el autor reporta 55,18 de mAP@50-95, algo por debajo de los 56,5 con NMS. La red consume 6,1 GFLOPs a 640 px y tiene 2,6 M de parámetros.

El afinado se realizó sobre el dataset HIT-UAV (Suo et al., *Scientific Data*, 2023): 17.518 cajas de anotación en entrenamiento y 4.780 en test, con cuatro clases (Person, Car, Bicycle, OtherVehicle). La receta fue de 150 épocas (detenidas en la 149), paciencia 30, batch 16, resolución 640 px, optimizador SGD con learning rate 0,01 y semilla 0. No se menciona RLHF/DPO ni técnicas de alineación, al no ser aplicables a un detector. Los metadatos del Hub indican `base_model:finetune`, por lo que se trata de un ajuste fino supervisado sobre el modelo preentrenado.

## Capacidades

- Detección de objetos en imagen térmica infrarroja aérea: personas, coches, bicicletas y vehículos "otros".
- Inferencia en tiempo real: 0,53 ms por imagen (1888 FPS) con TensorRT bf16 en RTX 4070 SUPER, solo red, sin NMS.
- Entrada a 640 px con salida estándar de Ultralytics (cajas, clases y puntuaciones).
- Integración directa con la librería `ultralytics` (`YOLO.predict`) y descarga vía `huggingface_hub`.
- Cabeza NMS-free opcional (`nms=False`), con precisión ligeramente inferior (55,18 mAP@50-95).
- No se documentan capacidades multilingües, tool calling, agentes ni otras modalidades: es exclusivamente un modelo de visión para detección.

## Casos de uso

- Vigilancia aérea con UAV térmico en entornos nocturnos o de baja visibilidad: el modelo está entrenado específicamente con HIT-UAV a altitudes de 60 a 130 m, por lo que encaja en patrullas con cámara térmica donde el objetivo mide unos 20 px de media.
- Búsqueda y rescate de personas: la clase Person alcanza 91,53 % de mAP@50 y 49,53 % de mAP@50-95, útil para localizar personas perdidas en terreno abierto con dron.
- Conteo y seguimiento de vehículos en carreteras o aparcamientos: la clase Car obtiene 97,79 % de mAP@50, lo que permite alimentar pipelines de conteo sobre secuencias de vídeo aéreo.
- Detección de bicicletas en vías y entornos urbanos: con 91,99 % de mAP@50 en la clase Bicycle, sirve para análisis de movilidad ciclista desde dron.
- Integración en pipelines de seguridad perimetral: al pesar 2,6 M de parámetros y alcanzar 1888 FPS sin NMS, puede ejecutarse a bordo de drones con hardware embebido o en un nodo cercano con GPU.
- Prototipado e investigación en detección térmica: el zoo de modelos comparados sobre el mismo dataset y la receta reproducible (150 épocas, batch 16, SGD lr 0.01) lo convierten en una referencia para nuevos experimentos o ablaciones.
- Monitorización de infraestructuras en condiciones de poca luz: la combinación de bajo coste computacional y detección térmica permite desplegar análisis en tiempo real sobre cámaras ya instaladas.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card; `verified: false`), medidos sobre el split de test de HIT-UAV a 640 px con Ultralytics `val` (conf 0,001, IoU 0,7); precision/recall al mejor F1:

| Métrica | Valor |
|---|---:|
| mAP@50 | 87,13 |
| mAP@50-95 | 56,5 |
| Precision | 89,07 |
| Recall | 84,73 |
| mAP@50-95 con NMS-free (`nms=False`) | 55,18 |
| Latencia TensorRT bf16 (batch 1, RTX 4070 SUPER, sin NMS) | 0,53 ms (1888 FPS) |

Precisión por clase (test split):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Person | 91,53 | 49,53 |
| Car | 97,79 | 73,26 |
| Bicycle | 91,99 | 56,84 |
| OtherVehicle | 67,23 | 46,37 |

Comparativa en el zoo HIT-UAV del autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 89,34 | 60,45 | 90,93 | 86,11 | 1,74 |
| RF-DETR Large | 88,77 | 59,45 | 93,15 | 90,79 | 3,04 |
| RF-DETR Medium | 87,99 | 58,48 | 91,39 | 91,92 | 2,45 |
| YOLO26s | 87,76 | 58,63 | 87,77 | 83,47 | 0,87 |
| RF-DETR Small | 87,22 | 57,54 | 91,93 | 91,11 | 2,38 |
| YOLOv8s | 87,19 | 57,7 | 88,23 | 85,42 | 0,79 |
| **YOLO26n (este modelo)** | **87,13** | **56,5** | **89,07** | **84,73** | **0,53** |
| YOLOv8n | 86,86 | 57,94 | 88,64 | 84,35 | 0,44 |
| YOLO11x | 86,85 | 58,34 | 90,76 | 84,32 | 4,36 |
| YOLOv8m | 86,55 | 57,38 | 90,2 | 86,22 | 1,94 |
| YOLO11n | 86,4 | 56,95 | 87,92 | 81,66 | 0,46 |
| RF-DETR Nano | 85,83 | 56,74 | 91,52 | 90,73 | 2,33 |

Latencia: TensorRT bf16, batch 1, RTX 4070 SUPER, solo red. YOLO y RF-DETR Nano/Small/Medium a 640 px; RF-DETR Large a 704 px. La latencia de los YOLO no incluye NMS; RF-DETR no lo necesita.

## Requisitos de hardware

- Por tamaño (2,6 M de parámetros, 6,1 GFLOPs a 640 px), cabe con holgura en cualquier GPU de consumo moderna.
- Latencia medida por el autor: 0,53 ms por imagen (1888 FPS) con TensorRT bf16 en RTX 4070 SUPER, solo red y sin NMS.
- GPU recomendadas: cualquier RTX 30/40/50, Tesla T4, L4, A10, A100, H100; el modelo no requiere VRAM significativa, por lo que se puede ejecutar en paralelo con otros modelos o en sistemas embebidos como Jetson.
- Opciones de despliegue: `ultralytics` con PyTorch, exportación a TensorRT bf16 (la configuración medida), y, por el formato de pesos, no se documentan GGUF ni soporte de llama.cpp/Ollama (son herramientas orientadas a LLM, no a este detector).
- Throughput: hasta 1888 FPS en RTX 4070 SUPER según la medición del autor (sin NMS).

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLO26n (este modelo) | 87,13 | 56,5 | 0,53 | AGPL-3.0 | Hub `dronefreak/hituav-yolo26n` |
| YOLO11n | 86,4 | 56,95 | 0,46 | AGPL-3.0 (Ultralytics) | Zoo HIT-UAV del autor |
| YOLOv8n | 86,86 | 57,94 | 0,44 | AGPL-3.0 (Ultralytics) | Zoo HIT-UAV del autor |
| RF-DETR Nano | 85,83 | 56,74 | 2,33 | no disponible en la información | Zoo HIT-UAV del autor |

Frente a YOLO11n y YOLOv8n, este YOLO26n obtiene mejor mAP@50 pero peor mAP@50-95, con una latencia algo mayor (0,53 ms frente a 0,44 y 0,46 ms). Frente a RF-DETR Nano, YOLO26n es más preciso en mAP y cuatro veces más rápido (0,53 frente a 2,33 ms), aunque RF-DETR Nano tiene mayor precision y recall absolutos (91,52 % y 90,73 % frente a 89,07 % y 84,73 %).

## Limitaciones y advertencias

- Entrenado únicamente con imagen térmica infrarroja de UAV a 60-130 m; no se ha probado con imágenes RGB ni con otras cámaras térmicas, por lo que no debe usarse fuera de ese dominio sin revalidación.
- El split oficial de HIT-UAV mezcla fotogramas del mismo vuelo en train y test, lo que infla las métricas; en vuelos nuevos cabe esperar puntuaciones inferiores.
- `OtherVehicle` es muy infrecuente (102 de 17.518 cajas en entrenamiento y 34 de 4.780 en test) pero representa una cuarta parte del mAP; las diferencias entre modelos pueden deberse en gran parte a esta clase.
- El vídeo de demostración usa dos clips publicados por los autores de HIT-UAV y algunos de sus fotogramas están en el conjunto de entrenamiento; no es una evaluación independiente.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso en red o distribución derivada; conviene revisar la compatibilidad antes de integrarlo en productos comerciales cerrados.
- HIT-UAV tiene licencia CC BY 4.0; es obligatorio acreditar a los autores del dataset en cualquier uso.
- Riesgo de alucinación/falsos positivos no cuantificado en la información disponible; en vigilancia conviene calibrar el umbral de confianza y validar con precisión/recall propias.
- Las métricas declaradas están marcadas como `verified: false` en el model-index; la latencia se midió con TensorRT bf16, mientras que la precisión se midió en PyTorch, no en el motor bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hituav-yolo26n
- Dataset HIT-UAV: https://huggingface.co/datasets/dronefreak/HIT-UAV
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Artículo de YOLO26: arXiv:2606.03748 (Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models)
- Artículo de HIT-UAV: Suo et al., *Scientific Data*, 2023, doi:10.1038/s41597-023-02066-6
- Vídeo de demostración: https://huggingface.co/dronefreak/hituav-yolo26n/resolve/main/assets/demo_banner.mp4
- Póster del vídeo: https://huggingface.co/dronefreak/hituav-yolo26n/resolve/main/assets/demo_banner_poster.jpg
