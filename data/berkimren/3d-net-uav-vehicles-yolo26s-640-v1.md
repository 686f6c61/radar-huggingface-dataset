# berkimren/3d-net-uav-vehicles-yolo26s-640-v1

## Resumen

El modelo 3d-net-uav-vehicles-yolo26s-640-v1 es un detector de objetos basado en la arquitectura YOLO26S de Ultralytics, desarrollado por el usuario berkimren y publicado en Hugging Face. Está especializado en la detección de vehículos y personas en imágenes aéreas capturadas desde un vehículo aéreo no tripulado (UAV) con un ángulo de visión oblicuo, a una altitud aproximada de 30 metros sobre una carretera en Austria. El modelo se ha entrenado con 5 clases: persona, coche, vehículo de dos ruedas, camión y autobús.

El modelo parte de pesos preentrenados en COCO y se ha ajustado durante hasta 100 épocas con un tamaño de entrada de 640 píxeles, usando una única GPU en la plataforma EVREN. El conjunto de datos empleado contiene 1.979 fotogramas en color de 852x672 píxeles y 2.784 cajas delimitadoras, divididos en escenas íntegras que separan los registros de mayo (entrenamiento) de los de enero (prueba).

Su relevancia radica en ser un baseline ligero y reproducible para tareas de vigilancia aérea y análisis de tráfico desde drones, con métricas de validación ponderables y un pipeline de inferencia estándar mediante la librería Ultralytics. La licencia AGPL-3.0 impone condiciones estrictas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), red de detección de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión, imágenes de entrada de 640 px) |
| Tipos de cuantizacion | no disponible (pesos en formato .pt; se admite cuantización estándar de Ultralytics/ONNX no especificada) |
| Idiomas soportados | no aplica (detección visual; etiquetas en inglés) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (.pt) mediante Ultralytics |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una sola etapa basado en redes convolucionales con extracción de características multiescala y cabezales de predicción desacoplados. Se inicializó desde pesos preentrenados en COCO y se ajustó en modo detección de objetos durante un máximo de 100 épocas con resolución de entrada de 640 píxeles, sobre una única GPU en la plataforma EVREN.

Los datos de entrenamiento provienen del conjunto `berkimren/3d-net-uav-vehicles-yolo` (licencia CC BY 4.0, DOI 10.5281/zenodo.20596728), formado por 1.979 fotogramas en color de 852x672 píxeles grabados oblicuamente desde un UAV a unos 30 metros sobre una carretera en Austria. Contiene 2.784 cajas: 1.119 coches, 991 camiones, 150 vehículos de dos ruedas, 69 autobuses y 455 personas, además de 237 fotogramas sin etiquetas. La partición mantiene escenas completas (1.123 / 296 / 560) y difiere de la partición original: el entrenamiento corresponde mayoritariamente a grabaciones de mayo y la prueba a la de enero. Solo se utiliza el canal de color, ya que las cajas están desplazadas respecto a los objetos en las imágenes térmicas. Los vehículos aparcados lejanos no están etiquetados. No se ha documentado el uso de RLHF/DPO ni de técnicas de decodificación especulativa.

## Capacidades

- Detección de objetos en imágenes aéreas con visión oblicua desde UAV, con 5 clases: persona, coche, vehículo de dos ruedas, camión y autobús.
- Detección en imágenes RGB de 852x672 píxeles a resolución de inferencia de 640 píxeles.
- Producción de cajas delimitadoras con puntuación de confianza y etiqueta de clase.
- Inferencia estándar mediante Ultralytics YOLO (`model.predict`), con soporte de visualización de resultados.
- Soporte de tool calling / function calling: no disponible (modelo de visión).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (las etiquetas de clase están en inglés).
- Capacidades especiales: no se documentan modos de razonamiento, visión térmica ni audio.

## Casos de uso

