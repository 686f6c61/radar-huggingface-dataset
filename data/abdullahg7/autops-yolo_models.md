# abdullahg7/AUTOPS-yolo_models

## Resumen

AUTOPS YOLO Models es una coleccion de cuatro checkpoints de deteccion y segmentacion de instancias entrenados para identificar y segmentar seis tipos de danos en carrocerias de vehiculos: abolladuras (dent), rayones (scratch), grietas (crack), rotura de cristal (glass_shatter), faro roto (lamp_broken) y neumatico pinchado (tire_flat). Los modelos estan desarrollados por el usuario de Hugging Face abdullahg7 y constituyen el motor de vision del proyecto AUTOPS, una aplicacion de codigo abierto para evaluacion de danos de automoviles.

Los checkpoints derivan de la familia Ultralytics (YOLOv8s, YOLO11s-seg y YOLO26s-seg) y se han ajustado sobre el dataset CarDD, un conjunto publico de imagenes de danos en vehiculos con anotaciones de cajas y mascaras. La version recomendada, V3.0.8.4.226 (YOLO26s-seg), tiene 10,4 millones de parametros, 34,3 GFLOPs y una ventana de inferencia de 736 px, y supera al mejor modelo del paper original de CarDD (DCN+ ResNet-101) en box AP (62,7 frente a 60,6) y mask AP (57,9 frente a 57,0) sobre el split de test oficial.

