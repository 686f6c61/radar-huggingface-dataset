# bayazidhs04/semi-autonomous-weeding-robot-models

## Resumen

Repositorio de pesos entrenados y exportaciones para edge (ONNX y NCNN) de un sistema de deteccion de malas hierbas y cultivos pensado para un rover agricola semiautonomo de 8 direcciones basado en Raspberry Pi 4, camara de profundidad ToF Sipeed MaixSense-A075V y un controlador ESP32 de motores y torreta. El autor, bayazidhs04 (Bayazid Habib Siddikee), publica dos familias de detectores: modelos YOLO26 (variantes `n` y `s`) entrenados en Kaggle sobre un dataset unificado de 4.020 imagenes con dos clases (`crop` y `weed`), y pesos heredados YOLOv8 (n y s) con 2 y 9 clases agricolas respectivamente.

El modelo resuelve la tarea de deteccion de objetos en tiempo casi real sobre hardware de bajo consumo, con el objetivo de que un rover identifique malas hierbas y cultivos en campo y accione una torreta de escarda. La relevancia practica esta en la combinacion de pesos listos para produccion, benchmarks reproducibles de latencia y FPS en CPU x86_64, y evaluacion sobre video real de campo, lo que permite comparar directamente variantes de distinto tamano antes de desplegar en Raspberry Pi 4.

No es un modelo de lenguaje: es un conjunto de detectores visuales YOLO con licencia MIT, sin datos de parametros totales ni contexto textual publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variantes n y s) y YOLOv8 (n y s) para deteccion de objetos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 en exportacion NCNN; ONNX sin cuantizacion especificada |
| Idiomas soportados | no aplica (modelo visual; etiquetas en ingles: `crop`, `weed` y 9 clases agricolas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), ONNX (`.onnx`), NCNN (`_ncnn_model/`) |

## Arquitectura y entrenamiento

Los modelos principales son detectores YOLO26 en dos escalas (`yolo26n` y `yolo26s`), entrenados en un kernel de Kaggle sobre un dataset unificado y deduplicado de 4.020 imagenes con anotaciones de cajas delimitadoras, dividido en 3.407 de entrenamiento, 365 de validacion y 248 de test. Las clases son dos: `0: crop` y `1: weed`. El dataset se construye a partir de dos fuentes de Hugging Face: `vinayakshanawad/weedcrop-image-dataset` y `ravirajsinh45/crop-and-weed-detection-data-with-bounding-boxes`.

En el directorio raiz se conservan pesos heredados de YOLOv8: `best.onnx` (YOLOv8s, entrada 256x320, 9 clases agricolas: Maize, Sugar beet, Soy, Sunflower, Potato, Pea, Bean, Pumpkin, Weed), `best.pt` (YOLOv8s, 640x640, 9 clases) y `smartweeder_best.pt` (YOLOv8n, 640x640, 2 clases `crop` y `weed`). No se detalla en la informacion disponible si hubo aumento de datos, tecnicas de regularizacion o ajuste fino adicional; el entrenamiento se realizo en Kaggle y las exportaciones a ONNX y NCNN se orientan a inferencia en Raspberry Pi 4 con aceleracion ARM NEON.

## Capacidades

- Deteccion de objetos en imagenes y video con cajas delimitadoras y puntuaciones de confianza.
- Clasificacion binaria de cultivo frente a mala hierba (modelos YOLO26 y `smartweeder_best.pt`).
- Clasificacion multiclase de 9 tipos agricolas con los pesos YOLOv8s heredados.
- Inferencia en edge sobre CPU (ONNX Runtime y NCNN FP16) y en Raspberry Pi 4.
- Integracion con un rover semiautonomo de 8 direcciones mediante ROS2, camara de profundidad ToF y controlador ESP32 de motores y torreta.
- Evaluacion sobre video real de campo con metricas de latencia, FPS y detecciones por fotograma.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto, al no ser un modelo de lenguaje.

## Casos de uso

