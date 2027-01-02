# Andreiavadanei/loona-floor-yolo26n-v1

## Resumen

`loona-floor-yolo26n-v1` es un detector de objetos de 26 clases especializado en el suelo y en interiores, ajustado (fine-tuning) a partir del checkpoint `yolo26n.pt` de Ultralytics y entrenado a una resolución nativa de 320×320. Lo publica el autor Andreiavadanei en Hugging Face como parte del stack de robótica companion `loona-robot`, y su objetivo es resolver un problema concreto: los checkpoints COCO-80 de nivel ocular se degradan a 12 cm de altura y no incluyen objetos habituales del suelo (zapatos, calcetines, cables, juguetes, restos de mascotas).

El modelo combina imágenes de perspectiva baja de robots de barrido con muestras equilibradas de hogar, mascotas y juguetes de Open Images V7, preservando además las 9 clases de mobiliario que el sistema de SLAM espacial de Loona usa como puntos de referencia. El resultado es un modelo pequeño (5,2 MB en PyTorch, 9,3 MB en ONNX FP32) pensado para inferencia en hardware embebido AArch64 mediante ONNX Runtime, con una huella en memoria de aproximadamente 44,5 MB RSS en `yolo_worker` con 2 hilos.

Su relevancia radica en la combinación de tamaño reducido, baja latencia en CPU embebida y una taxonomía orientada a la navegación doméstica de robots, con licencia AGPL-3.0 heredada del framework Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26n (detector one-stage, fine-tune de `yolo26n.pt`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32 (exportación ONNX estática); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (opset=17, batch=1, entrada `[1, 3, 320, 320]`, salida `[1, 30, 2100]`) y PyTorch `.pt` de Ultralytics |
| Resolucion nativa | 320×320 |
| Numero de clases | 26 |
| Tarea | object-detection |
| Libreria | ultralytics |
| Dataset base | ODSR-IHS / YOLO_SRv2 + Google Open Images V7 (subconjunto de 37 categorías) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una sola etapa basado en la familia YOLO26 de Ultralytics, en su variante nano (`yolo26n`), ajustado a 320×320 durante 90 épocas en una GPU A100. La salida ONNX estática está pensada para inferencia determinista en C++ con ONNX Runtime, con forma de entrada `[1, 3, 320, 320]` y salida `[1, 30, 2100]`, compatible con el componente `yolo_worker` del stack `loona-robot`.

El conjunto de entrenamiento combina el dataset ODSR-IHS / YOLO_SRv2 de escenas domésticas de robots de barrido (11.104 imágenes de perspectiva baja) con un subconjunto equilibrado de 37 categorías de Google Open Images V7. Para las categorías ausentes en ODSR-IHS (`toy`, `ball`, `cat`, `dog`, `bag`, `box`, `bottle`, `bowl`, `pillow`, `potted plant`, `tv`, `refrigerator`, `oven`, `sink`) se aplicó pseudo-etiquetado entre fuentes con `YOLOE-26l-seg` a umbral de confianza ≥ 0,58, sin sobrescribir las cajas de verdad de campo. El notebook de entrenamiento reproducible está en `loona_hal/tools/train_floor_yolo_colab.ipynb`.

## Capacidades

- Detección de objetos en 26 clases orientadas al suelo y a interiores domésticos: `shoe`, `sock`, `toy`, `cable`, `ball`, `pet_mess`, `cat`, `dog`, `bag`, `box`, `bottle`, `bowl`, `pillow`, `book`, `trash_can`, `potted plant`, `chair`, `couch`, `bed`, `dining table`, `toilet`, `tv`, `refrigerator`, `oven`, `sink`, `rug`.
- Detección específica de obstáculos y peligros del suelo (`cable`, `pet_mess`, `trash_can`) y objetos de interacción (`shoe`, `sock`, `toy`, `ball`).
- Preservación de 9 clases de mobiliario usadas como puntos de referencia de SLAM espacial: `couch`, `bed`, `dining table`, `toilet`, `tv`, `refrigerator`, `oven`, `sink`, `potted plant`.
- Inferencia en perspectiva baja (aproximadamente 12 cm de altura), optimizada para robots de suelo y no para cámaras de nivel ocular.
- Ejecución en hardware embebido AArch64 vía ONNX Runtime (C++), sin necesidad de PyTorch ni Ultralytics en tiempo de ejecución.
- No soporta tool calling, agentes, generación de texto, visión general ni capacidades de lenguaje: es exclusivamente un detector de objetos.

## Casos de uso

- Navegación de robots aspiradores y companion en interiores: el modelo identifica obstáculos del suelo (`cable`, `pet_mess`, `toy`) desde una perspectiva baja, lo que permite planificar rutas y evitar atascos sin depender de checkpoints COCO-80.
- SLAM espacial con puntos de referencia: las 9 clases de mobiliario (`couch`, `bed`, `dining table`, `toilet`, `tv`, `refrigerator`, `oven`, `sink`, `potted plant`) se usan como landmarks para la localización del robot dentro de la vivienda.
- Interacción con objetos del hogar: la detección de `sock`, `shoe`, `ball` y `toy` permite al robot reconocer objetos que debería recoger o evitar, con umbrales específicos por clase.
- Monitorización de mascotas: las clases `cat`, `dog` y `pet_mess` habilitan alertas sobre la presencia de mascotas o restos en el suelo.
- Detección de obstáculos peligrosos en robótica doméstica: `cable` (mAP@50 0,574) y `pet_mess` (0,835) permiten parar o rodear antes de enredar el cepillo o ensuciar.
- Despliegue en hardware embebido AArch64: con 9,3 MB de ONNX FP32 y aproximadamente 44,5 MB RSS en `yolo_worker` a 2 hilos, es adecuado para SoCs como Horizon X3M Cortex-A53.
- Reentrenamiento rápido en habitaciones propias: el checkpoint PyTorch (`loona_floor_320.pt`, 5,2 MB) permite ajustar el modelo con fotos del entorno concreto y reexportar a ONNX.
- Verificación de integridad en pipelines de despliegue: el repositorio incluye `SHA256SUMS.txt` y un script `fetch_yolo_model.sh` que descarga y verifica el modelo y las etiquetas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, sobre la validación combinada ODSR-IHS + Open Images V7 Floor Validation Split a 320×320 y 26 clases (no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 | 0,6488 |
| mAP@50-95 | 0,4586 |

Rendimiento declarado por el autor: aproximadamente 44,5 MB RSS y unas 2,3 veces más rápido que `416×416` COCO-80 (230-260 ms en Horizon X3M Cortex-A53).

mAP@50 por clase (según la model card):

| ID | Clase | mAP@50 |
|---:|---|---:|
| 0 | shoe | 0,440 |
| 1 | sock | 0,731 |
| 2 | toy | 0,375 |
| 3 | cable | 0,574 |
| 4 | ball | 0,615 |
| 5 | pet_mess | 0,835 |
| 6 | cat | 0,611 |
| 7 | dog | 0,560 |
| 8 | bag | 0,638 |
| 9 | box | 0,509 |
| 10 | bottle | 0,603 |
| 11 | bowl | 0,708 |
| 12 | pillow | 0,467 |
| 13 | book | 0,678 |
| 14 | trash_can | 0,804 |
| 15 | potted plant | 0,488 |
| 16 | chair | 0,801 |
| 17 | couch | 0,848 |
| 18 | bed | 0,937 |
| 19 | dining table | 0,771 |
| 20 | toilet | 0,940 |
| 21 | tv | 0,785 |
| 22 | refrigerator | 0,180 |
| 23 | oven | 0,622 |
| 24 | sink | 0,543 |
| 25 | rug | 0,807 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con entrada `[1, 3, 320, 320]` y FP32, el consumo en CPU embebida es de aproximadamente 44,5 MB RSS (medido en `yolo_worker` con ONNX Runtime y 2 hilos).
- GPU recomendadas: entrenamiento declarado en A100; para inferencia no se especifican GPUs concretas.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo (9,3 MB ONNX), aunque no se aportan tiempos medidos en RTX 4090 u otras tarjetas.
- Hardware objetivo: AArch64 embebido, con ejemplo de latencia en Horizon X3M Cortex-A53 (aproximadamente 230-260 ms).
- Opciones de despliegue: ONNX Runtime (C++, `yolo_worker`) y Ultralytics con el checkpoint PyTorch; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: aproximadamente 2,3 veces más rápido que `416×416` COCO-80 en Horizon X3M Cortex-A53 con 2 hilos.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Resolucion | Licencia | Notas |
|---|---|---:|---|---|---|
| `loona-floor-yolo26n-v1` | YOLO26n fine-tune | 26 | 320×320 | AGPL-3.0 | Específico de suelo e interiores, landmarks de SLAM incluidos |
| `yolo26n.pt` (Ultralytics) | YOLO26n base | 80 | variable | AGPL-3.0 | Checkpoint COCO-80 de nivel ocular; sin objetos de suelo específicos |
| Checkpoints COCO-80 genéricos | Detección general | 80 | 416×416 (referencia) | variable | Referencia comparativa usada por el autor; más lentos en Horizon X3M |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a tipo, resolución y licencia.

## Limitaciones y advertencias

- Rendimiento muy bajo en `refrigerator` (mAP@50 de 0,180), atribuido por el autor a una muestra de entrenamiento limitada; no es fiable como landmark en producción.
- Clases con mAP@50 bajo: `toy` (0,375), `shoe` (0,440), `pillow` (0,467), `potted plant` (0,488) y `box` (0,509); conviene revisar umbrales por clase antes de usarlas en navegación.
- Métricas no verificadas (`verified: false` en el `model-index`); conviene reproducir la validación antes de adoptar el modelo en producción.
- El modelo está entrenado para perspectiva baja (alrededor de 12 cm de altura) y resolución 320×320; su uso en cámaras de nivel ocular o a mayor resolución puede degradar la precisión.
- Posible sesgo de dominio hacia escenas domésticas de ODSR-IHS y Open Images V7; la generalización a otros entornos (oficinas, exteriores) no está documentada.
- Las pseudo-etiquetas generadas con `YOLOE-26l-seg` (confianza ≥ 0,58) pueden introducir ruido en el entrenamiento y afectar a las clases suplementadas.
- Licencia AGPL-3.0 heredada de Ultralytics: implica obligations de copyleft de código abierto si se distribuye el modelo o software derivado, y puede ser restrictiva para uso comercial propietario.
- No se documentan cuantizaciones (INT8, INT4) ni un formato GGUF; el despliegue está pensado para ONNX Runtime FP32.
- Modelo de visión sin capacidades de lenguaje, razonamiento, tool calling ni agentes; no debe usarse para tareas fuera de detección de objetos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Andreiavadanei/loona-floor-yolo26n-v1
- Repositorio del stack Loona: https://github.com/AndreiAvadanei/loona-robot
- Notebook de entrenamiento: `loona_hal/tools/train_floor_yolo_colab.ipynb` (en el repositorio anterior)
- Dataset ODSR-IHS: `lvyongshjd/A-new-benchmark-dataset-for-sweeping-robot`
- Dataset YOLO_SRv2: `lvyongshjd/YOLO_SRv2`
- Google Open Images V7: https://storage.googleapis.com/openimages/web/index.html
- Artículo ODSR-IHS: Y. Lv, Y. Fang, W. Chi, G. Chen, L. Sun, "Object Detection for Sweeping Robots in Home Scenes (ODSR-IHS): A Novel Benchmark Dataset", IEEE Access, 2021, 9: 17820-17828
- Artículo YOLO_SRv2: Y. Lv, Y. Zhou, W. Chi et al., "YOLO_SRv2: An evolved version of YOLO_SR", Engineering Applications of Artificial Intelligence, 2024, 130: 107657
