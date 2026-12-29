# dequyce/ROAD

## Resumen

ROAD (Road-damage Object-detection with Adaptive pruning, segun la nomenclatura implícita del repo "ROAD Gain") es un detector de objetos derivado de YOLO11s especializado en daños en carreteras (grietas, baches, etc.). Lo publica el usuario de Hugging Face `dequyce` como parte de un estudio de pruning por canales con cuantización INT8, exportado a ONNX para ejecución con `onnxruntime`. El repositorio incluye 18 modelos autónomos INT8 (tres datasets × tres semillas × dos presupuestos de despliegue: Pico y V10), además de checkpoints PyTorch, ablaciones y modelos de comparación.

El problema que aborda es la reducción del coste de despliegue de un detector YOLO11s mediante pruning estructurado por canales y fine-tuning posterior de 16 épocas, manteniendo cada modelo específico de un dataset concreto (China_Drone, Japan y UAV-PDD). La relevancia reside en que publica pesos y exports reproducibles con hashes SHA-256 en `models.csv`, aunque la precisión reportada es muy baja (AP medio 10.511 sobre 100), lo que limita su uso fuera de investigación.

Se trata de un modelo de visión por computador de tamaño no especificado de forma explícita en la información disponible: el repositorio ocupa 6,3 GB e incluye múltiples artefactos (ONNX, checkpoints `.pt` y ZIPs de ablaciones). No es un modelo de lenguaje: no tiene contexto, tokens ni capacidades multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector one-stage) con pruning por canales y fine-tuning; exportado a ONNX |
| Parametros totales | No disponible (el tamaño exacto de YOLO11s base no se indica en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | INT8 (todos los modelos publicados bajo `onnx/` son INT8); checkpoints FP32 en `.pt` para estudio |
| Idiomas soportados | No aplica / no disponible (modelo de visión) |
| Licencia | No disponible (la model card indica "Consult upstream model and dataset licenses before reuse") |
| Formato de pesos | ONNX (INT8, entrada 640×640 RGB, float32 NCHW, batch 1, escala [0,1]); checkpoints PyTorch `.pt` para estudio, no compatibles con YOLO Hub genérico |
| Pipeline | object-detection |
| Libreria | onnxruntime (requiere  según el ejemplo) |
| Datasets | China_Drone (D00, D10, D20, D40), Japan (D00, D10, D20, D40), UAV-PDD (LC, TC, AC, OC, RP, PH) |
| Semillas | 42, 43, 44 |
| Presupuestos de despliegue | Pico y V10 |
| Puntuación umbral | 0.25 para visualización; 0.001 antes de NMS class-wise con IoU 0.7 para evaluación |

## Arquitectura y entrenamiento

El modelo parte de YOLO11s y aplica pruning por canales (`channel-pruning`) con dos presupuestos de despliegue (Pico, el más agresivo, y V10) a continuación de una fase de entrenamiento del modelo fuente sobre cada dataset. Tras el pruning se realiza un fine-tuning de 16 épocas por modelo. Cada modelo resultante es específico de un único dataset, y el repositorio publica los pares de checkpoints PyTorch e infracciones INT8 en `gain10/GAIN10_CHECKPOINTS.zip` (nueve fuentes y 198 pares, incluyendo controles).

La evaluación de los modelos GAIN10 se reporta como media de AP50-95 sobre las semillas 42-44 con 272 imágenes de test por dataset. No se detalla en la información disponible la composición exacta de los datasets ni si se usó data augmentation específico, RLHF (no aplica en visión) o técnicas como decodificación especulativa. Se menciona que la selección de los seis modelos en `recommended/` maximiza FP32 validation AP sobre dos ejecuciones por dataset y presupuesto, y que esta selección es independiente de la media reportada.

## Capacidades

- Detección de objetos en imágenes (daños en carretera) con entrada 640×640 RGB y salida de cajas etiquetadas.
- Procesamiento de vídeo (con exportación de vídeo sin audio), usando una nueva ruta de salida.
- Inferencia sobre CPU con `onnxruntime` (según el ejemplo de la model card).
- Salida por clase con NMS class-wise a IoU 0.7 en evaluación.
- Ejecución offline: descarga de un único fichero ONNX y ruta indicada con `--model`.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un detector de visión).
- Modelos disponibles por dataset: China_Drone, Japan, UAV-PDD, cada uno con su propio orden de etiquetas.

## Casos de uso