- Escarda selectiva en campo: el rover usa `yolo26n` para localizar malas hierbas en cada fotograma y, combinando la deteccion con la camara de profundidad ToF, estima la posicion y acciona la torreta de escarda sobre la planta objetivo.
- Navegacion agricola asistida: las detecciones de `crop` y `weed` alimentan la logica de ROS2 para ajustar la trayectoria del rover y evitar danar cultivos mientras se desplaza por la parcela.
- Monitorizacion de parcelas con Raspberry Pi 4: el modelo NCNN FP16 se ejecuta en el propio rover sin conexion a la nube, registrando detecciones y confidencias para generar mapas de presion de malas hierbas.
- Clasificacion de cultivos en imagenes multiespecie: los pesos YOLOv8s de 9 clases permiten identificar Maiz, Remolacha, Soja, Girasol, Patata, Guisante, Judia, Calabaza y mala hierba en inventarios fotograficos.
- Prototipado y validacion en escritorio: los ONNX permiten probar el pipeline completo en CPU x86_64 con ONNX Runtime antes de portar a la Raspberry Pi, con latencias medidas de 84,5 ms para `yolo26n`.
- Generacion de datasets y etiquetado asistido: el detector puede preanotar nuevas imagenes de campo con cajas de cultivo y mala hierba para reducir el coste de etiquetado manual en futuras iteraciones.
- Demostracion y telemetria remota: el panel web en Vercel y los videos de prueba permiten supervisar el comportamiento del sistema y comparar variantes `n` frente a `s` en condiciones reales.

## Benchmarks y rendimiento

Resultados en el conjunto de test no visto (`imgsz=640`):

| Modelo | Precision | Recall | mAP50 | mAP50-95 | Crop mAP50 | Weed Recall | Weed mAP50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `yolo26n` | 0,7163 | 0,7829 | 0,8049 | 0,4790 | 0,8364 | 0,7459 | 0,7734 |
| `yolo26s` | 0,7568 | 0,7958 | 0,8244 | 0,4705 | 0,8791 | 0,7384 | 0,7698 |

Benchmark de runtime homogeneo (640x640, `conf=0.30`, mismas imagenes de test, CPU x86_64):

| Artefacto | Runtime | Media (ms) | Mediana (ms) | P95 (ms) | FPS | Detecciones medias |
|---|---|---:|---:|---:|---:|---:|
| `yolo26n_best.onnx` | ONNX Runtime | 84,5 | 76,8 | 114,9 | 11,83 | 5,73 |
| `weed_detector_ncnn_model/` (`yolo26n`) | NCNN (FP16) | 255,6 | 245,5 | 296,7 | 3,91 | 5,73 |
| `yolo26s_best.onnx` | ONNX Runtime | 229,1 | 220,0 | 273,9 | 4,37 | 6,80 |
| `yolo26s_ncnn_model/` (`yolo26s`) | NCNN (FP16) | 593,5 | 643,5 | 702,2 | 1,69 | 6,27 |

Evaluacion sobre video real de campo (848x478 a 30,08 FPS, 1.383 fotogramas, 45,98 s, `conf=0.25`, `imgsz=640`):

| Modelo | Latencia media (CPU) | FPS efectivos | Detecciones de cultivo | Detecciones de mala hierba | Fotogramas con mala hierba | Confianza media de mala hierba |
|---|---:|---:|---:|---:|---:|---:|
| `yolo26n_best.pt` | 134,63 ms | 7,43 | 163 (137 fotogramas) | 262 | 261 | 0,457 |
| `yolo26s_best.pt` | 421,46 ms | 2,37 | 166 (138 fotogramas) | 438 (+67 %) | 394 | 0,386 |

