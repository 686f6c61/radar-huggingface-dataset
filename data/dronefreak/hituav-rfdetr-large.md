# dronefreak/hituav-rfdetr-large

## Resumen

`dronefreak/hituav-rfdetr-large` es un modelo de detección de objetos ajustado (fine-tuning) sobre RF-DETR Large de Roboflow para detección de personas y vehículos en imágenes térmicas infrarrojas capturadas desde UAV (drones) a alta altitud. El autor, dronefreak, lo ha entrenado con su propio pipeline DetectionBench sobre el dataset público HIT-UAV y lo publica bajo licencia Apache 2.0.

El modelo resuelve un caso de uso concreto: la detección en tiempo real sobre vídeo térmico aéreo, donde los objetivos son muy pequeños (el objeto mediano mide unos 20 px) y las condiciones de iluminación son adversas. Emplea la arquitectura DETR de RF-DETR, que elimina la necesidad de NMS posterior, con 33,9 millones de parámetros y una latencia de 3,04 ms por imagen en TensorRT bf16 (329 FPS) sobre una RTX 4070 SUPER.

Es relevante porque ofrece una alternativa abierta y ligera en la categoría de detección térmica aérea: alcanza 88,77 mAP@50 y 59,45 mAP@50-95 en el split de test de HIT-UAV, compitiendo de cerca con detectores YOLO más rápidos pero con mejor precisión y recall (93,15 % y 90,79 % respectivamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Detection Transformer) con backbone DINOv2; variante Large |
| Parametros totales | 33,9 M (según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, entrada de imagen a 704 px en evaluación) |
| Tipos de cuantizacion | No disponible (mencionado formato bf16 para motor TensorRT) |
| Idiomas soportados | No aplica / no disponible |
| Licencia | Apache-2.0 (dataset HIT-UAV bajo CC BY 4.0) |
| Formato de pesos | `.pth` (PyTorch, safetensors declarado como tag de librería); librería `rfdetr` |

## Arquitectura y entrenamiento

Se trata de un ajuste fino del modelo base `Roboflow/rf-detr-large`, un detector DETR (Detection Transformer) que utiliza un backbone DINOv2 y una cabeza de detección transformer sin post-procesado NMS. El modelo pertenece a la familia RF-DETR presentada en ICLR 2026 (arXiv:2511.09554). Con 33,9 millones de parámetros, es una arquitectura pensada para inferencia en tiempo real en GPUs comerciales.

El entrenamiento se realizó con DetectionBench, el pipeline del autor, sobre el dataset HIT-UAV. Los hiperparámetros declarados son: 60 épocas con early stopping a la 41 (paciencia 15), batch 9, resolución 704 px, optimizador AdamW con learning rate 0.0001 y semilla 42. No se especifican número total de tokens ni composición detallada del dataset de ajuste, ni si se empleó RLHF/DPO (no aplica a un detector). Las métricas declaradas corresponden a evaluación en PyTorch (no sobre el motor bf16).

## Capacidades

- Detección de objetos en imágenes térmicas infrarrojas aéreas tomadas por UAV a 60-130 m de altitud.
- Clases detectadas: `Person`, `Car`, `Bicycle` y `OtherVehicle`.
- Inferencia en tiempo real (3,04 ms por imagen en TensorRT bf16, 329 FPS, batch 1, red sin NMS).
- Detección de objetos pequeños (mediana ~20 px de ancho).
- No incluye generación de texto, razonamiento, código, tool calling ni capacidades multimodales más allá de la detección visual.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica.

## Casos de uso

- Vigilancia de perímetros y seguridad: detección automática de personas y vehículos en vídeo térmico nocturno capturado por drones, con procesado por fotograma a 329 FPS que permite análisis en tiempo real embarcado o en estación.
- Búsqueda y rescate: localización de personas en entornos con poca visibilidad (humo, noche) gracias a la entrada infrarroja y a la detección de objetos pequeños (~20 px).
- Monitorización de tráfico aéreo de bajo coste: conteo de coches y bicicletas en carreteras y zonas urbanas vistas desde UAV, aprovechando las clases `Car` y `Bicycle` con mAP@50 superior al 94 %.
- Inspección de infraestructuras: identificación de vehículos y presencia humana en zonas industriales o de difícil acceso mediante vuelos térmicos a 60-130 m.
- Integración en pipelines de visión industrial: el formato `.pth` y la API de `rfdetr` permiten cargar el modelo y ejecutar `model.predict(image, threshold=0.25)` sobre lotes de imágenes o vídeo.
- Investigación en detección aérea térmica: punto de partida reproducible (receta DetectionBench, semilla 42) para comparar con detectores YOLO u otros DETR sobre HIT-UAV.
- Sistemas antihumano/detección en frontera: apoyo a operadores con alertas de detección de personas en zonas remotas, teniendo en cuenta las limitaciones de generalización a nuevos vuelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de HIT-UAV a 704 px (mAP medida con Supervisión; precisión y recall al umbral de confianza que maximiza F1, IoU 0.5). Verificación: no verificados.

| Métrica | Valor |
|---|---:|
| mAP@50 | 88,77 % |
| mAP@50-95 | 59,45 % |
| Precision | 93,15 % |
| Recall | 90,79 % |
| Parámetros | 33,9 M |
| FLOPs | N/A |
| Latencia | 3,04 ms (329 FPS, TensorRT bf16, RTX 4070 SUPER, batch 1) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Person | 94,58 | 52,43 |
| Car | 97,33 | 74,64 |
| Bicycle | 94,00 | 59,13 |
| OtherVehicle | 69,18 | 51,58 |

