# datatiles/maritime

## Resumen

Maritime v2 es un modelo de detección de objetos especializado en embarcaciones, desarrollado por datatiles y publicado en Hugging Face con identificador `datatiles/maritime`. Detecta una única clase, `boat`, que agrupa cualquier tipo de embarcación, desde barcas pequeñas hasta buques portacontenedores y buques de guerra, sobre imágenes y vídeo de cualquier resolución, incluido 4K.

El modelo se distribuye en formato ONNX con dos tamaños de entrada: 960×960 (por defecto, mayor precisión) y 640×640 (aproximadamente 2,25 veces menos cómputo). El repositorio incluye además un script (`boats.py`) que permite ejecutarlo sobre imágenes, ficheros de vídeo y flujos RTSP de cámaras, con opciones para procesar un fotograma de cada N y guardar las salidas.

Su relevancia radica en la especialización: frente a detectores genéricos entrenados con COCO, Maritime v2 mejora notablemente la detección de la clase `boat` en un conjunto de 19 test sets públicos marítimos, lo que lo hace útil para tareas de vigilancia costera, monitorización de tráfico marítimo y análisis de vídeo. El repositorio ocupa 0,2 GB y la licencia es AGPL-3.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos; no se especifica la familia en la model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`maritime-v2-960.onnx`, `maritime-v2-640.onnx`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del detector, ni el número de parámetros, ni la composición del dataset de entrenamiento o el número de muestras utilizadas. Lo que sí se especifica es el formato de salida: el modelo produce un tensor de forma `(1, 5, 18900)` con la entrada de 960×960 y `(1, 5, 8400)` con la de 640×640, donde las cinco componentes corresponden a centro en x, centro en y, ancho, alto y puntuación. El post-procesado de NMS (IoU 0,7) se aplica en el script `boats.py`, no dentro del modelo.

Existe una única clase, `boat`, que cubre cualquier embarcación. El modelo admite cualquier tamaño de fotograma de entrada, incluido 4K, y se ofrecen dos variantes de resolución de entrada entrenadas con los mismos pesos. No se menciona en la información disponible si hubo ajuste con RLHF, DPO ni técnicas equivalentes, ni si se usa decodificación especulativa u otras optimizaciones; tampoco se indica el número de tokens ni de imágenes de entrenamiento.

## Capacidades

- Detección de objetos de una sola clase (`boat`) en imágenes estáticas, vídeo y flujos RTSP de cámara.
- Soporte de entradas de cualquier tamaño, incluidos fotogramas 4K, con dos resoluciones de trabajo: 960×960 y 640×640.
- Salida con coordenadas en píxeles de la imagen original: `x1,y1,x2,y2,score` por objeto detectado.
- Umbral de confianza configurable (por defecto 0,4 mediante `--conf`) y NMS con IoU 0,7 aplicado en el script.
- Ejecución sobre vídeo con muestreo de fotogramas (`--every N`) y guardado de resultados en disco (`--save`).
- Aceleración por hardware: OpenVINO en CPU Intel (`--device openvino`) y `onnxruntime-gpu` en GPU NVIDIA.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo, al ser un detector de objetos especializado.

## Casos de uso

- Vigilancia costera con cámaras RTSP: el script acepta directamente URLs `rtsp://camera/stream` y procesa un fotograma de cada N, lo que permite monitorizar embarcaciones en tiempo casi real sin escribir infraestructura adicional.
- Análisis de vídeo marítimo grabado: con `python boats.py video.mp4 --every 5` se extraen detecciones por fotograma para conteo de embarcaciones, estimación de tráfico o revisión posterior de incidentes.
- Detección de buques en imágenes satelitales o aéreas: al aceptar cualquier tamaño de entrada, incluido 4K, el modelo puede aplicarse a recortes de imagen de alta resolución para localizar embarcaciones en puertos y rutas marítimas.
- Automatización de procesos portuarios: integración en pipelines de inspección de muelles y atraques para registrar la presencia de embarcaciones a partir de cámaras fijas.
- Procesamiento en CPU Intel sin GPU: la opción `--device openvino` permite desplegar el detector en equipos con CPU Intel, útil en instalaciones remotas o embarcadas donde no hay GPU.
- Despliegue en GPU NVIDIA para mayor throughput: usando `onnxruntime-gpu` se puede procesar vídeo de forma más rápida en servidores con GPU, adecuado para flujos de varias cámaras.
- Filtrado y curado de datasets marítimos: como detector especializado con AP50 de 0,917 sobre 19 test sets públicos, puede usarse para etiquetar o prefiltrar imágenes que contengan embarcaciones antes de un etiquetado manual.

## Benchmarks y rendimiento

La model card publica el mean AP50 sobre 19 test sets públicos marítimos:

| Modelo | AP50 |
|---|---:|
| maritime-v2, entrada 960 | 0,917 |
| maritime-v2, entrada 640 | 0,900 |
| Detector genérico COCO del mismo tamaño, clase `boat` | 0,780 |

La model card señala que a 640×640 las mayores pérdidas se producen en buques de guerra y en embarcaciones pequeñas y lejanas. No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), que además no aplican a un detector de objetos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio completo ocupa 0,2 GB, lo que da una referencia del tamaño de los ficheros ONNX.
- GPU recomendadas: no se especifican modelos concretos. La model card indica que en GPU NVIDIA debe instalarse `onnxruntime-gpu` en lugar de `onnxruntime`.
- CPU: se soporta ejecución en CPU Intel con `pip install openvino` y la opción `--device openvino`.
- Cabe en GPU de consumo: no disponible (no se indican requisitos mínimos de VRAM).
- Opciones de despliegue: ONNX Runtime (CPU y GPU NVIDIA), OpenVINO (CPU Intel) y el script `boats.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card solo indica que la entrada de 640×640 supone aproximadamente 2,25 veces menos cómputo que la de 960×960.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maritime-v2 (960) | no disponible | cualquier tamaño, entrada de trabajo 960×960 | AP50 0,917 en 19 test sets marítimos | AGPL-3.0 | Hugging Face, ONNX |
| maritime-v2 (640) | no disponible | cualquier tamaño, entrada de trabajo 640×640 | AP50 0,900 | AGPL-3.0 | Hugging Face, ONNX |
| Detector genérico COCO del mismo tamaño, clase `boat` | no disponible | no disponible | AP50 0,780 | no disponible | no disponible |

No se dispone de datos de otros detectores marítimos especializados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card. Al entrenarse para una única clase, no distingue tipos de embarcación ni detecta otros objetos.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero sí existe riesgo de falsos positivos y falsos negativos; el umbral de confianza por defecto es 0,4 y es ajustable con `--conf`.
- Limitaciones de resolución: con la entrada de 640×640 se pierde precisión en buques de guerra y en embarcaciones pequeñas y lejanas, según la propia model card.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: AGPL-3.0. Es una licencia copyleft que obliga a distribuir el código fuente de las obras derivadas y puede afectar al uso en productos propietarios o servicios en red; conviene revisar las obligaciones antes de un despliegue comercial.
- Caveat de producción: el NMS (IoU 0,7) no está dentro del modelo ONNX, sino en `boats.py`; cualquier integración propia debe replicar ese post-procesado para obtener resultados equivalentes.
- No se especifican requisitos mínimos de hardware ni latencias, por lo que el dimensionamiento debe medirse en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/datatiles/maritime
