# dronefreak/brackish-yolov8m

## Resumen
`dronefreak/brackish-yolov8m` es un modelo de deteccion de objetos basado en YOLOv8m (Ultralytics) afinado sobre el dataset Brackish Underwater, un conjunto de imagenes submarinas en agua salobre con seis clases de fauna marina (crab, fish, jellyfish, shrimp, small_fish y starfish). Lo publica el usuario dronefreak y esta pensado para tareas de vision por computador aplicadas a biologia marina y monitorizacion subacuatica.

El modelo parte de los pesos preentrenados de YOLOv8m y se ha reentrenado con la receta de DetectionBench durante 500 epocas a 640 px. Cuenta con 25,9 M de parametros y un coste de 78,9 GFLOPs a 640 px, lo que lo situa en el rango medio de la familia YOLOv8. Su relevancia radica en ofrecer una linea base reproducible y con metricas publicadas para deteccion subacuatica, un dominio con pocos modelos abiertos y con condiciones de visibilidad muy variables.

La ficha tecnica se centra en su uso como detector de fauna marina en imagenes fijas o flujos de video procedentes de camaras subacuaticas, con la advertencia de que el entrenamiento proviene de una unica localizacion y camara, por lo que la generalizacion a otros entornos no esta validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (Ultralytics), red convolucional de deteccion de objetos en una etapa |
| Parametros totales | 25.892.914 (25,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos PyTorch/safetensors; cuantizacion a INT8/FP16 no documentada) |
| Idiomas soportados | no disponible (modelo de vision sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (repo) y `best.pt` (PyTorch, usado en el ejemplo de inferencia) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura YOLOv8m de Ultralytics: un detector de objetos en una etapa con backbone convolucional, cuello de tipo PAN-FPN y cabeza de deteccion sin anclas (anchor-free). La variante "m" (medium) equilibra precision y coste computacional, con 25,9 M de parametros y 78,9 GFLOPs a 640 px.

El ajuste fino se realizo sobre el dataset Brackish Underwater con la receta de DetectionBench: 500 epocas, paciencia de 100, batch de 32, resolucion de 640 px, optimizador automatico, learning rate de 0,001 y semilla 0. El dataset contiene seis clases con fuerte desbalance: `crab` (34,6 %) y `small_fish` (30,4 %) concentran cerca de dos tercios de las cajas anotadas, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son clases minoritarias. Aproximadamente el 15 % de las imagenes no contienen objetos anotados (fotogramas solo de fondo, parte del diseno de visibilidad variable del dataset). No se documenta el uso de tecnicas de aumento especificas ni de reequilibrado de clases en la informacion disponible.

## Capacidades
- Deteccion de objetos en imagenes subacuaticas en seis clases: `crab`, `fish`, `jellyfish`, `shrimp`, `small_fish` y `starfish`.
- Inferencia sobre imagenes individuales y flujos de video mediante la libreria Ultralytics (`model.predict`).
- Salida con cajas delimitadoras, etiquetas de clase y puntuaciones de confianza; umbral de confianza configurable (ejemplo con `conf=0.25`).
- Evaluacion integrada con `val` de Ultralytics (conf 0,001, IoU 0,7) y calculo de mAP@50, mAP@50-95, precision y recall.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo thinking, vision-lenguaje, audio ni generacion de texto.

## Casos de uso
- Monitorizacion de fauna marina en camaras fijas: el modelo puede procesar fotogramas de una camara subacuatica y contar detecciones por clase (peces, cangrejos, medusas, camarones) para estudios de biodiversidad o seguimiento temporal.
- Analisis de video grabado en estudios de biologia marina: aplicar inferencia por lotes sobre videos existentes para anotar automaticamente presencia y frecuencia de especies, reduciendo el etiquetado manual.
- Sistemas de alerta temprana en acuicultura o viveros: detectar la aparicion de medusas o cambios en la proporcion de especies en agua salobre mediante un pipeline con Ultralytics y umbrales de confianza ajustados.
- Prototipado rapido de pipelines de vision subacuatica: al venir con pesos `best.pt` y un ejemplo de carga via `hf_hub_download`, sirve como punto de partida para experimentos en DetectionBench o para comparar familias YOLO.
- Investigacion reproducible en deteccion subacuatica: las metricas publicadas y la receta de entrenamiento permiten reproducir o comparar resultados frente a YOLOv8s, YOLO11 y YOLO26 en el mismo split de test.
- Educacion y demostraciones de vision por computador: el modelo es ligero (25,9 M de parametros) y cabe en GPU de consumo, lo que facilita talleres y pruebas en portatiles con GPU.
- Filtrado de fotogramas relevantes en grandes archivos de video: usar el detector para descartar fotogramas sin objetos (el dataset incluye ~15 % de imagenes solo de fondo) y priorizar la revision humana.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) sobre el split de test del dataset Brackish Underwater a 640 px, evaluados con `val` de Ultralytics (conf 0,001, IoU 0,7; precision y recall al mejor F1):

