# dronefreak/hituav-yolov8n

## Resumen

hituav-yolov8n es un detector de objetos YOLOv8n (variante *nano*) afinado por el usuario dronefreak sobre el conjunto de datos HIT-UAV, un corpus de imágenes térmicas en infrarrojo captadas desde vehículos aéreos no tripulados (UAV) a altitudes de 60-130 m. El modelo detecta cuatro clases: persona, coche, bicicleta y «OtherVehicle».

Se trata de un fine-tuning del checkpoint base Ultralytics/YOLOv8 con 3.022.028 parámetros (aproximadamente 3,2 M) y un coste computacional de 8,7 GFLOPs a 640 px. Su relevancia radica en que ofrece un detector muy ligero (0,44 ms de latencia en red, TensorRT bf16, RTX 4070 SUPER) con mAP@50 de 86,86 % en el split de test de HIT-UAV, pensado para despliegue en tiempo real sobre plataformas aéreas con recursos limitados.

El modelo forma parte del «HIT-UAV model zoo» del autor, una comparativa homogénea de distintas familias (YOLOv8, YOLO11, YOLO26, RF-DETR) entrenadas con la misma receta de DetectionBench y evaluadas de forma consistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de objetos de una etapa, familia Ultralytics YOLOv8, red tipo CNN) |
| Parametros totales | 3.022.028 (~3,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible de forma explícita; se reporta inferencia con TensorRT en bf16 |
| Idiomas soportados | No disponible (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors (tag de la ficha) y PyTorch (`best.pt` en el ejemplo de uso); exportable a TensorRT |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Dataset de entrenamiento | dronefreak/HIT-UAV |
| Modelo base | Ultralytics/YOLOv8 |

## Arquitectura y entrenamiento

La arquitectura corresponde al backbone y cabeza estándar de YOLOv8n: un detector de una etapa basado en CNN con predicciones ancla-libres y asignación de etiquetas tipo TaskAligned. El modelo ha sido afinado sobre el conjunto HIT-UAV de imágenes térmicas infrarrojas tomadas por un UAV. El entrenamiento se realizó durante 150 épocas con paciencia de 30, tamaño de lote 16, resolución de 640 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. La receta de fine-tuning y evaluación procede del proyecto DetectionBench del mismo autor.

No se documenta en la información disponible el uso de RLHF, DPO, decodificación especulativa u otras innovaciones de inferencia; al ser un modelo de detección, el entrenamiento se limita a supervisión de cajas delimitadoras y etiquetas de clase. Los resultados se evalúan con la herramienta `val` de Ultralytics a 640 px, con umbral de confianza 0,001 e IoU 0,7; precisión y recall se reportan en la confianza de mejor F1.

## Capacidades

- Detección de objetos en imágenes térmicas infrarrojas (luz visible no soportada).
- Cuatro clases: persona, coche, bicicleta y «OtherVehicle».
- Inferencia en tiempo real (0,44 ms de red, ~2263 FPS en RTX 4070 SUPER con TensorRT bf16).
- Detección de objetos pequeños (objeto mediano de unos 20 px de ancho en escenas a 60-130 m).
- Exportación a TensorRT (bf16) y otros formatos soportados por Ultralytics.
- Integración con la API `ultralytics.YOLO` y descarga vía `huggingface_hub`.
- No dispone de capacidades de texto, visión RGB, tool calling ni razonamiento multi-paso.

## Casos de uso

- Vigilancia y seguridad perimetral con drones: detección de personas en entornos nocturnos o de baja visibilidad mediante cámara térmica, aprovechando la ligereza del modelo (3,2 M de parámetros) para ejecución a bordo.
- Búsqueda y rescate aéreo: localización de personas en terreno de difícil acceso con cámara infrarroja, con latencia de fracciones de milisegundo por fotograma que permite procesamiento de vídeo a tiempo real.
- Monitorización de tráfico aéreo no tripulado: conteo y localización de coches y bicicletas desde UAV en misiones de inspección; la clase Car obtiene el mejor mAP@50 (97,06 %).
- Análisis forestal y agrícola en condiciones de poca luz: uso de la banda térmica para detectar personas u objetos calientes en parcelas con drones de inspección.
- Investigación académica en detección térmica: punto de partida de bajo coste para comparativas o baselines con HIT-UAV y reproducción de la receta DetectionBench.
- Despliegue embebido en hardware restringido: el modelo de 3,2 M de parámetros y 8,7 GFLOPs cabe en GPUs de borde y placas con aceleradores de baja potencia para tareas de detección continua.
- Preprocesado de pipelines de vídeo térmico: filtrado y marcado automático de fotogramas relevantes en flujos largos de grabación aérea antes de otros análisis.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, split de test de HIT-UAV, 640 px, `val` de Ultralytics con conf 0,001 e IoU 0,7):

| Metrica | Valor |
|---|---|
| mAP@50 (test split) | 86,86 % |
| mAP@50-95 (test split) | 57,94 % |
| Precision (mejor F1) | 88,64 % |
| Recall (mejor F1) | 84,35 % |
| FLOPs | 8,7 B @ 640 px |
| Latencia (TensorRT bf16, red, RTX 4070 SUPER) | 0,44 ms (2263 FPS) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Person | 92,02 | 49,53 |
| Car | 97,06 | 73,33 |
| Bicycle | 90,37 | 57,28 |
| OtherVehicle | 67,99 | 51,64 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo (3,2 M de parámetros) es muy baja y cabe en cualquier GPU consumer y en dispositivos de borde.
- GPU recomendadas: se reporta latencia medida en RTX 4070 SUPER con TensorRT bf16; por su tamaño puede ejecutarse también en GPUs integradas, Jetson u otras plataformas de borde.
- Cabe en GPU consumer: sí; el fabricante reporta 0,44 ms de red a batch 1.
- Opciones de despliegue: Ultralytics (`YOLO`), exportación a TensorRT bf16, y en general los exportadores de Ultralytics (formato no especificado en la ficha).
- Latencia y throughput estimados: 0,44 ms por imagen (2263 FPS) en red con TensorRT bf16 sobre RTX 4070 SUPER; no incluye NMS ni otras operaciones de posprocesado.

## Comparativa con modelos similares

El autor publica una comparativa del zoo HIT-UAV con la misma receta y evaluación (test split, 640 px; RF-DETR Large a 704 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 89,34 | 60,45 | 90,93 | 86,11 | 1,74 |
| RF-DETR Large | 88,77 | 59,45 | 93,15 | 90,79 | 3,04 |
| RF-DETR Medium | 87,99 | 58,48 | 91,39 | 91,92 | 2,45 |
| YOLO26s | 87,76 | 58,63 | 87,77 | 83,47 | 0,87 |
| RF-DETR Small | 87,22 | 57,54 | 91,93 | 91,11 | 2,38 |
| YOLOv8s | 87,19 | 57,7 | 88,23 | 85,42 | 0,79 |
| YOLO26n | 87,13 | 56,5 | 89,07 | 84,73 | 0,53 |
| **YOLOv8n (este)** | **86,86** | **57,94** | **88,64** | **84,35** | **0,44** |
| YOLO11x | 86,85 | 58,34 | 90,76 | 84,32 | 4,36 |
| YOLOv8m | 86,55 | 57,38 | 90,2 | 86,22 | 1,94 |
| YOLO11n | 86,4 | 56,95 | 87,92 | 81,66 | 0,46 |
| RF-DETR Nano | 85,83 | 56,74 | 91,52 | 90,73 | 2,33 |

La latencia se midió con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red y sin NMS; los modelos YOLO requieren NMS y los RF-DETR no. En este zoo, YOLOv8n obtiene la latencia más baja (0,44 ms) con mAP competitivo; RF-DETR Nano obtiene un mAP@50 ligeramente inferior (85,83 %) con recall superior (90,73 %). Todos los modelos comparados se evalúan sobre el mismo dataset y receta, por lo que la comparativa es homogénea.

## Limitaciones y advertencias

- Entrenado exclusivamente con imágenes térmicas infrarrojas; no se ha probado en RGB ni con otras cámaras térmicas.
- El reparto oficial de HIT-UAV mezcla fotogramas del mismo vuelo en train y test, por lo que se espera un rendimiento inferior en vuelos nuevos.
- La clase OtherVehicle es muy rara (102 de 17.518 cajas en entrenamiento y 34 de 4.780 en test) y aun así supone una cuarta parte del mAP; las diferencias pequeñas entre modelos pueden deberse solo a esta clase.
- Los objetos detectados son pequeños en la imagen (mediana de unos 20 px de ancho a 60-130 m); el rendimiento puede degradarse en escenas más lejanas o con objetos más pequeños.
- El vídeo de demostración usa dos clips publicados por los autores de HIT-UAV a 2x velocidad; algunos de sus fotogramas están en el conjunto de entrenamiento.
- La licencia del modelo es AGPL-3.0, con implicaciones para uso comercial que deben revisarse; el dataset HIT-UAV es CC BY 4.0 y exige atribución a los autores del dataset.
- El modelo es un fine-tuning de terceros (dronefreak) sobre YOLOv8, sin verificación formal del model-index (métricas con `verified: false`).
- No se han documentado sesgos específicos ni análisis de robustez más allá de los resultados reportados; el riesgo de alucinación no aplica a un detector, pero existen falsos positivos/negativos inherentes a la detección.
- La información sobre cuantizaciones disponibles es limitada: se documenta inferencia TensorRT bf16, pero no se especifica una matriz de cuantizaciones (INT8, FP16, GGUF, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/hituav-yolov8n
- Dataset HIT-UAV: https://huggingface.co/datasets/dronefreak/HIT-UAV
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Paper del dataset HIT-UAV: Scientific Data, 10, 227 (2023), DOI 10.1038/s41597-023-02066-6
