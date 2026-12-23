# JTech-Dev/yll-scene-v2-detect

## Resumen

YLL Scene v2 Detect es un detector de objetos basado en Ultralytics YOLO (etiquetado como yolo26 en el repositorio) y desarrollado por JTech-Dev como parte del proyecto YLL (YOLO–LiDAR–Lightweight AI). Su propósito es la detección de 16 clases de objetos relevantes para escenas urbanas —personas, vehículos, mobiliario urbano y objetos cotidianos— directamente sobre una Raspberry Pi 4B, devolviendo coordenadas de caja delimitadora, ID de clase y confianza.

El modelo se distribuye como un NCNN FP32 de entrada 320 × 320, derivado de un `best.pt` seleccionado de la ejecución `detect_train50k01`. Se entrenó partiendo de un detector de referencia YLL entrenado sobre Open Images V7 durante 100 épocas y se ajustó posteriormente con un subconjunto de anotaciones de COCO 2017 limitado a esas 16 clases durante 20 épocas adicionales, usando 50 000 imágenes de entrenamiento y 2 000 de validación pública.

Su relevancia radica en ser un ejemplo de despliegue edge de bajo coste: un detector ligero, cuantizado en FP32 y exportado a NCNN, pensado para inferencia en CPU en placas Raspberry Pi, con pesos verificables mediante manifiesto SHA-256 y licencia AGPL-3.0 heredada de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO (Ultralytics, etiqueta yolo26) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 320 × 320) |
| Tipos de cuantizacion | FP32 (NCNN); no se documentan otras precisiones |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | NCNN (`model.ncnn.bin`, `model.ncnn.param`); checkpoint original `best.pt` en PyTorch |
| Entrada | Imagen RGB, 320 × 320 (entrenamiento a 512 px con letterbox) |
| Clases | 16 (person, bicycle, car, motorcycle, bus, truck, bench, backpack, bottle, chair, potted_plant, suitcase, dining_table, traffic_light, stop_sign, dog) |
| Librería | Ultralytics 8.4.218 + ncnn |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de detección de objetos de la familia YOLO implementada en Ultralytics, con una única etapa de inferencia que produce cajas delimitadoras, clases y puntuaciones de confianza. No se documentan detalles internos de capas, número de parámetros ni diseño de la cabeza de detección; la información disponible solo indica la etiqueta `yolo26` y la librería `ultralytics`.

El entrenamiento se realizó en dos fases: primero, un detector de referencia YLL entrenado sobre Open Images V7 durante 100 épocas; después, un ajuste fino de 20 épocas sobre un subconjunto de COCO 2017 restringido a las 16 clases del modelo. Se emplearon 50 000 imágenes de entrenamiento y 2 000 de validación pública, con entrada RGB de 512 px en formato letterbox, semilla 42, sobre Google Colab con GPU Tesla T4, Ultralytics 8.4.218 y PyTorch 2.14.1+cu130. No se menciona uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión. La conversión final a NCNN a 320 × 320 FP32 está documentada en `export_manifest.json` con hashes SHA-256 del checkpoint y de los ficheros convertidos.

## Capacidades

