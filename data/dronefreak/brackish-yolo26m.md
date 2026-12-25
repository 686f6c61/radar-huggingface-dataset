# dronefreak/brackish-yolo26m

## Resumen

Brackish-yolo26m es un modelo de deteccion de objetos en imagenes subacuaticas desarrollado por el usuario dronefreak, consistente en un ajuste fino del modelo base Ultralytics YOLO26m sobre el conjunto de datos Brackish Underwater. El modelo detecta seis clases de fauna marina presentes en aguas salobres: cangrejo, pez, medusa, gamba, pez pequeno y estrella de mar.

El entrenamiento se ha realizado con el framework DetectionBench sobre imagenes de una camara fija situada a 9 metros de profundidad en el puente de Limfjord (Dinamarca), con una resolucion de 1920x1080 y una ventana de inferencia de 640 px. Con 21,9 millones de parametros y 75,4 GFLOPs, el modelo prioriza la eficiencia computacional frente a variantes mas grandes de la misma familia.

Su relevancia actual radica en que ofrece un punto de partida ligero para tareas de vision artificial marina y vigilancia ecologica en entornos de recursos limitados, con metricas declaradas de mAP@50 del 98,74 % y una latencia de 1,73 ms en TensorRT bf16 sobre una RTX 4070 SUPER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para deteccion de objetos (familia YOLO26, Ultralytics); no se especifica la variante interna |
| Parametros totales | 21,9 M (21.838.332) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | No disponible; se reporta inferencia en bf16 con TensorRT |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 (dataset Brackish bajo CC BY-SA 4.0) |
| Formato de pesos | Safetensors y PyTorch (`best.pt` segun instrucciones de uso) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia YOLO26 de Ultralytics, referencia `Ultralytics/YOLO26`, y se distribuye con el pipeline de deteccion de objetos de la libreria `ultralytics`. El modelo base ha sido ajustado mediante el recetario de DetectionBench sobre el conjunto de datos Brackish Underwater. Los detalles internos de la arquitectura YOLO26 (bloques, mecanismos de atencion o de fusion) no se especifican en la informacion disponible mas alla de la referencia al articulo arXiv:2606.03748.

El ajuste fino se realizo durante 500 epocas con paciencia de 100, tamano de lote 32, resolucion de 640 px con seleccion automatica, tasa de aprendizaje de 0,001 y semilla 0. La evaluacion reportada usa el comando `val` de Ultralytics con confianza 0,001 e IoU 0,7; precision y recall se calculan en el punto de mejor F1. La latencia se midio con TensorRT bf16, lote 1, sobre una RTX 4070 SUPER, considerando solo la red (el modelo no requiere NMS). La exactitud se midio en PyTorch, no en el motor bf16.

## Capacidades

- Deteccion de objetos en imagenes subacuaticas de aguas salobres para seis clases: `crab`, `fish`, `jellyfish`, `shrimp`, `small_fish` y `starfish`.
- Inferencia en tiempo real: 1,73 ms por imagen (579 FPS) en TensorRT bf16 con lote 1 sobre RTX 4070 SUPER.
- Salida directa de cajas delimitadoras sin necesidad de supresion de no maximos (NMS), segun indica la model card.
- Integracion con el ecosistema Ultralytics mediante `YOLO(hf_hub_download(...))` y el metodo `predict`.
- Capacidades de razonamiento, generacion de texto, codigo, matematicas, vision generativa, tool calling o agentes: no disponibles (modelo puramente de deteccion de imagenes).
- Soporte multilingue: no disponible.

## Casos de uso

- Monitorizacion ecologica continua en instalaciones subacuaticas fijas: el modelo puede procesar fotogramas de una camara estatica para contar y clasificar fauna salobre con alta tasa de acierto en las clases mayoritarias (`crab`, `small_fish`) y a velocidad de tiempo real.
- Seguimiento de poblaciones de peces y gambas en acuicultura o estuarios: las detecciones por fotograma permiten construir series temporales de abundancia y tamano relativo de objetos.
- Investigacion marina y estudios de biodiversidad en aguas salobres: como componente de pipelines de analisis de video donde se requiera una linea base afinada respecto a modelos genericos.
- Deteccion de medusas y organismos de bajo ratio en estudios de impacto ambiental: aunque su rendimiento es inferior (mAP@50-95 de 73,13 % para `jellyfish`), el modelo cubre estas clases y puede combinarse con umbrales de confianza ajustados.
- Prototipado rapido en sistemas embebidos o drones subacuaticos con GPU de consumo: el bajo coste computacional permitiria inferencia en tiempo real en plataformas con recursos moderados.
- Automatizacion de inventarios en video archivado: el modelo puede reprocesar grabaciones historicamente almacenadas para generar anotaciones preliminares de deteccion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de Brackish Underwater a 640 px, con `val` de Ultralytics (conf 0,001, IoU 0,7) en PyTorch:

| Metrica | Valor |
|---|---|
| mAP@50 | 98,74 % |
| mAP@50-95 | 85,93 % |
| Precision (mejor F1) | 98,74 % |
| Recall (mejor F1) | 97,32 % |
| Parametros | 21,9 M |
| FLOPs | 75,4 B @ 640 px |
| Latencia | 1,73 ms (579 FPS) en TensorRT bf16, lote 1, RTX 4070 SUPER, solo red |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,5 | 95,53 |
| fish | 99,44 | 89,89 |
| jellyfish | 96,31 | 73,13 |
| shrimp | 99,47 | 79,23 |
| small_fish | 98,21 | 78,42 |
| starfish | 99,5 | 99,4 |

