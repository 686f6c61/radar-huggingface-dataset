# leeyunjai/easydetect-hub

## Resumen

easydetect hub es un repositorio de 667 modelos de vision por computador listos para ejecutar, entrenados sobre 219 conjuntos de datos publicos, desarrollado por el usuario leeyunjai y distribuido a traves de la libreria `easydetect`. No es un unico modelo, sino un catalogo de detectores, clasificadores, segmentadores y estimadores de poses empaquetados como un unico archivo `.onnx` con los nombres de clase y el umbral de confianza incrustados.

La familia se articula en cuatro variantes principales: `ed-s` a 320 px (225 modelos), `ed-s` a 640 px (225), `ed-l` a 640 px (139) y clasificadores `ed-s` a 224 px (77, mas 1 de `ed-l`). La arquitectura base es DETR en tiempo real, concretamente `ed-s` descrito como un DETR de 10 millones de parametros sin NMS que requiere ajuste, lo que simplifica el postprocesado en produccion.

Su relevancia radica en que elimina la dependencia de PyTorch y de GPU: solo requiere ONNX Runtime y OpenVINO, y funciona en CPU de portatil, NPU de Intel o Raspberry Pi 4B. Con 489 descargas y un tamano de repositorio de 117,5 GB (por el volumen de checkpoints), el proyecto se posiciona como una alternativa empaquetada para despliegues de vision en el borde (edge computing) sin infraestructura CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR en tiempo real (sin NMS) para deteccion; clasificadores y cabezales de segmentacion y keypoints |
| Parametros totales | 10 millones (variante ed-s; ed-l no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | ONNX en 8 bits (INT8), ONNX en precision completa y formato OpenVINO |
| Idiomas soportados | No aplica (vision); no disponibles |
| Licencia | Base ed-s: Apache-2.0; cada modelo hereda los terminos de su dataset (`dataset-terms`, "other") |
| Formato de pesos | ONNX (archivo unico con metadatos incrustados); checkpoints para fine-tuning disponibles por carpeta |

## Arquitectura y entrenamiento

La arquitectura base es DETR (Detection Transformer) en su variante en tiempo real: prediccion directa de cajas por conjunto sin supresion de no maximos, lo que reduce la logica de postprocesado y facilita despliegues deterministas. Sobre esa base, el catalogo cubre cuatro tareas: 211 detectores de cajas, 11 con mascaras de segmentacion, 3 con keypoints y 77 clasificadores de imagen. Las dos resoluciones de entrada (320 y 640 px) y los dos tamanos (ed-s y ed-l) permiten elegir entre latencia y precision.

No se especifica en la informacion disponible el numero de tokens ni la composicion exacta de los datos de entrenamiento, ni si se emplearon tecnicas de alineacion como RLHF o DPO (no aplicable en este dominio). Si se documenta que cada modelo se evalua sobre las imagenes de validacion de su propio dataset y con la metodologia de COCO, incluyendo la version cuantizada a 8 bits, lo que da cifras comparables entre variantes. Cada carpeta incluye el checkpoint desde el que hacer fine-tuning, y existe una herramienta denominada easydetect lab para reentrenar con imagenes propias en el navegador.

## Capacidades

- Deteccion de objetos por cajas delimitadoras sobre 219 conjuntos de datos publicos.
- Segmentacion de instancias (11 modelos con mascaras).
- Estimacion de keypoints o poses (3 modelos).
- Clasificacion de imagen (77 clasificadores ed-s a 224 px y 1 ed-l).
- Inferencia en un unico archivo ONNX, con nombres de clase y umbral incrustados.
- Ejecucion sin PyTorch ni GPU, mediante ONNX Runtime y OpenVINO.
- Cuantizacion a 8 bits integrada en el paquete para dispositivos de baja potencia.
- Compatibilidad con Intel NPU y Raspberry Pi 4B.
- Aplicaciones interactivas de dibujo: Quick, Draw! 100 (clasificacion y deteccion sobre trazos).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje.

## Casos de uso

- Deteccion de residuos y reciclaje en el borde: con `rf100vl-recode-waste` en la variante `ed-s` a 640 px se identifican y localizan residuos en una camara de contenedor, ejecutando en una CPU Intel o NPU sin GPU dedicada.
- Control de calidad en cadena de produccion: modelos de la categoria "industry and electronics" permiten inspeccionar piezas en tiempo real; la ausencia de NMS simplifica el postprocesado y el determinismo en linea.
- Seguridad y extincion de incendios: el modelo sobre D-Fire detecta humo y llama en camaras fijas; con 320 px en 8 bits puede correr en Raspberry Pi 4B (318 ms por imagen segun el autor) para alertas tempranas.
- Agricultura de precision: `gwhd` (Global Wheat Head 2021) permite contar espigas de trigo en imagenes de campo, y el catalogo incluye modelos de plantas y medio ambiente para monitorizacion de cultivos en dispositivos autonos.
- Monitorizacion animal y bienestar ganadero: la familia `swinepose` detecta y estima poses de cerdos; `ap10k` cubre animales con deteccion, pose y clasificacion para estudios de comportamiento o conteo.
- Aplicaciones educativas o interactivas: Quick, Draw! 100 y `quickdraw-det-100` nombran y localizan dibujos sobre un lienzo en el navegador; sirven para demos, ludificacion o prototipos sin backend GPU.
- Revision documental y de pantallas: los modelos de la categoria "documents and screens" permiten localizar y clasificar elementos en capturas o documentos escaneados en equipos de oficina sin aceleracion.
- Analisis de juego de mesa: `chess-pieces` y `poker-cards` en RF100 posibilitan reconocer piezas o cartas en imagenes de tablero para aplicaciones de registro de partidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en formato tabular accesible. El autor indica que cada modelo se puntua sobre las imagenes de validacion de su dataset con la metodologia de COCO, y que las cifras aparecen en las tablas del repositorio y en la pagina de cada modelo, pero dichos valores no se incluyen en la informacion proporcionada.

Datos de latencia declarados por el autor para `ed-s` (10 millones de parametros):

| Escenario | Resolucion | Precisión | Latencia |
|---|---|---|---|
| CPU Intel | 640 px | no especificada | 26 ms por imagen |
| NPU Intel (OpenVINO) | no especificada | no especificada | 38 ms por imagen |
| Raspberry Pi 4B | 320 px | 8 bits | 318 ms por imagen |

## Requisitos de hardware

- Inferencia en CPU convencional: el autor reporta 26 ms por imagen a 640 px para `ed-s`, lo que lo hace ejecutable en un portatil sin GPU.
- Intel NPU: 38 ms por imagen mediante OpenVINO.
- Raspberry Pi 4B: 318 ms por imagen a 320 px en 8 bits, aproximadamente 3 imagenes por segundo.
- GPU dedicadas (A100, H100, RTX 4090): no se documentan requisitos ni recomendaciones especificas; la variante `ed-l` a 640 px se recomienda "para una GPU donde puntua mas alto que ed-s", sin cifras de VRAM.
- Opciones de despliegue: ONNX Runtime y OpenVINO como dependencias de `pip install easydetect`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de vision).
- Con 10 millones de parametros, el modelo cabe con holgura en cualquier GPU de consumo en precision completa o INT8, aunque el proyecto esta disenado para ejecucion en CPU y NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tareas | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| easydetect (ed-s) | 10 M | Deteccion, segmentacion, keypoints, clasificacion | ONNX, OpenVINO, INT8 | Apache-2.0 (base), terminos por dataset | Hugging Face, PyPI, GitHub |
| DETR clasico | No disponible | Deteccion | PyTorch | Apache-2.0 | Hugging Face Transformers |
| YOLO (familia) | No disponible | Deteccion, segmentacion, pose | ONNX, PyTorch, TFLite | Segun variante (AGPL/otros) | Ultralytics, Hugging Face |
| RT-DETR | No disponible | Deteccion | PyTorch, ONNX | Apache-2.0 | Hugging Face, GitHub |