- Detección de objetos en imágenes RGB con 16 clases predefinidas de escena urbana y cotidiana.
- Salida de cajas delimitadoras (formato xyxy), ID de clase y puntuación de confianza por detección.
- Inferencia en CPU mediante NCNN, orientada a dispositivos edge como Raspberry Pi 4B.
- Ejecución con Ultralytics (`YOLO(..., task="detect")`) y umbral de confianza configurable (por defecto en los ejemplos, `conf=0.25`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye visión generativa, descripción de imágenes ni modo de razonamiento.
- El modelo no estima distancia: en el proyecto YLL la profundidad se obtiene por separado con LiDAR y correspondencia entre sensores.

## Casos de uso

- Vigilancia urbana en edge: desplegado en Raspberry Pi 4B, detecta personas, vehículos y mobiliario urbano en tiempo real desde una cámara RGB, con inferencia NCNN en CPU y sin dependencia de la nube.
- Señalización y control de tráfico: las clases `traffic_light`, `stop_sign`, `car`, `bus` y `truck` permiten construir un módulo de conteo y clasificación de flujo vehicular en intersecciones.
- Asistencia a la movilidad en interiores y exteriores: detección de `chair`, `bench`, `dining_table`, `bottle` y `potted_plant` para aplicaciones de navegación asistida o inventario de escena.
- Inventario y logística ligera: las clases `backpack` y `suitcase` permiten contar equipajes o bultos en puntos de control con hardware de bajo coste.
- Integración con sensores LiDAR en el proyecto YLL: el detector aporta las cajas 2D y el LiDAR la profundidad, combinándose para estimar posición 3D de objetos en escena.
- Prototipado educativo y de investigación: modelo pequeño, con manifiesto de integridad y scripts de inferencia reproducibles, adecuado para prácticas de despliegue edge y validación de pipelines NCNN.
- Monitorización de presencia de personas y animales: las clases `person` y `dog` permiten alertas sencillas en entornos domésticos o de oficina.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint PyTorch `best.pt` evaluado sobre 2 000 imágenes de validación pública:

| Entrada | mAP50 | mAP50–95 |
|---|---:|---:|
| 512 px | 0.4740 | 0.3240 |
| 320 px | 0.3867 | 0.2617 |

No se han publicado resultados de benchmarks del modelo NCNN convertido ni comparativas con otros detectores en la información disponible. En la prueba de campo en Raspberry Pi 4B del 14 de diciembre de 2026 se confirmó la salida de cajas de detección; en una reproducción de escena fija, las cajas pequeñas y los objetivos bajos no se detectaron en ninguno de los 15 fotogramas de muestra. La precisión general en campo y el rendimiento en ejecuciones prolongadas no están verificados.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para inferencia en CPU con NCNN, por lo que no requiere GPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una Tesla T4 (Google Colab). Para inferencia no es necesaria GPU.
- Compatibilidad con GPU de consumo: sí, cualquier GPU puede ejecutar el checkpoint PyTorch, aunque el formato distribuido (NCNN) está orientado a CPU.
- Dispositivo de referencia: Raspberry Pi 4B, con salida de detecciones verificada en el panel de control del proyecto.
- Opciones de despliegue: Ultralytics 8.4.218 con el paquete `ncnn` para el formato NCNN; el checkpoint `best.pt` puede ejecutarse con PyTorch/Ultralytics.
- Latencia y throughput: no disponibles. El modelo es de 320 × 320 FP32, lo que sugiere inferencia ligera en CPU, pero no se publican cifras de FPS ni milisegundos por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| YLL Scene v2 Detect | no disponible | 320 × 320 | 16 | AGPL-3.0 | NCNN, PyTorch | Especializado en escena urbana y Raspberry Pi |
| YOLOv8n (Ultralytics) | ~3,2 M | configurable (p. ej. 640) | 80 (COCO) | AGPL-3.0 | PyTorch, ONNX, NCNN, etc. | Referencia generalista de la misma familia |
| YOLO11n (Ultralytics) | ~2,6 M | configurable | 80 (COCO) | AGPL-3.0 | PyTorch, ONNX, NCNN, etc. | Generación posterior de la familia |
| MobileNet-SSD | ~5,8 M | 300 × 300 | 20 (VOC) o 80 (COCO) | Apache 2.0 / BSD | Caffe, TensorFlow | Detector clásico para edge, menos preciso |

La comparativa con YOLOv8n y YOLO11n se basa en especificaciones públicas de Ultralytics y no en mediciones del repositorio; el modelo YLL no publica número de parámetros ni comparativas directas. Frente a los detectores generalistas de 80 clases, YLL Scene v2 Detect reduce el espacio de clases a 16 y fija una entrada de 320 × 320 para favorecer el despliegue en Raspberry Pi.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en red o distribución de software derivado obliga a liberar el código fuente bajo la misma licencia; revisar implicaciones antes de uso comercial.
- Riesgo de alucinación y falsos positivos: como todo detector, puede producir cajas espurias o clasificaciones erróneas, especialmente con `conf` bajo.
- Limitación documentada en campo: las cajas pequeñas y los objetivos bajos no se detectaron en ninguno de los 15 fotogramas de la prueba de escena fija.
- Precisión moderada: mAP50 de 0.3867 a 320 px sobre validación pública; el rendimiento en escenas reales no está verificado.
- Solo 16 clases: no cubre objetos fuera de ese conjunto y no debe usarse como detector generalista.
- Sin estimación de distancia: la profundidad requiere LiDAR u otro sensor externo en el proyecto YLL.
- Sin información sobre sesgos demográficos, condiciones de iluminación, clima o ángulos extremos.
- El modelo se distribuye en FP32; no se documentan versiones cuantizadas (INT8, FP16) que podrían reducir aún más el coste en edge.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/JTech-Dev/yll-scene-v2-detect
- Proyecto YLL (GitHub): https://github.com/Protocol314/YLL
- Código Python y notebooks: https://github.com/Protocol314/YLL-Python-Code
- Registro de entrenamiento y evaluación (Colab): https://github.com/Protocol314/YLL/blob/main/docs/11_COLAB_HANDOFF.md
- Resultados de prueba de campo en Raspberry Pi: https://github.com/Protocol314/YLL/blob/main/docs/23_PI_FIELD_RESULTS.md
- Notebook de ajuste fino: https://github.com/Protocol314/YLL/blob/main/notebooks/YLL_colab_yolo26n_scene_finetune.ipynb
- Archivo público en Cloudflare: https://yll-code.jtech-co.workers.dev/
- Licencia de Ultralytics: https://www.ultralytics.com/license
