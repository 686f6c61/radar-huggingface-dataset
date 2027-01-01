# berkimren/cycar-uav-vehicles-yolo26s-640-v1

## Resumen

`cycar-uav-vehicles-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, entrenado específicamente para la detección de vehículos (clase única `car`) en imágenes aéreas capturadas desde vehículos aéreos no tripulados (UAV), a altitudes de entre 20 y 500 metros. El modelo lo publica el usuario de Hugging Face `berkimren` y parte de pesos preentrenados en COCO, ajustados con el conjunto de datos CyCAR, derivado del dataset académico de Kouris, Kyrkou y Bouganis (2020) sobre imágenes cenitales de Nicosia.

El modelo resuelve el problema del reconocimiento de vehículos a distintas escalas en perspectiva de dron, con especial hincapié en objetivos pequeños (pocos píxeles a gran altitud). Se entrenó con imágenes de entrada de 640 px durante hasta 100 épocas en una única GPU sobre la plataforma EVREN. Su relevancia radica en que ofrece una línea base reproducible de detección aérea con métricas publicadas (mAP@50 de 0,9887 y mAP@50-95 de 0,8070), útil para aplicaciones de vigilancia, análisis de tráfico e inspección con drones, aunque el conjunto de entrenamiento es reducido (176 imágenes y 925 cajas), lo que condiciona su generalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO, detección de objetos en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, `best.pt`); admite la exportación habitual de Ultralytics a formatos como ONNX, TensorRT o TFLite, aunque no se indica en la model card |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | AGPL-3.0 (pesos); conjunto de datos de entrenamiento bajo CC BY 4.0 |
| Formato de pesos | PyTorch (`.pt`); el repositorio indica un tamaño de 0.0 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos en una sola etapa pensado para inferencia en tiempo real. Se inicializa a partir de pesos preentrenados en COCO y se ajusta durante hasta 100 épocas con imágenes de entrada de 640 px, en una sola GPU y sobre la plataforma EVREN. No se documentan en la información disponible detalles sobre composición exacta del preentrenamiento, técnicas de aumento de datos, funciones de pérdida ni procesos de optimización posteriores como RLHF (no aplicable a un detector) o ajuste fino por destilación.

El conjunto de entrenamiento, `berkimren/cycar-uav-vehicles-yolo` (CC BY 4.0; DOI original 10.5281/zenodo.8233484), contiene 176 imágenes cenitales tomadas por tres UAV sobre Nicosia, con 925 cajas anotadas de la clase `car`. Las imágenes se redujeron a un máximo de 2.560 px. La partición de datos (121 / 27 / 28) mantiene juntos los fotogramas de un mismo vídeo y escenas similares para evitar fugas de información. La altitud de vuelo oscila entre 20 y 500 m, lo que provoca una fuerte variación de tamaño de los vehículos; a gran altitud los objetos ocupan solo unos pocos píxeles, por lo que la model card recomienda entrenar a alta resolución.

## Capacidades

- Detección de vehículos de la clase única `car` en imágenes aéreas cenitales capturadas por UAV.
- Localización mediante cajas delimitadoras generadas con Ultralytics (salida con resultados accedidos a través de `results[0].show()`).
- Robustez declarada ante variaciones de escala asociadas a altitudes de 20 a 500 m.
- Inferencia configurable con parámetros habituales de Ultralytics, como `imgsz=640`.
- Disponibilidad de pesos descargables desde Hugging Face con `hf_hub_download` e integrables en el ecosistema `ultralytics`.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, multilingüismo, visión general (más allá de la detección de vehículos), audio ni modo de pensamiento.

## Casos de uso

- Vigilancia de tráfico urbano con drones: el modelo detecta vehículos en toma cenital a altitudes medias; con mAP@50 de 98,9 %, es adecuado para obtener recuentos y localizaciones de vehículos en escenas urbanas como las de Nicosia empleadas en el entrenamiento.
- Inspección de aparcamientos y playas de estacionamiento: la detección de cajas de clase `car` permite estimar ocupación en tiempo real desde un dron, siempre que los vehículos tengan un tamaño de píxel suficiente (altitud moderada).
- Monitorización de convoyes o flotas en entornos controlados: el modelo puede integrarse en un dron para seguir vehículos en movimiento, aprovechando el rendimiento de la arquitectura YOLO26S en inferencia rápida.
- Control de accesos y perímetros en instalaciones: detección de vehículos que entran o circulan por zonas restringidas, complementando cámaras fijas con la movilidad del dron.
- Análisis de congestión y densidad vial: procesar secuencias de vídeo aéreo fotograma a fotograma y agregar detecciones para medir ocupación de carriles y flujo de tráfico.
- Sistemas de cartografía rápida post-evento: sobrevolar una zona y contar vehículos en vías o aparcamientos tras una incidencia, con la advertencia de que el entrenamiento es reducido y la generalización puede requerir validación local.
- Integración en pipelines de visión con exportación a ONNX/TensorRT (según la capacidad estándar de Ultralytics, no indicada explícitamente en la model card) para inferencia embebida en hardware de dron.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el conjunto de validación del dataset CyCAR (clase única `car`):

| Métrica | Valor |
|---|---|
| box mAP@50 | 0,98873 (98,9 %) |
| box mAP@50-95 | 0,80698 (80,7 %) |
| Precisión | 96,1 % |
| Recuerdo | 96,9 % |

Desglose por clase:

| Clase | AP@50 | Precisión | Recuerdo |
|---|---|---|---|
| car | 98,9 % | 96,1 % | 96,9 % |

No se han publicado otros resultados de benchmarks en la información disponible (no hay comparaciones con MMLU, HumanEval, GSM8K ni otros modelos).

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; para un detector YOLO26S a 640 px en precisión FP32/FP16, la inferencia en GPU suele situarse en el rango de 2-6 GB, aunque no se aporta un dato concreto.
- GPU recomendadas: no indicadas; el entrenamiento se realizó en una sola GPU sin especificar modelo.
- Compatibilidad con GPU de consumo: muy probable en tarjetas con 8 GB o más (RTX 3060/4060, RTX 4090), aunque no está confirmado por el autor.
- Opciones de despliegue: ecosistema Ultralytics (`ultralytics.YOLO`), con la posibilidad de exportación estándar (no documentada explícitamente en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| cycar-uav-vehicles-yolo26s-640-v1 | Detección de vehículos aérea, 1 clase | no disponible | AGPL-3.0 (pesos) | Hugging Face |
| Ultralytics YOLO26S preentrenado en COCO | Detección general, 80 clases | no disponible en la información | AGPL-3.0 | Repositorio Ultralytics |
| Modelos similares de detección aérea (YOLOv5/v8 u otros) | Detección de vehículos en UAV | no disponible | variable (GPL/AGPL) | múltiples |

No se dispone de información suficiente para una comparativa cuantitativa con modelos concretos de la misma categoría; no disponible.

## Limitaciones y advertencias

- El conjunto de entrenamiento es muy reducido (176 imágenes, 925 cajas, 27 imágenes de validación), por lo que las métricas de validación pueden no reflejar un rendimiento realista en entornos nuevos o con distinto hardware de captura.
- Los vehículos a alta altitud ocupan pocos píxeles; la model card recomienda entrenar a alta resolución para paliar la pérdida de detalle.
- Posible sesgo geográfico: las imágenes proceden de Nicosia, con las condiciones de iluminación, vegetación y tipo de vía de esa campaña; no hay garantía de generalización a otras ciudades.
- Riesgo de falsos positivos y negativos en presencia de objetos con apariencia similar a vehículos o en condiciones meteorológicas adversas, no evaluadas en la validación.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia empresarial de Ultralytics.
- El conjunto de datos de entrenamiento está bajo CC BY 4.0 y exige atribución a Kouris, Kyrkou y Bouganis (2020).
- No se documentan intenciones de uso, sesgos demográficos ni limitaciones específicas de clase más allá de `car`.
- El repositorio ocupa 0.0 GB y el modelo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación de terceros.
- La model card contiene etiquetas de metadatos YAML con la licencia y los tags; no se han detectado etiquetas think en el contenido disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/cycar-uav-vehicles-yolo26s-640-v1
- Conjunto de datos: https://huggingface.co/datasets/berkimren/cycar-uav-vehicles-yolo
- DOI del dataset CyCAR: https://doi.org/10.5281/zenodo.8233484
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/iha-dan-arac-tespiti-cycar-yolo26s
- Citación del dataset: Alexandros Kouris, Christos Kyrkou, & Christos-Savvas Bouganis (2020). CyCAR Dataset. Zenodo. https://doi.org/10.5281/zenodo.8233484 (CC BY 4.0)