No se dispone de cifras de precision de easydetect para comparar directamente con DETR, YOLO o RT-DETR; la comparativa debe hacerse consultando las tablas del repositorio y los resultados publicados de cada alternativa. La diferencia principal de easydetect es su empaquetado como archivo unico ONNX con metadatos y su catalogo de 667 modelos especializados por dataset, frente a los modelos genericos de las alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento ni tool calling.
- Latencia en Raspberry Pi 4B de aproximadamente 318 ms por imagen a 320 px; insuficiente para aplicaciones de tiempo real estricto por encima de 3 fps en ese dispositivo.
- La licencia no es uniforme: la base `ed-s` es Apache-2.0, pero cada modelo hereda los terminos de su dataset (`dataset-terms`). Es obligatorio revisar la licencia concreta antes de cualquier uso comercial y mantener la atribucion.
- El repositorio ocupa 117,5 GB por el volumen de checkpoints, lo que puede penalizar la descarga y el almacenamiento en entornos limitados.
- La cuantizacion a 8 bits introduce una perdida de precision no cuantificada en la informacion disponible; el autor indica que los modelos se evaluan tambien en 8 bits, pero no se aportan las cifras en esta ficha.
- No se documentan sesgos conocidos, riesgo de alucinacion (no aplicable en vision) ni cobertura idiomatica.
- La informacion no detalla el numero de tokens de entrenamiento ni la composicion de los datasets; la calidad en dominios fuera de los 219 datasets cubiertos no esta garantizada.
- La etiqueta `inference: false` en la model card indica que no hay inferencia gestionada en Hugging Face; el despliegue es local o en infraestructura propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/leeyunjai/easydetect-hub
- Demo en navegador: https://themakerrobot.github.io/easydetect/
- Space de Hugging Face: https://huggingface.co/spaces/leeyunjai/easydetect
- Paquete PyPI: https://pypi.org/project/easydetect/
- GitHub: https://github.com/themakerrobot/easydetect
- Herramienta de entrenamiento (easydetect lab): https://github.com/themakerrobot/easydetect-lab/
- Aplicacion web de entrenamiento: https://themakerrobot.github.io/easydetect-lab/
- Licencia: https://huggingface.co/leeyunjai/easydetect-hub#licence