| Metrica | Valor |
|---|---:|
| mAP@50 | 99,19 % |
| mAP@50-95 | 86,04 % |
| Precision | 98,69 % |
| Recall | 98,71 % |
| Parametros | 25,9 M |
| FLOPs | 78,9 G @ 640 px |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,5 | 95,2 |
| fish | 99,49 | 90,19 |
| jellyfish | 97,86 | 73,83 |
| shrimp | 99,5 | 79,27 |
| small_fish | 99,27 | 78,37 |
| starfish | 99,5 | 99,4 |

Comparativa dentro del zoo Brackish Underwater publicado por el autor (mismos datos y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLOv8s | 99,3 | 85,65 | 99,36 | 98,53 |
| YOLOv8m (este modelo) | 99,19 | 86,04 | 98,69 | 98,71 |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 25,9 M de parametros y 78,9 GFLOPs a 640 px, el modelo es ligero y cabe holgadamente en GPUs de consumo (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU NVIDIA moderna con CUDA; el autor no publica recomendaciones especificas. Por tamano, es adecuado para RTX 3060/4060 o superiores, y tambien para A100/H100 en despliegues por lotes.
- Cabe en GPU de consumo: si, por el reducido numero de parametros (25,9 M) y el tamano del repo (0,1 GB).
- Opciones de despliegue: libreria Ultralytics (PyTorch) como via principal documentada; exportacion a otros formatos (ONNX, TensorRT, etc.) es posible en Ultralytics pero no esta documentada en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
Dentro del mismo zoo Brackish Underwater (mismos datos y receta de DetectionBench), el autor publica alternativas directamente comparables:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLOv8m (este modelo) | 25,9 M | 99,19 | 86,04 | AGPL-3.0 | Hugging Face (dronefreak/brackish-yolov8m) |
| YOLOv8s | no disponible | 99,3 | 85,65 | AGPL-3.0 (heredada de Ultralytics) | Zoo Brackish del autor |
| YOLO11x | no disponible | 98,89 | 86,3 | AGPL-3.0 (heredada de Ultralytics) | Zoo Brackish del autor |
| YOLO26m | no disponible | 98,74 | 85,93 | no disponible | Zoo Brackish del autor |

Nota: los parametros de los modelos comparados no se detallan en la informacion proporcionada; solo se indica que todos comparten receta y evaluacion. Frente a alternativas genericas de deteccion (YOLOv8m preentrenado en COCO), este modelo esta especializado en clases de fauna marina subacuatica, pero no se dispone de metricas comparativas fuera del dataset Brackish.

## Limitaciones y advertencias
- Generalizacion no validada: todo el material procede de una unica camara fija a 9 metros de profundidad en el puente de Limfjords (Dinamarca); no se ha probado en otras camaras, localizaciones ni tipos de agua (salobre frente a marina o dulce).
- Fuerte desbalance de clases: `crab` y `small_fish` dominan las anotaciones, mientras que `shrimp` y `jellyfish` son minoritarias; la precision por clase en las clases raras se mide sobre muy pocos ejemplos, como refleja el mAP@50-95 mas bajo en `jellyfish` (73,83) y `small_fish` (78,37).
- Aproximadamente el 15 % de las imagenes no tienen objetos anotados (solo fondo), lo que puede afectar a la calibracion de la confianza en escenas vacias.
- Procedencia en dos saltos: el dataset se convirtio a formato YOLO mediante una exportacion de terceros (Roboflow), no directamente desde la publicacion original de video anotado; las imagenes estan pre-redimensionadas a 1920x1080.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribucion; el uso comercial en productos propietarios requiere revision legal o licencia comercial de Ultralytics.
- El dataset Brackish es CC BY-SA 4.0 (atribucion y share-alike), lo que anade obligaciones sobre los datos derivados.
- Metricas no verificadas: los resultados del model-index tienen `verified: false`; son declaraciones del autor.
- Riesgo de alucinacion/falsos positivos: como cualquier detector, puede producir detecciones espurias en imagenes con baja visibilidad o condiciones fuera de dominio; se recomienda ajustar el umbral de confianza por caso de uso.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento; cualquier aplicacion debe integrarlo en un pipeline de vision.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolov8m
- Dataset Brackish Underwater: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper del dataset Brackish (CVPR Workshops 2019): Pedersen, Haurum, Gade, Moeslund y Madsen, "Detection of Marine Animals in a New Underwater Dataset with Varying Visibility" (referencia bibliografica incluida en la model card; no se proporciona URL directa en la informacion disponible).
