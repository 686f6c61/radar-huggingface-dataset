# ANZ-Innovation/fire-smoke-detection

## Resumen

`ANZ-Innovation/fire-smoke-detection` es un detector de objetos basado en la arquitectura YOLO26n de Ultralytics, especializado en la detección de humo (clase 0) y fuego (clase 1) para camaras domesticas. Lo publica la organizacion ANZ-Innovation y parte del modelo base `Anviksara/drishti-edge-models` (concretamente el checkpoint `fire_smoke.pt`). El caso de uso original apunta a un dispositivo ESP32-P4 con firmware propietario, aunque el repositorio tambien distribuye pesos PyTorch y un ONNX FP32 para inferencia en escritorio o servidor.

El modelo se presenta en dos iteraciones "residenciales" (v1 y v2). La v2 se selecciono maximizando la F1 media sobre dos conjuntos de validacion (866 y 35 imagenes) con una restriccion de hasta 6/400 imagenes con falso positivo. Sobre 901 imagenes (501 etiquetadas y 400 negativas) alcanza un mAP50 de 76,95 % en v2, frente al 61,35 % del checkpoint original, con 3/400 falsos positivos. Es relevante porque documenta con detalle el proceso de ajuste y evaluacion (umbrales, ficheros de metricas, hashes de integridad), algo poco habitual en detectores de fuego de borde.

