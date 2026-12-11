# GreenIO-On-Device/vehicle5-yolo11m-qnn

## Resumen

vehicle5-yolo11m-qnn es un modelo de detección de objetos derivado de Ultralytics YOLO11m, exportado y cuantizado específicamente para su ejecución en los aceleradores neuronales (NPU) de Qualcomm mediante el formato QNN. Lo publica la organización GreenIO-On-Device, centrada en despliegues de inferencia en dispositivo, y está pensado para plataformas como QCS6490, QCS8275 y QCS9075, con soporte también para el runtime SNPE.

El modelo resuelve el problema de llevar un detector YOLO11 de tamaño medio a hardware embebido de Qualcomm sin depender de la GPU ni de la CPU principal, aprovechando el motor de inferencia cuantizado del SoC. El repositorio ocupa aproximadamente 0,3 GB e incluye los artefactos en formato ONNX y QNN necesarios para el despliegue. Se distribuye bajo licencia AGPL-3.0, heredada de Ultralytics YOLO11.

La relevancia actual reside en la creciente demanda de visión por computador en el borde (edge): vigilancia, automoción, robótica o inspección industrial, donde la latencia, el consumo energético y la privacidad de los datos hacen preferible procesar en local. Este modelo ofrece un punto de partida ya cuantizado para esos escenarios, aunque su información publicada es muy escasa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11m (detector de objetos de una etapa, backbone CSP + cabeza de detección), exportado a ONNX y QNN |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | cuantización para QNN/SNPE (precisiones exactas no disponibles) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX y QNN (artefactos para Qualcomm); tamaño del repo ~0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics YOLO11m, un detector de objetos de una sola etapa con backbone basado en bloques convolucionales y mecanismos de atención C2PSA característicos de la familia YOLO11. La variante "m" corresponde al tamaño medio de la familia, que equilibra precisión y coste computacional. Sobre esa base, el autor ha realizado la exportación a ONNX y la conversión al formato QNN para su ejecución en las NPU de Qualcomm (QCS6490, QCS8275, QCS9075), incluyendo el proceso de cuantización necesario para esos aceleradores.

El conjunto de datos de referencia indicado es iisc-aim/UVH-26, un dataset de detección de vehículos. No se detalla en la información disponible el número de imágenes, la composición exacta del dataset, ni si hubo un reentrenamiento específico o únicamente un ajuste fino sobre los pesos de YOLO11m. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia cadena de exportación y cuantización para QNN.

## Capacidades

- Detección de objetos en imágenes, orientada específicamente a vehículos según el dataset de referencia (UVH-26).
- Inferencia en dispositivo sobre NPU de Qualcomm mediante QNN y SNPE, con las ventajas de latencia y consumo que ello implica.
- Ejecución en plataformas QCS6490, QCS8275 y QCS9075.
- Exportación a ONNX, lo que permite su uso en otros runtimes compatibles con ONNX además de QNN.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje, al tratarse de un modelo puramente de visión.
- Capacidades multilingües: no aplica.

## Casos de uso

- Vigilancia de tráfico en el borde: el modelo detecta vehículos en tiempo real directamente sobre la NPU del SoC, permitiendo desplegar cámaras inteligentes sin servidor central y con bajo consumo.
- Aparcamiento inteligente: integrado en un dispositivo QCS6490, puede contar plazas ocupadas y clasificar vehículos localmente, reduciendo el ancho de banda necesario al enviar solo metadatos.
- Inspección industrial en línea de producción: detección de vehículos o elementos en cintas transportadoras con latencia mínima gracias a la inferencia en NPU.
- Robótica móvil y AGV: percepción de vehículos y obstáculos en robots autónomos que incorporan SoC Qualcomm, aprovechando el bajo consumo del acelerador neuronal.
- Sistemas de peaje o control de acceso: reconocimiento y conteo de vehículos en dispositivos empotrados con conectividad limitada, donde el procesamiento local evita depender de la nube.
- Prototipado rápido en hardware Qualcomm: al estar ya exportado a QNN/ONNX, sirve como base para validar pipelines de visión en placas de desarrollo QCS antes de entrenar un modelo propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo está pensado para ejecutarse en NPU de Qualcomm, no en GPU convencional. El tamaño del repo (~0,3 GB) da una idea del espacio en almacenamiento necesario.
- GPU recomendadas: no aplica para el artefacto QNN; para la variante ONNX podría ejecutarse en GPU de escritorio, pero no se especifican requisitos.
- Cabe en GPU de consumo: no disponible; el objetivo es hardware embebido Qualcomm (QCS6490, QCS8275, QCS9075).
- Opciones de despliegue: runtime QNN y SNPE de Qualcomm; el artefacto ONNX puede cargarse con ONNX Runtime u otros motores compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| vehicle5-yolo11m-qnn | YOLO11m cuantizado para QNN | Imagen (visión) | AGPL-3.0 | Hugging Face |
| Ultralytics YOLO11m (base) | YOLO11m | Imagen (visión) | AGPL-3.0 | Hugging Face / Ultralytics |
| YOLOv8m | YOLOv8m | Imagen (visión) | AGPL-3.0 | Hugging Face / Ultralytics |

La comparación directa con alternativas cuantizadas para NPU de Qualcomm no está disponible en la información proporcionada; los modelos base de la familia YOLO pueden servir como referencia de precisión y tamaño, pero no se aportan métricas comparativas.

## Limitaciones y advertencias

- La información publicada es mínima: no se detallan parámetros, métricas de precisión (mAP), ni el proceso exacto de entrenamiento o ajuste fino.
- El modelo está especializado en vehículos (dataset UVH-26); su rendimiento en otras clases de objetos no está documentado y podría degradarse.
- La cuantización para QNN puede introducir pérdida de precisión respecto al modelo original en punto flotante; no se cuantifica esa pérdida.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte. El uso comercial en productos propietarios requiere revisar cuidadosamente las condiciones y, en su caso, contactar con Ultralytics por licencias alternativas.
- Al ser un modelo de detección, no genera texto ni razona; no debe emplearse en tareas de lenguaje.
- Riesgo de sesgos y alucinaciones en detección: falsos positivos o negativos según condiciones de iluminación, oclusión o dominio de las imágenes, sin datos publicados que lo caractericen.
- No se documentan limitaciones idiomáticas ni de contexto por tratarse de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenIO-On-Device/vehicle5-yolo11m-qnn
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Dataset de referencia: https://huggingface.co/datasets/iisc-aim/UVH-26
- Ultralytics (documentación y repositorio): https://github.com/ultralytics/ultralytics
- Qualcomm QNN / SNPE: no disponible en la información proporcionada.
