# LibreYOLO/LibreYOLO26xl-obj365

## Resumen

LibreYOLO26xl-obj365 es el detector de objetos de tamano extra grande (xl) de la familia LibreYOLO26, publicado por LibreYOLO y entrenado sobre las 365 clases de Objects365 v2. Se distribuye como pesos preentrenados pensados como punto de partida para ajuste fino (fine-tuning) en conjuntos de datos propios, con una resolucion de entrada fija de 640x640 pixeles. Su licencia Apache 2.0 y su empaquetado en el paquete `libreyolo` (Python) lo sitian como alternativa abierta a otros detectores en tiempo real orientados a produccion.

Con 55,50 millones de parametros y 175,3 GFLOPs, alcanza 40,65 de box mAP 50:95 en la validacion de Objects365 v2, lo que lo convierte en el modelo de mayor precision de la gama Objects365 de LibreYOLO26. Es relevante ahora porque el ecosistema de deteccion en tiempo real mantiene una tension entre modelos cerrados y modelos abiertos con licencias permisivas; esta variante ofrece una base de preentrenamiento de 365 categorias, muy superior a las 80 de COCO, para tareas de dominio amplio.

La ficha resume la informacion publicada por el autor en la model card y en el model-index del repositorio. No hay datos disponibles sobre composicion exacta del dataset de entrenamiento, esquema de aumentos, hiperparametros ni latencias medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector tipo YOLO (familia LibreYOLO26), backbone HGNetv2 |
| Parametros totales | 55,50 M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica; entrada de imagen de 640 x 640 pixeles |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision; sin etiquetas de idioma en el repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), 223,3 MB; disponible via `libreyolo` |
| Familia / variante | LibreYOLO26 tamano xl, preentrenada en Objects365 v2 |
| Clases | 365 (Objects365 v2) |
| Tarea (pipeline) | object-detection |
| Biblioteca | `libreyolo` (>= 1.10.0) |
| FLOPs | 175,3 G |
| Hash SHA-256 de los pesos | `47059c9a971a53c8bcc1753e5e4360cb377c8bb70279b0961a39dc50460dafb7` |
| Tamano del repositorio | 0,2 GB |
| Descargas / likes (a fecha de consulta) | 236 / 1 |
| Fecha de creacion / actualizacion | 2026-12-24 / 2026-12-28 |

## Arquitectura y entrenamiento

LibreYOLO26xl-obj365 es un detector de un solo estadio de la familia LibreYOLO26, construido sobre un backbone HGNetv2 y orientado a deteccion en tiempo real. La model card no detalla la arquitectura del cuello (neck) ni de la cabeza de deteccion, ni el uso de mecanismos como attention lineal o asignacion dinamica de etiquetas, por lo que esos extremos deben considerarse no disponibles.

El proceso de entrenamiento publicado consta de dos etapas. Primero, el backbone HGNetv2 parte del checkpoint de Objects365 de D-FINE (`dfine_x_obj365.pth`), que a su vez arranca de pesos ImageNet de PaddleClas. Segundo, el detector completo se entrena sobre Objects365 v2 con sus 365 clases para producir este modelo. No hay informacion disponible sobre numero de tokens o imagenes vistas, composicion del dataset, tecnicas de aumento de datos, estrategia de RLHF/DPO (no aplica en deteccion) ni sobre decodificacion especulativa. El modelo `LibreYOLO26xl` para las 80 clases de COCO se obtuvo por ajuste fino a partir de este mismo checkpoint, lo que confirma la cadena de transferencia.

Entrenamiento e inferencia se realizan mediante el paquete `libreyolo` (a partir de la version 1.10.0), con API de tipo `model = LibreYOLO("LibreYOLO26xl-obj365.pt")` y `model.train(data="dataset.yaml", epochs=100)`. Los pesos se descargan en el primer uso.

## Capacidades

- Deteccion de objetos en imagen con cajas delimitadoras, entrenada sobre las 365 categorias de Objects365 v2.
- Resolucion de entrada fija de 640 x 640 pixeles.
- Punto de partida para ajuste fino en dominios propios mediante `model.train(...)` con ficheros YAML de dataset.
- Arquitectura orientada a inferencia en tiempo real (categoria "real-time" en las etiquetas del repositorio).
- Compatible con la gama LibreYOLO26, que cubre tareas de deteccion, segmentacion, pose, orientacion (OBB) y clasificacion en distintos tamanos.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision por computador.
- No se documentan capacidades especiales como modo de razonamiento, audio o multilingue.

