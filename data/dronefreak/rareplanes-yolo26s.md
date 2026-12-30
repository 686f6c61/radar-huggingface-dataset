# dronefreak/rareplanes-yolo26s

## Resumen

RarePlanes YOLO26s es un detector de objetos de la familia YOLO26 de Ultralytics, ajustado (fine-tuned) por el usuario dronefreak sobre el conjunto de datos RarePlanes para la deteccion de aeronaves en imagenes satelitales de alta resolucion. El modelo parte de los pesos preentrenados Ultralytics/YOLO26 y se ha entrenado con el recetario del proyecto DetectionBench, que unifica entrenamiento y evaluacion para comparar distintas familias de detectores sobre el mismo conjunto.

Con aproximadamente 9,99 millones de parametros, el modelo opera sobre recortes (tiles) de 512x512 pixeles de WorldView-3 en RGB con una resolucion de 0,31 a 0,40 metros por pixel. Sobre el split de test alcanza un mAP@50 de 81,8 % y un mAP@50-95 de 63,08 %, con una latencia de red de 0,85 ms (1171 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER, lo que lo situa como una opcion de muy baja latencia dentro de la comparativa del zoo RarePlanes.

Su relevancia actual reside en que ofrece una referencia reproducible y ligera para deteccion de aeronaves en imagenes de teledeteccion, con metricas por clase, matriz de confusion y comparativa abierta frente a RF-DETR y otros modelos YOLO. El modelo se publica bajo licencia AGPL-3.0 y el conjunto de datos subyacente bajo CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de objetos de la familia Ultralytics YOLO26) |
| Parametros totales | 9.991.266 (~10,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagenes de 512x512 px en entrenamiento, inferencia a 640 px) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `best.pt`; el autor reporta latencia con TensorRT bf16) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (dataset RarePlanes: CC BY-SA 4.0) |
| Formato de pesos | PyTorch (`best.pt`); tags del Hub indican safetensors |
| Coste computacional | 22,8 GFLOPs a 640 px |
| Libreria | ultralytics |
| Tarea | object-detection |

## Arquitectura y entrenamiento

El modelo es un YOLO26s de Ultralytics, un detector de objetos de una etapa (single-stage) disenado para inferencia en tiempo real y con soporte de cabeza sin NMS (`nms=False`). Se parte de los pesos preentrenados Ultralytics/YOLO26 y se ajusta sobre el conjunto RarePlanes, compuesto por recortes satelitales WorldView-3 en RGB a 0,31-0,40 m por pixel, con anotaciones de aeronaves en siete clases (transporte/utilidad civil de tamano pequeno, mediano y grande; transporte/utilidad/AWAC militar; bombardero militar; caza/interceptor/ataque militar; y entrenador militar).

El entrenamiento se realizo durante 150 epocas, con batch de 16, imagenes de 640 px, optimizador SGD con learning rate 0,01 y semilla 0. El author indica que `best.pt` contiene los pesos de la ultima epoca, porque el split de validacion tiene solo 5 cajas para tres de las clases militares combinadas, insuficiente para seleccionar la mejor epoca. La evaluacion se realizo con Ultralytics 8.4.153 usando `val` (confianza 0,001, IoU 0,7), y la precision y el recall se reportan en la confianza de mejor F1. La latencia se midio en TensorRT bf16, batch 1, sobre RTX 4070 SUPER, considerando solo la red (sin NMS); la exactitud se midio en PyTorch, no sobre el motor bf16.

## Capacidades

- Deteccion de objetos en imagenes aereas y satelitales: localizacion y clasificacion de aeronaves en siete clases.
- Inferencia en tiempo real: 0,85 ms de latencia de red en TensorRT bf16 y 1171 FPS sobre RTX 4070 SUPER.
- Soporte de cabeza NMS-free (`nms=False`), aunque con menor exactitud (63,93 mAP@50-95 frente a 63,08 con NMS en la configuracion evaluada; consultar la nota del autor).
- Evaluacion reproducible mediante el recetario DetectionBench, con matriz de confusion y metricas por clase.
- Integracion con la libreria Ultralytics (`YOLO(...).predict(...)`) y descarga directa desde Hugging Face Hub.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingues; es un modelo exclusivamente de vision por computador para deteccion.

## Casos de uso

