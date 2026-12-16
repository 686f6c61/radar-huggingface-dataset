# mobilint/YOLOv5m

## Resumen

mobilint/YOLOv5m es una versión cuantizada y compilada del detector de objetos YOLOv5m de Ultralytics, publicada por mobilint en formato propietario MXQ (MXQv7) para su acelerador ARIES-RB. No es un modelo entrenado desde cero por mobilint, sino una conversión del checkpoint original de YOLOv5m con relación de modelo base marcada como "quantized", orientada a la inferencia sobre el hardware de la compañía.

El modelo resuelve detección de objetos en imágenes (pipeline `object-detection`) con 5.000 muestras de evaluación sobre COCO val2017, donde alcanza un mAP@[0.5:0.95] de 0,44485, con una retención del 98,34 % respecto al modelo de referencia. El repositorio ocupa 0,2 GB y el fichero MXQ pesa 23.718.959 bytes.

Su relevancia es limitada fuera del ecosistema mobilint: la distribución en MXQ no es directamente ejecutable con frameworks estándar como PyTorch o ONNX Runtime, y la licencia GPL-3.0 impone obligaciones copyleft para uso comercial. Resulta útil únicamente para quien despliegue inferencia en el acelerador ARIES-RB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5m (red convolucional de detección de objetos en una etapa, familia YOLOv5) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (formato MXQv7 compilado; modos de ejecución soportados: `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQ (MXQv7); etiquetado también con el tag `onnx` |

## Arquitectura y entrenamiento

YOLOv5m es un detector de objetos de una sola etapa basado en una red convolucional con backbone CSPDarknet, cuello PANet y cabezas de predicción ancladas. El modelo publica únicamente el artefacto compilado (MXQv7) generado por la toolchain de mobilint (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T091459Z-e38aa6c1`); no se documentan en la model card el número de parámetros, los datos de entrenamiento, ni si hubo etapas de ajuste posteriores.

La innovación técnica relevante es la compilación a MXQ con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) orientados al acelerador ARIES-RB. El modelo se evaluó con el protocolo `coco/coco-bbox-map@1` sobre `coco/val2017/all` con 5.000 muestras, obteniendo mAP@[0.5:0.95] = 0,44485 y una retención del 98,34 % frente al modelo de referencia, lo que indica una pérdida de precisión mínima tras la cuantización.

## Capacidades

- Detección de objetos en imágenes con cajas delimitadoras (pipeline `object-detection`).
- Inferencia sobre el acelerador ARIES-RB de mobilint en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).
- Evaluación validada sobre COCO val2017 (5.000 muestras) con mAP@[0.5:0.95] de 0,44485.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión-lenguaje, tool calling, agentes ni multilingüismo.
- No se documenta soporte de segmentación, pose estimation ni clasificación; el pipeline declarado es exclusivamente detección de objetos.

## Casos de uso

- Detección de objetos en tiempo real en dispositivos con acelerador ARIES-RB: el modelo compilado en MXQv7 está optimizado para ese hardware y permite ejecutar inferencia de detección sin depender de PyTorch en producción.
- Monitorización de vídeo industrial: YOLOv5m ofrece un equilibrio entre precisión (mAP 0,44485 en COCO) y coste computacional adecuado para detectar defectos o presencia de objetos en líneas de producción.
- Sistemas de vigilancia y conteo: detección de personas y vehículos en flujos de cámara, con la ventaja de que el artefacto MXQ reduce el consumo energético en el acelerador dedicado.
- Automatización de inventario y logística: detección de paquetes o productos en imágenes de almacén, aprovechando que el modelo es una conversión fiel del YOLOv5m estándar (retención del 98,34 %).
- Vehículos autónomos o robótica de bajo nivel: percepción de obstáculos y peatones en plataformas embebidas con ARIES-RB, donde el formato compilado simplifica el despliegue.
- Validación de pipelines de cuantización: el repositorio incluye metadatos de evaluación (hashes de anotaciones y de lista de muestras) que permiten reproducir la comparación entre el modelo original y el compilado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| COCO val2017 (5.000 muestras) | mAP@[0.5:0.95] | 0,44485 |
| Retención frente al modelo de referencia | mAP@[0.5:0.95] | 98,34 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es un detector de objetos y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto MXQ (23.718.959 bytes) está pensado para el acelerador ARIES-RB, no para GPU convencional.
- GPU recomendadas: no aplica; el modelo compilado requiere hardware ARIES-RB de mobilint. El YOLOv5m original de Ultralytics puede ejecutarse en GPU NVIDIA (A100, H100, RTX 4090, etc.), pero esta conversión MXQ no es directamente portable a ellas.
- Cabe en consumer GPU: no disponible para el formato MXQ; el YOLOv5m original sí cabe en GPUs de consumo (por ejemplo, RTX 3060 o superiores) con precisión FP16.
- Opciones de despliegue: runtime de mobilint para ARIES-RB con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un detector de objetos).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv5m (MXQ) | no disponible | no aplica | mAP@[0.5:0.95] 0,44485 en COCO val2017 | GPL-3.0 | Solo hardware ARIES-RB |
| Ultralytics/YOLOv5m (original) | no disponible en la información | no aplica | Referencia de la retención del 98,34 % | GPL-3.0 | PyTorch / ONNX, GPU convencional |
| Otros detectores de la familia YOLO | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas como YOLOv8m o YOLOv11m.

## Limitaciones y advertencias

- El formato MXQv7 es propietario de mobilint y está atado al acelerador ARIES-RB; no se puede cargar con PyTorch, ONNX Runtime ni TensorRT sin la toolchain de mobilint.
- Licencia GPL-3.0: cualquier uso comercial o distribución derivada obliga a liberar el código bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Riesgo de alucinación: en detección de objetos se traduce en falsos positivos y falsos negativos; el mAP de 0,44485 en COCO indica que la precisión no es alta en objetos pequeños o poco representados.
- Sesgos conocidos: no se documentan, pero al derivar de YOLOv5m entrenado sobre COCO, hereda los sesgos de ese dataset (clases limitadas a 80 categorías, sesgo hacia objetos grandes y bien iluminados).
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Caveat para producción: el repositorio tiene 5 descargas y 0 likes, y la fecha de creación (2026-02-04) y actualización (2026-12-16) son recientes; no hay evidencia de adopción ni de mantenimiento continuado.
- La model card no documenta número de parámetros, datos de entrenamiento ni detalles de cuantización, lo que dificulta la reproducibilidad fuera del entorno mobilint.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv5m
- Repositorio de artefactos mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/YOLOv5m
- YOLOv5 original (Ultralytics): https://github.com/ultralytics/yolov5