- Inspección de carreteras con drones: los modelos China_Drone y UAV-PDD están entrenados sobre datasets de UAV; sirven para revisar rutas grabadas y obtener propuestas de cajas de daños que un operario verifica manualmente, gracias a la entrada 640×640 y la ejecución CPU con `onnxruntime`.
- Auditoría de modelos de visión en la nube: `recommended/China_Drone/pico.onnx` y `v10.onnx` ofrecen dos presupuestos de despliegue para comparar latencia y precisión (AP 17.336 vs. 19.300 en China_Drone) en entornos donde se quiere minimizar el coste de cómputo.
- Estudio de pruning para investigadores: los 18 ONNX en `onnx/<dataset>/<seed>/<tier>.onnx` permiten reproducir la evaluación semilla a semilla (42, 43, 44) y contrastar técnicas de pruning y cuantización frente a los modelos de comparación adaptados que incluye el repositorio.
- Clasificación de daños por tipo en infraestructura: el orden de etiquetas D00/D10/D20/D40 (China_Drone y Japan) y LC/TC/AC/OC/RP/PH (UAV-PDD) permite clasificar hallazgos para priorizar revisión, con la advertencia de que la precisión es baja.
- Integración como componente de carga en un pipeline de revisión: el modelo está expuesto como ONNX de batch 1 con salida estándar de detección, fácil de insertar en un servicio que encole imágenes de cámaras y derive predicciones a revisión humana.
- Evaluación de exportaciones INT8 en producción a pequeña escala: el repositorio permite comparar los 18 ONNX INT8 frente a los checkpoints `.pt` FP32 y a las ablaciones incluidas, útil para validar pipelines de cuantización ONNX antes de producción en otro modelo.
- Investigación académica sobre detección de daños en carretera: los reportes y código en el repositorio GitHub permiten replicar los experimentos con 272 imágenes de test por dataset y los hashes en `models.csv`.

## Benchmarks y rendimiento

Los resultados de validación en test, AP50-95 en escala 0-100, promediados sobre las semillas 42, 43 y 44 (272 imágenes de test por dataset):

| Dataset | Pico AP | V10 AP |
|---|---:|---:|
| China_Drone | 17.336 | 19.300 |
| Japan | 9.565 | 10.489 |
| UAV-PDD | 3.047 | 3.332 |
| Media reportada (AP medio) | 10.511 | — |

Resultados adicionales de GAIN10 Full (media de semillas 42-44, test INT8 AP50-95):

| Dataset | Pico | V10 |
|---|---:|---:|
| China Drone | 18.191 | 20.089 |
| Japan | 10.084 | 10.562 |
| UAV-PDD | 3.233 | 3.573 |

No se publican benchmarks comparativos frente a YOLO11s FP32, YOLOv8 ni otros detectores en la información proporcionada. Los seis ficheros de `recommended/` maximizan FP32 validation AP y no necesariamente el AP INT8.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; la model card indica que el ejemplo funciona en CPU y descarga solo el ONNX elegido. Al ser modelos derivados de YOLO11s con entrada 640×640 y cuantización INT8, el tamaño de cada ONNX es pequeño, pero no se indica cifra concreta.
- GPU recomendadas: no disponibles. El ejemplo documentado es ejecución CPU con `onnxruntime==1.23.2`.
- Cabida en GPU de consumo: no confirmada en la información; el modelo se puede ejecutar en CPU.
- Despliegue: `onnxruntime` (versión 1.23.2 en el ejemplo), con ONNX Runtime para CPU; el repositorio no documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a esta familia).
- Latencia y throughput: no disponibles.
- Dependencias del ejemplo: Python 3.10 o 3.11, `huggingface_hub`, `numpy`, `opencv-python`, `onnxruntime==1.23.2`.
- Tamaño del repositorio completo: 6,3 GB, aunque solo es necesario descargar un ONNX individual para inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables con métricas head-to-head; el repositorio indica que contiene "ablations and adapted comparison models" en ZIP aparte, pero no se detallan sus arquitecturas ni resultados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ROAD (dequyce) | No disponible (base YOLO11s) | No aplica | AP medio 10.511 | No disponible | ONNX INT8 en HF + checkpoints `.pt` |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Precisión muy baja: AP medio 10.511 sobre 100, con UAV-PDD particularmente débil (Pico 3.047, V10 3.332). La propia model card avisa de que los modelos son inadecuados para conducción autónoma o decisiones de seguridad de infraestructuras.
- Uso previsto: investigación y revisión manual de predicciones.
- Licencia no declarada en Hugging Face; la model card remite a las licencias upstream del modelo (YOLO11s/Ultralytics) y de los datasets, que deben consultarse antes de cualquier reutilización.
- Cada modelo es específico de un dataset: emparejar dataset y fichero ONNX es obligatorio; usar el fichero de un dataset con otro lleva a etiquetas y convenciones inconsistentes.
- Los checkpoints `.pt` no son modelos genéricos de YOLO Hub; algunos baselines pueden requerir decodificadores distintos.
- No se incluyen imágenes de entrenamiento en el repositorio.
- La selección en `recommended/` optimiza FP32 validation AP, no necesariamente INT8 AP; puede no reproducir exactamente la media reportada.
- El umbral 0.25 es solo para visualización; la evaluación usa 0.001 antes de NMS class-wise con IoU 0.7.
- No hay información sobre sesgos ni sobre el origen de las imágenes de los datasets (posibles sesgos geográficos/de captura).
- No se admite audio en el export de vídeo; se recomienda usar nueva ruta de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dequyce/ROAD
- Código, evaluación y reporte técnico: https://github.com/dequynoce/ROAD
- Fichero de puntos de control GAIN10: `gain10/GAIN10_CHECKPOINTS.zip` en el repositorio de HF
- Selección recomendada y hashes: `recommended/models.csv` y `models.csv` en el repositorio de HF
- Directorio de exports ONNX: `onnx/<dataset>/<seed>/<tier>.onnx` en el repositorio de HF
- Script de demo `predict.py`: descargable con `hf download dequyce/ROAD predict.py`
