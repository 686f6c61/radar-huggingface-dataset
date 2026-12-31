# leeyunjai/easydetect-hub

## Resumen

easydetect hub es una coleccion de 739 modelos de vision por computador listos para ejecutar, entrenados sobre 219 datasets publicos y distribuidos por el autor leeyunjai bajo el formato de un unico fichero `.onnx` autocontenido. El repositorio agrupa detectores de objetos (cajas), modelos de segmentacion (mascaras), estimadores de keypoints y clasificadores de imagen, todos derivados de la familia DETR en su variante ed-s (en torno a 10 millones de parametros) y en la variante mas grande ed-l pensada para GPU.

El interes practico del proyecto reside en la ausencia total de dependencias de PyTorch en inferencia: la libreria `easydetect` sobre PyPI incluye ONNX Runtime y OpenVINO, de modo que cada modelo se carga desde un unico fichero que embebe los nombres de clase y los umbrales de deteccion. Los modelos ed-s operan a 320 px y 640 px, con ficheros cuantizados a 8 bits (int8) para Raspberry Pi y CPU de portatil, mientras que ed-l se orienta a GPU a 640 px.

Se trata, por tanto, de un catalogo de modelos de deteccion y clasificacion de proposito especifico, no de un modelo fundacional generativo: cubre 211 tareas de deteccion con cajas, 11 con mascaras, 3 con keypoints y 77 de clasificacion, con cobertura tematica que va desde COCO, Oxford-IIIT Pet o AP-10K hasta dominios industriales, agricolas, medicos y de seguridad (deteccion de fuego en D-Fire, cabezas de trigo en GWHD, residuos en Recode waste, piezas de ajedrez o barajas en RF100).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR sin NMS (familia ed-s / ed-l); el material indica que ed-s es un DETR en tiempo real de ~10M de parametros |
| Parametros totales | ed-s: ~10M; ed-l: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision) |
| Tipos de cuantizacion | int8 (ficheros de 8 bits), ademas de pesos sin cuantizar |
| Idiomas soportados | no disponible (tarea visual) |
| Licencia | other / dataset-terms (enlace en la model card: https://huggingface.co/leeyunjai/easydetect-hub#licence) |
| Formato de pesos | ONNX (un unico `.onnx` por modelo, con nombres de clase y umbral embebidos); exportacion tambien para OpenVINO |

Resoluciones y variantes disponibles:

| Variante | Resoluciones | Uso previsto |
|---|---|---|
| ed-s | 320 px y 640 px | CPU, NPU Intel, Raspberry Pi |
| ed-l | 640 px (y 224 px en un caso de clasificacion) | GPU |

Recuento de modelos por tarea:

| Tarea | Datasets | Modelos |
|---|---|---|
| Deteccion (cajas) | 211 | 633 |
| Segmentacion (mascaras) | 11 | 22 |
| Keypoints | 3 | 6 |
| Clasificacion | 77 | 78 |
| Total | 219 | 739 |

## Arquitectura y entrenamiento

La model card describe los modelos como DETR en tiempo real, sin NMS que ajustar, con la variante ed-s de unos 10 millones de parametros. La familia se acompaña de una variante mayor, ed-l, orientada a GPU a 640 px. El proyecto no documenta en el material disponible el numero de tokens de entrenamiento (no aplica en vision), la composicion exacta de los datasets ni si se aplico RLHF o DPO; estos datos figuran como no disponibles.

Cada modelo se entrena sobre el conjunto de anotaciones de un dataset publico concreto y se evalua sobre las imagenes de validacion del propio dataset siguiendo la metodologia de COCO, incluyendo la version cuantizada a 8 bits. El empaquetado en un unico fichero ONNX con las etiquetas y los umbrales embebidos elimina la necesidad de un grafo de preprocesado externo. Los modelos ed-l de clasificacion son escasos (1 frente a 77 en ed-s) y no hay modelos ed-l para segmentacion ni keypoints segun la tabla del repositorio. Para reentrenar con datos propios el autor ofrece easydetect lab, y solo en ese caso se requiere PyTorch.

## Capacidades

- Deteccion de objetos con cajas delimitadoras en 211 datasets publicos (633 modelos), sin postprocesado NMS.
- Segmentacion de instancias mediante mascaras en 11 datasets (22 modelos).
- Estimacion de keypoints en 3 datasets (6 modelos).
- Clasificacion de imagen en 77 datasets (78 modelos).
- Ejecucion en un unico fichero ONNX con etiquetas y umbrales incluidos, usando ONNX Runtime u OpenVINO.
- Compatibilidad con cuantizacion int8 para dispositivos de borde (Raspberry Pi 4B, NPU Intel).
- Modos de demo interactiva en navegador para Quick, Draw! (clasificacion de 100 clases infantiles y deteccion de multiples dibujos en un lienzo) y version ampliada de 345 clases.
- No dispone de tool calling, function calling, generacion de texto, razonamiento o capacidades multilingues: es un catalogo de modelos visuales de proposito especifico.

## Casos de uso

- Deteccion de fuego y humo en vigilancia ambiental: el modelo D-Fire (variantes ed-s a 320 y 640 px con clasificacion) permite procesar fotogramas en una Raspberry Pi o en una CPU sin GPU ni PyTorch, integrándose en camaras IP con inferencia local.
- Agricultura de precision en cabezas de trigo (GWHD 2021): el detector ed-s/ed-l posibilita contar espigas en parcelas experimentales, usando la variante de 320 px en dispositivos embebidos de campo y la de 640 px para analisis de mayor precision.
- Gestion de residuos y reciclaje con Recode waste: un clasificador y detector integrado en una linea conveyor ordena residuos por categoria usando OpenVINO sobre NPU Intel a 26-38 ms por imagen a 640 px, con un unico fichero ONNX desplegado en el PLC o gateway.
- Reconocimiento de estado animal en ganaderia (SwinePose): la variante de deteccion y keypoints permite estimar la postura de cerdos en granjas, procesando video con inferencia en borde y sin hardware GPU.
- Clasificacion de mascotas y razas (Oxford-IIIT Pet): aplicaciones de identificacion en movil o web con ed-s/ed-l donde la mascara de segmentacion permite recortar la region del animal y clasificar la raza con un solo fichero de modelo.
- Vision en videojuegos y cartas (Rf100 poker-cards, uno-deck, chess-pieces): deteccion y clasificacion de piezas de ajedrez o barajas en tiempo real desde camara web, con latencia de decenas de milisegundos por fotograma en CPU.
- Documentos y pantallas (categoria documental del catalogo): extraccion de regiones de interes en imagenes de documentos y pantallas mediante deteccion sin NMS, apto para pipelines de captura con bajo coste de infraestructura.
- Microbiologia y ambito medico (categoria del catalogo): deteccion y clasificacion de estructuras en imagenes de microscopia con modelos listos para ejecutar, evitando mantener entornos PyTorch en el puesto experimental.
- Prototipado e investigacion: el catalogo de 219 datasets y sus puntuaciones COCO publicadas permiten comparar rapidamente enfoques en dominios de nicho antes de entrenar un modelo propio con easydetect lab.

## Benchmarks y rendimiento

La model card indica que cada modelo se evalua sobre las imagenes de validacion de su propio dataset "a la manera de COCO", incluida la version de 8 bits, pero las cifras concretas se encuentran en las tablas y paginas individuales del repositorio, no en el texto proporcionado. Por tanto, en la informacion disponible no figuran resultados numericos de benchmarks (mAP, precisión, etc.) del catalogo.

| Dato | Fuente | Valor |
|---|---|---|
| mAP por modelo | tablas y paginas del hub | no disponible en el texto proporcionado |
| Latencia ed-s a 640 px en CPU Intel | model card | 26 ms por imagen |
| Latencia ed-s a 640 px en NPU Intel (OpenVINO) | model card | 38 ms por imagen |
| Latencia ed-s a 320 px, 8 bits, Raspberry Pi 4B | model card | 318 ms por imagen |

## Requisitos de hardware

- RAM/VRAM: ed-s ronda los 10 millones de parametros, por lo que la inferencia en ONNX Runtime o OpenVINO cabe en CPU y en Raspberry Pi; las variantes int8 reducen el tamaño del fichero y el uso de memoria. VRAM exacta no disponible.
- GPU recomendadas: ed-l se orienta a GPU a 640 px (la model card no cita modelos concretos como A100, H100 o RTX 4090); ed-s funciona en CPU, NPU Intel y Raspberry Pi.
- Cabe en hardware consumer: si, los modelos ed-s estan disenados para portatil, NPU y Raspberry Pi 4B; no se dan requisitos minimos de memoria publicados.
- Despliegue: ONNX Runtime y OpenVINO a traves de la libreria `easydetect` (pip), sin PyTorch en inferencia; PyTorch solo para fine-tuning con easydetect lab. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia medida: 26 ms (CPU Intel, 640 px), 38 ms (NPU Intel via OpenVINO, 640 px) y 318 ms (Raspberry Pi 4B, 320 px, 8 bits). Throughput maximo no disponible.

## Comparativa con modelos similares

La informacion proporcionada no incluye una comparativa oficial con otros modelos; a continuacion se contrastan caracteristicas publicas del hub con alternativas habituales de deteccion de proposito general, aunque los datos de terceros no estan en la fuente y deben verificarse:

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| easydetect hub (ed-s / ed-l) | DETR sin NMS, un unico ONNX por tarea | ~10M (ed-s); ed-l no disponible | 320 px y 640 px | dataset-terms | Hugging Face, PyPI, GitHub, Space |
| YOLO (familia) | CNN/transformer con NMS | varias escalas | varias resoluciones | depende de la version | amplia |
| DETR original (Facebook) | Transformer + Hungarian | ~40M y mayor | 512 px tipico | Apache-2.0 | amplia |
| Grounding DINO / OWL-ViT | deteccion guiada por texto | grandes | variable | variables | amplia |

Los valores de terceros no provienen de la model card de easydetect y se incluyen solo como referencia de categoria; para una comparacion rigurosa seria necesaria una evaluacion con los datos de validacion del propio catalogo, que no estan en el texto disponible.

## Limitaciones y advertencias

- Sesgos: cada modelo hereda los sesgos y la distribucion del dataset publico de entrenamiento (por ejemplo, clase de objetos, iluminacion o geografia del conjunto); no hay evaluacion de sesgos en la documentacion disponible.
- Alucinacion / falsos positivos: la umbralizacion viene embebida en el fichero ONNX; sin recalibrado pueden aparecer detecciones espurias en dominios distintos al de entrenamiento.
- Alcance limitado: el catalogo son modelos especializados por dataset, no un modelo generico; un modelo entrenado para una tarea concreta no generaliza a otras categorias.
- Cobertura de ed-l: solo hay un modelo ed-l de clasificacion y ninguno de segmentacion o keypoints; para esas tareas solo existen las variantes ed-s.
- Idioma: no aplica; son modelos visuales, y no se ofrecen etiquetas en castellano.
- Licencia: se declara `other` con nombre `dataset-terms` y un enlace a la seccion de licencia del repositorio; es imprescindible revisar esas condiciones antes de uso comercial o redistribucion, ya que no es una licencia permisiva estandar como Apache-2.0 o MIT.
- Tamano del repositorio: 146,5 GB; descargar el hub completo no es viable en entornos con disco limitado, hay que bajar solo las carpetas de interes.
- Inferencia: la model card declara `inference: false` en los metadatos de Hub, es decir, no se usa el widget de inferencia de Hugging Face; la ejecucion se realiza fuera del Hub con la libreria easydetect.
- Versionado: repositorio actualizado en diciembre de 2026 con creacion en noviembre de 2026; la parte de entrenamiento propio (easydetect lab) es un recien llegado y su madurez no esta documentada en el material.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leeyunjai/easydetect-hub
- Seccion de licencia: https://huggingface.co/leeyunjai/easydetect-hub#licence
- Demostracion en navegador: https://themakerrobot.github.io/easydetect/
- Space de Hugging Face: https://huggingface.co/spaces/leeyunjai/easydetect
- Paquete PyPI: https://pypi.org/project/easydetect/
- Repositorio en GitHub: https://github.com/themakerrobot/easydetect
- easydetect lab (entrenamiento): https://themakerrobot.github.io/easydetect-lab/
- Ejemplo Quick, Draw! interactivo: https://themakerrobot.github.io/easydetect/try.html#quickdraw-100/ed-s-224-cls
- Ejemplo deteccion Quick, Draw!: https://themakerrobot.github.io/easydetect/try.html#quickdraw-det-100/ed-s-640
