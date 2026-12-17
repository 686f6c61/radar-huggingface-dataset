# anguoyang/damoyolo

## Resumen

DAMO-YOLO-S es un detector de objetos de la familia DAMO-YOLO, desarrollado originalmente por el laboratorio TinyVision (Alibaba DAMO Academy) y empaquetado en este repositorio por el usuario anguoyang como receta reproducible para Qualcomm AI Hub Models. El modelo emplea una arquitectura de deteccion en una sola etapa con backbone generado mediante busqueda neuronal (TinyNAS L25) a una resolucion de entrada de 640x640, y alcanza 46,8 mAP en COCO val2017.

La relevancia de esta ficha radica en que el autor ha medido el rendimiento real sobre silicio Qualcomm: el grafo cuantizado en w8a8 se ejecuta completamente en la NPU (231/231 capas en RB3 Gen 2 y 234/234 en Galaxy S25), con latencias de 13,3 ms y 2,4 ms respectivamente. Es un caso practico de despliegue edge de deteccion de objetos con cuantizacion entera y sin capas de respaldo en CPU o GPU.

El repositorio incluye el ONNX exportado (entrada `image` de forma [1,3,640,640], salidas `boxes`, `scores` y `class_idx`) y scripts de pre y postprocesado, lo que facilita su integracion en pipelines de inferencia en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos en una etapa tipo YOLO con backbone TinyNAS L25 y cabeza DAMO-YOLO (no disponible el detalle completo de capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640x640) |
| Tipos de cuantizacion | w8a8 (calibrado con 23 imagenes reales de COCO val2017) y float |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (state dict), ONNX exportado (damoyolo.onnx), grafo QNN precompilado y TFLite |
| Resolucion de entrada | 640x640 |
| Pipeline | object-detection |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

DAMO-YOLO es un detector de objetos en una etapa que combina un backbone descubierto mediante busqueda de arquitectura neuronal (TinyNAS, variante L25 en esta configuracion) con una cabeza de deteccion inspirada en YOLO. La entrada es una imagen RGB de 640x640 y la salida son cajas delimitadoras, puntuaciones de confianza e indices de clase. El paper de referencia es arXiv:2211.15444.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste por refuerzo. El unico dato de calibracion documentado es el usado para la cuantizacion w8a8: 23 imagenes reales de COCO val2017 (job de cuantizacion `j578040lp`, modelo cuantizado `mq3eed2p6`).

La innovacion practica destacable de esta receta no esta en el entrenamiento sino en el despliegue: el grafo w8a8 se compila y perfila con Qualcomm AI Hub Workbench para quedar completamente residente en la NPU, sin capas de respaldo. El autor verifico la integridad de los pesos mediante carga estricta del state dict con sha256 `07b5c00c15f344110e9c2af724cce8d6a2f7e3af65b11bc88e518b58f221a7ab`, ya que el host original de checkpoints devuelve `NoSuchBucket` y los enlaces upstream dan 404.

## Capacidades

- Deteccion de objetos en imagenes RGB de 640x640 con salida de cajas, puntuaciones y clases.
- Inferencia en dispositivo edge sobre NPU Qualcomm (QCS6490 y SM8750) con grafo w8a8 completamente residente.
- Exportacion a ONNX con interfaz estandar (`image`, `boxes`, `scores`, `class_idx`) para integracion en pipelines propios.
- Ejecucion mediante CLI de Qualcomm AI Hub Models (`register`, `install`, `demo`, `export`).
- Compatibilidad con runtime QNN precompilado y con TFLite (w8a8 y float).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al ser un modelo exclusivamente de vision.

## Casos de uso

- Deteccion de objetos en tiempo real en dispositivos moviles de gama alta: con 2,4 ms de latencia en Galaxy S25 (SM8750) usando QNN w8a8, el modelo permite procesar video a decenas de fotogramas por segundo en el propio telefono sin enviar imagenes a la nube.
- Vision artificial en camaras inteligentes y dispositivos IoT con QCS6490: los 13,3 ms por inferencia en RB3 Gen 2 y la residencia total en NPU lo hacen adecuado para vigilancia, conteo de personas o control de calidad en linea de produccion.
- Automocion y robotica embebida: la entrada fija de 640x640 y la salida estructurada en cajas, puntuaciones y clases simplifican la integracion en bucles de percepcion con requisitos de latencia estrictos.
- Sistemas de conteo y analitica de retail: el modelo puede alimentar pipelines de conteo de aforo o analisis de estanterias en dispositivos de bajo consumo, con cuantizacion w8a8 calibrada sobre imagenes reales de COCO.
- Prototipado rapido con ONNX: el archivo `damoyolo.onnx` incluido permite validar el modelo en servidor o en PC antes de compilarlo para NPU, usando los scripts de pre y postprocesado de `demo.py`.
- Evaluacion comparativa de despliegue edge: la receta sirve como referencia reproducible para medir latencia y precision en silicio Qualcomm frente a alternativas como YOLOv8-S, con IDs de job y log de verificacion en `REPORT.md`.
- Deteccion en aplicaciones de drones o camaras de bajo consumo donde la precision prima sobre la latencia: el autor recomienda DAMO-YOLO-S cuando importa la precision (+1,9 mAP sobre YOLOv8-S) y YOLOv8 cuando importa la latencia (DAMO es 2-3 veces mas lento en el mismo silicio).

## Benchmarks y rendimiento