- Monitorizacion de trafico aereo en imagenes satelitales: procesar recortes WorldView-3 de 512x512 px para contar y clasificar aeronaves en aeropuertos y bases aereas, aprovechando la baja latencia (0,85 ms) para lotes grandes.
- Analisis de imagenes de inteligencia (IMINT) en escenarios militares: distinguir entre transporte, bombardero, caza y entrenador con las metricas por clase reportadas, teniendo en cuenta las clases raras.
- Auditoria de flotas y aparcamiento en aerodromos: inventariar aeronaves civiles por tamano (pequeno, mediano, grande) a partir de la salida del detector, con precision y recall de referencia del 79,95 % y 78,06 %.
- Pipeline de teledeteccion a escala regional: desplegar el modelo en lotes sobre mosaicos satelitales, integrandolo con el recetario DetectionBench para evaluar deriva y comparar con otras familias (RF-DETR, YOLOv8, YOLO11).
- Prototipado rapido en borde (edge): usar la variante YOLO26s con solo 10,0 M de parametros y 22,8 GFLOPs en GPUs de consumo para demostraciones y validaciones iniciales de deteccion de aeronaves.
- Benchmarking abierto: servir como linea base reproducible en investigacion de deteccion en teledeteccion, gracias a la comparativa publica del zoo RarePlanes y a la matriz de confusion incluida.
- Control de calidad de datasets: usar el modelo para pre-etiquetar recortes satelitales y revisar manualmente las detecciones de baja confianza, acelerando la anotacion de nuevas imagenes.
- Integracion en plataformas de analitica geoespacial: consumir el modelo desde Ultralytics en Python (descarga via `hf_hub_download`) y exportar detecciones a sistemas SIG para correlacion con coordenadas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de RarePlanes (Ultralytics `val`, conf 0,001, IoU 0,7, a 640 px; precision/recall en confianza de mejor F1). No verificados por el Hub.

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 81,8 |
| mAP@50-95 (%) | 63,08 |
| Precision (%) | 79,95 |
| Recall (%) | 78,06 |
| Parametros | 10,0 M |
| FLOPs | 22,8 B @ 640 px |
| Latencia | 0,85 ms (1171 FPS, TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS) |

