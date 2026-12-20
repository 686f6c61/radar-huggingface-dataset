# ketiswp/tensorflow-MobileNetV1-0.5-ImageNet-224-uint8-onnx

## Resumen

El modelo `ketiswp/tensorflow-MobileNetV1-0.5-ImageNet-224-uint8-onnx` es una conversión a formato ONNX del clásico MobileNetV1, con factor de ancho 0.5 y entrada de 224x224 píxeles, entrenado en el conjunto de datos ImageNet. El autor, ketiswp, ha aplicado una cuantización estática de 8 bits sin signo (UINT8) en formato QDQ (Quantize-Dequantize), lo que permite reducir el tamaño del modelo y acelerar la inferencia en hardware sin soporte nativo de coma flotante, como CPUs ARM o aceleradores de bajo consumo.

Este modelo resuelve el problema de clasificación de imágenes en entornos con recursos limitados, donde la eficiencia es más crítica que la precisión máxima. Es relevante ahora porque la cuantización UINT8 es un estándar de facto en el despliegue de modelos de visión en producción, y la disponibilidad de versiones ONNX cuantizadas facilita la integración en pipelines con ONNX Runtime, TensorRT u otros motores de inferencia. El tamaño del repositorio es de 0.0 GB, lo que indica que el peso del modelo no se ha subido correctamente o es muy reducido, y no se dispone de información adicional sobre parámetros totales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV1 (factor de ancho 0.5), red convolucional con separación en profundidad (depthwise separable convolutions) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | UINT8 estática, formato QDQ |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizado a uint8) |

## Arquitectura y entrenamiento

MobileNetV1 es una red neuronal convolucional diseñada para clasificación de imágenes en dispositivos con pocos recursos. Su innovación principal es el uso de convoluciones separables en profundidad (depthwise separable convolutions), que descomponen una convolución estándar en una convolución por canal seguida de una convolución 1x1, reduciendo drásticamente el coste computacional y el número de parámetros. El factor de ancho 0.5 indica que el número de canales en cada capa se reduce a la mitad respecto al MobileNetV1 original, lo que a su vez reduce el coste computacional y la precisión.

El modelo original fue entrenado por el equipo de Google en el conjunto de datos ImageNet (más de 1.2 millones de imágenes en 1000 clases). En esta versión, el autor ha convertido el modelo TensorFlow a ONNX y ha aplicado una cuantización estática UINT8, que convierte los pesos y las activaciones a enteros de 8 bits, con calibración previa. No se ha publicado información sobre el proceso exacto de calibración ni sobre el dataset de calibración utilizado.

## Capacidades

- Clasificación de imágenes en 1000 categorías de ImageNet (perros, gatos, objetos, escenas, etc.).
- Inferencia eficiente en CPU y dispositivos embebidos gracias a la cuantización UINT8.
- Compatibilidad con el ecosistema ONNX y ONNX Runtime, lo que permite su integración en pipelines de visión por computador.
- No soporta tool calling, agentes, generación de texto ni razonamiento multimodal; es exclusivamente un clasificador de imágenes.
- No dispone de modo de pensamiento (thinking mode) ni capacidades de visión más allá de la clasificación.

## Casos de uso

- Clasificación de imágenes en dispositivos IoT: el modelo puede ejecutarse en una Raspberry Pi o en un microcontrolador con soporte ONNX Runtime, clasificando imágenes de cámaras de seguridad o sensores en tiempo real.
- Aplicación móvil de identificación de especies: una app de botánica que identifica plantas o flores a partir de una foto, gracias a su tamaño reducido y bajo consumo de batería.
- Filtrado de contenido en servidores de bajo coste: clasificación de imágenes de usuario en plataformas de contenido generado, usando instancias CPU de tipo t2.micro o similar, sin necesidad de GPU.
- Sistema de control de calidad en industria: clasificación de piezas o productos en una línea de montaje con cámaras de bajo coste y microcontroladores, donde la latencia es crítica.
- Clasificación de imágenes de satélite o drones: el modelo puede distinguir tipos de terreno, vegetación o estructuras en imágenes de resolución moderada, con una huella de memoria muy pequeña.
- Educación y prototipado: estudiantes e investigadores pueden usar el modelo como base para aprender sobre cuantización y despliegue de modelos de visión, o como punto de partida para fine-tuning en datasets pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No se dispone de cifras de precisión Top-1 ni Top-5 para esta versión cuantizada. El modelo original de MobileNetV1 con factor 0.5 alcanza aproximadamente un 63.5% de precisión Top-1 en ImageNet según la literatura, pero esta cifra no se confirma en la documentación del repositorio y puede variar tras la cuantización.

