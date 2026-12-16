# datatiles/maritime

## Resumen

Maritime v2 es un detector de objetos especializado en embarcaciones, publicado por el usuario datatiles en Hugging Face. El modelo detecta una unica clase, `boat`, que agrupa cualquier tipo de embarcacion, desde barcos pequenos hasta portacontenedores y buques de guerra. Se distribuye en formato ONNX con una resolucion de entrada de 960x960, aunque acepta fotogramas de cualquier tamano, incluido 4K.

El repositorio incluye, ademas del modelo (`maritime-v2-960.onnx`), un script de inferencia (`boats.py`) que procesa imagenes, videos y flujos RTSP de camaras, aplicando NMS con IoU 0.7 y un umbral de confianza por defecto de 0.4. El modelo declara un mAP50 medio de 0.917 sobre 19 conjuntos de prueba maritimos publicos, frente a 0.780 de un detector generico entrenado en COCO del mismo tamano.

Su relevancia radica en la especializacion: para tareas de vigilancia maritima, trafico portuario o analisis de video costero, un detector de una sola clase afinado en dominio ofrece una precision notablemente superior a la de detectores generalistas, con un despliegue sencillo via ONNX Runtime (CPU, OpenVINO en Intel o GPU NVIDIA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (detector de objetos en formato ONNX; familia no especificada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | No disponible (se distribuye un unico ONNX a 960x960) |
| Idiomas soportados | No aplica |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`maritime-v2-960.onnx`) |
| Resolucion de entrada | 960x960 (acepta cualquier tamano de fotograma, incluido 4K) |
| Clases | 1 (`boat`) |
| Salida | Tensor `(1, 5, 18900)`: cx, cy, w, h, score |
| NMS | IoU 0.7 (aplicado en `boats.py`) |
| Umbral de confianza por defecto | 0.4 (`--conf`) |
| Tamano del repositorio | 0.1 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del detector (no se especifica si es una familia YOLO, DETR u otra), ni el numero de parametros, ni la composicion del dataset de entrenamiento o el numero de imagenes utilizadas. Lo unico documentado es que se trata de un detector de una sola clase exportado a ONNX con entrada de 960x960 y una salida de 18.900 predicciones candidatas en formato centro-ancho-alto-puntuacion, lo que es consistente con un detector denso tipo anchor-free o basado en rejilla.

El autor reporta que el modelo fue evaluado sobre 19 conjuntos de prueba maritimos publicos, obteniendo un mAP50 medio de 0.917, y lo compara con un detector generico entrenado en COCO del mismo tamano, que alcanza 0.780 en la clase `boat`. No se documenta si hubo tecnicas de aumento de datos, destilacion, RLHF (no aplica) ni procesos de post-entrenamiento. Tampoco se indica la fecha de entrenamiento ni la version exacta de la que deriva "v2".

## Capacidades

- Deteccion de embarcaciones de una unica clase (`boat`), cubriendo desde barcos pequenos hasta portacontenedores y buques de guerra.
- Procesamiento de imagenes individuales, archivos de video y flujos RTSP de camaras en directo.
- Inferencia sobre fotogramas de cualquier resolucion, incluidos 4K, con entrada interna de 960x960.
- Muestreo configurable de fotogramas en video (`--every N`).
- Ejecucion en CPU con ONNX Runtime, aceleracion en CPU Intel mediante OpenVINO (`--device openvino`) y en GPU NVIDIA mediante `onnxruntime-gpu`.
- Salida en coordenadas de pixel de la imagen original, con puntuacion por deteccion y NMS integrado en el script.
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni capacidades multilingues (es un detector de objetos, no un modelo de lenguaje).

## Casos de uso

- Vigilancia de puertos y costas: el modelo puede analizar flujos RTSP de camaras fijas y emitir detecciones en tiempo real con `--every 5`, lo que permite monitorizar el trafico de embarcaciones en una zona portuaria sin infraestructura GPU dedicada.
- Analisis forense de video maritimo: procesar grabaciones de camaras costeras o de satelite para localizar y contar embarcaciones en fotogramas concretos, aprovechando que acepta resoluciones 4K y devuelve coordenadas en pixeles de la imagen original.
- Control de accesos en zonas restringidas: integrar el detector en un pipeline que dispare alertas cuando se detecte una embarcacion dentro de una region de interes (ROI) definida sobre la imagen, con el umbral `--conf` ajustable para reducir falsos positivos.
- Monitorizacion de trafico en canales y rios: contar embarcaciones que cruzan una linea virtual en video, usando el muestreo `--every N` para ajustar la tasa de procesamiento al ancho de banda disponible.
- Procesamiento batch de imagenes de satelite o dron: ejecutar `boats.py` sobre directorios de imagenes para inventariar embarcaciones en una zona, con salida en texto plano facil de parsear (`x1,y1,x2,y2,score`).
- Sistemas embebidos en CPU: al distribuirse como ONNX y soportar OpenVINO en Intel, el modelo puede desplegarse en equipos sin GPU en muelles, faros o estaciones remotas, con un coste de inferencia bajo comparado con detectores genericos.
- Preliminar para pipelines de analitica maritima: usar las detecciones como entrada para un segundo modelo (clasificacion de tipo de buque, seguimiento multi-objeto) en un sistema de gestion de flota o de seguridad portuaria.

## Benchmarks y rendimiento

| Metrica | Maritime v2 | Detector generico COCO del mismo tamano (clase `boat`) |
|---|---|---|
| mAP50 medio (19 conjuntos de prueba maritimos publicos) | 0.917 | 0.780 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, mAP50-95, precision/recall por conjunto, latencia o throughput) en la informacion disponible. Tampoco se especifica el nombre exacto del detector generico de comparacion ni su arquitectura.

