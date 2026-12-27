# abdullahg7/AUTOPS-yolo_models

## Resumen
AUTOPS YOLO Models es una coleccion de cuatro checkpoints de segmentacion de instancias basados en la familia YOLO (Ultralytics) y ajustados sobre el dataset CarDD para detectar y segmentar seis tipos de danos en carroceria de automoviles: abolladura (dent), rayadura (scratch), grieta (crack), rotura de cristal (glass_shatter), faro roto (lamp_broken) y neumatico desinflado (tire_flat). El autor es abdullahg7 y los pesos alimentan la aplicacion AUTOPS, orientada a la inspeccion de danos para el sector asegurador.

La version recomendada es V3.0.8.4.226, basada en YOLO26s-seg, con 10,4 millones de parametros, 34,3 GFLOPs y un fichero de 23,3 MB. Sobre el split oficial de test de CarDD (374 imagenes, 785 instancias) obtiene 62,7 de box AP y 57,9 de mask AP en metrica COCO (IoU 0,50-0,95), superando al mejor modelo del paper original de CarDD (DCN+ ResNet-101, con 60,6 y 57,0 respectivamente) con una fraccion minima del coste computacional: se entrena y ejecuta en una GPU de portatil de 4 GB.

El interes practico reside en que traslada un problema de vision por computador de nivel investigacion a hardware de consumo, con inferencia en torno a 14 ms a 736 px sobre una RTX 3050 Laptop. La licencia es AGPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de deteccion y segmentacion de instancias de una etapa, familia YOLO (Ultralytics); la version recomendada es YOLO26s-seg; tambien hay checkpoints YOLOv8s y YOLO11s-seg |
| Parametros totales | 10,4 M en V3.0.8.4.226 (10,1 M en V2.8.4.226; 11,8 M en V2.8.0.196) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica: modelo de vision, no de lenguaje; se evalua a resolucion de entrada de 736 px (V2/V3) o 1024 px (V1/V2) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en formato PyTorch `.pt` sin cuantizar) |
| Idiomas soportados | No aplica como modelo de vision; la documentacion y las etiquetas de clase estan en ingles (`en`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Checkpoints de Ultralytics en PyTorch (`.pt`), organizados por version en subcarpetas `V<modelo>.<ultralytics_version>/best.pt` |

## Arquitectura y entrenamiento
Los cuatro checkpoints derivan del repositorio `ultralytics/ultralytics`. V1.8.0.196 y V2.8.0.196 son YOLOv8s (el primero solo deteccion, el segundo con cabeza de segmentacion), V2.8.4.226 es YOLO11s-seg y V3.0.8.4.226 es YOLO26s-seg. Todos parten de pesos preentrenados de Ultralytics y se ajustan con fines generales sobre el dataset CarDD (deteccion de danos de coche, USTC), con seis clases de dano. Los tamanos de entrenamiento son 1024 px para las versiones V1 y V2 basadas en YOLOv8s y 736 px para YOLO11s-seg y YOLO26s-seg. No se documentan el numero de tokens (no aplica) ni la composicion detallada del dataset, ni el uso de tecnicas de refuerzo (RLHF/DPO, no aplicables en vision). La cabeza de segmentacion genera mascaras por instancia ademas de cajas.

El autor reporta un experimento negativo: entrenamiento multi-escala (`multi_scale=0.5`, redimensionado aleatorio por lote entre 352 y 1120 px alrededor de 736 px) en Google Colab con NVIDIA L4 durante 50 epocas, que empeoro todos los agregados (box AP 60,7 frente a 62,7; mask AP 56,8 frente a 57,9) y no se publico. Tambien documenta que el checkpoint V2.8.0.196 es marcado como "unsafe" por Hugging Face porque la cabeza de segmentacion de Ultralytics 8.0.x serializa una referencia a `Detect.forward` mediante `getattr`, que el escaner de la plataforma considera arriesgado; la referencia no puede eliminarse sin romper la carga en Ultralytics 8.0.196. Con V3.0.8.4.226 se necesita Ultralytics 8.4.226 o superior; con V1.8.0.196 y V2.8.0.196, Ultralytics 8.0.196.

## Capacidades
- Deteccion de objetos y segmentacion de instancias en imagenes de vehiculos, con seis clases de dano: dent, scratch, crack, glass_shatter, lamp_broken y tire_flat.
- Salida simultanea de cajas delimitadoras y mascaras por instancia con puntuaciones de confianza, evaluables con `pycocotools`.
- Evaluacion por tamano de objeto: pequenos (<128²), medianos (128²-256²) y grandes (>256²).
- Inferencia de baja latencia apta para pipelines de inspeccion de imagenes en tiempo casi real.
- Exportacion a formatos de despliegue que soporte Ultralytics (no documentada en la model card; requiere validacion del autor).
- No dispone de tool calling, capacidades agenticas, modo razonamiento ni procesamiento de lenguaje natural o audio; es un modelo estrictamente de vision.
- No se documentan capacidades multilingues ni de generacion de texto.

## Casos de uso
- Peritaje automatizado de danos en seguros: el modelo segmenta abolladuras, rayaduras, roturas de cristal y faros sobre fotografias de vehiculos enviadas por el asegurado, generando una primera valoracion de danos que el perito humano revisa.
- Triaje de siniestros en aseguradoras: dado un lote de imagenes de un parte, el modelo identifica que piezas presentan dano y su extension (mascara), permitiendo clasificar automaticamente el siniestro por gravedad.
- Aplicaciones moviles de autoevaluacion: con 10,4 M de parametros y 23,3 MB de pesos, el modelo puede ejecutarse en portatiles o integrados con GPU modesta, facilitando la captura de fotos en el lugar del siniestro y la previsualizacion de danos en tiempo real (~14 ms por imagen a 736 px).
- Inspeccion en flotas y alquiler de vehiculos: procesado por lotes de fotografias de devolucion de coches para detectar rayaduras y abolladuras y estimar cargos o tareas de mantenimiento.
- Control de calidad en talleres y concesionarios: verificacion de imagenes post-reparacion para confirmar que no quedan danos visibles antes de cerrar la orden de trabajo.
- Priorizacion de casos en call centers: cuando llegan fotografias por canales de atencion al cliente, el modelo extrae automaticamente las clases de dano y su area de mascara para enrutar el caso al equipo adecuado.
- Generacion de anotaciones asistidas: usar las predicciones con alta confianza como preetiquetado en pipelines de anotacion para ampliar datasets propios del dominio.

## Benchmarks y rendimiento
Resultados sobre el split de test oficial de CarDD (374 imagenes, 785 instancias), en metrica COCO AP (IoU 0,50-0,95), con predicciones de Ultralytics 8.4.226 y evaluacion con `pycocotools` sobre `instances_test2017.json`.

Box AP:
| Version | AP | AP50 | AP75 | AP_S | AP_M | AP_L |
|---|---|---|---|---|---|---|
| V2.8.0.196 (YOLOv8s-seg) | 58,3 | 75,2 | 62,4 | 39,1 | 46,4 | 60,2 |
| V2.8.4.226 (YOLO11s-seg) | 59,8 | 75,5 | 63,6 | 36,7 | 53,2 | 64,2 |
| V3.0.8.4.226 (YOLO26s-seg) | 62,7 | 79,5 | 65,6 | 38,9 | 57,2 | 69,5 |

Mask AP:
| Version | AP | AP50 | AP75 | AP_S | AP_M | AP_L |
|---|---|---|---|---|---|---|
| V2.8.0.196 | 55,5 | 74,9 | 55,7 | 34,2 | 44,3 | 58,7 |
| V2.8.4.226 | 54,6 | 73,7 | 54,8 | 31,9 | 48,3 | 59,1 |
| V3.0.8.4.226 | 57,9 | 76,7 | 58,2 | 36,0 | 51,1 | 65,8 |

Comparativa con el paper de CarDD (ResNet-101 y variantes, mismo test set, COCO AP):
| Metodo | Box AP50 | Box AP | Mask AP50 | Mask AP |
|---|---|---|---|---|
| Mask R-CNN | 67,7 | 51,1 | 66,0 | 49,4 |
| Cascade Mask R-CNN | 65,4 | 52,0 | 63,9 | 49,2 |
| GCNet | 69,3 | 52,6 | 67,6 | 50,9 |
| HTC | 68,4 | 53,4 | 65,8 | 50,9 |
| DCN | 69,8 | 54,3 | 68,7 | 52,5 |
| DCN+ ResNet-101 (mejor del paper) | 78,8 | 60,6 | 77,7 | 57,0 |
| V2.8.0.196 (YOLOv8s-seg) | 75,2 | 58,3 | 74,9 | 55,5 |
| V3.0.8.4.226 (YOLO26s-seg) | 79,5 | 62,7 | 76,7 | 57,9 |

Mask AP por tamano frente a DCN+ ResNet-101: AP_S 36,0 frente a 34,6; AP_M 51,1 frente a 44,0; AP_L 65,8 frente a 71,6.

Mask AP por clase (V3.0.8.4.226 frente a DCN+ ResNet-101): dent 38,5 frente a 40,5; scratch 31,1 frente a 34,3; crack 19,3 frente a 16,6; glass_shatter 93,6 frente a 89,6; lamp_broken 77,2 frente a 70,8; tire_flat 88,0 frente a 90,0.

Tamano y velocidad:
| Version | Parametros | GFLOPs | Tamano de fichero | Inferencia (RTX 3050 Laptop) |
|---|---|---|---|---|
| V2.8.0.196 | 11,8 M | 39,9 | 23,9 MB | 21,9 ms a 1024 px |
| V2.8.4.226 | 10,1 M | 32,9 | 20,5 MB | 13,6 ms a 736 px |
| V3.0.8.4.226 | 10,4 M | 34,3 | 23,3 MB | 14,2 ms a 736 px |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita en la model card; con 10,4 M de parametros y 23,3 MB de pesos, la huella de inferencia en precision completa es pequeña y cabe holgadamente en GPUs de consumo.
- GPU de entrenamiento reportada por el autor: portatil con 4 GB de VRAM; los experimentos descartados de multi-escala se ejecutaron en NVIDIA L4 (entorno Google Colab).
- Rendimiento de inferencia medido en GPU de consumo: RTX 3050 Laptop a 14,2 ms por imagen a 736 px (V3.0.8.4.226) y 13,6 ms (V2.8.4.226); 21,9 ms a 1024 px para V2.8.0.196.
- Despliegue: los ficheros son checkpoints de Ultralytics (`.pt`) y requieren el paquete `ultralytics` en la version indicada (8.4.226+ para V3; 8.0.196 para V1 y V2). El autor no documenta exportaciones a ONNX, TensorRT, TFLite ni despliegue con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision puro).
- Latencia y throughput adicionales (CPU, Jetson, H100) no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / resolucion | Rendimiento en CarDD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V3.0.8.4.226 (YOLO26s-seg) | 10,4 M | 736 px | Box AP 62,7 / Mask AP 57,9 | AGPL-3.0 | Hugging Face (`abdullahg7/AUTOPS-yolo_models`) |
| V2.8.4.226 (YOLO11s-seg) | 10,1 M | 736 px | Box AP 59,8 / Mask AP 54,6 | AGPL-3.0 | Mismo repo |
| V2.8.0.196 (YOLOv8s-seg) | 11,8 M | 1024 px | Box AP 58,3 / Mask AP 55,5 | AGPL-3.0 | Mismo repo |
| DCN+ ResNet-101 (paper CarDD) | No disponible en la informacion (backbone ResNet-101) | No disponible | Box AP 60,6 / Mask AP 57,0 | No disponible en la informacion | Baseline del paper de CarDD |