## Requisitos de hardware

- VRAM estimada: no requiere VRAM si se ejecuta en CPU; en GPU, la memoria necesaria es inferior a 100 MB con cuantización UINT8.
- GPU recomendada: no es necesaria. Funciona en cualquier CPU moderna, incluso en ARM (Raspberry Pi, teléfonos móviles).
- Cabe en consumer GPU: sí, incluso en iGPUs integradas o en tarjetas con menos de 1 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (CPU y CUDA), TensorRT, OpenVINO, ONNX.js para navegador.
- Latencia y throughput estimados: no disponibles. En una CPU moderna, la inferencia típica de un MobileNetV1 0.5 cuantizado es del orden de milisegundos por imagen, pero no se confirma en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Cuantizacion | Licencia | Precision Top-1 ImageNet (aprox.) |
|---|---|---|---|---|---|
| MobileNetV1 0.5 (este) | MobileNetV1 | no disponible | UINT8 | Apache 2.0 | no disponible |
| MobileNetV2 0.5 | MobileNetV2 | 1.9M | FP32/UINT8 | Apache 2.0 | ~65.4% |
| EfficientNet-B0 | EfficientNet | 5.3M | FP32 | Apache 2.0 | ~77.1% |
| SqueezeNet 1.1 | SqueezeNet | 1.2M | FP32 | BSD | ~58.0% |

Nota: los datos de la tabla comparativa provienen de la literatura general sobre estos modelos, no de la documentación del repositorio. La comparativa se limita a modelos de clasificación de imágenes de tamaño similar.

## Limitaciones y advertencias

- La cuantización UINT8 puede degradar la precisión respecto al modelo FP32 original; el grado de degradación no se ha documentado.
- El modelo solo clasifica imágenes en las 1000 categorías de ImageNet; no es flexible para clases personalizadas sin reentrenamiento.
- El repositorio tiene 0 descargas y 0 me gusta, y el tamaño del repo es 0.0 GB, lo que sugiere que el archivo de pesos puede no estar correctamente subido o disponible.
- No se proporciona información sobre el proceso de calibración de la cuantización, lo que puede afectar a la fiabilidad de la inferencia en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo original de TensorFlow proviene de Google y puede tener condiciones adicionales; se recomienda revisar la documentación original.
- Al ser un modelo de visión, no tiene soporte para idiomas ni texto.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/ketiswp/tensorflow-MobileNetV1-0.5-ImageNet-224-uint8-onnx
- Versión FP32 del mismo autor: https://huggingface.co/ketiswp/tensorflow-MobileNetV1-0.5-ImageNet-224-fp32-onnx
- Documentación original de MobileNetV1 en TensorFlow: https://github.com/tensorflow/models/blob/master/research/slim/nets/mobilenet/README.md
- Repositorio de MobileNet en TensorFlow: https://github.com/Zehaos/MobileNet
- API de tf.keras.applications.mobilenet: https://www.tensorflow.org/api_docs/python/tf/keras/applications/mobilenet

Nota: el modelo no tiene paper específico publicado en el repositorio; la arquitectura original se describe en el paper "MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications" (Howard et al., 2017).## Resumen

El modelo `ketiswp/tensorflow-MobileNetV1-0.5-ImageNet-224-uint8-onnx` es una conversión a formato ONNX del clásico MobileNetV1 con factor de ancho 0.5, entrada de 224x224 píxeles y entrenamiento en ImageNet. El autor ha aplicado una cuantización estática de 8 bits sin signo (UINT8) en formato QDQ, lo que reduce el tamaño y acelera la inferencia en motores como ONNX Runtime, especialmente en CPUs y dispositivos embebidos. La licencia es Apache 2.0 y el pipeline declarado es de clasificación de imágenes.

La relevancia de este modelo reside en su papel como ejemplo de despliegue eficiente de redes convolucionales en entornos con recursos limitados. Al ser una conversión cuantizada de un modelo clásico, resulta útil para evaluar el impacto de la cuantización en la precisión y para integrarse en sistemas de visión por computador que requieren baja latencia y consumo de memoria. Sin embargo, el repositorio presenta datos incompletos: el tamaño del repositorio es de 0.0 GB, no se especifican los parámetros totales y no se publican resultados de benchmarks en la información disponible.