Comparativa del zoo HIT-UAV declarada por el autor (misma receta y evaluación):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 89,34 | 60,45 | 90,93 | 86,11 | 1,74 |
| RF-DETR Large (este) | 88,77 | 59,45 | 93,15 | 90,79 | 3,04 |
| RF-DETR Medium | 87,99 | 58,48 | 91,39 | 91,92 | 2,45 |
| YOLO26s | 87,76 | 58,63 | 87,77 | 83,47 | 0,87 |
| RF-DETR Small | 87,22 | 57,54 | 91,93 | 91,11 | 2,38 |
| YOLOv8s | 87,19 | 57,7 | 88,23 | 85,42 | 0,79 |
| YOLO26n | 87,13 | 56,5 | 89,07 | 84,73 | 0,53 |
| YOLOv8n | 86,86 | 57,94 | 88,64 | 84,35 | 0,44 |
| YOLO11x | 86,85 | 58,34 | 90,76 | 84,32 | 4,36 |
| YOLOv8m | 86,55 | 57,38 | 90,2 | 86,22 | 1,94 |
| YOLO11n | 86,4 | 56,95 | 87,92 | 81,66 | 0,46 |
| RF-DETR Nano | 85,83 | 56,74 | 91,52 | 90,73 | 2,33 |

Notas del autor: la latencia se midió en TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS (YOLO y RF-DETR Nano/Small/Medium a 640 px; RF-DETR Large a 704 px); la precisión se midió en PyTorch y no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El tamaño del repo es de 0,3 GB, lo que da una referencia aproximada del peso en disco, pero no se especifica el pico de VRAM en inferencia.
- GPU recomendadas: RTX 4070 SUPER (usada para medir latencia, 3,04 ms/image en TensorRT bf16). No se han publicado mediciones en A100, H100 u otras GPU.
- Cabe en consumer GPU: sí, con una GPU de gama media como RTX 4070 SUPER se obtienen 329 FPS; el modelo de 33,9 M de parámetros es ligero para GPUs comerciales.
- Opciones de despliegue: librería `rfdetr` para PyTorch, exportación a TensorRT bf16 para producción. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI (son herramientas de LLM y no aplican).
- Latencia y throughput: 3,04 ms por imagen / 329 FPS (TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS).

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo HIT-UAV y otro detector relevante (métricas del autor):

| Modelo | Parámetros | Entrada | mAP@50 | mAP@50-95 | Latencia | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| RF-DETR Large (este) | 33,9 M | 704 px | 88,77 | 59,45 | 3,04 ms | Apache-2.0 | Hugging Face |
| YOLO26m | No disponible | 640 px | 89,34 | 60,45 | 1,74 ms | No disponible en la info | No disponible en la info |
| RF-DETR Medium | No disponible | 640 px | 87,99 | 58,48 | 2,45 ms | No disponible en la info | No disponible en la info |
| YOLOv8s | No disponible | 640 px | 87,19 | 57,7 | 0,79 ms | No disponible en la info | No disponible en la info |

Frente a los detectores YOLO más rápidos (YOLOv8n, YOLO11n) este modelo es más lento pero superior en mAP@50-95 y en precisión/recall. Frente al modelo base `Roboflow/rf-detr-large` (no se han publicado sus métricas en HIT-UAV en la información disponible), este checkpoint incorpora el ajuste específico al dominio térmico aéreo.

## Limitaciones y advertencias

- Solo imágenes térmicas infrarrojas tomadas por UAV a 60-130 m; el autor advierte que no ha sido probado con imágenes RGB ni con otras cámaras térmicas.
- La clase `OtherVehicle` es muy rara (102 de 17.518 cajas en train y 34 de 4.780 en test) y representa una cuarta parte del mAP; sus valores son sensiblemente inferiores (69,18 mAP@50) y las diferencias pequeñas entre modelos pueden deberse solo a esa clase.
- El split oficial de HIT-UAV coloca fotogramas del mismo vuelo en train y test, por lo que se esperan puntuaciones más bajas en vuelos nuevos (el autor lo advierte explícitamente).
- Objetos de tamaño pequeño (mediana ~20 px): puede fallar cuando los objetivos son más pequeños o están ocluidos.
- El vídeo de demo usa dos clips publicados por los autores de HIT-UAV y algunos de sus fotogramas están en el conjunto de entrenamiento.
- Licencia: el modelo se publica bajo Apache-2.0, pero el dataset HIT-UAV es CC BY 4.0, por lo que hay que acreditar a los autores del dataset si se usa en publicaciones o productos.
- Los benchmarks están marcados como no verificados en el model-index; las mediciones de precisión/recall se hicieron en PyTorch, no sobre el motor bf16.
- Riesgo de alucinación: propio de un detector de objetos, aunque puede producir detecciones falsas en condiciones atípicas; no se han publicado estudios de sesgos.
- No se ha detectado uso de RLHF/DPO ni datos de composición de entrenamiento más allá de la receta de épocas y optimizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hituav-rfdetr-large
- Dataset HIT-UAV: https://huggingface.co/datasets/dronefreak/HIT-UAV
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Modelo base Roboflow RF-DETR Large: https://huggingface.co/Roboflow/rf-detr-large
- Paper HIT-UAV (Scientific Data, 2023): https://doi.org/10.1038/s41597-023-02066-6
