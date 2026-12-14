# HindAlthabi/crack-lowlight-models

## Resumen

`HindAlthabi/crack-lowlight-models` es un repositorio de pesos y código de demostración para segmentación de grietas en imágenes de baja luminosidad, desarrollado por Hind Althabi y Ghada Almohammadi en el marco del proyecto MSCS821 titulado *Low-Light Crack Segmentation: Enhance or Adapt?*. El modelo se basa en YOLO11s-seg, una arquitectura de segmentación de instancias de la familia YOLO11 de Ultralytics, y se distribuye con licencia MIT.

El repositorio contiene dos conjuntos de pesos: un modelo base (`E1.pt`) entrenado sobre el dataset público Roboflow Surface Crack Segmentation, y un modelo afinado (`D.pt`) entrenado con un currículo de oscuridad sintética de intensidad creciente que imita condiciones de cámara reales. La propuesta central del trabajo es comparar dos estrategias frente al problema de la baja luminosidad: mejorar la imagen antes de segmentar (preprocesado con filtro de mediana y corrección gamma) o adaptar el modelo mediante fine-tuning con datos oscuros sintéticos.

El resultado reportado es que el modelo adaptado (`D.pt`) alcanza un Dice de píxel de 0,60 ± 0,05 sobre 41 imágenes reales de baja luminosidad del dataset LCSD, frente a 0,49 del modelo base con preprocesado y 0,09 del modelo base sin él. Es relevante porque aborda un caso práctico de inspección de infraestructuras donde la iluminación deficiente degrada gravemente los detectores convencionales. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que los pesos no están efectivamente alojados o que el repo está vacío.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-seg (segmentación de instancias, familia YOLO11 de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints de Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea YOLO11s-seg, la variante small de la familia YOLO11 de Ultralytics para segmentación de instancias. Se trata de una red convolucional de una sola etapa que predice simultáneamente cajas delimitadoras y máscaras de píxel por instancia. El repositorio incluye dos checkpoints: `E1.pt`, el modelo base entrenado sobre el dataset Roboflow Surface Crack Segmentation, y `D.pt`, afinado sobre ese mismo punto de partida con oscuridad sintética de tipo cámara real aplicando un currículo de intensidad suave a fuerte.

No se especifican en la información disponible el número de tokens ni la composición detallada del dataset de entrenamiento, ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de segmentación). La innovación técnica destacable es la estrategia de adaptación por currículo de oscuridad sintética, que evita depender de un preprocesado de realce de imagen en tiempo de inferencia. El código de demostración (`app.py`, paquete `crackseg/`) implementa una puerta de brillo, filtro de mediana más corrección gamma, segmentación, morfología y medición.

## Capacidades

- Segmentación de instancias de grietas en imágenes de baja luminosidad.
- Detección y delimitación de regiones de grieta a nivel de píxel (máscaras).
- Medición de grietas a partir de las máscaras segmentadas (incluida en el demo).
- Preprocesado integrado de realce de imagen (puerta de brillo, mediana, gamma).
- Postprocesado morfológico para limpieza de máscaras.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- Inspección de infraestructuras en condiciones de poca luz: el modelo `D.pt` segmenta grietas en imágenes capturadas con iluminación deficiente, lo que permite sustituir el realce manual de imagen por un detector ya adaptado a esa condición.
- Mantenimiento predictivo de puentes y túneles: integrado en un pipeline de captura con drones o cámaras fijas, genera máscaras de grieta que alimentan sistemas de alerta temprana sobre el estado estructural.
- Automatización de informes de patología: el demo incluye medición de grietas a partir de las máscaras, útil para generar fichas de inspección con longitud y anchura estimadas.
- Procesado por lotes de archivos históricos: al tener pesos ligeros (variante small) y formato `.pt`, puede ejecutarse en CPU o GPU modesta para reprocesar grandes volúmenes de imágenes de archivo.
- Investigación comparativa de estrategias: el par de checkpoints (`E1.pt` con preprocesado frente a `D.pt` con fine-tuning) sirve como referencia reproducible para estudiar realce de imagen frente a adaptación de dominio.
- Despliegue en entornos con recursos limitados: al ser YOLO11s-seg, el coste computacional es bajo comparado con segmentadores de mayor tamaño, lo que permite inferencia en dispositivos de borde.
- Prototipado rápido con Gradio: el `app.py` incluido permite levantar una interfaz de demostración en Google Colab sin infraestructura adicional.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de Dice de píxel sobre 41 imágenes reales de baja luminosidad del dataset LCSD:

| Configuracion | Dice de pixel (LCSD, 41 imagenes) |
|---|---|
| Baseline (`E1.pt`) sin preprocesado | 0,09 |
| Baseline (`E1.pt`) + Median & Gamma | 0,49 |
| Modelo adaptado (`D.pt`) | 0,60 ± 0,05 (tres semillas de entrenamiento) |

No se han publicado resultados de otros benchmarks (mAP, IoU, F1) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser YOLO11s-seg, el consumo es moderado y cabe en GPUs de consumo con holgura.
- GPU recomendadas: no especificadas; por el tamaño de la variante small, una RTX 3060 o superior es suficiente para inferencia interactiva.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque no se confirma en la información disponible.
- Opciones de despliegue: Ultralytics (PyTorch), exportación a ONNX/TensorRT mediante las utilidades de Ultralytics, y ejecución en Google Colab mediante el notebook `Crack_LowLight_Demo.ipynb`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `HindAlthabi/crack-lowlight-models` (`D.pt`) | YOLO11s-seg | no disponible | no aplica | Dice 0,60 en LCSD | MIT | Repo Hugging Face (0 descargas) |
| YOLO11s-seg base (`E1.pt`, mismo repo) | YOLO11s-seg | no disponible | no aplica | Dice 0,49 con realce, 0,09 sin él | MIT | Mismo repo |
| YOLOv8s-seg (Ultralytics) | YOLOv8s-seg | no disponible | no aplica | no disponible en esta informacion | AGPL-3.0 (Ultralytics) | Disponible en Ultralytics |

No se dispone de datos de benchmarks de alternativas en la información proporcionada para una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB, lo que sugiere que los pesos podrían no estar efectivamente publicados; conviene verificar antes de depender de él.
- El rendimiento reportado se limita a 41 imágenes de un único dataset (LCSD); la generalización a otras cámaras, superficies o tipos de grieta no está validada.
- El Dice de 0,60 ± 0,05 es moderado y puede ser insuficiente para aplicaciones críticas de seguridad estructural sin revisión humana.
- Riesgo de falsos negativos en condiciones de iluminación extremas no cubiertas por el currículo sintético de entrenamiento.
- No se documentan sesgos del dataset ni la composición demográfica o material del mismo.
- Licencia MIT: permite uso comercial, pero conviene revisar las obligaciones de la licencia de Ultralytics YOLO11 si se redistribuyen los pesos derivados.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; su uso está restringido a segmentación de imágenes.
- El demo depende de Gradio y de un notebook de Colab, sin garantías de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HindAlthabi/crack-lowlight-models
- Dataset Roboflow Surface Crack Segmentation: no disponible en la información proporcionada (referenciado en la model card sin URL)
- Dataset LCSD: no disponible en la información proporcionada (referenciado en la model card sin URL)
- Notebook de demostración `Crack_LowLight_Demo.ipynb`: incluido en el repositorio, sin URL directa disponible
- Ultralytics YOLO11: no disponible en la información proporcionada
