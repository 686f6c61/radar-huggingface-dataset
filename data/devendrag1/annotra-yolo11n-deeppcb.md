# DevendraG1/Annotra-YOLO11n-DeepPCB

## Resumen

Annotra-YOLO11n-DeepPCB es un modelo de deteccion de objetos especializado en la identificacion de defectos en placas de circuito impreso (PCB). Lo desarrolla Devendra Santosh Ghawat en el marco del curso AI Vision del M.Sc. Applied AI and Data Science de la SRH University Heidelberg, como componente opcional de Annotra, una plataforma de anotacion de imagenes asistida por IA. El modelo parte de Ultralytics YOLO11n y se ha ajustado fino sobre el conjunto de datos DeepPCB.

El problema que aborda es la deteccion automatica de seis tipos de defectos de fabricacion en PCB: apertura (Open), cortocircuito (Short), mordida de raton (Mousebite), rebaba (Spur), cobre residual (Copper) y poro (Pin-hole). Se trata de una tarea de inspeccion visual industrial donde la anotacion manual es costosa y propensa a errores, por lo que un detector especializado acelera el etiquetado previo a la revision humana.

La relevancia del modelo es acotada: es una variante nano de YOLO11 (checkpoint de aproximadamente 5,5 MB) entrenada con solo 850 imagenes. Su utilidad practica se limita al flujo de anotacion asistida dentro de Annotra y a experimentos academicos, no a control de calidad industrial en produccion, tal como advierte el propio autor. La licencia AGPL-3.0 y la procedencia del dataset DeepPCB (con aviso de uso exclusivamente investigador) condicionan su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible (checkpoint de 5.479.258 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640 px) |
| Tipos de cuantizacion | no disponible (se distribuye checkpoint FP32 `best.pt`) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | AGPL-3.0, sujeta a terminos upstream de Ultralytics y DeepPCB |
| Formato de pesos | PyTorch `.pt` (checkpoint Ultralytics `best.pt`) |

## Arquitectura y entrenamiento

La arquitectura es YOLO11n, la variante nano de la familia YOLO11 de Ultralytics: un detector de objetos de una sola etapa basado en una red troncal convolucional con modulos C3k2 y un cabezal de deteccion anclado libre que predice cajas y clases directamente. La resolucion de entrada es de 640 pixeles. El modelo se ha ajustado fino sobre el checkpoint preentrenado de YOLO11n.

El entrenamiento se realizo sobre el dataset DeepPCB, con 850 imagenes de entrenamiento, 150 de validacion y 500 de test. El conjunto contiene 3.140 defectos de referencia en la particion de test oficial. Se definieron seis clases de defecto. No se dispone de informacion sobre el numero de epocas, el regimen de aumentacion de datos, la funcion de perdida empleada ni si se aplicaron tecnicas de regularizacion adicionales. El umbral de confianza de evaluacion se selecciono a partir de los datos de validacion (0,55), mientras que la aplicacion usa 0,25 y un IoU de NMS de 0,70.

## Capacidades

- Deteccion de objetos en imagenes de PCB con seis clases: Open, Short, Mousebite, Spur, Copper y Pin-hole.
- Localizacion de cajas delimitadoras con puntuaciones de confianza por deteccion.
- Inferencia sobre imagenes de entrada de 640 px, apta para inspeccion visual de alta resolucion previa redimension.
- Integracion con el flujo de anotacion asistida de Annotra: el checkpoint se coloca en el directorio `model_weights` y activa el flujo especialista de PCB.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto: es un modelo puramente visual.
- No dispone de modo de razonamiento (thinking mode), vision multimodal ni audio.

## Casos de uso

- Anotacion asistida de imagenes de PCB: el modelo preetiqueta defectos sobre nuevas imagenes y el anotador humano revisa y corrige las cajas, reduciendo el tiempo de etiquetado respecto a la anotacion manual desde cero.
- Preetiquetado en lotes para construir datasets de inspeccion: se ejecuta el detector sobre un lote de imagenes de placas para generar borradores de etiquetas que luego se validan, acelerando la creacion de conjuntos de entrenamiento mayores.
- Docencia y practicas de vision artificial: sirve como ejemplo reproducible de ajuste fino de YOLO11 con un dataset industrial, con metodologia documentada en el repositorio del autor.
- Investigacion en deteccion de defectos: punto de partida para comparar tecnicas de deteccion de anomalias en PCB o para experimentar con aumentacion de datos y umbrales de confianza.
- Demostracion de integracion de modelos especialistas en plataformas de anotacion: muestra como un detector de dominio especifico se incorpora como flujo opcional junto a modelos generalistas como YOLO-World v2 y CLIP.
- Filtrado previo en revision de calidad con supervision humana: en un entorno controlado de laboratorio, el modelo puede priorizar imagenes candidatas a contener defectos para que un operario las inspeccione, siempre con revision humana obligatoria.
- Prototipado de pipelines de vision en entornos academicos: permite montar rapidamente un pipeline de deteccion sobre imagenes de PCB para validar una idea antes de invertir en un modelo mayor o en datos propios.