El repo ocupa 0,6 GB e incluye los pesos, un ONNX con seis cabezas, un modelo ESP-DL INT8 cuantizado para ESP32-P4, umbrales y scripts de reproduccion. La model card esta redactada en vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (detector de objetos, familia Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de vision) |
| Tipos de cuantizacion | FP32 (`.pt`, ONNX); INT8 en el fichero `yolo26n_fire_smoke_int8.espdl` para ESP32-P4 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt`, ONNX (FP32) y `.espdl` (ESP-DL, INT8) |

## Arquitectura y entrenamiento

La arquitectura es YOLO26n, un detector de objetos tipo convolucional de la familia YOLO mantenida por Ultralytics, en su variante "nano". El modelo se inicializa desde el checkpoint `fire_smoke.pt` de `Anviksara/drishti-edge-models` y se afina en dos rondas para datos residenciales. La model card no proporciona el numero de parametros ni el grafico exacto de capas, pero la inferencia de ejemplo usa `imgsz=(384, 640)` con `remap` rectangular (`rect=False`) y `nms=False`, lo que sugiere que la version ONNX expone seis cabezas pre-decordificacion (tres por clase y dos escalas) y requiere post-procesado manual.

Los datos de entrenamiento provienen de varias fuentes: `IFireSmoke` (a traves de una particion agrupada), `D-Fire` y, en iteraciones historicas, `Pyro-SDIS`, imagenes sinteticas (`fire-and-smoke-synthetic-10k`) y `BoWFire`. Se aplico filtrado de imagenes casi duplicadas y remuestreo. La v2 no viene cuantizada ni se ha medido sobre ESP32-P4; el fichero ESP-DL corresponde a una tercera version cuantizada (KD3) y distribuye solo las puntuaciones, no el modelo fuente. El proceso de seleccion de checkpoint consistio en maximizar la F1 media de dos conjuntos de validacion bajo la restriccion de 6/400 falsos positivos; el fichero `epoch4.pt` corresponde en realidad a la quinta epoca (indexacion 0). Los umbrales por clase (0,20 para fuego y 0,25 para humo en la inferencia de ejemplo) se distribuyen en `thresholds.json`.

## Capacidades

- Deteccion de objetos de dos clases: humo (clase 0) y fuego (clase 1).
- Inferencia sobre imagenes RGB a resolucion variable; la evaluacion se hace en marco 640 x 360 con padding hasta 640 x 384.
- Salida por defecto sin NMS (`nms=False`), lo que exige aplicar la supresion de no maximos en el post-procesado o usar el umbral y la estructura de las seis cabezas ONNX.
- Despliegue en borde: modelo INT8 `.espdl` para ESP32-P4 (en un fichero distinto, generado con KD3).
- Reproduccion de metricas offline sin GPU mediante `residential-v2/replay.py`.
- No soporta generacion de texto, razonamiento, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Vigilancia domestica con camaras IP: integrado en un servicio que analice fotogramas cada N segundos a 640 x 384, el modelo aplica umbrales por clase (0,20 fuego / 0,25 humo) y dispara alertas si la confianza supera el umbral, manteniendo los falsos positivos en el entorno de 3/400 imagenes negativas segun la evaluacion publicada.
- Dispositivo de borde autonimo: el fichero `.espdl` INT8 permite ejecutar la deteccion en un microcontrolador ESP32-P4 junto a una camara, sin depender de la nube, para alarmas locales en viviendas o pequenos locales.
- Filtro previo en pipelines de video: desplegar `slim.onnx` en un servidor ONNX Runtime para pre-filtrar flujos de camaras y solo reenviar fotogramas candidatos a un modelo o a un humano, reduciendo el coste frente a procesar todos los fotogramas.
- Prototipos de investigacion en deteccion de incendios: el repositorio incluye `metrics.csv`, `scores.json`, `inventory.json` y scripts de repeticion, lo que permite comparar tecnicas de cuantizacion o reentrenamiento sobre las mismas particiones (866 y 35 imagenes de validacion mas 400 negativas).
- Integracion con plataformas Ultralytics: al cargar `epoch4.pt` con `ultralytics` 8.4.178 se obtienen resultados estandar (`result.boxes`) compatibles con exportaciones a TensorRT, OpenVINO o TFLite.
- Sistemas de alerta con verificacion humana: el modelo sirve como primera senal (recall de fuego 63,34 % y de humo 84,64 % en v2 a IoU 0,50) para avisar a un operador o activar una camara de mayor resolucion, no como unico criterio de alarma.

## Benchmarks y rendimiento

Evaluacion sobre 901 imagenes (501 etiquetadas, 400 negativas), IoU 0,50, marco 640 x 360 con padding a 640 x 384, umbral por modelo:

| Modelo | Precision fuego | Recall fuego | Precision humo | Recall humo | mAP50 | Falsos positivos |
|---|---:|---:|---:|---:|---:|---:|
| Original | 66,12 % | 51,45 % | 78,08 % | 61,07 % | 61,35 % | 5/400 |
| Ronda 1 | 73,73 % | 60,45 % | 87,40 % | 81,79 % | 75,71 % | 4/400 |
| Ronda 2 | 69,12 % | 63,34 % | 84,95 % | 84,64 % | 76,95 % | 3/400 |

En un conjunto externo de 29 imagenes exteriores seleccionadas manualmente, la ronda 2 detecta 18/35 regiones de fuego y 15/26 regiones de humo, con una precision de humo del 65,22 %. El autor advierte que el conjunto es pequeno, contiene escenas similares y se uso en la comparacion de rondas previas; ademas, algunas imagenes incluyen humo compuesto o fuego intencionado. No se han publicado resultados de benchmarks en la informacion disponible para las cabezas ONNX o el fichero `.espdl`.

## Requisitos de hardware

- VRAM estimada: no se especifica. Para un YOLO26n a 640 x 384 en FP32 cabe holgadamente en cualquier GPU con al menos 1-2 GB libres.
- GPU recomendadas: cualquier GPU moderna para inferencia en tiempo real (RTX 3060, RTX 4090, A10, L4, A100, H100) en funcion del numero de flujos de camara; la evaluacion publicada se realizo sin GPU (script de repeticion sobre predicciones guardadas).
- Cabe en GPU de consumo: si, cualquier GPU consumer con 2 GB o mas de VRAM; en CPU es viable a varios fotogramas por segundo a 640 x 384.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime (fichero `slim.onnx`), ESP-DL en ESP32-P4, y exportaciones estandar de Ultralytics (TensorRT, OpenVINO, TFLite) aunque no se distribuyen en el repo.
- Latencia y throughput: no disponibles. La model card no publica mediciones de latencia ni de ejecucion sobre ESP32-P4.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento (mAP50 propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ANZ-Innovation/fire-smoke-detection (v2) | YOLO26n | no disponible | no aplicable | 76,95 % | AGPL-3.0 | Hugging Face + GitHub (privado) |
| Anviksara/drishti-edge-models (`fire_smoke.pt`) | YOLO (familia no especificada) | no disponible | no aplicable | 61,35 % como modelo base en la misma evaluacion | no disponible | Hugging Face |
| Alternativas YOLO genericas de deteccion de fuego | YOLOv5/v8/v11 | no disponible | no aplicable | no disponible | GPL/AGPL o MIT segun repo | GitHub / Hugging Face |

No hay datos en la informacion proporcionada para comparar con detectores como Pyronear o modelos OpenVINO especificos de humo.

## Limitaciones y advertencias

- La evaluacion publicada usa 901 imagenes, un conjunto externo de solo 29 imagenes exteriores y particiones pequenas (35 imagenes en una validacion). Los resultados no garantizan el rendimiento de un sistema de alarma de incendio.
- Dos conjuntos de validacion y las comparaciones externas se han reutilizado entre rondas, lo que puede inflar las metricas de la v2.
- Etiquetas sin distincion entre situacion peligrosa y actividad cotidiana (cocina, barbacoa, chimenea, etc.): puede producir falsos positivos en entornos residenciales reales.
- Sensibilidad reducida en exterior: 18/35 regiones de fuego y 15/26 de humo en 29 imagenes exteriores, con precision de humo del 65,22 %.
- El modelo v2 no se ha cuantizado ni medido sobre ESP32-P4; el fichero `.espdl` es una version distinta (KD3) y su comportamiento no esta caracterizado en la model card.
- Inferencia sin NMS por defecto en el ejemplo: el post-procesado debe implementarse o configurarse correctamente para evitar cajas duplicadas.
- Licencia AGPL-3.0: obliga a liberar el codigo de las aplicaciones que integren el modelo si se distribuyen o se ofrecen por red; revisar implicaciones para productos comerciales cerrados.
- El firmware del dispositivo ESP32-P4 reside en un repositorio privado; el funcionamiento completo no es reproducible desde el material publico.
- La model card esta en vietnamita; parte de la documentacion (nombres de columnas, notas) puede requerir traduccion.
- Riesgo de sobreajuste a las fuentes de datos usadas (`IFireSmoke`, `D-Fire`, `Pyro-SDIS`, `BoWFire`, sinteticas) y a las condiciones de grabacion de esas fuentes.
- Solo se pueden cargar los `.pt` desde fuentes de confianza; la model card incide en ello y distribuye `SHA256SUMS` para verificar integridad.

## Enlaces

- Hugging Face: https://huggingface.co/ANZ-Innovation/fire-smoke-detection
- Modelo base: https://huggingface.co/Anviksara/drishti-edge-models
- Checkpoint base `fire_smoke.pt`: https://huggingface.co/Anviksara/drishti-edge-models/blob/b7a99364c23312285f4e112f2a7326b4d0e0f420/fire_smoke.pt
- Repositorio de firmware ESP32-P4 (privado): https://github.com/a11-1n-0n3/esp32-p4-fire-smoke
- Ultralytics: https://github.com/ultralytics/ultralytics
- Dataset IFireSmoke: https://huggingface.co/datasets/shahriar-5/IFireSmoke
- Particion agrupada IFireSmoke: https://huggingface.co/datasets/Stevebirth/fire-ulm-indoor-fs-grouped
- Dataset D-Fire: https://github.com/gaia-solutions-on-demand/DFireDataset
- Dataset Pyro-SDIS: https://huggingface.co/datasets/pyronear/pyro-sdis
- Dataset sintetico fire-and-smoke-synthetic-10k: https://huggingface.co/datasets/athkot/fire-and-smoke-synthetic-10k
- Dataset BoWFire: https://www.kaggle.com/datasets/malligasenthil/bowfire
