# bhaskar1707/guardex-conveyor-counter

## Resumen

Guardex conveyor counter es un proyecto de vision por computador publicado en Hugging Face por el usuario bhaskar1707. No se trata de un modelo de lenguaje, sino de un sistema de deteccion y conteo de paquetes sobre una cinta transportadora, construido sobre la libreria Ultralytics y la familia de detectores YOLO26. El repositorio combina un detector nano con seguimiento multiobjeto (ByteTrack), una transformacion de perspectiva para convertir pixeles en centimetros y un estimador de velocidad de la cinta basado en flujo optico.

El objetivo del proyecto es contar bultos que cruzan una linea virtual, estimar la velocidad de cada paquete y de la propia cinta, y determinar si la cinta esta en marcha o detenida. Es un ejemplo de despliegue de IA en el borde (edge AI) orientado a logistica industrial, donde el coste computacional y la latencia importan mas que la precision absoluta.

El repositorio incluye dos pesos: un YOLOE-26n preentrenado con prompts de texto, usado en la demo, y un YOLO26n ajustado por el autor sobre cajas de carton. El autor documenta que el modelo ajustado genero cajas erroneas y sobredimensionadas en el metraje de la demo, por lo que el video final emplea el modelo preentrenado. La validacion del modelo ajustado sobre su propio conjunto de datos alcanza precision 0,960, recall 0,978, mAP50 0,996 y mAP50-95 0,855, si bien estas cifras describen solo el dataset y no el video de demostracion. El sistema procesa a 13,9 FPS en una GPU Colab T4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26 (familia Ultralytics), variante nano; YOLOE-26n con prompts de texto en la demo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; los prompts de texto de YOLOE dependen del vocabulario) |
| Licencia | AGPL-3.0 |
| Formato de pesos | .pt (PyTorch, Ultralytics) |

## Arquitectura y entrenamiento

El sistema se compone de varias etapas encadenadas. En primer lugar, un detector nano de la familia YOLO26 localiza los paquetes en cada fotograma. Sobre esas detecciones, ByteTrack asigna y mantiene un identificador estable por paquete. A continuacion, una transformacion de perspectiva convierte coordenadas de pixel en centimetros, lo que permite estimar distancias y velocidades reales. Un paquete se contabiliza cuando cruza una linea virtual definida en la escena. Por ultimo, la velocidad de la cinta se estima mediante flujo optico sobre una franja de la propia cinta, y de ahi se deduce si esta en marcha o detenida.

El autor ajusto un YOLO26n sobre un conjunto de datos de deteccion de cajas de carton procedente de Roboflow (Box detection, de Ana Baltaretu, con licencia CC BY 4.0). No se documentan el numero de imagenes, el numero de epocas ni la composicion exacta del dataset. La validacion reportada sobre ese conjunto es precision 0,960, recall 0,978, mAP50 0,996 y mAP50-95 0,855. No obstante, el propio autor senala que el modelo ajustado fallo en el metraje de la demo, produciendo cajas sobredimensionadas, por lo que la demostracion recurre al YOLOE-26n preentrenado con prompts de texto. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision.

## Capacidades

- Deteccion de objetos en tiempo real sobre secuencias de video, concretamente paquetes y cajas de carton sobre una cinta transportadora.
- Seguimiento multiobjeto con identidad persistente por paquete mediante ByteTrack.
- Conteo de objetos por cruce de linea virtual.
- Estimacion de velocidad por paquete y de la cinta a partir de calibracion por transformacion de perspectiva y flujo optico.
- Clasificacion del estado de la cinta (en marcha o detenida).
- Deteccion guiada por texto en la variante YOLOE-26n, que permite especificar las clases de interes mediante prompts.
- Ejecucion en el borde: el sistema completo corre a 13,9 FPS en una GPU T4.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling ni capacidades de agente, al no ser un modelo de lenguaje.

## Casos de uso

- Conteo de paquetes en lineas de clasificacion logistica: el sistema detecta cada bulto, le asigna un ID con ByteTrack y lo contabiliza al cruzar una linea virtual, lo que permite auditar el volumen procesado por turno sin intervencion manual.
- Monitorizacion del estado de la cinta: mediante flujo optico sobre una franja de la cinta, el sistema distingue entre cinta en marcha y detenida, lo que sirve para detectar paradas no planificadas o microparadas en planta.
- Estimacion de throughput y velocidad de transporte: la conversion de pixeles a centimetros permite calcular la velocidad de cada paquete y de la cinta en cm/s, util para ajustar la cadencia de la linea o detectar atascos.
- Control de calidad en el borde con hardware de bajo coste: al ejecutarse a 13,9 FPS en una T4 y emplear un detector nano, el sistema es candidato a desplegarse en dispositivos con GPU modesta o aceleradores de borde junto a la cinta.
- Prototipado rapido de analitica de video industrial: la combinacion de Ultralytics, ByteTrack y calibracion por perspectiva sirve como base para extender el sistema a otras clases de objetos o a otras cintas con cambios minimos.
- Deteccion de incidencias por perdida de paquetes: la comparacion entre paquetes detectados y paquetes contados permite senalar posibles omisiones, util para senalar puntos de la linea donde se pierden bultos.
- Investigacion y docencia en vision por computador aplicada: el repositorio documenta el flujo completo (deteccion, tracking, calibracion, conteo, estimacion de velocidad) e incluye graficas de entrenamiento, validacion y test, lo que lo hace util como ejemplo didactico.