## Limitaciones y advertencias
- Riesgo de alucinacion en sentido estricto reducido por ser un detector, pero el modelo puede producir falsos positivos, especialmente en clases con menor AP como crack (19,3 de mask AP) y scratch (31,1).
- Rendimiento inferior al baseline DCN+ ResNet-101 en las clases dent, scratch y tire_flat y en objetos grandes (AP_L 65,8 frente a 71,6).
- La licencia AGPL-3.0 es copyleft: si se integra en un servicio o producto distribuido, puede obligar a liberar el codigo fuente del conjunto; requiere revision legal antes de uso comercial propietario.
- El checkpoint V2.8.0.196 esta marcado como inseguro por Hugging Face por un uso de `getattr` en la serializacion de la cabeza de segmentacion de Ultralytics 8.0.x; como todo fichero pickle, solo debe cargarse desde fuentes confiables.
- La version recomendada (V3.0.8.4.226) exige Ultralytics 8.4.226 o superior; cargarlo en versiones anteriores puede fallar.
- Entrenado unicamente sobre CarDD y documentado para ingles; no hay evidencia de generalizacion a fotografias fuera de dominio, iluminacion adversa, angulos extremos u otros tipos de dano no cubiertos por las seis clases.
- El split de test tiene 374 imagenes y 785 instancias: los AP tienen varianza apreciable y las diferencias de pocos puntos decimales (por ejemplo, 57,9 frente a 57,0) deben interpretarse con cautela.
- No hay resultados publicados de cuantizacion, exportacion a ONNX/TensorRT ni comportamiento en CPU; todo el rendimiento reportado es en GPU.
- El repositorio ocupa 0,1 GB y no incluye pesos del experimento multi-escala, por lo que no es reproducible a partir de los artefactos publicados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/abdullahg7/AUTOPS-yolo_models
- Aplicacion AUTOPS (GitHub): https://github.com/AbdullahG7/AUTOPS
- Dataset CarDD: https://cardd-ustc.github.io
- Repositorio base de Ultralytics: https://github.com/ultralytics/ultralytics
- Paper de CarDD (Wang et al.): no disponible como enlace directo en la informacion proporcionada