## Benchmarks y rendimiento

Evaluado sobre la particion de test oficial de DeepPCB (500 imagenes, 3.140 defectos de referencia). Precision, recall y F1 medidos a confianza 0,55 e IoU 0,50.

| Metrica | Resultado |
|---|---:|
| mAP@50 | 97,32 % |
| mAP@50:95 | 76,37 % |
| Precision | 93,65 % |
| Recall | 94,87 % |
| Micro-F1 | 94,26 % |
| Verdaderos positivos | 2.979 |
| Falsos positivos | 202 |
| Falsos negativos | 161 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el checkpoint de 5,5 MB; el consumo real lo domina el tamaño del lote y la resolucion de entrada (640 px), tipicamente por debajo de 2 GB con lotes moderados.
- GPU recomendadas: cualquier GPU moderna sirve; para produccion en lote, una NVIDIA T4, L4, A10 o superior ofrece margen sobrado. En GPU de consumo, una RTX 3060 o superior es mas que suficiente.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650, RTX 2050 y modelos integrados con suficiente memoria compartida para lotes pequenos.
- Opciones de despliegue: Ultralytics (Python, CLI), exportacion a ONNX, TensorRT, OpenVINO y TFLite mediante las utilidades de Ultralytics; tambien es posible servir mediante Triton o TorchServe con el checkpoint exportado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser una variante nano, se espera inferencia en el orden de milisegundos por imagen en GPU moderna, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Annotra-YOLO11n-DeepPCB | no disponible (checkpoint 5,5 MB) | imagen 640 px | mAP@50 97,32 % en DeepPCB test | AGPL-3.0 | Hugging Face, 86 descargas |
| YOLO11n (base Ultralytics) | no disponible | imagen configurable (640 px por defecto) | no evaluado en DeepPCB en la informacion disponible | AGPL-3.0 | Ultralytics y Hugging Face |
| YOLO-World v2 (usado en Annotra para flujo general) | no disponible | imagen, vocabulario abierto | no disponible | no disponible | Ultralytics |
| CLIP (usado en Annotra para flujo general) | no disponible | imagen + texto | no disponible | no disponible | OpenAI / Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor indica que el modelo no ha sido validado para decisiones de control de calidad en produccion; su uso previsto es educativo y de investigacion con revision humana.
- El rendimiento puede degradarse en disenos de placa no vistos y en condiciones de imagen distintas a las del dataset DeepPCB.
- Entrenado con solo 850 imagenes, lo que limita la generalizacion a nuevas condiciones de iluminacion, camara y fabricante.
- Sesgos conocidos: no disponibles; al derivarse de un dataset concreto, hereda sus sesgos de composicion y etiquetado.
- Riesgo de alucinacion: como detector, puede producir falsos positivos (202 en el test) y falsos negativos (161), por lo que la revision humana es imprescindible.
- Limitacion de idioma: no aplica, es un modelo visual sin procesamiento de lenguaje.
- Licencia AGPL-3.0: el uso comercial exige cumplir las obligaciones de copyleft de la AGPL y los terminos de Ultralytics; el dataset DeepPCB tiene aviso de uso exclusivamente investigador.
- La redistribucion del checkpoint no cuenta con autorizacion independiente confirmada, segun el propio autor.
- No se redistribuyen imagenes de DeepPCB en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevendraG1/Annotra-YOLO11n-DeepPCB
- Codigo fuente de Annotra: https://github.com/DevaGhawat/PCBGuard-AI-Vision
- Metodologia de entrenamiento: https://github.com/DevaGhawat/PCBGuard-AI-Vision/blob/v1.0.0/docs/STAGE_2_TRAINING.md
- Metodologia de evaluacion: https://github.com/DevaGhawat/PCBGuard-AI-Vision/blob/v1.0.0/docs/MODEL_EVALUATION.md
- Documentacion de Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- Licencia de Ultralytics: https://www.ultralytics.com/license
- Dataset DeepPCB: https://github.com/tangsanli5201/DeepPCB
- Paper de DeepPCB: https://arxiv.org/abs/1902.06197
