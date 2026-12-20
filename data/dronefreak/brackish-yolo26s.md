# dronefreak/brackish-yolo26s

## Resumen

`dronefreak/brackish-yolo26s` es un modelo de deteccion de objetos derivado de Ultralytics YOLO26s y ajustado (fine-tuning) sobre el conjunto de datos Brackish Underwater, una coleccion de imagenes submarinas con visibilidad variable captadas en aguas salobres. Lo publica el usuario de Hugging Face `dronefreak` y esta pensado para detectar fauna marina (cangrejos, peces, medusas, gambas, peces pequenos y estrellas de mar) en imagenes subacuaticas.

El modelo parte de la arquitectura YOLO26s de Ultralytics (familia presentada en el preprint arXiv:2606.03748) y cuenta con 9.990.492 parametros, con un coste de 22,8 GFLOPs a 640 px. Se distribuye en formato de pesos PyTorch (`best.pt`) y utiliza la libreria `ultralytics` para inferencia y evaluacion. Su relevancia radica en que ofrece un punto de partida ya entrenado para vision submarina, un dominio con pocos modelos publicos y con condiciones de imagen dificiles (turbidez, baja visibilidad, cambios de iluminacion).

El autor reporta metricas muy altas en el split de test del dataset (mAP@50 de 99,1 % y mAP@50-95 de 85,77 %), aunque se trata de resultados no verificados por terceros y obtenidos sobre un unico conjunto de datos de una sola localizacion y camara, por lo que la generalizacion a otros entornos subacuaticos no esta demostrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics, deteccion de objetos en una etapa, end-to-end) |
| Parametros totales | 9.990.492 (aproximadamente 10,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos PyTorch `best.pt`; no se documentan variantes GGUF/ONNX/TensorRT) |
| Idiomas soportados | No disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, safetensors como tag del repo) |

Datos adicionales: coste computacional de 22,8 GFLOPs a 640 px, tarea `object-detection`, libreria `ultralytics`, modelo base `Ultralytics/YOLO26`.

## Arquitectura y entrenamiento

El modelo es un detector de objetos de la familia YOLO26 en su variante "s" (small), una arquitectura de deteccion en una sola etapa que en la version 26 se presenta como un diseno unificado end-to-end en tiempo real. El backbone y la cabeza de deteccion se heredan del checkpoint `Ultralytics/YOLO26` y se reentrenan sobre el dataset Brackish Underwater.

El ajuste fino se realizo con la receta de DetectionBench: 500 epocas, paciencia de 100, batch de 32, resolucion de 640 px, optimizador automatico, learning rate de 0,001 y semilla 0. El conjunto de datos contiene seis clases (crab, fish, jellyfish, shrimp, small_fish y starfish) y presenta un desequilibrio de clases severo: `crab` (34,6 %) y `small_fish` (30,4 %) concentran aproximadamente dos tercios de las cajas anotadas, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son clases minoritarias. Aproximadamente el 15 % de las imagenes no contienen objetos anotados (fotogramas solo de fondo, por diseno del dataset). Las imagenes se redimensionaron a 1920x1080 mediante una exportacion de terceros a Roboflow, por lo que la procedencia de los datos es de dos saltos respecto a la publicacion original del dataset.

## Capacidades

- Deteccion de objetos en imagenes subacuaticas en seis clases: cangrejo, pez, medusa, gamba, pez pequeno y estrella de mar.
- Inferencia en tiempo real gracias al bajo coste computacional (22,8 GFLOPs a 640 px) y al tamano reducido del modelo (aproximadamente 10 M de parametros).
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase mediante la API de Ultralytics (`model.predict`).
- Integracion directa con el ecosistema Ultralytics (entrenamiento, validacion, exportacion a otros formatos si se desea).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento de audio.
- No es un modelo multimodal ni de lenguaje: no tiene capacidades multilingues.

## Casos de uso