## Requisitos de hardware

- El repositorio ocupa 0.1 GB, por lo que el archivo ONNX es pequeno y cabe holgadamente en cualquier GPU consumer.
- VRAM estimada: no disponible de forma explicita; por el tamano del modelo (inferior a 100 MB) y la entrada de 960x960, es previsible que requiera menos de 1-2 GB de VRAM en GPU, aunque el dato no esta confirmado en la documentacion.
- GPU recomendadas: no se especifican modelos concretos. El autor indica que en NVIDIA se use `onnxruntime-gpu`, lo que permite ejecutar en cualquier GPU NVIDIA compatible con CUDA.
- Cabe en GPU consumer: si, por el tamano del archivo, aunque no se documentan modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: ONNX Runtime (CPU), OpenVINO en CPU Intel (`pip install openvino` y `--device openvino`), ONNX Runtime GPU en NVIDIA (`onnxruntime-gpu`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles. El script permite procesar video con `--every N` para reducir la carga, pero no se publican cifras de FPS.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Entrada | mAP50 (maritimo) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Maritime v2 (datatiles) | Detector de objetos | 1 (`boat`) | 960x960 | 0.917 (media en 19 conjuntos) | AGPL-3.0 | ONNX |
| Detector generico COCO del mismo tamano | Detector de objetos | 80 (COCO) | No disponible | 0.780 en clase `boat` | No disponible | No disponible |
| Otros detectores maritimos especializados | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada por el autor es frente a un detector generico entrenado en COCO del mismo tamano, sobre el que Maritime v2 obtiene una ventaja de 0.137 puntos de mAP50 en la clase `boat`. No se dispone de datos de otros detectores especializados en dominio maritimo para establecer una comparativa mas amplia.

## Limitaciones y advertencias

- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial en productos o servicios distribuidos o expuestos por red puede obligar a liberar el codigo fuente bajo la misma licencia. Conviene revisar el cumplimiento legal antes de integrarlo en produccion.
- Una unica clase: el modelo no distingue tipos de embarcacion (velero, remolcador, portacontenedores, etc.); solo devuelve `boat`. Tareas que requieran clasificacion fina necesitan un segundo modelo.
- Riesgo de falsos positivos y negativos: no se documentan tasas de error por escenario (noche, niebla, mar agitado, embarcaciones parcialmente ocultas). El umbral por defecto de 0.4 es un punto de partida, no una garantia.
- Sin datos de entrenamiento: se desconoce la composicion del dataset, el numero de imagenes y la distribucion geografica, lo que dificulta evaluar sesgos por tipo de embarcacion, region o condiciones de iluminacion.
- Resolucion interna fija de 960x960: aunque acepta fotogramas 4K, la inferencia se realiza a 960x960, por lo que embarcaciones muy pequenas en imagenes de alta resolucion pueden perderse.
- Sin informacion de latencia ni throughput: no se puede planificar capacidad de computo en produccion sin medir el rendimiento real en el hardware objetivo.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso en produccion ni de validacion independiente por parte de la comunidad.
- Fecha de creacion del repositorio: 2026-12-16, segun los metadatos de Hugging Face; conviene verificar la vigencia y el mantenimiento del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/datatiles/maritime
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
