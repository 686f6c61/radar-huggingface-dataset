# Blaize-AI/YOLO11n_COCO

## Resumen

YOLO11n_COCO es una versión optimizada del detector de objetos YOLO11 Nano de Ultralytics, adaptada por Blaize-AI para su ejecución sobre aceleradores de IA Blaize Xplorer mediante el SDK Picasso y la arquitectura Graph Streaming Processor (GSP). No se trata de un modelo de lenguaje, sino de un modelo de visión por computador para detección de objetos entrenado sobre el conjunto de datos COCO 2017.

El repositorio distribuye cuatro variantes compiladas en formato `.bm` (Blaize Model), cada una con una resolución de entrada distinta (416×256, 416×416, 640×384 y 640×640) y cuantización AMP (mezcla de INT8 y BF16). El objetivo es ofrecer inferencia de baja latencia y bajo consumo en el borde (edge AI), aprovechando el diseño basado en grafos del hardware GSP.

Es relevante para desarrolladores que despliegan detección de objetos en hardware Blaize, ya que evita tener que compilar y optimizar manualmente el modelo original de PyTorch. La licencia AGPL-3.0 impone obligaciones de copyleft que condicionan su uso en productos propietarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11 Nano (red neuronal convolucional de detección de objetos de una etapa) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | INT8, BF16, AMP (mezcla INT8 + BF16) |
| Idiomas soportados | no disponible (no aplica; modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.bm` (Blaize Model), compilado para hardware GSP |
| Resoluciones de entrada | 416×256, 416×416, 640×384, 640×640 |
| Dataset de entrenamiento | COCO 2017 (CC-BY-4.0) |
| Framework original | PyTorch (Ultralytics, versión 11.0) |
| Hardware objetivo | Blaize Xplorer AI accelerator (GSP) |

## Arquitectura y entrenamiento

El modelo base es YOLO11 Nano de Ultralytics, un detector de objetos de una sola etapa con arquitectura convolucional. La variante Nano es la de menor tamaño de la familia YOLO11, pensada para inferencia en dispositivos con recursos limitados. El entrenamiento se realizó sobre COCO 2017, un conjunto estándar de detección con 80 clases de objetos cotidianos.

Blaize-AI no ha modificado el código fuente del modelo, sino que ha realizado optimizaciones específicas de hardware para que sea compatible con el Graph Streaming Processor (GSP). El resultado se empaqueta en formato `.bm`, que debe cargarse con el SDK Picasso. Se ofrecen tres modos de cuantización: INT8 (máxima velocidad y menor tamaño), BF16 (máxima precisión) y AMP (equilibrio entre precisión y velocidad). No se detalla en la información disponible el número de tokens ni la composición exacta del dataset más allá de COCO 2017, ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Detección de objetos en imágenes para las 80 clases de COCO 2017.
- Inferencia optimizada para el acelerador Blaize Xplorer mediante el SDK Picasso.
- Cuatro resoluciones de entrada precompiladas para adaptar latencia y precisión al caso de uso.
- Tres modos de cuantización (INT8, BF16, AMP) para ajustar el compromiso precisión/rendimiento.
- Inspección del modelo mediante la utilidad `blaize-modeltool info`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión multimodal, tool calling ni agentes; es exclusivamente un detector de objetos.

## Casos de uso

- Vigilancia y videovigilancia en el borde: el modelo puede ejecutarse en un acelerador Blaize Xplorer junto a una cámara para detectar personas, vehículos u objetos en tiempo real sin enviar vídeo a la nube, reduciendo latencia y ancho de banda.
- Automatización industrial: detección de defectos o piezas en líneas de producción con la variante 640×640 para mayor precisión o 416×416 para mayor velocidad, integrada en un PLC o sistema de control.
- Análisis de tráfico: conteo y clasificación de vehículos y peatones en cámaras de tráfico usando la resolución 640×384, adecuada para escenas panorámicas.
- Robótica móvil: percepción de obstáculos y objetos en robots autónomos que incorporan hardware Blaize, con la variante 416×256 para minimizar el consumo energético.
- Comercio minorista: análisis de afluencia y detección de productos en estanterías mediante cámaras conectadas a un dispositivo de borde con GSP.
- Sistemas de conteo y aforo: detección de personas en espacios públicos con la variante de menor resolución para maximizar el rendimiento por vatio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión (mAP) ni de latencia o throughput para las variantes `.bm`.

## Requisitos de hardware

- Requiere un acelerador Blaize Xplorer AI y el SDK Picasso instalado y configurado.
- No es ejecutable en GPU convencionales (NVIDIA, AMD) ni en CPU con los formatos `.bm` proporcionados.
- No cabe en GPU de consumo porque el formato está compilado para el GSP de Blaize; no aplica la estimación de VRAM habitual.
- Opciones de despliegue: SDK Picasso de Blaize; la utilidad `blaize-modeltool` permite inspeccionar el modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| YOLO11n_COCO (Blaize) | no disponible | 416×256 a 640×640 | AGPL-3.0 | Solo hardware Blaize Xplorer |
| YOLO11n (Ultralytics original) | no disponible | configurable | AGPL-3.0 / Enterprise | PyTorch, ONNX, múltiples runtimes |
| YOLOv8n (Ultralytics) | no disponible | configurable | AGPL-3.0 / Enterprise | PyTorch, ONNX, múltiples runtimes |

La comparativa se limita a la familia YOLO porque no se dispone de datos de rendimiento de esta variante frente a alternativas. La diferencia principal frente al YOLO11n original es la compilación para hardware Blaize y la ausencia de pesos en formato estándar (safetensors, ONNX o PyTorch) en este repositorio.

## Limitaciones y advertencias

- Dependencia total del hardware Blaize Xplorer y del SDK Picasso; no es portable a otras plataformas.
- Licencia AGPL-3.0: el uso en productos propietarios o servicios en red puede obligar a liberar el código fuente; para uso comercial cerrado se requiere la licencia Enterprise de Ultralytics.
- El modelo solo detecta las 80 clases de COCO 2017; no cubre clases personalizadas sin reentrenamiento.
- Riesgo de falsos positivos y negativos inherente a la variante Nano, la de menor precisión de la familia YOLO11.
- No se proporcionan métricas de precisión ni de latencia para las variantes cuantizadas, por lo que el rendimiento real debe validarse en el hardware objetivo.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.
- Blaize declara que el modelo es contenido de terceros y no ofrece garantías sobre su funcionamiento ni sobre posibles infracciones de propiedad intelectual.
- El tamaño del repo es de 0.0 GB según la información disponible, lo que puede indicar que los archivos no están realmente alojados o que la métrica no se ha actualizado.

## Enlaces

- Hugging Face: https://huggingface.co/Blaize-AI/YOLO11n_COCO
- Repositorio original Ultralytics: https://www.github.com/ultralytics/ultralytics
- Dataset COCO: https://cocodataset.org
- Blaize: https://www.blaize.com