Comparativa dentro del zoo publicado por el autor sobre el mismo conjunto y protocolo:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLOv8s | 99,3 | 85,65 | 99,36 | 98,53 | 0,79 |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 | 1,93 |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 | 0,86 |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 | 0,53 |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 | 4,32 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 | 0,47 |
| YOLO26m (este) | 98,74 | 85,93 | 98,74 | 97,32 | 1,73 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 | 0,44 |

La latencia se midio con TensorRT bf16, lote 1, RTX 4070 SUPER, a 640 px y solo red; no incluye NMS para YOLOv8 y YOLO11. Es importante notar que el modelo comparativo YOLO26s obtiene mejor mAP@50 y menor latencia que el YOLO26m en este conjunto, por lo que conviene validar si la variante media aporta ventajas en el escenario concreto de despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona de forma explicita. Como referencia orientativa, un modelo de deteccion de 21,9 M de parametros en bf16 y a 640 px requiere en la practica unos pocos GB de VRAM (menos de 2 GB para pesos; el pico dependera del tamano de lote y del motor de ejecucion).
- GPU recomendadas: la medicion oficial se realizo sobre una NVIDIA RTX 4070 SUPER con TensorRT bf16. Cualquier GPU consumer moderna (RTX 30/40, Apple Silicon via MPS) deberia ser suficiente para inferencia en tiempo real; la documentacion no recomienda GPUs especificas para entrenamiento.
- Cabe en GPU de consumo: si, el modelo es de tamano medio (21,9 M de parametros) y la latencia reportada (1,73 ms) es compatible con consumer GPU.
- Opciones de despliegue: Ultralytics `YOLO.predict` (PyTorch), exportacion a TensorRT (medicion oficial en bf16), ONNX y otros formatos soportados por Ultralytics. El paquete de los pesos pesa 0,1 GB en el Hub.
- Latencia y throughput: 1,73 ms por imagen (579 FPS) en TensorRT bf16, lote 1, RTX 4070 SUPER, solo red. No se reportan datos de throughput para otros lotes ni otras GPUs.

## Comparativa con modelos similares

Dentro del mismo conjunto Brackish y la misma receta de DetectionBench, el modelo se compara con otras variantes de la familia YOLO. Los datos proceden del zoo del autor:

| Modelo | Params (referencia) | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---|---:|---:|---:|---|
| YOLO26m (este) | 21,9 M | 98,74 | 85,93 | 1,73 | AGPL-3.0 |
| YOLO26s | No disponible | 99,1 | 85,77 | 0,86 | AGPL-3.0 |
| YOLO26n | No disponible | 98,95 | 83,66 | 0,53 | AGPL-3.0 |
| YOLOv8m | No disponible | 99,19 | 86,04 | 1,93 | AGPL-3.0 |
| YOLO11x | No disponible | 98,89 | 86,3 | 4,32 | AGPL-3.0 |

No se dispone de comparativas con modelos de deteccion especializados en entornos subacuaticos ajenos a esta familia en la informacion proporcionada.

## Limitaciones y advertencias

- **Desequilibrio severo de clases**: `crab` (34,6 %) y `small_fish` (30,4 %) representan cerca de dos tercios de las cajas anotadas en entrenamiento, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son muy escasas. La precision en clases minoritarias se mide sobre muy pocos ejemplos.
- **Falta de generalizacion demostrada**: todas las imagenes provienen de una unica camara fija a 9 metros de profundidad en el puente de Limfjord (Dinamarca). No se ha probado en otras camaras, ubicaciones, tipos de agua (salobre frente a marina o dulce) ni condiciones de visibilidad distintas.
- **Procedencia en dos saltos**: el dataset se convirtio a formato YOLO mediante una exportacion de terceros en Roboflow, con imagenes pre-redimensionadas a 1920x1080, en lugar de partir de la version anotada original de video.
- **Fotogramas sin anotaciones**: aproximadamente el 15 % de las imagenes no contienen ningun objeto anotado, por diseno del dataset (variacion de visibilidad), lo que puede afectar a la interpretacion de metricas.
- **Riesgo de alucinacion / falsos positivos**: no se reporta tasa de falsos positivos en fondos complejos ni en escenas ajenas al dominio; el umbral de confianza (recomendado 0,25 en el ejemplo de uso) debe calibrarse en produccion.
- **Limitacion de licencia**: el modelo se distribuye bajo AGPL-3.0, licencia copyleft que impone obligaciones de publicacion del codigo fuente en servicios en red; para uso comercial propietario habria que evaluarlo con asesoria legal. El dataset Brackish esta bajo CC BY-SA 4.0 (atribucion y compartir igual).
- **Metricas no verificadas**: los valores de mAP, precision y recall estan declarados por el autor con `verified: false` en el model-index.
- **Accuracy en PyTorch, latencia en TensorRT**: las metricas de precision se midieron en PyTorch y la latencia en TensorRT bf16, por lo que no hay garantia de que la exactitud se mantenga identica en el motor optimizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolo26m
- Conjunto de datos: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo YOLO26 (arXiv): https://arxiv.org/abs/2606.03748
- Articulo del dataset Brackish (Pedersen et al., CVPR Workshops 2019): https://openaccess.thecvf.com/content_CVPRW_2019/html/CVPPP/Pedersen_Detection_of_Marine_Animals_in_a_New_Underwater_Dataset_with_CVPRW_2019_paper.html (referencia bibliografica citada en la model card; URL inferida, no verificada en la busqueda)
