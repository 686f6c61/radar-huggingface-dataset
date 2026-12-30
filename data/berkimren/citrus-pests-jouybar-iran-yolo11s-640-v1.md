# berkimren/citrus-pests-jouybar-iran-yolo11s-640-v1

## Resumen

`citrus-pests-jouybar-iran-yolo11s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO11S, entrenado para identificar plagas en plantaciones de citricos de los huertos de Jouybar (Iran). Lo publica el usuario de Hugging Face `berkimren` y se distribuye con pesos `best.pt` en formato Ultralytics, listo para inferencia con la libreria `ultralytics`.

El modelo resuelve un problema agronomico concreto: la deteccion automatica de 10 clases de plagas de citricos a partir de imagenes de campo. Se ha entrenado a partir de pesos preentrenados en COCO, a resolucion de 640 px y durante un maximo de 100 epocas en una sola GPU, sobre un conjunto de 468 imagenes de 512x512 px con 2.160 cajas anotadas.

Su relevancia es limitada pero practica: es un baseline de referencia para esa plaga y esa region geografica, con una licencia AGPL-3.0 condicionada por Ultralytics. El rendimiento global es moderado (mAP@50 de 61,9 %), con clases muy bien resueltas y otras claramente deficitarias, lo que lo hace util sobre todo como punto de partida y no como sistema listo para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, familia YOLO, red de deteccion de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no es MoE (no aplica) |
| Longitud de contexto | no aplica (modelo de vision por imagen, entrada de 640 px) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt` de Ultralytics; no se documentan build GGUF, TensorRT ni INT8) |
| Idiomas soportados | no disponible (modelo de vision, no de lenguaje) |
| Licencia | AGPL-3.0 (los pesos, por descender de Ultralytics YOLO; uso comercial requiere licencia Enterprise de Ultralytics) |
| Formato de pesos | Ultralytics PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

YOLO11S es una red convolucional de deteccion en una etapa de la familia YOLO11 de Ultralytics, pensada para inferencia en tiempo real. La model card no detalla la estructura interna (backbone, cuello, cabeza) ni innovaciones especificas; se limita a indicar que se partio de pesos preentrenados en COCO y se entreno a 640 px, hasta 100 epocas, en una unica GPU mediante la plataforma EVREN.

El conjunto de entrenamiento proviene de `berkimren/citrus-pests-jouybar-iran-yolo` (CC BY 4.0, DOI 10.5281/zenodo.25292487): 468 imagenes de movil de 512x512 px con 2.160 cajas, derivadas de 2.158 poligonos de origen. El split por imagen es aleatorio y se mantiene: 330 de entrenamiento, 93 de validacion y 45 de test. Se eliminaron 12 imagenes sin etiquetas porque en ellas se ven plagas. Dos nombres de clase se corrigieron segun el README del origen: `Diaspididae` pasa a ser `Aonidiella aurantii`, y `dens Parlatoria ziziphi` se convierte en una clase de colonia densa. En las colonias densas no se etiquetan todos los insectos, y la anotacion la realizo un unico anotador. No se documenta RLHF, DPO ni reentrenamiento adicional; tampoco datos de aumento o metodos de regularizacion.

## Capacidades

- Deteccion de objetos en imagenes RGB de campo, con 10 clases de plagas de citricos: `Dialeurodes citri`, `Aonidiella aurantii`, `Parlatoria ziziphi`, `Planococcus citri`, `Parlatoria ziziphi dense colony`, `aphids`, `Icerya purchasi`, `Lepidosaphes beckii`, `Pulvinaria aurantii` y `leafminer`.
- Localizacion con cajas delimitadoras y, derivado, conteo de individuos por imagen o por region de la planta.
- Inferencia de una etapa con entrada de 640 px, adecuada para flujo de imagen en tiempo real.
- Integracion con la API de Ultralytics (`YOLO(...).predict`), que proporciona coordenadas, etiquetas y puntuaciones de confianza.
- No soporta generacion de texto, razonamiento simbolico, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.
- No se documentan modos especiales (thinking, segmentacion, pose, vision multimodal ni audio).

## Casos de uso

- Monitoreo de plagas en campo con movil: el modelo clasifica y localiza infestaciones en fotos de 512-640 px tomadas en el huerto, utilizando la misma distribucion de datos que JE el conjunto de origen (imagenes de movil en plantaciones de Jouybar).
- Triaje asistido para tecnicos agricolas: sirve como primera pasada que marca visualmente las areas con mayor densidad de insectos para que un especialista revise solo las imagenes prioritarias.
- Conteo de poblacion de cochinillas: las clases `Aonidiella aurantii` (AP@50 81,5 %) y `Dialeurodes citri` (95,1 %) son las mejor resueltas y permiten estimar abundancia en hojas o ramas cuando la densidad es moderada.
- Datos de entrada para modelos de pronostico de riesgo: las detecciones geolocalizadas por parcela y fecha pueden alimentar modelos de seguimiento temporal de infestaciones.
- Generacion de bases de datos anotadas para reentrenamiento: las predicciones se pueden revisar y corregir para ampliar el conjunto de entrenamiento en nuevas plantaciones o variedades de citricos.
- Integracion en aplicaciones de campo sin conexion: al ser un modelo pequeno de una etapa, cabe en dispositivos con GPU modestas o en portatiles y se puede usar en una aplicacion de escritorio o movil con `ultralytics`.
- Evaluacion comparativa de arquitecturas: su mAP y su curva por clase lo hacen util como referencia de YOLO11S en una tarea agricola especifica frente a versiones mas grandes o mas pequenas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente) sobre el conjunto de deteccion de plagas de citricos de Jouybar, Iran, con 10 clases.

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,61932 (61,9 %) |
| box mAP@50-95 | 0,39526 (39,5 %) |
| Precision | 59,3 % |
| Recall | 58,0 % |