- Vigilancia de tráfico desde drones: el modelo detecta coches, camiones, autobuses y vehículos de dos ruedas en imágenes oblicuas de carretera a unos 30 metros de altitud, lo que permite monitorizar flujos de tráfico con un detector ligero integrable en el bucle de captura del UAV.
- Conteo y seguimiento de peatones en entornos viarios: la clase persona alcanza un AP@50 del 98,9% y un recuerdo del 100%, lo que la hace adecuada para alertar sobre peatones en zonas de paso o cruces.
- Análisis de estacionamiento y ocupación: al tratarse de un detector de vehículos ligeros, puede combinarse con un rastreador para estimar la ocupación de zonas de aparcamiento visibles desde la cámara (teniendo en cuenta que los vehículos aparcados lejanos no están etiquetados).
- Sistemas de vigilancia con recursos limitados: el tamaño YOLO26S y la entrada de 640 píxeles permiten desplegar inferencia en hardware de borde o en una GPU de consumo, útil para drones con carga computacional reducida.
- Extracción de metadatos en pipelines de archivo de vídeo aéreo: el modelo puede procesar fotogramas extraídos de grabaciones de UAV para etiquetar automáticamente vehículos y personas antes de un análisis posterior.
- Generación de anotaciones preliminares para nuevos conjuntos de datos: como baseline sobre imágenes de carretera desde UAV, puede servir para preetiquetar y acelerar la revisión manual en proyectos de etiquetado.
- Análisis de composición del tráfico por clase: con clases separadas para coche, camión, autobús y dos ruedas, permite estimar proporciones de tipos de vehículo en una vía a lo largo de distintos periodos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados; el campo `verified` es `false` en el model-index):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,74581 |
| box mAP@50-95 | 0,59258 |
| Precision (box) | 87,2% |
| Recall (box) | 68,3% |

Resultados por clase, según la model card:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| person | 98,9% | 98,2% | 100,0% |
| car | 94,7% | 91,6% | 87,0% |
| two_wheeler | 85,5% | 83,3% | 68,6% |
| truck | 84,2% | 62,6% | 85,7% |
| bus | 9,7% | 100,0% | 0,0% |

No se han publicado resultados de comparación con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño de entrada de 640 píxeles y la arquitectura YOLO26S son compatibles con GPUs de gama media, pero no se especifica una cifra concreta.
- GPU recomendadas: no indicadas por el autor; el entrenamiento se realizó en una única GPU en la plataforma EVREN sin especificar el modelo.
- Cabe en GPU de consumo: no se documenta explícitamente, pero el tamaño "S" y la resolución de 640 píxeles de la familia YOLO son compatibles con GPUs de consumo; faltan datos concretos para confirmarlo.
- Opciones de despliegue: librería Ultralytics (`ultralytics` + `huggingface_hub`), con la API `YOLO(...).predict("image.jpg", imgsz=640)`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector visual).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Clase autobús prácticamente inutilizable: AP@50 del 9,7% y recuerdo del 0,0%, pese a una precisión del 100%; el modelo no detecta autobuses de forma fiable.
- Desequilibrio del conjunto: solo 69 cajas de autobús frente a 1.119 de coche y 991 de camión.
- Riesgo de alucinación: no aplica en el sentido de texto, pero el detector puede producir falsos positivos en clases poco representadas o en condiciones de imagen distintas a las de entrenamiento.
- Sesgo de dominio: entrenado solo con escenas de una carretera de Austria, a unos 30 metros de altitud y visión oblicua; no se garantiza su rendimiento en otros países, altitudes, ángulos o condiciones meteorológicas.
- Solo canal de color: las imágenes térmicas no son utilizables porque las cajas están desplazadas respecto a los objetos.
- Vehículos aparcados lejanos no etiquetados: el modelo puede no detectarlos o penalizarse en evaluación en esos casos.
- Partición temporal: entrenamiento en grabaciones de mayo y prueba en la de enero, lo que introduce variación estacional; el rendimiento en otras fechas no está validado.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Datos de entrenamiento bajo CC BY 4.0: es obligatorio citar a los autores del conjunto de datos (Schweigl, D., 2026) si se usa el modelo.
- Métricas no verificadas: los resultados del model-index tienen `verified: false`; no han sido auditados por un tercero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/3d-net-uav-vehicles-yolo26s-640-v1
- Conjunto de datos: https://huggingface.co/datasets/berkimren/3d-net-uav-vehicles-yolo
- DOI del conjunto de datos: https://doi.org/10.5281/zenodo.20596728
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-dan-egik-bakisla-arac-ve-insan-tespiti-3d-yolo26s
- Cita del conjunto de datos: Schweigl, D. (2026). 3D-Net Dataset. Zenodo. https://doi.org/10.5281/zenodo.20596728 (CC BY 4.0).