## Casos de uso

- **Ajuste fino en deteccion de dominio especifico (retail, industria, agricultura)**: el modelo sirve como inicializacion con 365 clases ya aprendidas; en lugar de entrenar desde cero, se ajusta con un dataset propio y se mantiene la cabeza o se reemplaza por la de las clases objetivo, reduciendo episodios de entrenamiento y datos etiquetados necesarios.
- **Sistemas de vision en produccion con requisitos de tiempo real**: con 175,3 GFLOPs y 640 x 640 de entrada, encaja en pipelines de video en directo donde se necesita procesar varios fotogramas por segundo en GPU media o alta, siempre que se valide la latencia real en el hardware objetivo (no disponible en la model card).
- **Preetiquetado y asistencia a la anotacion**: al cubrir 365 clases, puede generar cajas candidatas sobre imagenes nuevas y usarse como autoetiquetador en herramientas de anotacion, con revision humana posterior, acelerando la creacion de datasets propios.
- **Tareas de recuperacion y conteo de objetos en grandes volumenes de imagenes**: el modelo permite indexar detecciones por clase (365 disponibles) para busqueda, auditoria de inventario o control de stock a partir de fotografias, alimentando una base de datos con las cajas y confidencias.
- **Sistemas de vigilancia y analisis de escenas con muchas categorias**: en escenarios con muchos tipos de objetos distintos (no solo las 80 de COCO), la cobertura de 365 clases reduce la necesidad de modelos especializados por categoria, aunque no se garantiza el rendimiento en clases raras.
- **Integracion en flujos de CI/CD de modelos de vision**: el paquete `libreyolo` permite instalar (`pip install -U libreyolo`), cargar el checkpoint, evaluar sobre un conjunto de validacion y entrenar dentro de un pipeline automatizado, con versionado de pesos mediante el SHA-256 publicado.
- **Prototipado rapido y notebooks**: existe un notebook de inicio rapido en Colab en el repositorio `libreyolo26`, lo que facilita la evaluacion inicial sin infraestructura local.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card, sobre la validacion de Objects365 v2 (los propios autores advierten que no son comparables con las puntuaciones de COCO):

| Modelo | Box mAP 50:95 | Box mAP 50 | Parametros (M) | FLOPs (G) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-obj365 | 21,7 | 30,6 | 3,46 | 9,1 |
| LibreYOLO26s-obj365 | 30,8 | 41,0 | 9,30 | 28,1 |
| LibreYOLO26m-obj365 | 32,9 | 43,1 | 12,53 | 39,6 |
| LibreYOLO26l-obj365 | 37,5 | 48,4 | 31,67 | 96,4 |
| **LibreYOLO26xl-obj365** | **40,6** (40,65 declarado en el model-index) | **51,6** | **55,50** | **175,3** |

El modelo tambien aparece en la tabla de la familia LibreYOLO26 como variante Objects365 dentro del tamano xl, con 40,6 de box mAP. Las otras tareas del tamano xl en COCO (detect 57,7; segment 49,5; pose 72,4; orient 43,3; classify top-1 84,3) corresponden a modelos distintos de la misma familia y no son directamente comparables con esta variante de 365 clases.

No hay datos publicados en la informacion disponible sobre latencia, throughput, evaluaciones por clase, ni sobre benchmarks de terceros que verifiquen los resultados (el model-index marca los resultados como `verified: false`).

## Requisitos de hardware

- **VRAM estimada**: no publicada por el autor. Como referencia orientativa, un modelo de 55,50 M de parametros en precision de 16 bits ocupa del orden de 110 MB en pesos, mas activaciones y batching; la memoria real dependera del tamano de lote, la resolucion y el motor de inferencia (no confirmado por el autor).
- **GPU recomendadas**: no disponibles. Por el numero de FLOPs (175,3 G por imagen a 640 x 640) es un modelo orientado a GPU con cierto margen de rendimiento; en CPU la latencia sera previsiblemente alta, aunque no hay mediciones en la informacion aportada.
- **Cabe en GPU de consumo**: el tamano del conjunto de pesos (223,3 MB) hace plausible su ejecucion en GPU de consumo modernas (gama RTX), pero el autor no publica requisitos ni pruebas especificas con modelos concretos.
- **Opciones de despliegue**: la via oficial es el paquete Python `libreyolo`. No se mencionan integraciones oficiales con vLLM, llama.cpp, Ollama ni TGI, ni exportaciones a formatos como ONNX, TensorRT o GGUF. La cuantizacion no esta documentada.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

