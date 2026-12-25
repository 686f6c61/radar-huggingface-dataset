# dronefreak/brackish-yolov8n

## Resumen
`dronefreak/brackish-yolov8n` es un modelo de deteccion de objetos YOLOv8 nano (variante "n", ~3,02 M de pesos segun los metadatos del Hub) afinado por el usuario dronefreak sobre el conjunto de datos Brackish Underwater, un corpus de imagenes submarinas grabadas en aguas salobres. Parte de los pesos preentrenados `Ultralytics/YOLOv8` y se ha entrenado con el flujo de trabajo del repositorio DetectionBench del mismo autor para detectar seis clases marinas: `crab`, `fish`, `jellyfish`, `shrimp`, `small_fish` y `starfish`.

El problema que aborda es la monitorizacion automatica de fauna marina en entornos con visibilidad variable, donde la deteccion precisa y de baja latencia permite procesar video submarino sin depender de anotacion manual. Es relevante porque ofrece un modelo de tan solo 3,2 M de parametros y 8,7 GFLOPs a 640 px que, segun el autor, alcanza un mAP@50 del 98,41 % y un mAP@50-95 del 83,01 % en el split de test, con una latencia de red de 0,44 ms en TensorRT bf16 sobre una RTX 4070 SUPER.

Al tratarse de un modelo de vision por computador, no es un modelo de lenguaje: no tiene contexto textual, no procesa idiomas ni admite tool calling. Las secciones de esta ficha adaptan la estructura habitual a las especificaciones reales del modelo (resolucion de entrada, framework, licencias del modelo y del dataset).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de una etapa, familia Ultralytics YOLOv8) |
| Parametros totales | 3.022.418 (≈3,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrenamiento 640 px) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el autor reporta latencia con motor TensorRT bf16 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 (modelo); el dataset Brackish es CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`, archivo `best.pt`) y `safetensors` segun las etiquetas del Hub |
| Libreria / framework | Ultralytics (PyTorch) |
| Pipeline | object-detection |
| Resolucion de entrada | 640 px (entrenamiento y evaluacion) |
| FLOPs | 8,7 GFLOPs @ 640 px |
| Clases | crab, fish, jellyfish, shrimp, small_fish, starfish |
| Modelo base | Ultralytics/YOLOv8 (fine-tuning) |
| Dataset de entrenamiento | dronefreak/Brackish |

## Arquitectura y entrenamiento
El modelo es un YOLOv8n, la variante mas pequena de la familia YOLOv8 de Ultralytics: un detector de una etapa con backbone CSPDarknet y cabeza de deteccion desacoplada (anchor-free), disenado para inferencia de baja latencia en el borde. Con 3,2 M de parametros y 8,7 GFLOPs a 640 px, es el punto de la familia orientado a dispositivos con recursos limitados. No hay innovaciones tecnicas adicionales documentadas en la informacion disponible (no se mencionan atencion linear, decodificacion especulativa ni modulos hibridos).

El fine-tuning se realizo con el receta de DetectionBench: 500 epocas, paciencia de 100, batch 32, resolucion 640 px, optimizador `auto` con learning rate 0,001 y semilla 0. El conjunto Brackish Underwater procede de una unica camara fija a 9 metros de profundidad en el puente del Limfjord (Dinamarca), con imagenes pre-redimensionadas a 1920x1080 mediante una exportacion de terceros a formato YOLO desde Roboflow. El autor no documenta uso de RLHF/DPO ni tecnicas de augmentacion especificas mas alla del receta estandar. La evaluacion se hizo en PyTorch (no sobre el motor bf16) con Ultralytics `val`, confianza 0,001 e IoU 0,7; la precision y el recall se reportan en el umbral de mejor F1.

## Capacidades
- Deteccion de objetos en imagen: seis clases marinas (`crab`, `fish`, `jellyfish`, `shrimp`, `small_fish`, `starfish`) con cajas delimitadoras y puntuaciones de confianza.
- Inferencia de baja latencia: 0,44 ms por imagen a 640 px en TensorRT bf16 (batch 1, RTX 4070 SUPER, solo red, sin NMS).
- Integracion directa con la API de Ultralytics (`YOLO(...).predict(...)`), incluyendo visualizacion de resultados.
- Procesamiento por lotes y sobre video (capacidad propia del pipeline de Ultralytics, no verificada en la model card).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo "thinking", vision multimodal de proposito general, audio ni generacion de texto.

## Casos de uso
- Monitorizacion de fauna en acuicultura: el modelo puede clasificar y contar individuos (`fish`, `shrimp`, `crab`) en fotogramas de camaras submarinas a 640 px, con 0,44 ms de latencia de red, lo que permite procesar video en tiempo real en un sistema embebido.
- Ecologia marina en video submarino: deteccion automatica de presencia de especies en grabaciones de camara fija para estudios de biodiversidad, aprovechando el mAP@50 del 98,41 % en el dominio de entrenamiento.
- Sistemas de alerta en tiempo real: despliegue en GPU de consumo o en el borde para avisar de la aparicion de `jellyfish` o `starfish` en una zona monitorizada, con un modelo de 3,2 M de parametros que cabe en hardware modesto.
- Revision asistida de anotaciones: uso del modelo como pre-etiquetador para acelerar el etiquetado manual de nuevos fotogramas marinos antes de reentrenar.
- Investigacion reproducible en deteccion subacuatica: servir como linea base ligera (YOLOv8n) dentro de la comparativa del zoo de modelos Brackish publicado por el autor.
- Prototipado en drones o ROV: al ser el miembro mas pequeno de la familia y tener 8,7 GFLOPs a 640 px, es adecuado para integrarse en plataformas con restricciones de computo, siempre que el dominio de captura sea similar al de entrenamiento.
- Educacion y demostraciones: ejemplo autocontenido de fine-tuning de YOLOv8 con el flujo de DetectionBench y evaluacion con el split de test del dataset.

## Benchmarks y rendimiento
Resultados declarados por el autor en el split de test del dataset Brackish Underwater a 640 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall en el umbral de mejor F1). No estan verificados por un tercero.

| Metrica | Valor |
|---|---:|
| mAP@50 | 98,41 % |
| mAP@50-95 | 83,01 % |
| Precision | 99,51 % |
| Recall | 96,95 % |
| Parametros | 3,2 M |
| FLOPs | 8,7 B @ 640 px |
| Latencia | 0,44 ms (2271 FPS, TensorRT bf16, RTX 4070 SUPER, solo red) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,5 | 90,88 |
| fish | 99,48 | 88,06 |
| jellyfish | 94,6 | 69,79 |
| shrimp | 99,5 | 77,75 |
| small_fish | 97,88 | 72,42 |
| starfish | 99,5 | 99,16 |

Comparativa con otros modelos del mismo zoo Brackish (mismos datos y receta; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, a 640 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLOv8s | 99,3 | 85,65 | 99,36 | 98,53 | 0,79 |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 | 1,93 |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 | 0,86 |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 | 0,53 |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 | 4,32 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 | 0,47 |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 | 1,73 |
| **YOLOv8n** | **98,41** | **83,01** | **99,51** | **96,95** | **0,44** |

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada. Con 3,2 M de parametros y 8,7 GFLOPs a 640 px, el modelo es muy ligero y cabe con holgura en GPUs de consumo; se recomienda validar el consumo real de memoria en el despliegue concreto.
- GPU recomendadas: el autor reporta latencia sobre RTX 4070 SUPER con TensorRT bf16 (0,44 ms, batch 1). No se documentan mediciones en A100, H100 ni otras GPU.
- GPU de consumo: por el tamano del modelo, es esperable que quepa en cualquier GPU de consumo moderna (p. ej. serie RTX 30/40) y probablemente en CPU, aunque no hay datos publicados de latencia en esos entornos.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT (bf16, escenario medido por el autor) y, potencialmente, otros formatos de exportacion de Ultralytics (ONNX, OpenVINO, CoreML), aunque la model card solo documenta el uso via `ultralytics` y el motor TensorRT.
- Latencia y throughput: 0,44 ms por imagen en TensorRT bf16 (batch 1, solo red, sin NMS) sobre RTX 4070 SUPER; ~2271 FPS segun el autor. La precision se midio en PyTorch, no sobre el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| **dronefreak/brackish-yolov8n** | 3,2 M | 98,41 | 83,01 | 0,44 | AGPL-3.0 | Hugging Face (153 descargas, 2 likes) |
| Brackish YOLO11n | no disponible | 98,87 | 83,27 | 0,47 | no disponible | zoo del autor |
| Brackish YOLO26n | no disponible | 98,95 | 83,66 | 0,53 | no disponible | zoo del autor |
| Brackish YOLOv8s | no disponible | 99,3 | 85,65 | 0,79 | no disponible | zoo del autor |
| Brackish YOLOv8m | no disponible | 99,19 | 86,04 | 1,93 | no disponible | zoo del autor |

Dentro de su categoria (modelos ligeros de deteccion subacuatica), YOLOv8n es el mas rapido del zoo (0,44 ms) y el que obtiene la mayor precision (99,51 %), pero el que menor mAP@50 y mAP@50-95 logra de los ocho modelos comparados. Las alternativas de mayor tamano (YOLOv8s/m, YOLO11x) mejoran el mAP a costa de mayor latencia.

## Limitaciones y advertencias
- Sesgos y desequilibrio de clases: `crab` (34,6 %) y `small_fish` (30,4 %) concentran cerca de dos tercios de las cajas anotadas del conjunto de entrenamiento, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son clases raras; la precision en las clases minoritarias se mide sobre muy pocos ejemplos (jellyfish obtiene mAP@50-95 de 69,79 y small_fish de 72,42, frente a 99,16 de starfish).
- Dominio muy restringido: todas las imagenes proceden de una unica camara fija a 9 metros de profundidad en el puente del Limfjord (Dinamarca). La generalizacion a otras camaras, ubicaciones o tipos de agua (salobre frente a marina o dulce) no esta probada.
- Cerca del 15 % de las imagenes no contienen objetos anotados (fotogramas solo de fondo, por diseno del conjunto); esto puede afectar a la calibracion de la confianza en escenas vacias.
- Procedencia en dos saltos: el dataset se convirtio a formato YOLO mediante una exportacion de terceros de Roboflow, no directamente desde la publicacion original de video anotado, y las imagenes se pre-redimensionaron a 1920x1080.
- Riesgo de falsos positivos y perdidas en escenas fuera de distribucion: al ser un modelo de vision y no de lenguaje, no existe riesgo de alucinacion textual, pero si de detecciones erroneas cuando cambian las condiciones de visibilidad, iluminacion o tipo de agua respecto al dominio de entrenamiento.
- Metricas no verificadas: los resultados del model-index tienen `verified: false`; la evaluacion se hizo en PyTorch y la latencia en TensorRT bf16, por lo que la precision sobre el motor desplegado no esta confirmada.
- Licencia restrictiva: el modelo se distribuye bajo AGPL-3.0, lo que impone obligaciones de copyleft en servicios en red; el dataset Brackish es CC BY-SA 4.0 (atribucion y share-alike). Para uso comercial cerrado habria que revisar ambas condiciones.
- El repositorio tiene un tamano declarado de 0,0 GB en los metadatos del Hub, lo que puede indicar que los pesos no estan presentes en el repositorio o que su tamano es despreciable; conviene comprobar la disponibilidad real de `best.pt` antes de integrarlo en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolov8n
- Dataset Brackish Underwater: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics (YOLOv8): https://github.com/ultralytics/ultralytics
- Paper del dataset Brackish (Pedersen et al., CVPR Workshops 2019): Detection of Marine Animals in a New Underwater Dataset with Varying Visibility
