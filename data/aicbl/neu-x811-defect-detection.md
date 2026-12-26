# AiCBL/neu-x811-defect-detection

## Resumen

NEU-X811 es un detector de defectos superficiales en acero laminado en caliente, ajustado sobre YOLOv5x v7.0 (unos 86,2 M de parámetros y 51,2 GFLOPs) para las seis clases del conjunto NEU-DET de la Universidad del Nordeste (crazing, inclusion, patches, pitted_surface, rolled-in_scale y scratches). Lo publica el usuario AiCBL en Hugging Face y el código de evaluación en el repositorio de GitHub de AiXxq2004.

El paquete no es un único checkpoint: incluye dos pesos completos (`x416_ft_v2.pt` como modelo principal y `x416_ft_crazing.pt` como ajuste complementario con sobre-muestreo 2x de la clase crazing) que se combinan en inferencia mediante Weighted Box Fusion (umbral de agrupación IoU 0,55) sobre cuatro pasadas (cada modelo con la imagen original y su volteo horizontal). La tubería de preprocesado "L320" escala la imagen de 200×200 a 320×320 y añade 16 px de relleno gris por lado para dar una entrada de 352×352.

El resultado en el conjunto de test (180 imágenes, 429 cajas) es mAP50 de 76,34 y mAP50-95 de 40,84 con precisión 59,2 y recall 79,3, frente a 73,45 / 39,39 del modelo único. Es un proyecto de investigación y docencia, no apto tal cual para inspección industrial en producción, y su licencia GPL-3.0 (heredada de Ultralytics YOLOv5) condiciona cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5x (familia YOLO de detección de objetos en una etapa, red CSP con PANet) |
| Parametros totales | ~86,2 M (modelo base YOLOv5x) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de imagen 352×352 tras preprocesado L320 |
| Tipos de cuantizacion | no disponible (los pesos publicados son checkpoints `.pt` en precisión de entrenamiento) |
| Idiomas soportados | zh, en (documentación y etiquetas de clase; el modelo no procesa texto) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.pt` (checkpoint de PyTorch/YOLOv5); dos archivos de 165 MiB cada uno |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics YOLOv5x v7.0, un detector en una etapa con backbone CSP-Darknet y cuello PANet que predice cajas y clases directamente sobre varias escalas de la imagen. Se ajustó sobre NEU-DET (1.800 imágenes de 200×200 en escala de grises replicadas a tres canales, seis clases de 300 imágenes cada una) con una división fija y estratificada por clase: 1.440 de entrenamiento, 180 de validación y 180 de test (429 cajas en test, 440 en validación).

La secuencia descrita en la model card es: entrenamiento base con YOLOv5x a 40 épocas, ajustes sucesivos centrados en la clase crazing (ft1/v2), aumento de datos con mosaic en la etapa mosaic02, ajuste a resolución de entrada 416 que produce `x416_ft_v2`, y finalmente un ajuste de 8 épocas con congelación de 10 capas, `lr0` de 0,001 y sobre-muestreo 2x de crazing que arranca en caliente desde `x416_ft_v2` para generar `x416_ft_crazing`. Todo el entrenamiento y los ajustes se ejecutaron en ModelScope DSW-CPU; la evaluación y la interfaz Gradio se validaron en GPU local. No se documenta uso de RLHF ni de datos adicionales fuera de NEU-DET, y los pesos de los experimentos de ablación no se han publicado.

La innovación del paquete no está en la arquitectura, sino en el postprocesado: prueba de tiempo de inferencia con volteo horizontal (con la recomposición de cajas `x1' = 352 - x2`, `x2' = 352 - x1`), fusión WBF entre las salidas de los dos modelos y umbrales de confianza por clase (0,08 para crazing y 0,13 para las cinco restantes), con NMS a IoU 0,60.

## Capacidades

- Detección de objetos con cajas delimitadoras sobre imágenes de superficie de acero, con seis clases: crazing, inclusion, patches, pitted_surface, rolled-in_scale y scratches.
- Inferencia con prueba de tiempo de aumento (volteo horizontal) y fusión WBF de pesos, con umbrales de confianza diferenciados por clase.
- Ejecución en dos modos alternativos: modelo único `x416_ft_v2` (una pasada, mAP50 73,45) o esquema B (`x416_ft_v2` con TTA y WBF, dos pasadas, mAP50 75,92).
- Procesamiento de imágenes de resolución distinta a 200×200, aunque con degradación esperada por diferencia de distribución.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni generación de texto: es un modelo puramente visual.
- No tiene modo de razonamiento ni capacidades de visión general; está especializado en texturas metálicas similares a las de NEU-DET.

## Casos de uso

- Inspección preliminar de bobinas en laboratorio: aplicar la tubería L320 + fusión de dos modelos sobre capturas de 200×200 para obtener un conteo y localización orientativos de defectos, útil para triaje previo a revisión humana.
- Docencia y prácticas de visión artificial: el repositorio incluye particiones fijas, scripts de evaluación y una interfaz Gradio, lo que permite reproducir métricas y comparar configuraciones (modelo único, TTA, fusión).
- Investigación en desequilibrio de clases: los dos checkpoints muestran el efecto de sobre-muestrear crazing sobre AP50 y recall; sirven como punto de partida para experimentos con técnicas como focal loss o re-muestreo ponderado.
- Integración como línea base en un pipeline de detección de defectos: usar `x416_ft_v2` con el CLI `predict_b.py` o la imagen Docker CPU para medir mAP y latencia antes de entrenar un modelo propio a mayor resolución.
- Automatización de etiquetado asistido: generar detecciones con recall alto (79,3 en la configuración recomendada, 93,1 en scratches) para pre-anotar y revisar manualmente cajas antes de un nuevo entrenamiento.
- Prototipos en entornos sin GPU: el Docker CPU y la dependencia de YOLOv5 v7.0 permiten levantar una demo local en un portátil y validar el flujo completo sin hardware dedicado.
- Selección de umbrales por clase en auditoría interna: los datos por clase (por ejemplo, P 88,6 / R 93,1 en scratches frente a P 32,1 / R 72,5 en crazing) permiten calibrar el compromiso precisión-recall para cada tipo de defecto.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor, evaluados sobre la partición fija de NEU-DET en test (180 imágenes, 429 cajas) con entrada L320, NMS a IoU 0,60 y `multi_label=1` para las métricas mAP.

| Configuración | Pasadas | mAP50 | mAP50-95 | P (despliegue) | R (despliegue) |
|---|---:|---:|---:|---:|---:|
| Modelo único `x416_ft_v2` | 1 | 73,45 | 39,39 | 54,8 | 76,5 |
| Esquema B: `x416_ft_v2` + TTA + WBF | 2 | 75,92 | 40,35 | 58,3 | 76,9 |
| `x416_ft_crazing` + TTA + WBF | 2 | 76,46 | 40,74 | no disponible | no disponible |
| Fusión de dos modelos (recomendada) | 4 | 76,34 | 40,84 | 59,2 | 79,3 |

Desglose por clase de la fusión de dos modelos (umbral crazing 0,08, resto 0,13):

| Defecto | P (%) | R (%) | AP50 (%) | AP50-95 (%) |
|---|---:|---:|---:|---:|
| crazing | 32,1 | 72,5 | 49,3 | 16,7 |
| inclusion | 82,8 | 73,7 | 83,2 | 44,1 |
| patches | 84,4 | 81,2 | 89,2 | 56,9 |
| pitted_surface | 85,1 | 68,9 | 77,6 | 44,0 |
| rolled-in_scale | 58,0 | 61,4 | 60,8 | 23,6 |
| scratches | 88,6 | 93,1 | 98,0 | 59,8 |
| Overall | 59,2 | 79,3 | 76,34 | 40,84 |

En validación, el modelo único obtiene 74,49 / 40,37, el esquema B 75,95 / 41,54 y la fusión 76,73 / 42,22 (P 58,7 / R 79,5, recall de crazing 70,4). No hay comparación publicada frente a otros detectores externos en la información disponible.

## Requisitos de hardware

- VRAM estimada: los dos checkpoints de YOLOv5x (86,2 M de parámetros cada uno, 165 MiB en disco) caben con holgura en una GPU de 8 GB en precisión completa; con cuatro pasadas y procesado por lotes pequeños no se espera superar los 4 GB. El tamaño del repositorio es de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB para un prototipo; para evaluación o entrenamiento, una RTX 3090, RTX 4090, A100 o H100. La model card indica que el entrenamiento se realizó en CPU (ModelScope DSW-CPU) y la evaluación en GPU local, sin especificar el modelo.
- Uso en GPU de consumo: es viable en RTX 3060 de 8 GB o superiores en modo inferencia; no se recomienda entrenamiento o ajuste fino desde cero en equipos de consumo.
- Opciones de despliegue: YOLOv5 v7.0 (PyTorch) como referencia; se han publicado Docker CPU, interfaz Gradio (`app_gradio.py`) y CLI (`predict_b.py`). No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI, opciones no aplicables a un detector de visión.
- Latencia y throughput: no disponibles. La fusión de dos modelos requiere 4 pasadas por imagen; el esquema B, 2; el modelo único, 1. El autor no publica tiempos medidos.

## Comparativa con modelos similares

No se proporcionan mediciones de terceros en la información disponible. La comparación se limita a configuraciones del propio paquete:

| Modelo | Parámetros | Contexto / entrada | mAP50 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEU-X811 fusión (`x416_ft_v2` + `x416_ft_crazing`) | ~86,2 M × 2 | entrada 352×352 tras L320 | 76,34 | GPL-3.0 | Hugging Face + GitHub |
| NEU-X811 esquema B (`x416_ft_v2` + TTA) | ~86,2 M | entrada 352×352 | 75,92 | GPL-3.0 | Hugging Face + GitHub |
| NEU-X811 modelo único (`x416_ft_v2`) | ~86,2 M | entrada 352×352 | 73,45 | GPL-3.0 | Hugging Face + GitHub |
| YOLOv5x v7.0 base (Ultralytics) | ~86,2 M | configurable | no disponible | GPL-3.0 | GitHub |

No se identifican en la información disponible otros detectores específicos de NEU-DET con los que comparar métricas o parámetros de forma verificable.

## Limitaciones y advertencias

- Crazing es el punto débil: AP50-95 de 16,7, P 32,1 y R 72,5; subir el recall por umbral no corrige la mala precisión y la ajustada posición de las cajas.
- pitted_surface baja tras la fusión: AP50 pasa de 80,6 en el modelo único a 77,6 con la fusión (cerca de 3 puntos porcentuales en test).
- Los datos están fuertemente desbalanceados en dificultad: patches y scratches se detectan bien, crazing y rolled-in_scale presentan AP50-95 de 23,6 y 16,7 respectivamente.
- El autor advierte de que el modelo está pensado para investigación y experimentos de curso, y no debería utilizarse directamente como base para decisiones de control de calidad en línea.
- La entrada asumida es el formato NEU-DET (200×200 en escala de grises replicada); imágenes con iluminación, escala o material distintos degradan el rendimiento.
- Riesgo de alucinación en forma de falsos positivos con umbrales tan bajos como 0,08 en crazing; conviene revisión humana.
- Licencia GPL-3.0 heredada de YOLOv5 v7.0: los requisitos de copyleft deben respetarse al redistribuir; no se garantiza compatibilidad con productos propietarios cerrados.
- No se distribuyen ni el conjunto de datos NEU-DET ni los registros de entrenamiento; solo los dos checkpoints citados. El resto de pesos de ablación no está publicado.
- La interfaz y los scripts de evaluación se han validado en un único entorno (GPU local, más entrenamiento en ModelScope DSW-CPU), y no se han publicado métricas de latencia ni evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/AiCBL/neu-x811-defect-detection
- Repositorio de código y evaluación: https://github.com/AiXxq2004/neu-x811-defect-detection
- Ultralytics YOLOv5 (rama v7.0): https://github.com/ultralytics/yolov5
- Dataset NEU-DET (referencia): K. Song, Y. Yan, *A noise robust method based on completed local binary patterns for hot-rolled steel strip surface defects*, Applied Surface Science 285 (2013) 858-864 (no hay URL directa en la información disponible)