No hay comparativas de terceros en la informacion proporcionada. La unica comparacion disponible es interna a la familia Objects365 de LibreYOLO26:

| Modelo | Parametros (M) | FLOPs (G) | Objects365 box mAP 50:95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| LibreYOLO26s-obj365 | 9,30 | 28,1 | 30,8 | Apache 2.0 | Hugging Face |
| LibreYOLO26l-obj365 | 31,67 | 96,4 | 37,5 | Apache 2.0 | Hugging Face |
| LibreYOLO26xl-obj365 | 55,50 | 175,3 | 40,65 | Apache 2.0 | Hugging Face |
| LibreYOLO26xl (COCO) | No disponible | No disponible | No aplica (COCO, 57,7 mAP en 80 clases) | Apache 2.0 | Hugging Face |

Para comparativas con modelos de otras familias (por ejemplo, detectores comerciales o de terceros) la informacion disponible no incluye datos verificables, por lo que se marca como no disponible.

## Limitaciones y advertencias

- **Datos de entrenamiento parcialmente documentados**: solo se describe la cadena de inicializacion (D-FINE Objects365 y PaddleClas ImageNet) y el entrenamiento sobre Objects365 v2; se desconoce la composicion exacta del dataset, el numero de imagenes, los hiperparametros y las tecnicas de aumento, lo que dificulta reproducir o auditar el entrenamiento.
- **Resultados no verificados**: el model-index marca los resultados como `verified: false`. No hay evaluacion independiente que confirme los valores de 40,65 y 51,6.
- **Riesgo de sesgo**: no se publica analisis de sesgos por clase ni de rendimiento diferencial entre categorias de Objects365, ni sobre dominios poco representados (pocas imagenes por clase).
- **Rendimiento en clases raras**: Objects365 v2 tiene 365 clases; las categorias con menor frecuencia en el dataset pueden presentar una precision muy inferior a la media, algo que no se reporta por clase.
- **Resolucion fija**: la entrada es de 640 x 640; objetos muy pequenos o escenas de alta resolucion pueden requerir redimensionado y perder detalle.
- **No es un modelo multimodal ni de lenguaje**: no genera texto, no acepta instrucciones en lenguaje natural ni soporta tool calling; cualquier caso de uso debe construirse sobre las cajas detectadas.
- **Licencia Apache 2.0**: permite uso comercial y distribucion, pero conviene revisar el fichero NOTICE, que recoge los creditos de la obra previa (D-FINE, PaddleClas), y cumplir las condiciones del paquete `libreyolo` utilizado.
- **Dependencia de la biblioteca**: la carga se hace via `libreyolo` >= 1.10.0; el formato de los pesos es `.pt` propietario y no se documentan exportaciones estandar.
- **Latencia sin medir**: no hay cifras oficiales de latencia ni de throughput, por lo que cualquier despliegue en produccion debe medirse en el hardware objetivo.
- **Uso recomendado por el autor**: el propio autor indica que esta variante es un punto de partida para ajuste fino; usarla tal cual con las 365 clases solo tiene sentido si el dominio objetivo se parece a Objects365.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/LibreYOLO/LibreYOLO26xl-obj365
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio GitHub de LibreYOLO26 (paper repo): https://github.com/LibreYOLO/libreyolo26
- Documentacion de modelos LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de todos los modelos LibreYOLO26 en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo LibreYOLO26xl (80 clases COCO): https://huggingface.co/LibreYOLO/LibreYOLO26xl
- Checkpoint de D-FINE Objects365 usado para inicializar el backbone: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_x_obj365.pth
- DOI de cita (Zenodo): https://doi.org/10.5281/zenodo.25725781
- Imagen de portada: https://huggingface.co/datasets/LibreYOLO/LibreYOLO26-assets/resolve/main/banner-LibreYOLO26xl-obj365.png
- Ilustracion de tareas y tamanos: https://huggingface.co/datasets/LibreYOLO/LibreYOLO26-assets/resolve/main/strip-LibreYOLO26xl-obj365.webp
