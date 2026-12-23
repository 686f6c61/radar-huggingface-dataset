# fhi/weld-seam-polar-rgb-yolo

## Resumen

`fhi/weld-seam-polar-rgb-yolo` es un conjunto de 86 checkpoints de segmentación de instancias basados en YOLOv11 (variantes n, s y m) y YOLOv8-s, entrenados por Fraunhofer Italia (usuario `fhi`) para la segmentación de cordones de soldadura en imágenes de polarimetría y RGB. El repositorio acompaña al artículo *Polarimetric versus RGB imaging for weld seam segmentation* y emplea una única clase, `Weld`, con la librería Ultralytics 8.3.141.

El modelo resuelve la detección y segmentación precisa de cordones de soldadura en entornos industriales de inspección, comparando el rendimiento de imagen RGB convencional frente a imagen polarimétrica (PolarSens). Cada checkpoint corresponde a una combinación de experimento, arquitectura y fold de validación cruzada, con métricas y umbrales operativos documentados en `runs.csv`.

Su relevancia radica en que publica todos los modelos y artefactos de entrenamiento de forma abierta bajo AGPL-3.0, lo que permite reproducir la comparativa RGB vs. polarimetría y desplegar segmentadores ligeros (desde YOLOv11n-seg) en pipelines de inspección de soldadura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv11-n/s/m-seg y YOLOv8-s-seg (Ultralytics) |
| Parametros totales | no disponible (depende de la variante: n, s, m) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Resolucion de entrada | 1920 px para RGB; 2464 px para PolarSens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | checkpoints Ultralytics `.pt` (PyTorch) |
| Clases | 1 (`Weld`) |
| Tamano del repo | 1.2 GB (86 checkpoints) |

## Arquitectura y entrenamiento

Los modelos emplean la arquitectura YOLO de Ultralytics orientada a segmentación de instancias (`-seg`), con cabezas de máscara sobre las variantes de backbone n, s y m de YOLOv11 y la variante s de YOLOv8. La tarea es de una sola clase (`Weld`), con predicción de máscaras de instancia por cordón de soldadura.

El entrenamiento se realizó sobre el dataset `fhi/weld-seam-polar-rgb`, que compara dos modalidades de captura: imagen RGB y imagen polarimétrica (PolarSens). Los 86 checkpoints cubren distintos experimentos (RGB controlado, polarimetría y configuraciones derivadas), arquitecturas y folds de validación cruzada. Cada carpeta incluye `args.yaml` y `results.csv`, y el archivo `runs.csv` agrega el umbral operativo y las métricas de test por checkpoint. No se dispone en la información proporcionada de detalles sobre número de imágenes, composición del dataset ni esquema de aumentos.

## Capacidades

- Segmentación de instancias de cordones de soldadura (clase única `Weld`).
- Inferencia sobre imagen RGB y sobre imagen polarimétrica (PolarSens) según el checkpoint.
- Detección y máscara por instancia, con umbral de confianza configurable (`conf=0.30` en el ejemplo de la model card).
- Rendimiento comparativo entre modalidades de imagen, útil para seleccionar pipeline de captura.
- Integración directa con la API de Ultralytics (`YOLO(...).predict(...)`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión).

## Casos de uso

- Inspección automatizada de soldadura en línea de producción: el modelo segmenta cada cordón en imágenes de 1920 px (RGB) o 2464 px (PolarSens), permitiendo medir longitud, anchura y área de la máscara para control de calidad.
- Selección de modalidad de captura: comparando checkpoints RGB y polarimétricos sobre el mismo banco de imágenes se decide si la inversión en cámara polarimétrica aporta mejora frente a RGB convencional.
- Control de calidad en fabricación de estructuras metálicas: detección de presencia/ausencia de cordón y localización de discontinuidades en piezas soldadas antes de la siguiente etapa de montaje.
- Integración en pipelines de visión industrial: los checkpoints `.pt` se cargan con Ultralytics en scripts Python y se despliegan en cámaras o PC industriales con GPU consumer.
- Análisis retrospectivo de lotes: procesado por lotes de imágenes almacenadas para auditar soldaduras y generar informes de cobertura de máscaras.
- Investigación en visión polarimétrica: reproducción de la comparativa del artículo usando los folds y `runs.csv` publicados, con métricas por checkpoint.
- Prototipado de robótica de soldadura: uso de las máscaras como referencia para guiado de cabezal o verificación post-soldadura en celdas robotizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las métricas de test por checkpoint y el umbral operativo están en `runs.csv`, pero los valores concretos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para variantes YOLOv11 n/s/m-seg a 1920-2464 px se requiere típicamente entre 2 y 8 GB de VRAM en FP16, dependiendo de la variante y del tamaño de batch.
- GPU recomendadas: no disponible en la información; por tamaño de modelo, caben en GPU consumer (RTX 3060/4060 en adelante) y en GPU de datacenter (A100, H100) para procesado por lotes.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 o superiores para las variantes n y s; la variante m requiere más VRAM.
- Opciones de despliegue: Ultralytics (PyTorch), exportación a ONNX/TensorRT/OpenVINO vía Ultralytics; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de visión).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Clases | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fhi/weld-seam-polar-rgb-yolo | Segmentación de instancias (soldadura) | 1 (`Weld`) | 1920 / 2464 px | AGPL-3.0 | Hugging Face (86 checkpoints) |
| YOLOv11-seg (Ultralytics base) | Segmentación de instancias genérica | 80 (COCO) | configurable | AGPL-3.0 | Ultralytics |
| YOLOv8-seg (Ultralytics base) | Segmentación de instancias genérica | 80 (COCO) | configurable | AGPL-3.0 | Ultralytics |

No se dispone de otros modelos públicos especializados en segmentación de cordones de soldadura con imagen polarimétrica en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: uso comercial permitido, pero con obligaciones de copyleft; para integración en productos propietarios puede requerir licencia comercial de Ultralytics.
- Modelo de una sola clase (`Weld`): no detecta otros defectos ni objetos; su uso queda restringido a segmentación de cordones.
- Dependencia de la resolución de entrada (1920 px RGB, 2464 px PolarSens): usar otras resoluciones puede degradar las métricas.
- Riesgo de alucinación visual: como todo segmentador, puede generar máscaras espurias en superficies con texturas similares a un cordón; se recomienda calibrar el umbral `conf`.
- No se documentan sesgos ni composición del dataset en la información disponible; la generalización a materiales, espesores o condiciones de iluminación distintos no está garantizada.
- Sin datos publicados de latencia, throughput ni requisitos exactos de VRAM.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación limitado.

## Enlaces

- Hugging Face: https://huggingface.co/fhi/weld-seam-polar-rgb-yolo
- Dataset: https://huggingface.co/datasets/fhi/weld-seam-polar-rgb
- Código: https://github.com/fraunhofer-italia/weld-seam-polar-rgb
- Ultralytics: https://github.com/ultralytics/ultralytics