Su relevancia practica reside en que ofrece un rendimiento de segmentacion de nivel SOTA en un modelo de 23,3 MB que se entrena e infiere en una GPU de portatil de 4 GB (RTX 3050 Laptop, 14,2 ms por imagen a 736 px), lo que lo hace viable para despliegue en entornos de aseguradoras, talleres o apps moviles sin infraestructura de servidor dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (familia Ultralytics: YOLOv8s, YOLO11s-seg, YOLO26s-seg) |
| Parametros totales | 10,4 M (V3.0.8.4.226); 10,1 M (V2.8.4.226); 11,8 M (V2.8.0.196) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints en .pt; cuantizacion no documentada) |
| Idiomas soportados | en (etiquetas de clase en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch checkpoint (.pt), compatible con Ultralytics 8.0.196 y 8.4.226+ |

## Arquitectura y entrenamiento

Los cuatro checkpoints son redes YOLO de la familia Ultralytics. Las versiones V1.8.0.196 y V2.8.0.196 se basan en YOLOv8s (11,8 M de parametros, 39,9 GFLOPs), la V2.8.4.226 en YOLO11s-seg (10,1 M, 32,9 GFLOPs) y la V3.0.8.4.226 en YOLO26s-seg (10,4 M, 34,3 GFLOPs). Todas incorporan cabeza de segmentacion de instancias salvo V1.8.0.196, que es solo deteccion. El entrenamiento se realizo sobre el dataset CarDD (Wang et al.), con imagenes de danos en carrocerias y anotaciones de cajas y mascaras para seis clases. Las resoluciones de entrada usadas en entrenamiento fueron 1024 px (V1 y V2.8.0.196) y 736 px (V2.8.4.226 y V3.0.8.4.226). La V3.0.8.4.226 se entreno durante 50 epocas a 736 px; las curvas de validacion muestran que el mAP sube hasta aproximadamente la epoca 40 y luego se estabiliza sin caida, lo que indica ausencia de sobreajuste.

No se documentan en la informacion disponible el numero total de tokens o imagenes del dataset, la composicion exacta del split de entrenamiento ni si se aplicaron tecnicas de aumento de datos, destilacion o ajuste fino progresivo. Tampoco se especifica si el entrenamiento partio de pesos preentrenados en COCO o de inicializacion aleatoria. La innovacion tecnica destacable es el uso de YOLO26s-seg, que con 10,4 M de parametros iguala o supera a baselines de dos etapas como Mask R-CNN, Cascade Mask R-CNN, GCNet, HTC y DCN+ ResNet-101 en el test oficial de CarDD.

## Capacidades

- Deteccion de objetos (bounding boxes) de seis clases de dano en vehiculos: dent, scratch, crack, glass_shatter, lamp_broken y tire_flat.
- Segmentacion de instancias (mascaras por objeto) en las versiones V2.8.0.196, V2.8.4.226 y V3.0.8.4.226.
- Deteccion y segmentacion multiobjeto en una misma imagen, con salida por instancia.
- Evaluacion por tamano de objeto (small < 128², medium 128²–256², large > 256²) segun los buckets del paper CarDD.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo de vision por computador.
- Capacidades multilingues: no aplica; las etiquetas de clase estan en ingles y el modelo no procesa texto.
- Capacidad especial: inferencia rapida en GPU de consumo (14,2 ms por imagen a 736 px en RTX 3050 Laptop para V3.0.8.4.226).

## Casos de uso

- Peritaje automatizado en aseguradoras: el modelo segmenta abolladuras, rayones, grietas, cristales rotos, faros y neumaticos en fotos enviadas por el asegurado, y las mascaras permiten estimar area danada por pieza para priorizar la revision humana. La mask AP de 57,9 y la box AP de 62,7 en CarDD lo hacen adecuado como primera pasada de triaje.
- Aplicacion movil de autoevaluacion de danos (el propio proyecto AUTOPS): con 23,3 MB de pesos y 14,2 ms por imagen en una GPU de portatil, el modelo puede ejecutarse en dispositivos de gama media o en un portatil sin GPU dedicada de gama alta, ofreciendo al usuario una estimacion inmediata del dano.
- Gestion de flotas y alquiler de vehiculos: inspeccion automatica de devoluciones comparando las mascaras detectadas antes y despues del alquiler para identificar danos nuevos por clase y localizacion.
- Talleres de chapa y pintura: generacion de presupuestos preliminares a partir de fotos del vehiculo, usando la segmentacion por instancia para contar y localizar cada dano y asignar tarifas por tipo.
- Control de calidad en cadenas de montaje o almacenamiento de vehiculos: deteccion de danos de transporte (crack, glass_shatter, lamp_broken) en imagenes de inspeccion, con la clase crack y glass_shatter especialmente bien resueltas (mask AP 19,3 y 93,6 respectivamente en V3.0.8.4.226).
- Analisis de siniestros en tiempo real en aseguradoras: integracion del checkpoint V3.0.8.4.226 en un pipeline de servidor con Ultralytics 8.4.226+ para procesar lotes de imagenes y devolver cajas y mascaras en formato COCO, facilitando el calculo de AP y la comparacion con anotaciones de peritos.
- Investigacion en vision por computador: uso como baseline rapido y reproducible sobre CarDD, ya que el autor publica resultados detallados de AP por tamano y por clase, curvas PR/F1 y matrices de confusion, lo que permite comparar metodos de segmentacion con un coste computacional bajo.

## Benchmarks y rendimiento

Resultados sobre el split de test oficial de CarDD (374 imagenes, 785 instancias), COCO AP con pycocotools, evaluados a la resolucion de entrenamiento de cada modelo.

### Box AP

| Version | AP | AP50 | AP75 | AP_S | AP_M | AP_L |
|---|---|---|---|---|---|---|
| V2.8.0.196 (YOLOv8s-seg) | 58,3 | 75,2 | 62,4 | 39,1 | 46,4 | 60,2 |
| V2.8.4.226 (YOLO11s-seg) | 59,8 | 75,5 | 63,6 | 36,7 | 53,2 | 64,2 |
| V3.0.8.4.226 (YOLO26s-seg) | 62,7 | 79,5 | 65,6 | 38,9 | 57,2 | 69,5 |

### Mask AP

| Version | AP | AP50 | AP75 | AP_S | AP_M | AP_L |
|---|---|---|---|---|---|---|
| V2.8.0.196 | 55,5 | 74,9 | 55,7 | 34,2 | 44,3 | 58,7 |
| V2.8.4.226 | 54,6 | 73,7 | 54,8 | 31,9 | 48,3 | 59,1 |
| V3.0.8.4.226 | 57,9 | 76,7 | 58,2 | 36,0 | 51,1 | 65,8 |

### Mask AP por clase

| Clase | V2.8.0.196 | V2.8.4.226 | V3.0.8.4.226 |
|---|---|---|---|
| dent | 34,9 | 33,5 | 38,5 |
| scratch | 30,0 | 30,1 | 31,1 |
| crack | 20,5 | 14,4 | 19,3 |
| glass_shatter | 87,9 | 90,6 | 93,6 |
| lamp_broken | 73,0 | 72,0 | 77,2 |
| tire_flat | 86,8 | 87,2 | 88,0 |

### Tamano y velocidad

| Version | Parametros | GFLOPs | Tamano de fichero | Inferencia (RTX 3050 Laptop) |
|---|---|---|---|---|
| V2.8.0.196 | 11,8 M | 39,9 | 23,9 MB | 21,9 ms a 1024 px |
| V2.8.4.226 | 10,1 M | 32,9 | 20,5 MB | 13,6 ms a 736 px |
| V3.0.8.4.226 | 10,4 M | 34,3 | 23,3 MB | 14,2 ms a 736 px |

### Comparativa con el paper CarDD (mismo test set, COCO AP)

| Metodo | Box AP50 | Box AP | Mask AP50 | Mask AP |
|---|---|---|---|---|
| Mask R-CNN | 67,7 | 51,1 | 66,0 | 49,4 |
| Cascade Mask R-CNN | 65,4 | 52,0 | 63,9 | 49,2 |
| GCNet | 69,3 | 52,6 | 67,6 | 50,9 |
| HTC | 68,4 | 53,4 | 65,8 | 50,9 |
| DCN | 69,8 | 54,3 | 68,7 | 52,5 |
| DCN+ (mejor del paper) | 78,8 | 60,6 | 77,7 | 57,0 |
| V2.8.0.196 (YOLOv8s-seg) | 75,2 | 58,3 | 74,9 | 55,5 |
| V3.0.8.4.226 (YOLO26s-seg) | 79,5 | 62,7 | 76,7 | 57,9 |

### Mask AP por tamano de objeto frente a DCN+

| Metodo | AP_S | AP_M | AP_L |
|---|---|---|---|
| DCN+ ResNet-101 | 34,6 | 44,0 | 71,6 |
| V3.0.8.4.226 | 36,0 | 51,1 | 65,8 |

### Mask AP por clase frente a DCN+

| Clase | DCN+ ResNet-101 | V3.0.8.4.226 | Diferencia |
|---|---|---|---|
| dent | 40,5 | 38,5 | −2,0 |
| scratch | 34,3 | 31,1 | −3,2 |
| crack | 16,6 | 19,3 | +2,7 |
| glass_shatter | 89,6 | 93,6 | +4,0 |
| lamp_broken | 70,8 | 77,2 | +6,4 |
| tire_flat | 90,0 | 88,0 | −2,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano (10,4 M de parametros, 23,3 MB de fichero) y resolucion de entrada (736 px), la inferencia cabe holgadamente en cualquier GPU con 4 GB o mas de VRAM.
- GPU recomendadas: RTX 3050 Laptop (medida por el autor: 14,2 ms a 736 px para V3.0.8.4.226), cualquier GPU NVIDIA consumer de los ultimos anos (RTX 3060, RTX 4060, RTX 4090), y GPUs de datacenter (A100, H100) para procesamiento por lotes.
- Cabe en GPU consumer: si, incluida una GPU de portatil de 4 GB. El autor indica que el entrenamiento de V3.0.8.4.226 se realizo en una GPU de portatil de 4 GB.
- Opciones de despliegue: Ultralytics 8.4.226 o superior para V3.0.8.4.226; Ultralytics 8.0.196 para V1.8.0.196 y V2.8.0.196. El formato .pt es directamente cargable con la libreria ultralytics. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni CoreML en la informacion disponible.
- Latencia y throughput estimados: 14,2 ms por imagen a 736 px en RTX 3050 Laptop para V3.0.8.4.226; 13,6 ms para V2.8.4.226; 21,9 ms a 1024 px para V2.8.0.196. El throughput en lote no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (CarDD test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AUTOPS V3.0.8.4.226 (YOLO26s-seg) | 10,4 M | 736 px | Box AP 62,7; Mask AP 57,9 | AGPL-3.0 | Hugging Face |
| AUTOPS V2.8.0.196 (YOLOv8s-seg) | 11,8 M | 1024 px | Box AP 58,3; Mask AP 55,5 | AGPL-3.0 | Hugging Face |
| DCN+ ResNet-101 (paper CarDD) | no disponible | no disponible | Box AP 60,6; Mask AP 57,0 | no disponible | paper |
| Mask R-CNN (ResNet-101, paper CarDD) | no disponible | no disponible | Box AP 51,1; Mask AP 49,4 | no disponible | paper |
| HTC (ResNet-101, paper CarDD) | no disponible | no disponible | Box AP 53,4; Mask AP 50,9 | no disponible | paper |

El modelo V3.0.8.4.226 supera a todos los baselines del paper CarDD en box AP y mask AP globales, con un orden de magnitud menos de parametros que los modelos de dos etapas basados en ResNet-101. Frente a DCN+, gana en objetos pequenos y medianos, en las clases crack, glass_shatter y lamp_broken, y pierde en dent, scratch, tire_flat y mascaras grandes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible. El dataset CarDD puede no representar la distribucion de danos de todos los mercados, tipos de vehiculo o condiciones de iluminacion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; en vision, el riesgo es de falsos positivos o falsos negativos en clases con bajo rendimiento (crack con mask AP 19,3; scratch con 31,1), que pueden llevar a presupuestos o decisiones de peritaje erroneas.
- Limitaciones de contexto o idioma: el modelo no procesa texto; las etiquetas de clase estan solo en ingles. No hay soporte multilingue porque no aplica.
- Restricciones de licencia: AGPL-3.0. El uso comercial es posible, pero obliga a liberar el codigo fuente de las obras derivadas y de los servicios en red que usen el modelo, lo que puede ser incompatible con productos propietarios de aseguradoras o talleres. Conviene revisar la compatibilidad con la licencia de Ultralytics (tambien AGPL-3.0 en su version open source).
- Caveat de seguridad: Hugging Face marca V2.8.0.196/best.pt como "unsafe" porque el checkpoint de Ultralytics 8.0.x usa `getattr` en la cabeza de segmentacion, lo que el escaner de HF interpreta como riesgo de pickle. El autor explica que es un falso positivo, pero la referencia no puede eliminarse sin romper la carga en Ultralytics 8.0.196. Como con cualquier fichero pickle, solo deben cargarse pesos de fuentes de confianza.
- Caveat de version: V3.0.8.4.226 requiere Ultralytics 8.4.226 o superior; V1.8.0.196 y V2.8.0.196 requieren Ultralytics 8.0.196. Cargar un checkpoint con una version incompatible puede fallar.
- Caveat de rendimiento: el rendimiento por clase es desigual; crack y scratch tienen mask AP muy bajas (19,3 y 31,1 en V3.0.8.4.226), por lo que no son fiables para decisiones automaticas sin revision humana. DCN+ supera a V3.0.8.4.226 en mascaras grandes (AP_L 71,6 frente a 65,8).
- Caveat de evaluacion: el test set de CarDD es pequeno (374 imagenes, 785 instancias), por lo que las diferencias de 1-2 puntos de AP pueden no ser estadisticamente significativas.

## Enlaces

- Hugging Face: https://huggingface.co/abdullahg7/AUTOPS-yolo_models
- Repositorio de la aplicacion AUTOPS: https://github.com/AbdullahG7/AUTOPS
- Dataset CarDD: https://cardd-ustc.github.io
- Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
