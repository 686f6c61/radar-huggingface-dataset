# dronefreak/pklot-yolov8s

## Resumen

`dronefreak/pklot-yolov8s` es un detector de objetos YOLOv8s (variante small de Ultralytics) afinado sobre el conjunto de datos PKLot para la tarea de ocupación de plazas de aparcamiento. Cada plaza marcada se trata como una caja delimitadora que se clasifica como `vacant` u `occupied`, en lugar de aplicar la clasificación por espacio a coordenadas fijas que propone el dataset original. El modelo tiene 11,2 millones de parámetros y se distribuye en formato PyTorch (`best.pt`) bajo licencia AGPL-3.0.

Su relevancia práctica radica en que ofrece una línea base reproducible para visión por computador aplicada a infraestructura urbana: detección densa (unas 56 cajas por imagen de media, hasta 100) con métricas declaradas muy altas en el split de test (mAP@50 de 99,33 % y mAP@50-95 de 95,33 %). El autor publica además un zoo de modelos comparables entrenados con la misma receta (DetectionBench), lo que permite contrastar familias YOLO y RF-DETR en igualdad de condiciones.

Conviene interpretar esas cifras con cautela: todas las imágenes provienen de tres cámaras fijas (PUCPR, UFPR04 y UFPR05), por lo que el detector puede memorizar la disposición de las plazas por cámara. Los splits están agrupados por (aparcamiento, día de captura), de modo que la evaluación mide generalización a días no vistos en cámaras ya vistas, no a nuevas ubicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (CNN de detección de una etapa, familia Ultralytics YOLOv8) |
| Parametros totales | 11.156.406 (11,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en PyTorch `best.pt`; admite exportación estándar de Ultralytics a ONNX, TensorRT, etc., aunque no se documenta en la ficha) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`); el repositorio declara etiqueta `safetensors` en los metadatos del Hub |
| Cómputo (FLOPs) | 64,4 GFLOPs a 960 px |
| Tarea | Object detection (detección densa de plazas: `vacant` / `occupied`) |
| Dataset de entrenamiento | PKLot (`dronefreak/PKLot`) |
| Modelo base | Ultralytics/YOLOv8 (finetune) |
| Librería | Ultralytics |

## Arquitectura y entrenamiento

El modelo parte de YOLOv8s, un detector de una etapa con backbone CNN y cabeza de detección acoplada, afinado mediante la receta del proyecto DetectionBench del propio autor. El entrenamiento se realizó durante 60 épocas con parada temprana en la época 41 (paciencia 15), tamaño de entrada de 960 px, optimizador AdamW con tasa de aprendizaje 0,001, batch automático y semilla 0. No se documenta el número de tokens (no aplica) ni detalles de aumentos de datos más allá de los valores por defecto de Ultralytics.

La innovación relevante no es arquitectónica sino de formulación de la tarea: PKLot se diseñó originalmente para clasificar la ocupación de plazas en posiciones fijas conocidas por cámara, mientras que este adaptador convierte cada plaza marcada en una caja a detectar y clasificar. Esto simplifica el problema (el modelo conoce la ubicación aproximada de las plazas) y explica las métricas tan altas. La evaluación se hizo con `val` de Ultralytics a 960 px, confianza 0,001 e IoU 0,7; precisión y recall se reportan en la confianza de mejor F1.

## Capacidades

- Detección de objetos densa en imágenes de aparcamientos: localiza cada plaza marcada y la clasifica como `vacant` u `occupied`.
- Manejo de escenas con hasta 100 plazas por imagen (media de 56 cajas, mediana de 40).
- Inferencia en imágenes fijas y, por la naturaleza de YOLOv8, en flujos de vídeo cuadro a cuadro.
- Integración directa con la librería Ultralytics (`YOLO(...).predict(...)`) y descarga vía `huggingface_hub`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de detección.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Monitorización de ocupación en aparcamientos con cámara fija: el modelo detecta y clasifica cada plaza en tiempo real; es adecuado porque las cámaras de PKLot son estacionarias y el modelo está optimizado para esa disposición.
- Gestión de plazas en tiempo real para paneles de disponibilidad: agregando las detecciones `vacant`/`occupied` por fotograma se obtiene el porcentaje de ocupación del aparcamiento, con la ventaja de 99,33 % de mAP@50 en el dominio de entrenamiento.
- Automatización de auditorías de ocupación: procesar lotes de imágenes históricas para medir patrones de uso por franja horaria, aprovechando la evaluación agrupada por día de captura.
- Sistemas de vigilancia y seguridad en aparcamientos: detección de plazas ocupadas de forma anómala o fuera de horario, con la advertencia de que el modelo no identifica vehículos individuales ni matrículas.
- Integración en pipelines de ciudades inteligentes: alimentar un servicio de conteo de plazas libres mediante la API de Ultralytics, exportando el modelo a ONNX o TensorRT para despliegue en el borde.
- Prototipado rápido de soluciones de smart parking: el modelo sirve como línea base reproducible (receta DetectionBench) para comparar con otros detectores del zoo antes de entrenar un modelo propio con cámaras nuevas.
- Investigación en detección densa: el conjunto de 56 cajas por imagen de media lo convierte en un banco de pruebas útil para estudiar detección con muchas instancias pequeñas y solapadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de PKLot a 960 px (Ultralytics `val`, confianza 0,001, IoU 0,7; precisión y recall en la confianza de mejor F1):

| Métrica | Valor |
|---|---:|
| mAP@50 (%) | 99,33 |
| mAP@50-95 (%) | 95,33 |
| Precision (%) | 99,5 |
| Recall (%) | 96,18 |
| Parámetros | 11,2 M |
| FLOPs | 64,4 G @ 960 px |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| vacant | 99,46 | 97,7 |
| occupied | 99,19 | 92,96 |

Comparación dentro del zoo PKLot del autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 |
| YOLO26n | 99,42 | 94,6 | 99,66 | 99,37 |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 |
| YOLO26m | 99,41 | 94,92 | 99,6 | 99,64 |
| **YOLOv8s** | **99,33** | **95,33** | **99,5** | **96,18** |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 |
| YOLOv8m | 98,41 | 95,4 | 99,55 | 97,67 |

El autor advierte de que mAP@50 satura muy rápido por la memorización de la disposición de las plazas en cámaras fijas, y recomienda usar mAP@50-95 como métrica discriminante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 11,2 M de parámetros y 64,4 GFLOPs a 960 px, el modelo es ligero y cabe con holgura en GPU de consumo, aunque no se documentan cifras exactas.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU con al menos 4-6 GB de VRAM debería poder ejecutarlo a 960 px, pero es una estimación no confirmada por el autor.
- Cabe en GPU de consumo: previsiblemente sí (gama RTX 30/40 y similares), sin datos oficiales de latencia.
- Opciones de despliegue: librería Ultralytics (PyTorch); el ecosistema Ultralytics permite exportar a ONNX, TensorRT, OpenVINO y otros formatos, aunque la ficha no lo detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparación con alternativas del mismo zoo PKLot (misma receta y evaluación):

| Modelo | Parámetros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLOv8s (este) | 11,2 M | 99,33 | 95,33 | AGPL-3.0 | Hugging Face (dronefreak/pklot-yolov8s) |
| YOLOv8n | No disponible | 99,42 | 94,85 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench |
| YOLOv8m | No disponible | 98,41 | 95,4 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench |
| YOLO11n | No disponible | 99,42 | 94,99 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench |
| RF-DETR Nano | No disponible | 98,93 | 91,63 | No disponible | Zoo DetectionBench |

En mAP@50-95, YOLOv8s queda por detrás de YOLOv8m (95,4) y por delante de las variantes nano y de RF-DETR Nano; en mAP@50, las variantes nano superan ligeramente a YOLOv8s. El autor no publica parámetros ni licencias de los modelos comparados más allá de lo indicado.

## Limitaciones y advertencias

- No es detección de coches en general: la tarea real de PKLot es clasificación por plaza en ubicaciones fijas; este adaptador convierte cada plaza en una caja, por lo que las métricas reflejan una tarea más fácil y consciente de la ubicación, no detección genérica de vehículos.
- Memorización de cámara fija: todas las imágenes provienen de 3 cámaras estacionarias (PUCPR, UFPR04, UFPR05) y 12.417 fotogramas con posiciones de plaza casi idénticas; los splits se agrupan por (aparcamiento, día), así que la evaluación mide generalización a días nuevos en cámaras vistas, no a nuevos aparcamientos ni colocaciones de cámara.
- Saturación de mAP@50: el autor advierte de que la métrica satura rápidamente; conviene usar mAP@50-95 para discriminar.
- Densidad muy alta: unas 56 cajas por imagen de media (mediana 40, hasta 100); aproximadamente un tercio de las imágenes alcanza el techo de 100 plazas del aparcamiento PUCPR.
- Cajas más laxas en un subconjunto: 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) carecen de polígono de contorno y solo tienen rectángulo rotado, con IoU medio de ~0,85 frente a las cajas derivadas de contorno.
- Clima: los días soleados y nublados dominan el periodo de captura; los fotogramas de lluvia son escasos, por lo que el rendimiento bajo lluvia se mide con menos ejemplos.
- Licencia AGPL-3.0: impone obligaciones de copyleft en servicios de red; para uso comercial propietario puede requerir licencia alternativa de Ultralytics.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos/negativos en condiciones fuera de dominio (nuevas cámaras, iluminación, clima).
- No se documentan sesgos demográficos ni de otro tipo; el modelo no procesa texto ni personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/pklot-yolov8s
- Dataset PKLot en Hugging Face: https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper del dataset PKLot (DOI): https://doi.org/10.1016/j.eswa.2015.02.009