- Monitorizacion de fauna marina en acuicultura: el modelo puede procesar fotogramas de camaras subacuaticas fijas para contar y localizar cangrejos, peces y gambas, aprovechando su baja latencia y su entrenamiento especifico en aguas salobres.
- Investigacion en biologia marina: permite anotar automaticamente grandes volumenes de video subacuatico para estudios de biodiversidad, reduciendo el trabajo manual de etiquetado.
- Seguimiento de especies invasoras o indicadoras: la deteccion de clases concretas como medusas o estrellas de mar facilita alertas tempranas en ecosistemas costeros.
- Automatizacion de censos en camaras fijas: al estar entrenado sobre imagenes de una camara fija a 9 metros de profundidad, encaja en despliegues de vigilancia continua con condiciones de visibilidad variable.
- Prototipado rapido en vision por computador: sirve como linea base para proyectos que necesiten deteccion subacuatica y quieran partir de un checkpoint ya ajustado en lugar de entrenar desde cero.
- Educacion y demostraciones: su integracion sencilla con la libreria `ultralytics` y el ejemplo de `quick start` de la model card lo hacen adecuado para talleres y pruebas de concepto.
- Sistemas de robotica submarina (ROV/AUV): el modelo puede embarcarse en plataformas con recursos limitados para deteccion a bordo, dado su reducido numero de parametros.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test del dataset Brackish Underwater (640 px, validacion de Ultralytics con conf 0,001 e IoU 0,7; precision y recall al mejor F1). No verificados por terceros.

| Metrica | Valor |
|---|---|
| mAP@50 | 99,1 % |
| mAP@50-95 | 85,77 % |
| Precision | 99,45 % |
| Recall | 97,83 % |
| Parametros | 10,0 M |
| FLOPs | 22,8 B a 640 px |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| crab | 99,5 | 94,53 |
| fish | 99,44 | 90,17 |
| jellyfish | 97,76 | 75,73 |
| shrimp | 99,5 | 78,22 |
| small_fish | 98,88 | 76,55 |
| starfish | 99,5 | 99,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con aproximadamente 10 M de parametros y 22,8 GFLOPs a 640 px, el modelo es muy ligero y cabe con holgura en cualquier GPU consumer moderna (estimacion orientativa por debajo de 1-2 GB en precision FP32/FP16, sin dato oficial).
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el modelo esta disenado para tiempo real, por lo que tarjetas como RTX 3060, RTX 4090 o incluso GPUs integradas/NPU pueden ejecutarlo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: libreria `ultralytics` (PyTorch), descarga via `huggingface_hub`; exportacion a otros formatos (ONNX, TensorRT, etc.) es posible a traves de Ultralytics, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

El autor incluye una comparativa dentro de la misma familia YOLO entrenada con la misma receta sobre Brackish Underwater (split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLOv8s | 99,3 | 85,65 | 99,36 | 98,53 |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 |
| **YOLO26s (este modelo)** | **99,1** | **85,77** | **99,45** | **97,83** |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 |

En parametros, contexto y licencia: todos los modelos de la familia Ultralytics comparten licencia AGPL-3.0; el contexto no aplica al ser modelos de vision. YOLO26s se situa en un punto intermedio de la familia: mejor precision que las variantes "n" y "m" en mAP@50 y precision, y un rendimiento cercano a YOLOv8s y YOLOv8m con menor coste que las variantes grandes (YOLO11x).

## Limitaciones y advertencias

- Sesgos conocidos: el dataset tiene un desequilibrio de clases severo; las clases minoritarias (`shrimp` 1,46 % y `jellyfish` 1,82 %) se evaluan sobre muy pocos ejemplos, por lo que su rendimiento puede ser menos fiable.
- Riesgo de alucinacion: como todo detector, puede producir falsos positivos o cajas mal localizadas en imagenes con baja visibilidad o condiciones distintas a las de entrenamiento.
- Limitaciones de contexto o idioma: no aplica (modelo de vision). La generalizacion a otras camaras, localizaciones o tipos de agua (marina o dulce frente a salobre) no ha sido probada: todo el material procede de una unica camara fija a 9 metros de profundidad en el puente de Limfjord (Dinamarca).
- Restricciones de licencia: el modelo se publica bajo AGPL-3.0, lo que impone obligaciones de copyleft para uso en red y puede ser restrictivo para productos comerciales cerrados. Ademas, el dataset Brackish tiene licencia CC BY-SA 4.0 (atribucion y share-alike), con las obligaciones que ello conlleva.
- Caveats para produccion: aproximadamente el 15 % de las imagenes son solo de fondo (sin objetos anotados), lo que puede afectar a la calibracion de la confianza; la procedencia de los datos es de dos saltos (exportacion a Roboflow) y las imagenes fueron redimensionadas a 1920x1080 por ese export, lo que puede introducir artefactos. Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolo26s
- Dataset Brackish Underwater: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Preprint de YOLO26 (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Dataset original Brackish (Pedersen et al., CVPR Workshops 2019): referencia en la model card, sin URL directa disponible.
