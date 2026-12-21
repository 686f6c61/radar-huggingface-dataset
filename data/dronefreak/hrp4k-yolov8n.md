# dronefreak/hrp4k-yolov8n

## Resumen

`dronefreak/hrp4k-yolov8n` es un modelo de deteccion de objetos basado en YOLOv8n (variante nano de Ultralytics) afinado por el usuario dronefreak sobre el dataset HRP4K, un conjunto de imagenes de carretera en perspectiva a resolucion 4K (3840x2160) para la deteccion de baches. El modelo resuelve una tarea concreta de vision por computador: localizar baches (clase unica `pothole`) en imagenes de alta resolucion tomadas desde perspectiva de carretera, un escenario con objetos muy pequenos (mediana de unos 61 px de ancho sobre el fotograma nativo) y cajas de aspecto ancho.

El modelo tiene 3.021.443 parametros (aproximadamente 3,2 M) y se distribuye en formato PyTorch (`best.pt`) para la libreria Ultralytics. Su relevancia radica en que forma parte de un zoo comparativo de modelos (RF-DETR, YOLO26, YOLOv8) evaluados con una receta comun (DetectionBench) sobre el mismo split de test, lo que permite comparar familias en igualdad de condiciones. Con 48,58 de mAP@50 y 26,24 de mAP@50-95 en el split de test a 1536 px, es una referencia ligera y de bajo coste computacional para inspeccion de infraestructura viaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de objetos de una etapa, familia Ultralytics YOLOv8) |
| Parametros totales | 3.021.443 (aproximadamente 3,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `best.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, libreria Ultralytics); el repo incluye safetensors segun los tags del Hub |

## Arquitectura y entrenamiento

El modelo es un YOLOv8n, el detector de objetos de una etapa mas pequeno de la familia YOLOv8 de Ultralytics, con backbone y cabeza de deteccion convolucionales. Se parte de los pesos preentrenados de `Ultralytics/YOLOv8` y se afina sobre HRP4K con la receta de DetectionBench. El entrenamiento se realizo durante 150 epocas configuradas (detenido en la epoca 86 por early stopping, paciencia 30), con batch automatico, resolucion de entrada de 1536 px, optimizador AdamW con learning rate 0,001 y semilla 0. No se documenta uso de RLHF, DPO ni tecnicas de alineacion, al tratarse de un modelo de vision supervisado.

El dataset HRP4K presenta particularidades relevantes para interpretar el entrenamiento: el split oficial de entrenamiento referencia 4203 imagenes, pero el archivo liberado solo incluye 2286, por lo que el entrenamiento efectivo uso 2286 imagenes con 2790 cajas; los splits de validacion y test estan completos con 900 imagenes cada uno. Es un dataset de clase unica (`pothole`) y objetivos dispersos (aproximadamente 1,2 cajas por imagen), con cerca de un tercio de imagenes sin bache en cada split (789 de 2286 en train, 300 de 900 en validacion y 300 de 900 en test). Todas las imagenes son de 3840x2160 y la mediana del bache es de unos 61 px de ancho (0,05 % del area de la imagen; el 5 % mas pequeno mide menos de 16 px), con cajas de mediana aproximadamente 2,9 veces mas anchas que altas por la perspectiva de la carretera.

## Capacidades

- Deteccion de objetos de clase unica: localizacion de baches (`pothole`) en imagenes de carretera en perspectiva de alta resolucion.
- Deteccion de objetos pequenos en fotogramas 4K, condicionada a la resolucion de entrada usada en inferencia (a 1536 px el rendimiento es el reportado; a 640 px muchos baches se reducen a pocos pixeles).
- Inferencia en una sola etapa con la libreria Ultralytics (`YOLO(...).predict(...)`), con umbral de confianza configurable.
- Salida de cajas delimitadoras con clase y puntuacion de confianza; no genera texto, descripciones ni atributos adicionales.
- No dispone de tool calling, function calling, razonamiento multi-paso, modo thinking, vision generativa, audio ni capacidades multilingues.
- Integrable en pipelines de vision por computador en Python mediante `huggingface_hub` y `ultralytics`.

## Casos de uso

- Inspeccion automatizada de carreteras: procesar imagenes 4K capturadas por vehiculos de inspeccion o drones para localizar baches y priorizar reparaciones; el modelo esta entrenado especificamente sobre imagenes de carretera en perspectiva a 4K, el escenario de captura habitual de estos sistemas.
- Mantenimiento predictivo de infraestructura viaria: ejecutar el detector sobre lotes de imagenes historicas para construir mapas de deterioro del firme y seguir su evolucion temporal, aprovechando su bajo coste computacional (3,2 M de parametros).
- Triaje en dispositivos de borde: por su tamano reducido, puede desplegarse en GPUs de consumo o hardware embebido para prefiltrar fotogramas con posibles baches antes de un analisis mas costoso.
- Generacion de alertas en tiempo casi real: integrar la inferencia en un pipeline de video de camara a bordo para marcar fotogramas con baches y activar revision humana, ajustando el umbral de confianza segun la tolerancia a falsos positivos.
- Benchmarking y comparativa de detectores: servir como referencia ligera dentro del zoo HRP4K (junto a RF-DETR y YOLO26) para evaluar el compromiso entre precision y coste computacional en deteccion de objetos pequenos.
- Etiquetado asistido y control de calidad de datasets: usar las detecciones como preetiquetado para acelerar la anotacion de nuevas imagenes de carretera, con revision manual posterior.
- Investigacion en deteccion de objetos pequenos en alta resolucion: base reproducible (receta DetectionBench, semilla 0) para estudiar el efecto de la resolucion de entrada en objetivos de pocos pixeles.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de HRP4K a 1536 px, evaluados con `val` de Ultralytics (conf 0,001, IoU 0,7); precision y recall al mejor F1:

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 48,58 |
| mAP@50-95 (%) | 26,24 |
| Precision (%) | 58,0 |
| Recall (%) | 46,58 |
| Parametros | 3,2 M |
| FLOPs | 50,1 B a 1536 px |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| pothole | 48,58 | 26,24 |

Comparativa dentro del zoo HRP4K (misma receta y mismo split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Small | 56,04 | 31,54 | 62,01 | 55,48 |
| RF-DETR Medium | 55,66 | 31,81 | 64,25 | 51,9 |
| RF-DETR Nano | 52,06 | 28,62 | 62,03 | 47,88 |
| YOLO26m | 51,62 | 29,83 | 57,33 | 49,89 |
| YOLO26s | 48,65 | 27,16 | 60,04 | 46,91 |
| YOLOv8n (este modelo) | 48,58 | 26,24 | 58,0 | 46,58 |
| YOLOv8s | 47,59 | 26,71 | 59,81 | 44,3 |
| YOLOv8m | 47,26 | 26,77 | 59,56 | 44,52 |

Los resultados no estan verificados por un tercero (`verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,2 M de parametros el peso en memoria es minimo (unos pocos MB en fp32), aunque la resolucion de entrada (1536 px, o mayor si se escala) domina el consumo de memoria de activaciones.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no se publican requisitos especificos. Por tamano, cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100 (sobradas para esta carga).
- Cabe en GPU de consumo: si; el cuello de botella es la resolucion de entrada, no el numero de parametros.
- Opciones de despliegue: libreria Ultralytics (PyTorch), con exportacion a formatos compatibles de Ultralytics (ONNX, TensorRT, etc. segun la propia libreria); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: no disponibles; los FLOPs reportados son 50,1 B a 1536 px, lo que da una idea del coste relativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (HRP4K) | mAP@50-95 (HRP4K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv8n (este modelo) | 3,2 M | no aplica | 48,58 | 26,24 | AGPL-3.0 | Hugging Face (`dronefreak/hrp4k-yolov8n`) |
| YOLOv8s | no disponible | no aplica | 47,59 | 26,71 | AGPL-3.0 (Ultralytics) | Zoo HRP4K / Ultralytics |
| YOLOv8m | no disponible | no aplica | 47,26 | 26,77 | AGPL-3.0 (Ultralytics) | Zoo HRP4K / Ultralytics |
| YOLO26s | no disponible | no aplica | 48,65 | 27,16 | no disponible | Zoo HRP4K |
| YOLO26m | no disponible | no aplica | 51,62 | 29,83 | no disponible | Zoo HRP4K |
| RF-DETR Nano | no disponible | no aplica | 52,06 | 28,62 | no disponible | Zoo HRP4K |
| RF-DETR Small | no disponible | no aplica | 56,04 | 31,54 | no disponible | Zoo HRP4K |
| RF-DETR Medium | no disponible | no aplica | 55,66 | 31,81 | no disponible | Zoo HRP4K |

En el zoo HRP4K, YOLOv8n queda por debajo de las variantes RF-DETR y de YOLO26m y YOLO26s en mAP@50, pero por encima de YOLOv8s y YOLOv8m, con un coste de parametros mucho menor. Las diferencias de aproximadamente un punto de mAP entre modelos estan dentro del ruido segun el propio autor.

## Limitaciones y advertencias

- Clase unica y dataset limitado: solo detecta `pothole`; no cubre otros tipos de dano viario ni objetos adicionales.
- Split de entrenamiento incompleto: el entrenamiento uso 2286 de las 4203 imagenes referenciadas por el split oficial, lo que puede limitar la generalizacion.
- Objetivos muy pequenos: la mediana del bache es de unos 61 px en 4K (el 5 % mide menos de 16 px); a resoluciones bajas como 640 px el rendimiento cae previsiblemente, y los resultados reportados corresponden a 1536 px.
- Falsos positivos penalizados: cerca de un tercio de las imagenes de test no contienen baches, por lo que un falso positivo sobre asfalto limpio reduce directamente la precision (58,0 %).
- Dominio de camara restringido: las cajas son de perspectiva de carretera (mediana 2,9 veces mas anchas que altas); la generalizacion a otras posiciones de camara (aerea o montada en vehiculo) no esta probada.
- Split de test pequeno: 900 imagenes con 921 cajas; diferencias de aproximadamente un punto de mAP entre modelos son ruido y deben leerse con cautela.
- Licencia AGPL-3.0: impone obligaciones de copyleft en red; el uso comercial en productos propietarios requiere evaluar el cumplimiento o contactar con el titular de los derechos. La licencia de Ultralytics YOLOv8 tambien es AGPL-3.0.
- Resultados no verificados: las metricas del model-index figuran como no verificadas (`verified: false`).
- Sin datos de sesgo, robustez ante condiciones de iluminacion o clima, ni evaluacion en dominios distintos al de HRP4K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hrp4k-yolov8n
- Dataset HRP4K: https://huggingface.co/datasets/dronefreak/HRP4K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper del dataset HRP4K (Scientific Data, 2026): doi 10.1038/s41597-026-07317-w
- Modelo base: https://huggingface.co/Ultralytics/YOLOv8