Comparativa del zoo RarePlanes (mismo recetario DetectionBench, mismos ajustes de evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Common | Latencia (ms) |
|---|---:|---:|---:|---:|---:|---:|
| RF-DETR Medium | 85,12 | 64,05 | 92,77 | 91,78 | 74,8 | 2,42 |
| RF-DETR Nano | 84,96 | 63,04 | 92,53 | 91,37 | 73,8 | 2,32 |
| RF-DETR Small | 84,48 | 61,02 | 91,12 | 92,57 | 73,9 | 2,38 |
| YOLO26s (este modelo) | 81,8 | 63,08 | 79,95 | 78,06 | 74,2 | 0,85 |
| RF-DETR Large | 80,2 | 62,81 | 92,22 | 92,54 | 75,3 | 3,04 |
| YOLO26m | 75,02 | 62,47 | 76,4 | 73,39 | 75,2 | 1,74 |
| YOLOv8m | 74,53 | 62,21 | 69,03 | 75,81 | 74,6 | 1,94 |
| YOLO26n | 70,84 | 56,47 | 84,88 | 64,33 | 69,9 | 0,53 |
| YOLOv8s | 68,08 | 55,7 | 68,87 | 67,88 | 71,4 | 0,79 |
| YOLOv8n | 65,56 | 52,92 | 81,76 | 59,17 | 69,0 | 0,44 |
| YOLO11n | 62,76 | 50,11 | 79,58 | 60,81 | 68,5 | 0,46 |

Notas del autor sobre la comparativa: "Common" es el mAP@50-95 sobre las 5 clases con mas de 100 cajas de test; la latencia es TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, con YOLO y RF-DETR Nano/Small/Medium a 640 px y RF-DETR Large a 704 px; el NMS de los modelos YOLO no esta incluido y RF-DETR no lo necesita.

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Small Civil Transport/Utility | 94,33 | 76,54 |
| Medium Civil Transport/Utility | 95,35 | 84,48 |
| Large Civil Transport/Utility | 95,59 | 85,11 |
| Military Transport/Utility/AWAC | 87,74 | 74,79 |
| Military Bomber | 66,17 | 22,75 |
| Military Fighter/Interceptor/Attack | 71,52 | 49,9 |
| Military Trainer | 61,93 | 48,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con ~10 M de parametros y 22,8 GFLOPs a 640 px, el modelo es de muy bajo coste y cabe holgadamente en GPU de consumo.
- GPU recomendadas: el autor reporta latencia sobre RTX 4070 SUPER con TensorRT bf16 (0,85 ms por imagen, batch 1, solo red); no se reportan mediciones en A100, H100 ni otras GPU.
- Si cabe en GPU de consumo: si; el modelo es compatible con GPUs de consumo actuales (la RTX 4070 SUPER es el caso reportado) y previsiblemente con modelos inferiores dado su tamano de ~10 M de parametros.
- Opciones de despliegue: Ultralytics (PyTorch) y TensorRT bf16 (usado por el autor para medir latencia); el Hub indica libreria `ultralytics`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de deteccion.
- Latencia y throughput estimados: 0,85 ms por imagen (1171 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Common | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| RF-DETR Medium | 85,12 | 64,05 | 74,8 | 2,42 | no disponible | zoo RarePlanes |
| RF-DETR Nano | 84,96 | 63,04 | 73,8 | 2,32 | no disponible | zoo RarePlanes |
| YOLO26s (este modelo) | 81,8 | 63,08 | 74,2 | 0,85 | AGPL-3.0 | Hugging Face |
| RF-DETR Large | 80,2 | 62,81 | 75,3 | 3,04 | no disponible | zoo RarePlanes |
| YOLO26m | 75,02 | 62,47 | 75,2 | 1,74 | no disponible | zoo RarePlanes |
| YOLOv8m | 74,53 | 62,21 | 74,6 | 1,94 | no disponible | zoo RarePlanes |
| YOLO26n | 70,84 | 56,47 | 69,9 | 0,53 | no disponible | zoo RarePlanes |

En mAP@50-95 sobre las cinco clases comunes, YOLO26s (74,2) queda por debajo de RF-DETR Large (75,3) y de YOLO26m (75,2), y cerca de RF-DETR Medium (74,8); en cambio, es el modelo mas rapido del zoo (0,85 ms frente a 1,74-3,04 ms del resto de variantes medias/grandes). En precision y recall reportados, RF-DETR supera ampliamente a YOLO26s (92,77/91,78 frente a 79,95/78,06), aunque el autor indica que precision/recall siguen la convencion de mejor F1 de cada framework.

## Limitaciones y advertencias

- Clases raras: Bomber (4 cajas de test) y Trainer (10 cajas) representan cada una un septimo del mAP, lo que penaliza la metrica global; el rendimiento en estas clases es bajo (22,75 y 48,0 mAP@50-95 respectivamente). Sobre las cinco clases comunes el modelo puntua 74,2 de mAP@50-95.
- Seleccion de epoca: `best.pt` contiene los pesos de la ultima epoca, no la mejor, porque el split de validacion tiene solo 5 cajas para tres de las clases militares combinadas; no hay garantia de que sea el punto optimo de entrenamiento.
- Dominio de imagenes: entrenado sobre recortes satelitales WorldView-3 RGB de 512x512 px a 0,31-0,40 m por pixel; no se ha probado con fotos de dron ni con otras resoluciones. Las aeronaves en los bordes del recorte aparecen cortadas.
- Posible sobreajuste al split de test: los recortes de entrenamiento y de test provienen de escenas distintas, pero las tiles de demostracion se seleccionaron por sus etiquetas y no por el rendimiento del modelo.
- Licencia AGPL-3.0: impone obligaciones de copyleft en uso de red que pueden afectar a despliegues comerciales; el dataset RarePlanes es CC BY-SA 4.0, por lo que se debe acreditar a los autores del dataset y compartir datos adaptados bajo la misma licencia.
- Dependencia de la version de Ultralytics: los resultados se obtuvieron con Ultralytics 8.4.153, que ejecuta YOLO26 con NMS por defecto; con la cabeza sin NMS (`nms=False`) el mAP@50-95 baja a 63,93, por lo que la exactitud depende de la configuracion de inferencia.
- La latencia reportada excluye el NMS y la exactitud se midio en PyTorch, no sobre el motor bf16 usado para la latencia; no se han verificado de forma independiente las metricas ni la latencia.
- Riesgo de alucinacion y sesgos: aplicable en la medida en que un detector de objetos puede producir falsos positivos y falsos negativos; no se proporcionan analisis de sesgo.
- Idiomas y usos no soportados: el modelo no procesa texto ni mantiene conversaciones; no tiene capacidades de razonamiento, codigo, matematicas ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rareplanes-yolo26s
- Dataset RarePlanes (Hugging Face): https://huggingface.co/datasets/dronefreak/RarePlanes
- Proyecto DetectionBench (GitHub): https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper de YOLO26: arXiv:2606.03748 (Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models)
- Paper de RarePlanes: arXiv:2606.03748 no corresponde; la cita del dataset es Shermeyer et al., WACV 2021, DOI 10.1109/WACV48630.2021.00025
- Recursos del repositorio: `best.pt`, `confusion_matrix_normalized.png`, `assets/demo_banner.mp4`, `assets/demo_banner_poster.jpg` (en la raiz del repositorio del modelo)
