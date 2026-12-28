# dronefreak/seadronessee-yolo11n

## Resumen

SeaDronesSee YOLO11n es un modelo de deteccion de objetos afinado por el usuario dronefreak sobre la arquitectura Ultralytics YOLO11, en su variante nano (2,6 millones de parametros). Está especializado en escenas aéreas maritimas captadas desde drones (UAV) y entrenado sobre el conjunto de datos SeaDronesSee, un benchmark de busqueda y rescate en mar abierto. El problema que resuelve es la deteccion de objetivos pequenos y de bajo contraste —nadadores, embarcaciones, motos acuaticas, boyas y material de salvamento— vistos desde altura sobre agua.

El modelo es relevante por su relacion precision/coste: con solo 2,6 millones de parametros y 6,6 GFLOPs a 640 px ofrece 69,93 % mAP@50 y 40,41 % mAP@50-95 sobre el split de validacion, y alcanza 0,46 ms de latencia de red en TensorRT bf16 sobre una RTX 4070 SUPER (2160 FPS). Está pensado para despliegue en plataformas con recursos limitados o en tiempo real a bordo de un dron.

Se distribuye como pesos PyTorch (`.pt`) bajo licencia AGPL-3.0, con una receta de entrenamiento comun y evaluacion reproducible mediante el framework DetectionBench del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), variante nano |
| Parametros totales | 2.606.191 (2,6 M) |
| Parametros activos | no aplicable (arquitectura densa, no MoE) |
| Longitud de contexto | no aplicable (modelo de vision, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (exportable a TensorRT bf16 segun la model card; otras cuantizaciones no documentadas) |
| Idiomas soportados | no disponible (modelo de vision sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (best.pt); tags de safetensors y pytorch en el Hub |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics YOLO11 en su variante nano, una arquitectura de deteccion de objetos en una sola etapa basada en redes convolucionales, con 2,6 M de parametros y 6,6 GFLOPs por imagen a 640 px. No existe un articulo oficial de Ultralytics para YOLO11; la model card cita como referencia independiente el analisis arquitectonico de Khanam y Hussain (arXiv:2410.17725).

El ajuste fino se realiza sobre el conjunto SeaDronesSee mediante la receta unificada de DetectionBench. El entrenamiento configura 500 epocas con parada temprana en la 283 (paciencia 100), batch 32, imagenes de 640 px, optimizador automatico, tasa de aprendizaje 0,001 y semilla 0. La validacion se hace con la utilidad `val` de Ultralytics a 640 px, con umbral de confianza 0,001 e IoU de 0,7, y la precision y el recall se reportan en el punto de mejor F1. La latencia se mide con TensorRT bf16, batch 1, solo red (sin NMS) sobre una RTX 4070 SUPER; la exactitud se mide en PyTorch, no sobre el motor bf16.

## Capacidades

- Deteccion de objetos en imagenes aereas maritimas desde dron.
- Clases detectadas: `swimmer`, `boat`, `jetski`, `life_saving_appliances` y `buoy`.
- Localizacion de objetivos pequenos y de bajo contraste (aproximadamente el 79 % de las cajas ocupan menos del 0,1 % del area de la imagen).
- Inferencia de muy baja latencia: 0,46 ms de red en TensorRT bf16 sobre RTX 4070 SUPER (2160 FPS).
- Integracion con la libreria Ultralytics (`YOLO(...).predict`).
- Soporte de exportacion a TensorRT bf16 segun la model card.
- No ofrece generacion de texto, razonamiento, tool calling, agentes, capacidades multilingues ni vision generativa: es exclusivamente un detector.

## Casos de uso

- Busqueda y rescate maritimo con drones: el modelo detecta nadadores y embarcaciones en mar abierto a partir de capturas aereas, la tarea para la que fue entrenado, con latencia de red inferior a 1 ms que permite procesar video en tiempo real a bordo.
- Vigilancia costera y control de aglomeraciones en el agua: la clase `swimmer` permite contar y localizar personas en zonas de bano desde UAV, aprovechando la deteccion de objetivos pequenos.
- Monitorizacion de trafico y seguridad en embarcaciones: las clases `boat` y `jetski` (con mAP@50 de 94,77 % y 86,88 % respectivamente) habilitan analisis de trafico maritimo y deteccion de motos acuaticas.
- Localizacion de boyas y material de salvamento: las clases `buoy` y `life_saving_appliances` permiten inventariar y avisar de elementos de seguridad flotantes, aunque con rendimiento mas bajo en la clase minoritaria.
- Procesado en borde (edge) sobre plataformas ligeras: con 2,6 M de parametros y pesos PyTorch exportables a TensorRT, cabe en GPU de consumo y en modulos de borde, permitiendo inferencia a bordo sin enviar video a la nube.
- Evaluacion y comparacion reproducible de detectores: el modelo forma parte del zoo SeaDronesSee con receta y evaluacion comunes de DetectionBench, util para establecer lineas base de pequenos detectores frente a variantes mayores.
- Investigacion en deteccion de objetos pequenos: el conjunto de resultados por clase y la confusion matrix publicados sirven como referencia para estudiar el efecto del desequilibrio de clases y los objetivos de bajo contraste.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`), sobre el split de validacion de SeaDronesSee a 640 px, Ultralytics `val` con conf 0,001 e IoU 0,7. Precision y recall en el punto de mejor F1. Latencia medida en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS).

| Metrica | Valor |
|---|---:|
| mAP@50 (val) | 69,93 |
| mAP@50-95 (val) | 40,41 |
| Precision (val) | 82,87 |
| Recall (val) | 69,04 |
| Parametros | 2,6 M |
| FLOPs | 6,6 G @ 640 px |
| Latencia (red) | 0,46 ms (2160 FPS) |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| swimmer | 71,68 | 27,07 |
| boat | 94,77 | 69,08 |
| jetski | 86,88 | 54,07 |
| life_saving_appliances | 32,30 | 13,45 |
| buoy | 64,04 | 38,39 |

## Requisitos de hardware

- Por tamano (2,6 M de parametros), los requisitos de VRAM son muy bajos; el valor exacto de VRAM en inferencia no está documentado en la informacion disponible.
- Latencia de referencia reportada: 0,46 ms de red en TensorRT bf16 sobre RTX 4070 SUPER (batch 1, sin NMS).
- Cabe con holgura en GPU de consumo; la medicion oficial usa una RTX 4070 SUPER.
- El modelo se carga con la libreria Ultralytics; la model card documenta exportacion a TensorRT bf16. No se documentan otras opciones de despliegue (llama.cpp, vLLM, Ollama) por tratarse de un detector de vision.
- Throughput de referencia: 2160 FPS de red (sin NMS) en TensorRT bf16 sobre RTX 4070 SUPER, batch 1.

## Comparativa con modelos similares

Comparativa del propio zoo SeaDronesSee del autor, todos evaluados en el split de validacion con la receta DetectionBench. Latencia en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS); YOLO a 640 px y RF-DETR a 384/512/576 px.

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 83,47 | 47,49 | 87,01 | 83,33 | 2,20 |
| YOLO26m | 82,38 | 49,57 | 90,01 | 81,18 | 1,73 |
| RF-DETR Small | 80,97 | 45,31 | 85,68 | 80,16 | 1,63 |
| YOLO26s | 80,14 | 47,35 | 88,50 | 77,51 | 0,85 |
| YOLO11x | 74,82 | 45,56 | 87,37 | 72,46 | 4,32 |
| YOLOv8s | 72,94 | 43,05 | 84,52 | 71,25 | 0,79 |
| RF-DETR Nano | 72,38 | 39,83 | 81,37 | 74,08 | 1,20 |
| **YOLO11n** | **69,93** | **40,41** | **82,87** | **69,04** | **0,46** |
| YOLOv8n | 69,22 | 40,35 | 82,46 | 68,36 | 0,44 |
| YOLOv8m | 62,08 | 34,41 | 77,30 | 61,01 | 1,93 |

En la comparativa, YOLO11n se situa como una de las opciones mas rapidas del zoo (0,46 ms), comparable a YOLOv8n (0,44 ms) y superando a variantes mayores en mAP@50, pero con precision mucho menor que RF-DETR Medium (83,47) o YOLO26m (82,38). Los parametros, contexto y licencia de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Desequilibrio de clases severo: `swimmer` (64,22 %) y `boat` (22,55 %) suman aproximadamente el 87 % de las cajas anotadas, mientras que `life_saving_appliances` (1,60 %) es rara; el rendimiento por clase en clases minoritarias se mide con pocos ejemplos (life_saving_appliances: 32,30 % mAP@50 y 13,45 % mAP@50-95).
- Objetos muy pequenos: aproximadamente el 79 % de las cajas ocupan menos del 0,1 % del area de la imagen, lo que limita la precision en nadadores y boyas.
- Sin etiquetas publicas del split de test: la evaluacion usa el split `valid`; los numeros no son directamente comparables con las clasificaciones oficiales del leaderboard de SeaDronesSee, que se puntuan contra el test retenido mediante el servidor del benchmark.
- Generalizacion no probada a escenas aereas no maritimas, otras condiciones de agua o iluminacion, o altitudes fuera del rango del conjunto de datos.
- Licencia AGPL-3.0: impone obligaciones de copyleft en uso comercial y de red; revisar implicaciones antes de integrarlo en productos propietarios.
- Riesgo de falsos positivos y negativos inherente a la deteccion de objetos pequenos; la model card no reporta analisis de falsos positivos.
- Exactitud medida en PyTorch, no sobre el motor TensorRT bf16 usado para la latencia, por lo que el rendimiento en el motor exportado puede diferir.
- Sesgos de dominio: el conjunto es maritimo y de busqueda y rescate; los resultados no garantizan comportamiento en otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/seadronessee-yolo11n
- Dataset SeaDronesSee en Hugging Face: https://huggingface.co/datasets/dronefreak/SeaDronesSee
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo SeaDronesSee (WACV 2022): https://arxiv.org/abs/2105.01922
- Analisis arquitectonico de YOLO11: https://arxiv.org/abs/2410.17725
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