Desglose por clase (según la model card):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Dialeurodes citri | 95,1 % | 87,3 % | 86,7 % |
| Aonidiella aurantii | 81,5 % | 74,0 % | 77,6 % |
| Parlatoria ziziphi | 70,2 % | 65,2 % | 65,8 % |
| Planococcus citri | 69,3 % | 59,2 % | 69,2 % |
| Parlatoria ziziphi dense colony | 59,2 % | 49,7 % | 63,9 % |
| aphids | 58,6 % | 66,1 % | 51,5 % |
| Icerya purchasi | 52,8 % | 42,5 % | 48,5 % |
| Lepidosaphes beckii | 48,0 % | 50,0 % | 60,0 % |
| Pulvinaria aurantii | 38,5 % | 48,5 % | 30,8 % |
| leafminer | 17,3 % | 15,6 % | 24,0 % |

No se han publicado en la informacion disponible resultados de benchmarks frente a otros modelos en MMLU, HumanEval, GSM8K u otras tareas ajenas a la deteccion de objetos; dichos benchmarks no aplican a un modelo de vision de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion. Como referencia habitual de la familia YOLO11S a 640 px, el modelo de pesos es de decenas de MB (el repositorio figura como 0,0 GB) y la inferencia en FP16 cabe holgadamente en cualquier GPU con 4-8 GB de VRAM; no obstante, no es un dato publicado por el autor.
- GPU recomendadas: no se indican. El entrenamiento se realizo en una sola GPU de la plataforma EVREN sin especificar modelo. Para inferencia, cualquier GPU consumer con soporte CUDA (por ejemplo GTX 16xx o RTX 20xx en adelante) es suficiente en terminos de capacidad de memoria.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas. Tambien es viable en CPU para lotes pequenos, con mayor latencia.
- Opciones de despliegue: `ultralytics` (API Python, CLI), exportacion estandar de Ultralytics a TensorRT, ONNX, OpenVINO o TFLite segun convenga; no se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI, herramientas de inferencia de modelos de lenguaje que no son aplicables.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible modelos directamente comparables publicados para la misma tarea (deteccion de estas 10 plagas de citricos en la region de Jouybar). Como referencia de categoria, la comparativa se limita a describir la posicion generica dentro de la familia YOLO11.

| Aspecto | citrus-pests-jouybar-iran-yolo11s-640-v1 | YOLO11n (referencia general) | YOLO11m/l (referencia general) |
|---|---|---|---|
| Tarea | Deteccion de plagas de citricos (10 clases) | Deteccion general COCO (80 clases) | Deteccion general COCO (80 clases) |
| Parametros | no disponible | no disponible | no disponible |
| Contexto / resolucion de entrada | 640 px | 640 px (estandar) | 640 px (estandar) |
| Rendimiento en la tarea | mAP@50 61,9 %; mAP@50-95 39,5 % | no evaluado en este dataset | no evaluado en este dataset |
| Licencia | AGPL-3.0 | AGPL-3.0 | AGPL-3.0 |
| Disponibilidad | Hugging Face, repo `best.pt` | Pesos oficiales Ultralytics | Pesos oficiales Ultralytics |

No se dispone de mAP comparativos verificables entre estos modelos en el conjunto de Jouybar, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Rendimiento bajo en clases concretas: `leafminer` (AP@50 17,3 %, precision 15,6 %, recall 24,0 %) y `Pulvinaria aurantii` (38,5 %) no alcanzan precisiones fiables para decision automatizada.
- Riesgo de alucinacion o falsos positivos y falsos negativos alto: la precision media del 59,3 % y el recall del 58,0 % implican detecciones tanto espureas como ausentes, sobre todo en clases poco representadas.
- Ambiguedad de etiquetado: en las colonias densas de `Parlatoria ziziphi` no se etiquetan todos los individuos, por lo que el modelo no cuenta de forma consistente y el AP esta subestimado o sesgado.
- Subjetividad de las etiquetas: un unico anotador dibujo todas las cajas, por lo que las etiquetas no tienen acuerdo inter-anotador y pueden estar sesgadas hacia su criterio.
- Conjunto pequeno y de una unica region: 468 imagenes de movil de huertos de Jouybar (Iran). La generalizacion a otras variedades, condiciones de iluminacion, camaras o paises no esta validada.
- Resolucion de origen limitada: las imagenes son de 512x512 px, mientras que el modelo se entreno a 640 px, lo que puede afectar la deteccion de insectos pequenos tras el reescalado.
- Restriccion de licencia: los pesos estan bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial exige la licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y obligan a citar a los autores del dataset.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones conversacionales; funciona solo como detector.
- Resultados no verificados: el autor declara `verified: false` en la model card, y las metricas son de validacion interna, no de una evaluacion independiente.
- Advertencia de citacion: si se utiliza el modelo en publicaciones, debe citarse el dataset de Yoosefi Lafooraki y Shayanmehr (2026), Zenodo, DOI 10.5281/zenodo.25292487.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/citrus-pests-jouybar-iran-yolo11s-640-v1
- Dataset en Hugging Face: https://huggingface.co/datasets/berkimren/citrus-pests-jouybar-iran-yolo
- DOI del dataset en Zenodo: https://doi.org/10.5281/zenodo.25292487
- Pagina de entrenamiento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/narenciye-zararlisi-tespiti-jouybar-bahceleri-yolo11s
- Documentacion de Ultralytics YOLO: https://docs.ultralytics.com/