## Benchmarks y rendimiento

Los unicos datos cuantitativos publicados corresponden a la validacion del YOLO26n ajustado sobre el conjunto de datos de cajas de carton, no sobre el video de la demo ni sobre un benchmark estandar de la comunidad.

| Metrica | Valor (YOLO26n ajustado, validacion sobre su dataset) |
|---|---|
| Precision | 0,960 |
| Recall | 0,978 |
| mAP50 | 0,996 |
| mAP50-95 | 0,855 |
| FPS en Colab T4 (sistema completo) | 13,9 |

Resultados de la ejecucion de demostracion:

| Metrica | Valor |
|---|---|
| Conteo del sistema | 9 |
| Conteo manual | no medido |
| Velocidad mediana de la cinta | 24,3 cm/s (estimacion) |

No se han publicado resultados en benchmarks estandar (COCO, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y tratarse de un detector nano, la huella de memoria es reducida y compatible con GPUs de consumo.
- GPU de referencia en la demo: NVIDIA T4 (Google Colab), con 13,9 FPS para el sistema completo (deteccion, tracking, calibracion y flujo optico).
- GPU recomendadas: cualquier GPU con soporte CUDA capaz de ejecutar Ultralytics; una RTX 4090 o A100 ofreceria margen sobrado, aunque el sistema esta disenado para hardware modesto.
- Cabe en GPU de consumo: si, al emplear un detector de escala nano; no se especifica el modelo concreto probado.
- Opciones de despliegue: Ultralytics (Python), exportacion a formatos soportados por Ultralytics (ONNX, TensorRT, entre otros) segun la documentacion de la libreria; no se detallan integraciones con vLLM, llama.cpp u Ollama, que no aplican a un modelo de vision.
- Latencia y throughput: 13,9 FPS en T4 segun la demo; no se publican latencias por etapa ni throughput en otro hardware.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para enfrentar este sistema con alternativas equivalentes (por ejemplo, otros contadores de cintas basados en YOLO o en detectores genericos). Se indica a continuacion lo que si puede compararse a nivel de familia de detectores, sin cifras de rendimiento del proyecto:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Guardex conveyor counter (YOLO26n/YOLOE-26n) | no disponible | no aplica | mAP50-95 0,855 en su dataset; 13,9 FPS en T4 | AGPL-3.0 | Hugging Face |
| YOLO26n generico (Ultralytics) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| YOLOE-26n preentrenado | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| Otros contadores de cinta basados en YOLO | no disponible | no aplica | no disponible | variable | no disponible |

## Limitaciones y advertencias

- El tamano de la cinta se asumio como 120 x 60 cm, por lo que todas las velocidades son estimaciones no validadas.
- El sistema puede omitir paquetes, lo que afecta directamente al conteo; en la demo el conteo manual no se midio, de modo que no hay verificacion del recuento.
- No se probaron en el metraje situaciones de parada de cinta, ralentizacion ni cambios de iluminacion.
- Los puntos de calibracion son especificos de la vista de camara empleada, por lo que el sistema no es directamente portable a otra instalacion sin recalibrar.
- El modelo ajustado por el autor genero cajas erroneas y sobredimensionadas en el video de demo, lo que obligo a usar el modelo preentrenado YOLOE-26n; la calidad del ajuste sobre datos reales de produccion queda en entredicho.
- Las metricas de validacion (precision 0,960, recall 0,978, mAP50 0,996, mAP50-95 0,855) describen solo el dataset de entrenamiento y no el rendimiento en produccion.
- Licencia AGPL-3.0: el uso comercial en productos de codigo cerrado requiere una licencia distinta de Ultralytics, tal y como advierte el propio autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card contiene secciones sin completar ("WRITE YOUR PLAN OF ACTION HERE", "WRITE A FEW LINES"), lo que indica un proyecto en estado inicial y escasamente validado por la comunidad.
- No se documentan sesgos de genero, raza u otros, al no tratarse de un modelo de lenguaje; el riesgo principal es de falsos negativos en deteccion y de calibracion incorrecta.
- El proyecto declara el uso de herramientas de IA para su construccion, sin detallar cuales ni en que medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhaskar1707/guardex-conveyor-counter
- Video de demostracion: https://huggingface.co/bhaskar1707/guardex-conveyor-counter/resolve/main/demo/annotated.mp4
- Metraje de demo original (Pexels, Erkan Avanoglu): https://www.pexels.com/video/packages-moving-on-a-conveyor-belt-5903898/
- Dataset de entrenamiento (Roboflow, Ana Baltaretu, Box detection, CC BY 4.0): https://universe.roboflow.com/ana-baltaretu/box-detection-xciah
- Ultralytics (libreria y modelos, AGPL-3.0): https://github.com/ultralytics/ultralytics