El autor justifica `yolo26n` como opcion provisional por defecto para Raspberry Pi 4 porque obtiene mayor recall de mala hierba (0,7459 frente a 0,7384) y mayor mAP50-95 (0,4790 frente a 0,4705) que `yolo26s`, con una velocidad aproximadamente 2,3 a 2,7 veces superior.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los modelos son de deteccion de objetos de escala `n` y `s` y estan pensados para ejecutarse en CPU, no en GPU.
- GPU recomendadas: no se especifican; el objetivo declarado es Raspberry Pi 4 con CPU ARM y aceleracion NEON.
- Compatibilidad con GPU de consumo: no es el escenario objetivo, aunque los `.pt` de YOLO pueden ejecutarse en GPU si se dispone de PyTorch y CUDA.
- Opciones de despliegue: ONNX Runtime, NCNN (FP16), PyTorch/YOLO (Ultralytics) y ROS2 sobre Raspberry Pi 4.
- Latencia y throughput estimados: en CPU x86_64, `yolo26n_best.onnx` a 11,83 FPS y `yolo26n` NCNN a 3,91 FPS; en video de campo, 7,43 FPS con `yolo26n_best.pt` y 2,37 FPS con `yolo26s_best.pt`. El autor recomienda medir directamente en la Raspberry Pi 4 objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yolo26n` (este repo) | no disponible | no aplica | mAP50 0,8049; mAP50-95 0,4790; 11,83 FPS ONNX | MIT | Hugging Face |
| `yolo26s` (este repo) | no disponible | no aplica | mAP50 0,8244; mAP50-95 0,4705; 4,37 FPS ONNX | MIT | Hugging Face |
| YOLOv8n `smartweeder_best.pt` (este repo) | no disponible | no aplica | no se publican metricas | MIT | Hugging Face |
| YOLOv8s `best.pt` / `best.onnx` (este repo) | no disponible | no aplica | no se publican metricas | MIT | Hugging Face |

No se aportan comparativas con detectores externos de malas hierbas en la informacion disponible.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto reciente y poco validado por la comunidad.
- El modelo se ha entrenado sobre un dataset de 4.020 imagenes; el rendimiento fuera de las condiciones de iluminacion, especies y camaras del dataset puede degradarse.
- No se publican metricas para los pesos heredados YOLOv8 (`best.onnx`, `best.pt`, `smartweeder_best.pt`), por lo que su fiabilidad en produccion no esta cuantificada.
- El despliegue en Raspberry Pi 4 no esta medido en la informacion disponible: los benchmarks son en CPU x86_64 y el autor recomienda validar NCNN y ONNX en el dispositivo objetivo.
- La licencia MIT permite uso comercial y modificacion, pero no se detallan condiciones adicionales sobre los datasets de origen.
- Al ser un detector visual, no ofrece razonamiento, generacion de texto ni soporte multilingue; cualquier logica de decision debe implementarse en el sistema que lo rodea.
- Riesgo de falsos positivos y negativos en campo abierto con oclusiones, malas hierbas solapadas o cultivos en fases tempranas; conviene aplicar umbrales de confianza calibrados y supervision humana en el rover semiautonomo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bayazidhs04/semi-autonomous-weeding-robot-models
- Panel web y demo: https://semi-autonomous-weeding-robot.vercel.app/
- Repositorio GitHub (rama `design`): https://github.com/BayazidHabibSiddikee/Semi-Autonomous-Weeding-Robot/tree/design
- Kernel de entrenamiento en Kaggle: https://www.kaggle.com/code/bayazidhs/weed-detector-yolo26-pi4-ncnn-training
- Dataset `vinayakshanawad/weedcrop-image-dataset`: https://huggingface.co/datasets/vinayakshanawad/weedcrop-image-dataset
- Dataset `ravirajsinh45/crop-and-weed-detection-data-with-bounding-boxes`: https://huggingface.co/datasets/ravirajsinh45/crop-and-weed-detection-data-with-bounding-boxes
- Videos de prueba: `proof_videos/yolo26n_proof.mp4`, `proof_videos/yolo26s_proof.mp4`, `proof_videos/comparison_yolo26n_vs_yolo26s.mp4`, `proof_videos/hardware_field_demo_2026_11_28.mp4`, `proof_videos/system_screen_recording_2026_11_29.mp4`
- Metricas JSON de evaluacion: `proof_videos/evaluation_summary.json`
