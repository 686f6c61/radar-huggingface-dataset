# dronefreak/brackish-yolo26m

## Resumen

Brackish-YOLO26m es un modelo de deteccion de objetos basado en la arquitectura YOLO26m de Ultralytics, afinado por el usuario dronefreak sobre el conjunto de datos Brackish Underwater, un dataset de imagenes subacuaticas capturadas en aguas salobres. El modelo detecta seis clases de fauna marina: cangrejo, pez, medusa, gamba, pez pequeno y estrella de mar, y esta pensado para aplicaciones de vision por computador en biologia marina y monitorizacion de ecosistemas acuaticos.

Con 21,8 millones de parametros y un coste computacional de 75,4 GFLOPs a 640 px, el modelo reporta un mAP@50 del 98,74 % y un mAP@50-95 del 85,93 % en el split de test del dataset Brackish. Se distribuye en formato PyTorch (`.pt`) compatible con la libreria Ultralytics y se publica bajo licencia AGPL-3.0. Su relevancia radica en ofrecer un punto de partida afinado y reproducible para deteccion subacuatica, aunque su generalizacion fuera del entorno de captura original no ha sido validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m (Ultralytics YOLO26, deteccion de objetos) |
| Parametros totales | 21.838.332 (21,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), safetensors en el repo |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Ultralytics YOLO26m, un detector de objetos de una etapa disenado para inferencia en tiempo real de extremo a extremo. La arquitectura sigue el paradigma YOLO (backbone CNN, cuello de agregacion de caracteristicas y cabeza de deteccion) con las mejoras introducidas en la generacion YOLO26 descrita en el preprint arXiv:2606.03748. El modelo base cuenta con 21,9 M de parametros y 75,4 GFLOPs a una resolucion de entrada de 640 px.

El entrenamiento se realizo con el framework DetectionBench sobre el dataset Brackish Underwater durante 500 epocas con paciencia de 100, tamano de batch 32, resolucion de 640 px, learning rate de 0,001 y semilla 0. El dataset fue convertido a formato YOLO mediante una exportacion de terceros (Roboflow), con imagenes pre-redimensionadas a 1920x1080. No se documenta en la informacion disponible el uso de tecnicas de aumento de datos, funciones de perdida especificas ni procesos de ajuste fino adicionales mas alla de los hiperparametros indicados.

## Capacidades

