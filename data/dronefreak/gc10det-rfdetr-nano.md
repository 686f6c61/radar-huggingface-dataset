# dronefreak/gc10det-rfdetr-nano

## Resumen

GC10-DET RF-DETR Nano es un modelo de deteccion de objetos ajustado por el usuario dronefreak sobre la arquitectura RF-DETR (Real-Time Detection Transformer) de Roboflow. El fine-tuning se ha realizado sobre el conjunto de datos GC10-DET, un benchmark de deteccion de defectos superficiales en acero laminado en frio, con imagenes industriales en escala de grises y diez clases de defectos. El modelo resuelve el problema del control de calidad automatizado en lineas de produccion metalurgica, sustituyendo inspecciones visuales manuales por deteccion en tiempo real. Su relevancia actual reside en que combina una arquitectura transformer de deteccion con una latencia muy baja (1,20 ms por imagen en una RTX 4070 SUPER con TensorRT bf16), lo que lo hace apto para despliegues de inspeccion en linea.

El modelo deriva de Roboflow/rf-detr-nano y se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y compatible con la libreria `rfdetr`. Tiene aproximadamente 30,5 millones de parametros. El repositorio ocupa 0,2 GB y las metricas oficiales reportan un mAP@50 de 70,17 % y un mAP@50-95 de 38,06 % sobre el split de test definido por el autor.

Es importante destacar que el conjunto GC10-DET cuenta con solo 1.840 imagenes de entrenamiento y un fuerte desequilibrio de clases, lo que limita la generalizacion y hace que las metricas por clase en las categorias mas raras deban interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer) |
| Parametros totales | 30,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint en `.pth` para la libreria rfdetr) |

## Arquitectura y entrenamiento

RF-DETR es un detector basado en transformer (DETR-like) que emplea un backbone derivado de DINOv2 y un decoder de deteccion sin necesidad de NMS. La variante Nano tiene 30,5 millones de parametros y procesa imagenes a 384 px. El modelo se ha ajustado partiendo de los pesos de Roboflow/rf-detr-nano mediante el pipeline DetectionBench.

El ajuste fino se realizo durante 180 epocas configuradas, deteniendose en la epoca 75 por early stopping (paciencia de 25), con batch de 7 imagenes a 384 px, optimizador AdamW con tasa de aprendizaje 0,0001 y semilla 42. No se indica si hubo RLHF/DPO (no aplica a un detector). El conjunto de datos GC10-DET no dispone de particion oficial en el articulo original, por lo que DetectionBench genera una particion determinista con semilla del 80/10/10 sobre la lista de imagenes ordenada y barajada.

## Capacidades

- Deteccion de objetos en imagenes industriales con diez clases de defectos superficiales en acero laminado: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.
- Inferencia en tiempo real con 1,20 ms de latencia y 830 FPS en condiciones de hardware especificas (TensorRT bf16, batch 1, RTX 4070 SUPER).
- No requiere Non-Maximum Suppression (NMS) gracias a la arquitectura DETR.
- Soporte de umbral de confianza configurable en la inferencia (`threshold=0.25` en el ejemplo).
- Procesamiento de imagenes en escala de grises de tipo line-scan industrial.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, audio ni tool calling, al ser un detector de objetos puro.
- No dispone de soporte multilingue por no procesar texto.
- No dispone de modo thinking ni capacidades de agentes.

## Casos de uso

