# midgramr/speech-bubble-seg-manhwa-v2

## Resumen

`speech-bubble-seg-manhwa-v2` es un modelo de segmentacion de instancias basado en YOLOv8m-seg, desarrollado por el usuario midgramr, especializado en detectar y segmentar globos de dialogo en paginas de manhwa y manga. Se trata de un fine-tuning del modelo `kitsumed/yolov8m_seg-speech-bubble`, entrenado sobre el dataset Tricky Manhwa Bubbles, e incluye mejoras sobre su version anterior (v1) en globos de colores, formas variadas y globos conectados que deben separarse.

El modelo resuelve una tarea concreta del pipeline de traduccion y edicion automatica de comics: localizar cada globo de texto con su mascara poligonal para permitir OCR, traduccion y redibujado posteriores. Su relevancia practica radica en la alta precision reportada (mAP@50-95 de 0,961 en cajas y 0,950 en mascaras) y en su ligereza (repositorio de 0,1 GB), lo que permite ejecutarlo en GPU de consumo.

Al ser un modelo de vision pura (no un LLM), no dispone de parametros de contexto, idiomas ni capacidades generativas de texto; la ficha se adapta a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m-seg (segmentacion de instancias, backbone CNN + cabeza de deteccion y mascaras) |
| Parametros totales | no disponible (variante "m" de YOLOv8-seg) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en formato .pt; compatible con exportacion de Ultralytics, no documentada en la model card) |
| Idiomas soportados | no disponible (no aplica; procesa imagenes, no texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (checkpoint Ultralytics) |
| Tamano del repositorio | 0,1 GB |
| Entrada de imagen | `imgsz=640` en entrenamiento; inferencia recomendada `conf=0.75`, `iou=0.7` |
| Clases | 1 clase: `0 = speech bubble` |
| Salidas | Cajas delimitadoras y mascaras poligonales (`retina_masks=True` recomendado) |

## Arquitectura y entrenamiento

El modelo es un YOLOv8m-seg de Ultralytics, una red de segmentacion de instancias que combina un backbone convolucional con una cabeza que predice simultaneamente cajas y mascaras poligonales por instancia. Se ha obtenido mediante fine-tuning del checkpoint `kitsumed/yolov8m_seg-speech-bubble`, partiendo a su vez de la version v1 del propio autor (`midgramr/speech-bubble-seg-manhwa-v1`).

El entrenamiento se realizo sobre el dataset Tricky Manhwa Bubbles, con 352 imagenes de entrenamiento y 101 de validacion, a una resolucion de 640 px. Se entreno durante 38 epocas con parada temprana, siendo la mejor epoca la 28. Respecto a v1, los datos siguen siendo en gran parte autoetiquetados, pero incorporan casos mas dificiles: globos de colores, formas variadas y globos conectados que deben segmentarse por separado. Ademas, se eliminaron los rabillos (stems) de las etiquetas para que el dibujado posterior trabaje con la forma limpia del globo. La configuracion de entrenamiento y las metricas por epoca estan en `args.yaml` y `results.csv` del repositorio.

## Capacidades

- Deteccion de globos de dialogo en paginas de manhwa y manga (una unica clase `speech bubble`).
- Segmentacion de instancias con mascaras poligonales por globo, ademas de cajas delimitadoras.
- Separacion de globos conectados o adyacentes en instancias distintas.
- Manejo de globos de colores y formas irregulares (mejora respecto a v1).
- Etiquetas sin rabillo, adecuadas para pipelines de redibujado.
- Inferencia configurable con umbrales de confianza e IoU (`conf=0.75`, `iou=0.7` recomendados).
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni vision general: es exclusivamente un modelo de segmentacion de imagenes.

## Casos de uso

- Traduccion automatica de manhwa: el modelo localiza y segmenta cada globo para recortar la region de texto, pasar el recorte a OCR y traducir el contenido antes de redibujar el globo traducido en su posicion original.
- Limpieza y redibujado de paginas: las mascaras poligonales sin rabillo permiten borrar el texto original (inpainting) y reinsertar el texto traducido respetando la forma del globo.
- Indexacion y busqueda de comics: extraer las regiones de dialogo de un corpus de paginas para construir un indice de texto asociado a pagina y posicion.
- Control de calidad editorial: detectar globos mal colocados, solapados o sin texto en paginas antes de publicacion.
- Automatizacion de doblaje o audiolibros de comics: obtener el orden de lectura aproximado a partir de las cajas detectadas y asociar cada globo a su transcripcion.
- Preprocesado para modelos de vision-lenguaje: aislar los globos como regiones de interes antes de pasar la pagina a un VLM, reduciendo ruido y coste computacional.
- Segmentacion masiva en lotes: al ser un modelo ligero (repo de 0,1 GB), puede ejecutarse sobre miles de paginas en GPU de consumo para construir datasets etiquetados.

## Benchmarks y rendimiento

Resultados en el conjunto de validacion (101 imagenes), segun la model card:

| Metrica | Precision | Recall | mAP@50 | mAP@50-95 |
|---|---|---|---|---|
| Caja (box) | 0,992 | 0,953 | 0,989 | 0,961 |
| Mascara (mask) | 0,992 | 0,953 | 0,989 | 0,950 |

Mejor epoca: 28 (entrenamiento de 38 epocas con parada temprana). No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; para un YOLOv8m-seg a `imgsz=640` suele bastar con 2-4 GB en FP32/FP16, pero el dato no esta confirmado por el autor.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el modelo cabe con holgura en RTX 3060, RTX 4070, RTX 4090, A100 o H100.
- GPU de consumo: si, es un modelo disenado para ejecutarse en GPU de consumo (variante "m" de YOLOv8-seg).
- Opciones de despliegue: libreria Ultralytics (Python), con descarga via `huggingface_hub`. Exportacion a otros formatos (ONNX, TensorRT, TFLite) es posible con Ultralytics, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | mAP@50-95 (mascara) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `midgramr/speech-bubble-seg-manhwa-v2` | YOLOv8m-seg fine-tuned | 1 (speech bubble) | 0,950 | no disponible | Hugging Face |
| `midgramr/speech-bubble-seg-manhwa-v1` | YOLOv8m-seg fine-tuned | 1 (speech bubble) | no disponible | no disponible | Hugging Face |
| `kitsumed/yolov8m_seg-speech-bubble` | YOLOv8m-seg | speech bubble | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos de la misma familia citados en la model card; no se dispone de metricas de v1 ni del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con datos en gran parte autoetiquetados, lo que puede introducir ruido en las etiquetas y errores sistematicos en casos atipicos.
- El conjunto de validacion es pequeno (101 imagenes), por lo que las metricas reportadas pueden no generalizar a todos los estilos de manhwa o manga.
- Una unica clase: no distingue globos de dialogo, pensamiento, narracion u onomatopeyas si no estan etiquetados como globo.
- Riesgo de falsos positivos en globos muy estilizados, fondos con formas ovaladas o texto fuera de globo.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- No se documentan sesgos, idiomas ni limitaciones de contexto porque el modelo no procesa texto.
- Los umbrales recomendados (`conf=0.75`, `iou=0.7`) son especificos del entrenamiento; otros estilos pueden requerir ajuste.
- Para produccion conviene validar el modelo sobre una muestra representativa del corpus propio antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/midgramr/speech-bubble-seg-manhwa-v2
- Version anterior: https://huggingface.co/midgramr/speech-bubble-seg-manhwa-v1
- Modelo base: https://huggingface.co/kitsumed/yolov8m_seg-speech-bubble
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
