# hugocornellier/animal_detection-models

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un espejo de un clasificador de imágenes en formato TensorFlow Lite: concretamente, una conversión a float16 de MobileNetV3-Small preentrenado en ImageNet-1k por torchvision. Lo publica el desarrollador hugocornellier como espejo byte a byte del asset `species_classifier_float16.tflite` de la release `models-v1` del proyecto `animal_detection`, un paquete Flutter para la identificación de especies animales. No se ha reentrenado, cuantizado ni podado nada respecto al original: es una conversión de formato (PyTorch → ONNX → onnx2tf → TFLite float16).

El modelo resuelve una tarea muy concreta: clasificación de imagen en 1000 clases de ImageNet, que el paquete Flutter mapea a especies animales. Su relevancia práctica está en el despliegue en dispositivo (móvil, edge), no en capacidades generativas: con 6,3 MB de pesos y una arquitectura MobileNetV3-Small, está pensado para inferencia local con requisitos de cómputo mínimos.

Conviene subrayar que el repositorio solo aloja uno de los cuatro ficheros de la release original. Los tres modelos SuperAnimal de pose y detección corporal no se redistribuyen aquí por restricciones de licencia (uso exclusivamente académico y no comercial, no transferible).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (CNN con bloques depthwise separable y SE, según Howard et al., ICCV 2019) |
| Parametros totales | no disponible (MobileNetV3-Small en torchvision ronda 2,5 M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | float16 (único artefacto publicado) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | BSD-3-Clause (torchvision) |
| Formato de pesos | TensorFlow Lite (`.tflite`), 6.314.836 bytes |

## Arquitectura y entrenamiento

La arquitectura es MobileNetV3-Small, una red convolucional diseñada para eficiencia en dispositivos con recursos limitados, con bloques depthwise separable, módulos de atención tipo squeeze-and-excitation y activaciones h-swish. Los pesos proceden de torchvision (`MobileNet_V3_Small_Weights.IMAGENET1K_V1`, fichero `mobilenet_v3_small-047dcff4.pth`) y se entrenaron originalmente sobre ImageNet-1k, con 1000 clases.

No hay entrenamiento adicional por parte del autor del repositorio. La única transformación aplicada es la conversión de formato: PyTorch → ONNX → onnx2tf → TensorFlow Lite con cuantización float16. No se ha realizado fine-tuning, destilación ni ajuste con RLHF/DPO (no aplicable a esta tarea). El SHA-256 del fichero es `89be99769318942995cbbaa51413e763dd3324965c2a63206d9a5aefad1911f2`, lo que permite verificar la integridad byte a byte respecto al asset de la release.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Mapeo de las clases ImageNet a especies animales mediante la lógica del paquete Flutter `animal_detection`.
- Inferencia en dispositivo (on-device) con LiteRT/TensorFlow Lite.
- Ejecución en móvil y edge gracias al tamaño reducido del modelo (6,3 MB).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Identificación de especies en aplicaciones móviles: el paquete Flutter `animal_detection` usa este clasificador para etiquetar la especie de un animal capturado por la cámara, con inferencia local y sin conexión.
- Procesamiento por lotes de imágenes de fauna en servidores modestos o dispositivos embebidos: el tamaño de 6,3 MB y el formato TFLite permiten clasificar lotes con CPU, sin GPU.
- Filtrado previo en pipelines de cámaras trampa: descartar o etiquetar imágenes con presencia de animales antes de un análisis más costoso (por ejemplo, los modelos SuperAnimal de pose).
- Aplicaciones de educación y divulgación naturalista: clasificación instantánea de especies en apps de campo para usuarios sin conectividad.
- Prototipado rápido en IoT y Raspberry Pi: al ser un `.tflite` float16, se integra con el intérprete de TensorFlow Lite en plataformas con recursos limitados.
- Etiquetado asistido de datasets de fauna: preetiquetar imágenes con las 1000 clases ImageNet para acelerar la anotación manual posterior.
- Verificación de integridad y reproducibilidad: el SHA-256 publicado permite auditar que los pesos desplegados coinciden con el asset original de la release.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión (top-1/top-5) ni latencia medidas para esta conversión float16 concreta.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo es de 6,3 MB y puede ejecutarse en CPU.
- GPU: no requiere GPU; funciona en CPU móvil, Raspberry Pi, Coral u otros aceleradores LiteRT.
- Cabe holgadamente en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.), aunque no es su entorno objetivo.
- Despliegue: intérprete TensorFlow Lite / LiteRT, con soporte de delegados (GPU delegate, NNAPI, XNNPACK). No es compatible con vLLM, TGI ni llama.cpp, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileNetV3-Small float16 (este repo) | no disponible (~2,5 M según torchvision, no confirmado) | no aplica | Clasificación ImageNet-1k | BSD-3-Clause | Hugging Face (espejo), release GitHub |
| MobileNetV3-Large (torchvision) | no disponible | no aplica | Clasificación ImageNet-1k | BSD-3-Clause | torchvision |
| EfficientNet-B0 (torchvision) | no disponible | no aplica | Clasificación ImageNet-1k | BSD-3-Clause | torchvision |
| SuperAnimal-Quadruped (Mathis Lab) | no disponible | no aplica | Pose y detección corporal animal | Solo académico, no comercial | Hugging Face (mwmathis) |

Los tres primeros son alternativas de la misma familia de clasificadores ligeros; el cuarto cubre una tarea distinta (pose) y no se redistribuye en este repositorio por su licencia.

## Limitaciones y advertencias

- No es un modelo generativo ni un LLM: no admite prompts, texto ni razonamiento; cualquier expectativa en ese sentido es errónea.
- Las clases se limitan a las 1000 de ImageNet-1k; el mapeo a especies animales es una aproximación del paquete Flutter y puede no cubrir especies fuera de ese vocabulario.
- La precisión de la conversión float16 puede diferir ligeramente de la del modelo PyTorch original; no se publican métricas que lo cuantifiquen.
- Riesgo de clasificación errónea en imágenes fuera de distribución (iluminación, oclusión, especies raras), inherente a un clasificador ImageNet.
- La licencia BSD-3-Clause cubre los pesos de torchvision, pero la documentación advierte de que los pesos preentrenados pueden arrastrar términos derivados del dataset de entrenamiento (ImageNet-1k); conviene verificar el uso comercial.
- Los modelos SuperAnimal de pose y detección no están incluidos y tienen licencia solo académica y no transferible; no deben redistribuirse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0.0 GB; la fecha de creación indicada (2026-12-09) es futura respecto a la redacción habitual, lo que conviene contrastar.
- No hay información sobre sesgos demográficos o de otro tipo más allá de los propios de ImageNet.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hugocornellier/animal_detection-models
- Proyecto GitHub: https://github.com/hugocornellier/animal_detection
- Release models-v1: https://github.com/hugocornellier/animal_detection/releases/tag/models-v1
- Paquete Flutter: https://pub.dev/packages/animal_detection
- Pesos originales torchvision: https://download.pytorch.org/models/mobilenet_v3_small-047dcff4.pth
- Paper MobileNetV3: https://arxiv.org/abs/1905.02244
- SuperAnimal-Quadruped (no incluido): https://huggingface.co/mwmathis/DeepLabCutModelZoo-SuperAnimal-Quadruped
