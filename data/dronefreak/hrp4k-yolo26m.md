# dronefreak/hrp4k-yolo26m

## Resumen

hrp4k-yolo26m es un modelo de deteccion de objetos basado en YOLO26m de Ultralytics, afinado por el usuario dronefreak sobre el conjunto de datos HRP4K para detectar baches (potholes) en imagenes de carretera de muy alta resolucion (3840x2160). El modelo resuelve un problema concreto de inspeccion de infraestructuras: la deteccion de objetos pequenos (mediana de unos 61 px de ancho en fotograma nativo) en imagenes 4K con perspectiva de superficie vial.

Con 21,83 millones de parametros y un coste de 434,3 GFLOPs a 1536 px, se posiciona como un detector de una sola clase, ligero y desplegable en entornos de produccion. Su relevancia actual radica en que forma parte de un zoo de modelos comparados bajo una misma receta de entrenamiento y evaluacion (DetectionBench), lo que permite comparar familias YOLO y RF-DETR con criterios homogeneos.

El modelo se distribuye en formato PyTorch (best.pt) con pesos en safetensors y licencia AGPL-3.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m (Ultralytics YOLO26), detector de objetos de una etapa |
| Parametros totales | 21.830.622 (21,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (best.pt) y safetensors |
| Resolucion de entrenamiento/evaluacion | 1536 px |
| Coste computacional | 434,3 GFLOPs @ 1536 px |
| Clases | 1 (pothole) |
| Libreria | ultralytics |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Ultralytics/YOLO26 en su variante media (m), un detector de objetos de una etapa de la familia YOLO26 descrita en el articulo arXiv:2606.03748 ("Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models"). La arquitectura concreta de la columna vertebral y la cabeza de deteccion no se detalla en la informacion disponible; se conoce el coste de 434,3 GFLOPs a 1536 px y los 21,9 M de parametros.

El entrenamiento se realizo con la receta de DetectionBench: 150 epocas planificadas con parada temprana en la epoca 82 (paciencia 30), batch automatico, resolucion de 1536 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. El conjunto de entrenamiento efectivo es de 2.286 imagenes con 2.790 cajas, debido a que el archivo oficial train.json referencia 4.203 imagenes pero solo se distribuyeron 2.286; las particiones de validacion y test estan completas con 900 imagenes cada una. No se menciona el uso de RLHF, DPO ni tecnicas de refuerzo, algo esperable en un detector de vision.

## Capacidades

- Deteccion de objetos de una sola clase: baches (pothole) en imagenes de carretera de alta resolucion.
- Deteccion de objetos pequenos en fotogramas 4K (mediana de 61 px de ancho, con el 5% mas pequeno por debajo de 16 px).
- Manejo de cajas con perspectiva vial amplia (mediana de relacion ancho/alto de aproximadamente 2,9).
- Inferencia en imagenes individuales mediante la API de Ultralytics (`model.predict`).
- Capacidad de procesar imagenes con o sin objetos (aproximadamente un tercio de las imagenes de cada particion no contienen baches).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision multimodal generativa ni audio.

## Casos de uso

- Inspeccion automatizada de carreteras: el modelo permite procesar imagenes captadas por vehiculos de inspeccion a 4K y localizar baches para priorizar reparaciones, aprovechando su entrenamiento especifico en objetivos pequenos en fotogramas grandes.
- Mantenimiento predictivo de infraestructura vial: integrado en un pipeline que analiza capturas periodicas de la misma via, permite comparar detecciones a lo largo del tiempo y estimar el deterioro.
- Procesamiento por lotes en servidores: con 21,9 M de parametros y 434,3 GFLOPs a 1536 px, puede ejecutarse en GPU de gama media para analizar miles de imagenes de un tramo de carretera en pocas horas.
- Sistemas embebidos en vehiculos de inspeccion: su tamano reducido (repo de 0,1 GB) facilita el despliegue en equipos con recursos limitados, siempre que se respete la resolucion de entrada adecuada.
- Generacion de inventarios geoespaciales de danos: combinando las detecciones con metadatos GPS de las capturas se pueden construir mapas de baches para administraciones publicas.
- Control de calidad de obras y repavimentaciones: permite verificar de forma automatica si una zona reparada sigue presentando detecciones de bache en imagenes posteriores.
- Investigacion en deteccion de objetos pequenos: el modelo y su receta sirven como linea base reproducible en el zoo HRP4K para comparar arquitecturas bajo las mismas condiciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (test split a 1536 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall al mejor F1). Los valores no estan verificados (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 51,62 |
| mAP@50-95 (%) | 29,83 |
| Precision (%) | 57,33 |
| Recall (%) | 49,89 |

Resultados por clase (unica clase: pothole):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pothole | 51,62 | 29,83 |

Comparativa dentro del zoo HRP4K (misma receta DetectionBench, test split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Small | 56,04 | 31,54 | 62,01 | 55,48 |
| RF-DETR Medium | 55,66 | 31,81 | 64,25 | 51,90 |
| RF-DETR Nano | 52,06 | 28,62 | 62,03 | 47,88 |
| **YOLO26m** | **51,62** | **29,83** | **57,33** | **49,89** |
| YOLO26s | 48,65 | 27,16 | 60,04 | 46,91 |
| YOLOv8n | 48,58 | 26,24 | 58,00 | 46,58 |
| YOLOv8s | 47,59 | 26,71 | 59,81 | 44,30 |
| YOLOv8m | 47,26 | 26,77 | 59,56 | 44,52 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 21,9 M de parametros en precision completa (FP32) los pesos ocupan aproximadamente 87 MB, por lo que la mayor parte del consumo de VRAM proviene de las activaciones a 1536 px, que no se cuantifican en la informacion disponible.
- GPU recomendadas: no se especifican en la model card. Por el coste de 434,3 GFLOPs a 1536 px, el modelo es adecuado para GPU de gama media y alta (por ejemplo, RTX 4090, A100, H100) en escenarios de procesamiento por lotes.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna con al menos unos pocos GB de VRAM, aunque no se aportan cifras concretas de consumo.
- Opciones de despliegue: la libreria oficial es Ultralytics (`ultralytics`), con carga mediante `hf_hub_download` y `YOLO(...)`. No se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo HRP4K (misma receta y evaluacion) y con el modelo base:

| Modelo | Parametros | Contexto | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hrp4k-yolo26m (este) | 21,9 M | no aplica | 51,62 | 29,83 | AGPL-3.0 | Hugging Face |
| RF-DETR Small | no disponible | no aplica | 56,04 | 31,54 | no disponible | zoo HRP4K |
| RF-DETR Medium | no disponible | no aplica | 55,66 | 31,81 | no disponible | zoo HRP4K |
| RF-DETR Nano | no disponible | no aplica | 52,06 | 28,62 | no disponible | zoo HRP4K |
| YOLO26s | no disponible | no aplica | 48,65 | 27,16 | no disponible | zoo HRP4K |
| YOLOv8m | no disponible | no aplica | 47,26 | 26,77 | no disponible | zoo HRP4K |

En mAP@50, hrp4k-yolo26m queda por debajo de las tres variantes de RF-DETR (Nano, Small y Medium) y por encima de YOLO26s y de las variantes de YOLOv8 evaluadas. En mAP@50-95 supera a RF-DETR Nano y a YOLO26s, pero queda por debajo de RF-DETR Small y Medium.

## Limitaciones y advertencias

- Conjunto de entrenamiento incompleto: el train.json oficial referencia 4.203 imagenes, pero solo se distribuyeron 2.286, por lo que el modelo se entreno con menos datos de los previstos originalmente.
- Clase unica y objetivos dispersos: solo detecta baches, con aproximadamente 1,2 cajas por imagen; alrededor de un tercio de las imagenes de cada particion no contienen ningun bache (789 de 2.286 en train, 300 de 900 en validacion, 300 de 900 en test), lo que penaliza la precision por falsos positivos en carreteras limpias.
- Sensibilidad a la resolucion: las imagenes son 3840x2160 y la mediana del bache es de unos 61 px (0,05% del area); a 640 px la mayoria de baches se reducen a unos pocos pixeles, por lo que el rendimiento depende criticamente de la resolucion de entrada.
- Cajas de perspectiva vial: la mediana de relacion ancho/alto es de aproximadamente 2,9; la generalizacion a otras posiciones de camara (aerea o montada en vehiculo) no ha sido probada.
- Test split pequeno: 900 imagenes con 921 cajas; diferencias de aproximadamente un punto de mAP entre modelos estan dentro del ruido y deben interpretarse con cautela.
- Riesgo de alucinacion: como detector de objetos, el riesgo se traduce en falsos positivos y falsos negativos, especialmente en imagenes sin baches.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso comercial y distribucion de obras derivadas; conviene revisar el cumplimiento antes de integrarlo en productos propietarios.
- Sesgos conocidos: no se documentan sesgos especificos mas alla de los derivados de la distribucion del conjunto HRP4K (perspectiva, iluminacion y tipo de via del dataset).
- Caveats para produccion: los resultados de benchmarks no estan verificados por un tercero (`verified: false`) y no se aportan datos de latencia ni de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hrp4k-yolo26m
- Dataset HRP4K: https://huggingface.co/datasets/dronefreak/HRP4K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Articulo YOLO26 (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Articulo del dataset HRP4K (Scientific Data, 2026): doi:10.1038/s41597-026-07317-w