Precision: 46,8 COCO mAP (DAMO-YOLO-S, TinyNAS L25, 640x640).

Latencias medidas en hardware real con AI Hub Workbench (estimacion de perfil / mediana sobre ~100 ejecuciones):

| Dispositivo | Runtime | Precision | Latencia | Capas en NPU |
|---|---|---|---|---|
| RB3 Gen 2 (QCS6490) | QNN precompilado | w8a8 | 13,3 / 14,8 ms | 231 / 231 |
| RB3 Gen 2 (QCS6490) | TFLite | w8a8 | 15,6 / 17,8 ms | 214 / 214 |
| RB3 Gen 2 (QCS6490) | TFLite | float | 180,3 / 238,8 ms | 26 / 186 |
| Galaxy S25 (SM8750) | QNN precompilado | w8a8 | 2,4 / 2,5 ms | 234 / 234 |
| Galaxy S25 (SM8750) | TFLite | w8a8 | 6,1 / 6,5 ms | 214 / 214 |
| Galaxy S25 (SM8750) | TFLite | float | 7,9 / 7,9 ms | 186 / 186 |

Comparacion directa con la receta oficial de Qualcomm para YOLOv8-S: 44,9 mAP frente a 46,8 mAP (+1,9 mAP a favor de DAMO-YOLO-S), con DAMO aproximadamente 2-3 veces mas lento en el mismo silicio.

## Requisitos de hardware

- Inferencia en dispositivo edge: NPU de QCS6490 (RB3 Gen 2) o SM8750 (Galaxy S25) con runtime QNN precompilado o TFLite; el grafo w8a8 queda completamente en NPU.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo esta orientado a NPU movil y el repositorio ocupa 0,1 GB.
- GPU de servidor o escritorio: no se documentan requisitos; el ONNX exportado puede ejecutarse en CPU o GPU convencional, pero no hay datos de latencia para esas plataformas.
- Cabe en GPU consumer: no disponible (no hay mediciones publicadas para RTX u otras GPU consumer).
- Opciones de despliegue: Qualcomm AI Hub Models CLI (`qai-hub-models register/install/demo/export`), Qualcomm AI Hub Workbench para compilacion y perfilado, runtime QNN y TFLite en dispositivo, ONNX Runtime para validacion en servidor o PC.
- Latencia y throughput: 2,4 ms (QNN w8a8, SM8750) y 13,3 ms (QNN w8a8, QCS6490) por imagen de 640x640; en float sobre TFLite la latencia sube a 180,3 ms en QCS6490, lo que muestra la importancia de la cuantizacion.
- Requisito de software: Python entre 3.10 y 3.14 (segun la nota de instalacion de la model card).

## Comparativa con modelos similares

| Modelo | Precision (COCO mAP) | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DAMO-YOLO-S (esta ficha) | 46,8 | Imagen 640x640 | Apache-2.0 | Hugging Face (anguoyang/damoyolo), ONNX incluido | Grafo w8a8 100% en NPU; 2-3x mas lento que YOLOv8-S |
| YOLOv8-S (receta oficial Qualcomm) | 44,9 | Imagen (no disponible la resolucion exacta en la informacion) | no disponible en la informacion | Catalogo oficial de Qualcomm AI Hub Models | Mas rapido que DAMO-YOLO-S en el mismo silicio |
| Otras variantes DAMO-YOLO (T/M/L) | no disponible | no disponible | Apache-2.0 (implementacion original) | Repositorio tinyvision/DAMO-YOLO | No se aportan metricas en esta ficha |

## Limitaciones y advertencias

- El host original de pesos upstream ya no existe (`NoSuchBucket`, enlaces 404); la reproducibilidad depende del espejo en Hugging Face fijado con sha256 `07b5c00c15f344110e9c2af724cce8d6a2f7e3af65b11bc88e518b58f221a7ab`.
- La receta no forma parte del catalogo oficial de Qualcomm AI Hub Models; es una receta independiente compatible con la CLI, por lo que el soporte y las garantias de mantenimiento son limitados.
- El modelo es 2-3 veces mas lento que YOLOv8-S en el mismo silicio; si la latencia es critica, el autor recomienda YOLOv8.
- La cuantizacion w8a8 se calibro con solo 23 imagenes de COCO val2017, lo que puede introducir sesgos de calibracion en dominios visuales distintos de COCO.
- En TFLite float sobre QCS6490 solo 26 de 186 capas quedan en NPU, con latencia de 180,3 ms; el rendimiento depende fuertemente del runtime y la precision elegidos.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento, riesgo de alucinacion (no aplica en deteccion, pero si falsos positivos y negativos), ni evaluacion en dominios fuera de COCO.
- No hay datos de rendimiento en GPU de servidor ni en GPU consumer.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia de la implementacion original de DAMO-YOLO enlazada en la model card.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy baja y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anguoyang/damoyolo
- Implementacion original DAMO-YOLO: https://github.com/tinyvision/DAMO-YOLO
- Licencia de la implementacion original: https://github.com/tinyvision/DAMO-YOLO/blob/main/LICENSE
- Paper DAMO-YOLO: https://arxiv.org/abs/2211.15444
- Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio de benchmarks qcs-bench: https://github.com/anguoyang/qcs-bench
- Comunidad AI Hub Slack: https://aihub.qualcomm.com/community/slack
- Solicitudes de evaluacion: https://forwarddeployedge.com/solutions/evaluation/
- Contacto de soporte: mailto:ai-hub-support@qti.qualcomm.com
