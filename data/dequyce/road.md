# dequyce/ROAD

## Resumen

ROAD es un conjunto de detectores de daños en carreteras derivados de YOLO11s, desarrollado por el usuario de Hugging Face dequyce. El proyecto aplica poda de canales (channel pruning) mediante una técnica denominada ROAD Gain para reducir el detector base a dos presupuestos de despliegue (tier "pico" y tier "v10"), seguido de un ajuste fino de 16 épocas por cada combinación de dataset y semilla. El resultado son 18 modelos ONNX cuantizados a INT8, cada uno específico de un dataset concreto (China_Drone, Japan o UAV-PDD).

El modelo resuelve la detección de cuatro o seis clases de daños viales según el dataset, con entrada de imagen RGB redimensionada a 640 × 640 en formato float32 NCHW y batch 1. Su relevancia es limitada: los propios autores reportan una precisión baja (AP medio de 10,511 en escala 0-100) y advierten explícitamente de que no es apto para conducción autónoma ni para decisiones de seguridad de infraestructuras, sino para investigación y revisión manual de predicciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s con poda de canales (ROAD Gain), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 640 × 640 RGB) |
| Tipos de cuantizacion | INT8 (modelos ONNX cuantizados) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor remite a las licencias de los modelos y datasets upstream) |
| Formato de pesos | ONNX (inferencia con onnxruntime 1.23.2); checkpoints .pt de estudio en gain.zip y source.zip |

## Arquitectura y entrenamiento

La arquitectura base es YOLO11s, un detector de objetos de una etapa. Sobre ese modelo se aplica ROAD Gain, un procedimiento de poda de canales que genera dos variantes con presupuestos de despliegue distintos (tier "pico" y tier "v10"). Cada variante se ajusta finamente durante 16 épocas de forma específica para cada dataset, de modo que los pesos no son genéricos: un modelo entrenado con China_Drone no debe usarse con Japan ni con UAV-PDD.

El repositorio contiene 18 modelos ONNX INT8 independientes (3 datasets × 3 semillas × 2 tiers), además de los checkpoints de estudio en gain.zip, los nueve checkpoints fuente de YOLO11s en source.zip y archivos ZIP adicionales con ablaciones y modelos de comparación adaptados. El archivo models.csv mapea los identificadores de método a dataset, tier, semilla, decodificador, checksums SHA-256 y puntuaciones. No se incluyen imágenes de entrenamiento en el repositorio.

## Capacidades

- Detección de objetos en imágenes y vídeos con entrada RGB de 640 × 640 píxeles.
- Clasificación de daños viales en cuatro clases para China_Drone y Japan (D00, D10, D20, D40) y en seis clases para UAV-PDD (LC, TC, AC, OC, RP, PH).
- Exportación de resultados visuales con cajas delimitadoras sobre imagen o vídeo (el vídeo exportado no incluye audio).
- Inferencia en CPU mediante onnxruntime 1.23.2, sin necesidad de GPU.
- Ejecución offline descargando un único archivo ONNX y pasándolo con la opción `--model`.
- Umbral de visualización configurable (0,25 por defecto); la evaluación usa 0,001 antes de NMS por clase con IoU 0,7.

## Casos de uso

- Investigación académica sobre poda de canales y cuantización INT8 en detectores YOLO: el repositorio incluye ablaciones, checkpoints fuente y modelos de comparación adaptados, lo que permite reproducir el estudio con semillas 42, 43 y 44.
- Revisión manual asistida de inventarios de daños viales: el modelo propone cajas delimitadoras sobre fotografías o vídeos y un operador valida las predicciones, dado el bajo AP reportado.
- Procesamiento por lotes en CPU de imágenes de drones: al ser ONNX INT8 y funcionar en CPU, se puede integrar en pipelines sin GPU para prefiltrar imágenes candidatas.
- Prototipado de sistemas de inspección de carreteras en entornos de investigación: sirve como línea base cuantizada para comparar con detectores sin poda.
- Evaluación comparativa de presupuestos de despliegue: los tiers pico y v10 permiten medir el compromiso entre tamaño y precisión (por ejemplo, China_Drone pasa de 17,336 AP en pico a 19,300 AP en v10).
- Docencia y demostraciones de detección de objetos con onnxruntime: el script predict.py funciona en CPU y solo descarga el archivo ONNX elegido.

## Benchmarks y rendimiento

Test AP50-95 en escala 0-100, promediado sobre las semillas 42, 43 y 44 por celda, con 272 imágenes de test por dataset:

| Dataset | Orden de etiquetas | Pico AP | V10 AP |
|---|---|---:|---:|
| China_Drone | D00, D10, D20, D40 | 17,336 | 19,300 |
| Japan | D00, D10, D20, D40 | 9,565 | 10,489 |
| UAV-PDD | LC, TC, AC, OC, RP, PH | 3,047 | 3,332 |

El AP medio reportado es de 10,511. Los autores señalan precisión limitada, especialmente en UAV-PDD. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el ejemplo oficial funciona en CPU con onnxruntime 1.23.2, Python 3.10 o 3.11, numpy y opencv-python.
- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 3,9 GB, pero corresponde al conjunto completo de checkpoints, exportaciones y ablaciones, no a un único modelo ONNX.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: onnxruntime (librería oficial del modelo); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ROAD (dequyce) | YOLO11s podado | 640 × 640 RGB | INT8 ONNX | no disponible | Hugging Face (dequyce/ROAD) |
| YOLO11s original | YOLO11s | 640 × 640 RGB | FP32/FP16 | no disponible en la información | Ultralytics |
| YOLOv8s | YOLOv8s | 640 × 640 RGB | FP32/FP16/INT8 | no disponible en la información | Ultralytics |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Precisión baja: AP medio de 10,511 en escala 0-100; en UAV-PDD el AP es de 3,047 (pico) y 3,332 (v10).
- Los autores advierten explícitamente de que los modelos no son aptos para conducción autónoma ni para decisiones de seguridad de infraestructuras.
- Cada modelo es específico de un dataset; usar un archivo ONNX con un dataset distinto al de su entrenamiento produce resultados inválidos.
- La semilla 42 es un ejemplo reproducible, no un ganador seleccionado por test.
- El umbral 0,25 es solo para visualización; la evaluación emplea 0,001 antes de NMS por clase con IoU 0,7.
- Los archivos .pt son checkpoints de estudio, no modelos genéricos de YOLO Hub; las líneas base de comparación pueden requerir decodificadores distintos.
- Licencia no disponible: el autor remite a las licencias de los modelos y datasets upstream, que deben consultarse antes de cualquier reutilización.
- No se incluyen imágenes de entrenamiento en el repositorio.
- El vídeo exportado no incluye audio.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/dequyce/ROAD
- Código y informes del estudio: https://github.com/dequynoce/ROAD