- Deteccion de objetos en imagenes subacuaticas de aguas salobres para seis clases: `crab`, `fish`, `jellyfish`, `shrimp`, `small_fish` y `starfish`.
- Inferencia en tiempo real gracias a la arquitectura YOLO26m y su coste de 75,4 GFLOPs a 640 px.
- Prediccion con umbral de confianza configurable (`conf`) y visualizacion de resultados mediante la API de Ultralytics.
- Integracion directa con el ecosistema Ultralytics (`YOLO`, `model.predict`, `results[0].show()`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas o multimodales de texto.
- No se documentan capacidades de segmentacion, clasificacion ni estimacion de pose en la informacion disponible.

## Casos de uso

- Monitorizacion de fauna marina en aguas salobres: el modelo puede procesar imagenes o fotogramas de camaras subacuaticas fijas para contar e identificar cangrejos, peces, medusas, gambas y estrellas de mar, aprovechando su mAP@50 del 98,74 % en el dominio de entrenamiento.
- Seguimiento de poblaciones en estudios de biologia marina: permite automatizar el conteo de individuos por clase en grabaciones de camaras submarinas, reduciendo la anotacion manual en investigaciones ecologicas.
- Vigilancia ambiental en infraestructuras costeras: con 75,4 GFLOPs a 640 px, el modelo es adecuado para desplegarse en sistemas de vision embebidos junto a puentes, presas o instalaciones portuarias que monitoricen la presencia de especies.
- Acuicultura y control de viveros: la deteccion de gambas y peces pequenos puede integrarse en pipelines de control de calidad o seguimiento de biomasa en instalaciones acuicolas de agua salobre.
- Procesamiento por lotes de archivos de video: la API de Ultralytics permite recorrer videos fotograma a fotograma para generar inventarios de detecciones por clase y marca temporal.
- Base para fine-tuning adicional: al estar construido sobre YOLO26m y distribuido en formato `.pt`, sirve como punto de partida para reentrenar sobre nuevos emplazamientos o especies con DetectionBench.
- Educacion y prototipado en vision por computador: su integracion en una sola linea con `huggingface_hub` y `ultralytics` lo hace util para demostraciones y proyectos academicos de deteccion subacuatica.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test del dataset Brackish Underwater (640 px, validacion de Ultralytics con conf 0,001 e IoU 0,7; precision y recall al mejor F1):

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 98,74 |
| mAP@50-95 (%) | 85,93 |
| Precision (%) | 98,74 |
| Recall (%) | 97,32 |
| Parametros | 21,9 M |
| FLOPs | 75,4 B @ 640 px |

Comparativa del zoo Brackish Underwater declarada por el autor (mismo recipe de DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLOv8s | 99,3 | 85,65 | 99,36 | 98,53 |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 |
| YOLO26m (este modelo) | 98,74 | 85,93 | 98,74 | 97,32 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 |

Resultados por clase del modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,5 | 95,53 |
| fish | 99,44 | 89,89 |
| jellyfish | 96,31 | 73,13 |
| shrimp | 99,47 | 79,23 |
| small_fish | 98,21 | 78,42 |
| starfish | 99,5 | 99,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 21,9 M de parametros y 75,4 GFLOPs a 640 px, el modelo es ligero y cabe holgadamente en GPUs de consumo (una estimacion razonable en FP32 ronda 1-2 GB incluyendo buffers de activacion, aunque el autor no publica cifras).
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) deberia ejecutarlo con holgura, y tambien GPUs de datacenter como A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPUs NVIDIA consumer con al menos 4 GB de VRAM, aunque no se aportan mediciones del autor.
- Opciones de despliegue: Ultralytics (`YOLO(...).predict(...)`), exportacion a otros formatos soportados por Ultralytics (ONNX, TensorRT, etc., segun la libreria) y ejecucion en CPU o GPU via PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (Brackish) | mAP@50-95 (Brackish) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO26m (este modelo) | 21,9 M | no aplica | 98,74 | 85,93 | AGPL-3.0 | Hugging Face |
| YOLOv8m | no disponible en la informacion | no aplica | 99,19 | 86,04 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| YOLO11x | no disponible en la informacion | no aplica | 98,89 | 86,3 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| YOLO26s | no disponible en la informacion | no aplica | 99,1 | 85,77 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |

En el zoo Brackish, YOLO26m ocupa una posicion intermedia: su mAP@50 (98,74) es el mas bajo de la tabla, mientras que su mAP@50-95 (85,93) queda por detras de YOLO11x (86,3) y YOLOv8m (86,04), pero por delante de YOLO26s, YOLO26n, YOLO11n y YOLOv8n. Los datos de parametros de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases: `crab` (34,6 %) y `small_fish` (30,4 %) concentran aproximadamente dos tercios de las cajas anotadas en entrenamiento, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son clases raras; la precision en clases minoritarias se mide sobre muy pocos ejemplos.
- Aproximadamente el 15 % de las imagenes no contienen objetos anotados (fotogramas solo de fondo, por diseno del dataset), lo que puede afectar a la calibracion de falsos positivos en escenarios reales.
- Captura en una unica localizacion y con una unica camara: todo el material procede de una camara fija a 9 metros de profundidad en el puente de Limfjord (Dinamarca); la generalizacion a otras camaras, ubicaciones o tipos de agua (salobre frente a marina o dulce) no ha sido probada.
- Procedencia en dos saltos: el dataset se convirtio a formato YOLO mediante una exportacion de terceros (Roboflow) y las imagenes fueron pre-redimensionadas a 1920x1080, lo que puede introducir artefactos o perdida de informacion respecto a la publicacion original.
- Licencia AGPL-3.0: el uso comercial del modelo implica obligaciones de copyleft; ademas, el dataset Brackish se distribuye bajo CC BY-SA 4.0 (atribucion y share-alike), con las obligaciones que ello conlleva.
- Riesgo de alucinacion y falsos positivos en dominios no vistos: los resultados de benchmark corresponden al split de test del propio dataset y no estan verificados de forma independiente (`verified: false` en el model-index).
- El modelo no dispone de capacidades linguisticas, de razonamiento ni multimodales mas alla de la deteccion de objetos; no debe emplearse para tareas distintas de la vision por computador.
- No se documentan cuantizaciones oficiales ni requisitos de hardware medidos, por lo que el despliegue en produccion requiere validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolo26m
- Dataset Brackish Underwater: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Preprint YOLO26: https://arxiv.org/abs/2606.03748
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper del dataset Brackish (CVPR Workshops 2019): Pedersen, Haurum, Gade, Moeslund y Madsen, "Detection of Marine Animals in a New Underwater Dataset with Varying Visibility"