- Inspeccion en linea de produccion siderurgica: el modelo detecta defectos superficiales en tiempo real sobre imagenes line-scan de acero laminado, con 830 FPS que permiten procesar varias camaras en paralelo sin cuello de botella.
- Control de calidad automatizado en fabricas: integracion en sistemas MES para clasificar y rechazar bobinas defectuosas antes del envio, con umbral ajustable segun tolerancia de defectos por cliente.
- Auditoria de lotes historicos: procesamiento por lotes de archivos de imagenes de inspeccion para identificar patrones de defectos y generar informes de trazabilidad.
- Sistemas de vision embebidos en linea de montaje: despliegue en GPU de gama media o edge (RTX 4070 SUPER o equivalente) junto a camaras industriales para inspeccion continua de superficies metalicas.
- Deteccion de defectos en prototipos de I+D metalurgica: evaluacion rapida de nuevas aleaciones o procesos antes de validacion a gran escala, gracias a la baja latencia y al reducido tamano del modelo (30,5 M de parametros).
- Generacion de datos etiquetados asistida: uso de las detecciones del modelo como pre-etiquetado para acelerar la anotacion humana en nuevos conjuntos de imagenes industriales del mismo dominio.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de GC10-DET a 384 px, medidos con Supervision mAP. Precision y recall calculados en la confianza que maximiza F1 (IoU 0,5). Los datos no estan verificados (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@50 | 70,17 % |
| mAP@50-95 | 38,06 % |
| Precision | 77,08 % |
| Recall | 71,04 % |
| Parametros | 30,5 M |
| Latencia | 1,20 ms (830 FPS, TensorRT bf16, batch 1, RTX 4070 SUPER, solo red) |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 17,32 | 10,90 |
| crescent_gap | 92,39 | 61,81 |
| inclusion | 50,13 | 11,40 |
| oil_spot | 55,59 | 22,62 |
| punching_hole | 90,98 | 47,98 |
| rolled_pit | 50,00 | 30,00 |
| silk_spot | 66,84 | 31,89 |
| waist_folding | 92,57 | 62,19 |
| water_spot | 86,60 | 54,29 |
| welding_line | 99,31 | 47,52 |

Comparativa dentro del zoo GC10-DET del mismo autor (DetectionBench, mismo split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,50 | 67,99 | 0,53 |
| YOLO26m | 73,97 | 36,94 | 75,70 | 68,19 | 1,73 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,80 | 0,79 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| YOLOv8m | 71,88 | 38,80 | 69,77 | 70,84 | 1,94 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,20 |

Nota: las latencias son TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px respectivamente. La NMS de YOLOv8 y YOLO11 no esta incluida. La precision/recall de cada framework sigue su convencion de mejor F1, por lo que la comparativa entre familias debe hacerse principalmente por mAP. La precision del modelo se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- El modelo tiene 30,5 M de parametros y un repositorio de 0,2 GB, por lo que cabe ampliamente en cualquier GPU consumer.
- Latencia medida: 1,20 ms por imagen (830 FPS) en una NVIDIA RTX 4070 SUPER con TensorRT bf16, batch 1, solo red.
- GPU recomendadas por el autor: RTX 4070 SUPER para las cifras publicadas. Al ser un modelo pequeno, es probable que funcione en GPUs inferiores (RTX 3060, RTX 4060, T4), aunque no se han publicado mediciones concretas para esas tarjetas.
- Cabe en GPU consumer sin problema; no se dispone de datos de VRAM exactos, pero el tamano del checkpoint (0,2 GB) sugiere requisitos de memoria muy reducidos.
- Opciones de despliegue: libreria oficial `rfdetr` (PyTorch), con conversion posible a TensorRT (formato usado en las mediciones de latencia). No se mencionan exportaciones a ONNX, OpenVINO, llama.cpp ni Ollama.
- Throughput: 830 FPS en RTX 4070 SUPER con TensorRT bf16, batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (GC10-DET) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Nano (este) | 30,5 M | no aplica | 70,17 | Apache 2.0 | Hugging Face (dronefreak/gc10det-rfdetr-nano) |
| RF-DETR Small | no disponible | no aplica | 76,07 | no disponible | zoo DetectionBench del autor |
| YOLO26n | no disponible | no aplica | 74,25 | no disponible | zoo DetectionBench del autor |
| YOLOv8n | no disponible | no aplica | 73,25 | no disponible | zoo DetectionBench del autor |

Alternativas de la misma categoria: dentro del zoo GC10-DET destacan RF-DETR Small (76,07 mAP@50, 1,64 ms), YOLO26n (74,25 mAP@50, 0,53 ms) y YOLOv8n (73,25 mAP@50, 0,44 ms). RF-DETR Nano se situa en el ultimo puesto por mAP@50 dentro del zoo, pero con menor latencia que RF-DETR Small y Medium, y sin necesidad de NMS. Los datos de parametros y licencia de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Particularizacion de dominio: el modelo se ha entrenado exclusivamente con imagenes industriales en escala de grises de acero laminado (GC10-DET). No se garantiza su rendimiento en escenas naturales, exteriores ni otros dominios visuales, y el autor advierte que los resultados no indican como se comportarian en deteccion de escenas naturales.
- Split no oficial: GC10-DET no define particion oficial, y DetectionBench crea una particion determinista 80/10/10. Los resultados no son directamente comparables con articulos que usen otra particion.
- Dataset pequeno: solo 1.840 imagenes de entrenamiento (2.300 totales) en 10 clases, lo que hace que las metricas absolutas sean sensibles al split concreto y las clases raras sean ruidosas.
- Desequilibrio severo de clases: `silk_spot` representa el 24,8 % de las cajas, mientras que `crease` solo tiene 74 instancias (2,1 %). La puntuacion de `crease` (17,32 mAP@50 / 10,90 mAP@50-95) debe interpretarse con cautela por el escaso numero de ejemplos.
- Densidad baja de objetos: 1,55 instancias por imagen de media (mediana 1, maximo 11), con cajas grandes (mediana 3,48 % del area de imagen). No es un modelo entrenado para deteccion de objetos pequenos ni para escenas densas.
- Riesgo de falsos positivos y negativos en defectos poco representados: el umbral de confianza por defecto del ejemplo es 0,25, pero para aplicaciones criticas de calidad conviene calibrarlo segun la tolerancia del proceso.
- Metricas no verificadas: los resultados del model-index estan marcados como `verified: false`; la precision y el recall se calculan en el umbral que maximiza F1 y la precision se midio en PyTorch, no sobre el motor bf16.
- Licencia Apache 2.0: permite uso comercial, pero es necesario cumplir las condiciones de atribucion y no se ofrecen garantias.
- Sesgos y alucinacion: al ser un detector de objetos no aplica el concepto de alucinacion generativa, pero si puede producir detecciones erroneas (falsos positivos) en superficies con texturas similares a defectos.
- Ausencia de datos de idioma, cuantizacion y VRAM exacta: estos campos se indican como no disponibles y no se han inventado.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/gc10det-rfdetr-nano
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Articulo DINOv2: https://arxiv.org/abs/2304.07193
- Modelo base Roboflow/rf-detr-nano: https://huggingface.co/Roboflow/rf-detr-nano
- Dataset original GC10-DET (articulo Lv et al., 2020): https://doi.org/10.3390/s20061562
