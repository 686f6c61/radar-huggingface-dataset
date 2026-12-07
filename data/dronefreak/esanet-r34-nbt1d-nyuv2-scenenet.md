# dronefreak/esanet-r34-nbt1d-nyuv2-scenenet

## Resumen

ESANet (ResNet34-NBt1D) es un modelo de segmentación semántica RGB-D diseñado para la comprensión de escenas interiores. Lo desarrollan Daniel Seichter y colaboradores del laboratorio de Neuroinformática y Robótica Cognitiva de la TU Ilmenau, y se presentó en la conferencia ICRA 2021 bajo el título "Efficient RGB-D Semantic Segmentation for Indoor Scene Analysis". El modelo resuelve la tarea de asignar una clase semántica a cada píxel de una imagen RGB combinada con su mapa de profundidad, lo que resulta especialmente útil en robótica móvil y análisis de interiores.

La arquitectura emplea dos codificadores ResNet34-NBt1D independientes, uno para RGB y otro para profundidad, fusionados mediante un módulo de atención. Con 47 millones de parámetros, está pensado para inferencia eficiente en tiempo real en plataformas robóticas, no para despliegue en servidores de gran escala. Se entrenó sobre el dataset NYUv2 con 40 clases semánticas, partiendo de un preentrenamiento en ImageNet y después en SceneNet RGB-D.

Este repositorio concreto es un espejo no oficial (community mirror) publicado por el usuario dronefreak. Los pesos son idénticos a los originales de TU Ilmenau, redistribuidos bajo licencia Apache-2.0, y añade una copia en formato safetensors junto con un `config.json` para facilitar su carga desde el Hub de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ESANet con dos codificadores ResNet34-NBt1D (RGB y profundidad) y fusión por atención |
| Parámetros totales | 47.006.272 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | No disponible (no se documentan cuantizaciones oficiales; al ser PyTorch podría aplicarse cuantización estándar de PyTorch) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (checkpoint original) y `.safetensors` (copia bit-exacta); incluye `config.json` y encoder ImageNet en `pretrained/imagenet_r34_NBt1D.pth` |

## Arquitectura y entrenamiento

ESANet es una red neuronal convolucional de tipo encoder-decoder para segmentación semántica densa. Utiliza dos codificadores ResNet34 con normalización por lotes y activación NBt1D (una variante de normalización por lotes con activación de tipo ReLU con umbral 1D), uno para la imagen RGB y otro para el mapa de profundidad. Las características de ambos flujos se combinan mediante un módulo de fusión basado en atención, que pondera selectivamente la información de cada modalidad antes de pasarla al decodificador, encargado de recuperar la resolución espacial completa para la predicción por píxel.

El entrenamiento sigue una cadena de preentrenamientos: primero ImageNet sobre el codificador ResNet34-NBt1D, después SceneNet RGB-D (un dataset sintético de interiores a gran escala) y finalmente ajuste fino sobre NYUv2 con 40 clases semánticas. El repositorio incluye tanto el checkpoint final como el encoder preentrenado en ImageNet. No se documentan en la información disponible detalles sobre número exacto de tokens de entrenamiento, composición del dataset o uso de RLHF/DPO, ya que no aplican a este tipo de modelo.

## Capacidades

- Segmentación semántica densa de escenas interiores a partir de pares RGB-D (imagen a color más mapa de profundidad).
- Clasificación por píxel en 40 clases semánticas del dataset NYUv2 (suelo, pared, muebles, objetos de cocina, etc.).
- Fusión multimodal RGB y profundidad mediante atención, lo que mejora la delimitación de objetos frente a modelos solo RGB.
- Inferencia eficiente orientada a tiempo real en plataformas robóticas, según el enfoque del paper original.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Robótica móvil de interior: el modelo permite a un robot identificar suelo transitable, obstáculos y mobiliario en tiempo real a partir de su cámara RGB-D, facilitando la navegación segura en entornos domésticos y de oficina.
- Asistencia a personas con movilidad reducida: integrado en sillas de ruedas o robots asistenciales, segmenta el entorno para detectar obstáculos y planificar rutas, aprovechando la fusión RGB-D para distinguir objetos cercanos.
- Análisis de escenas para realidad aumentada: permite anclar objetos virtuales sobre superficies reales (mesas, suelos) al conocer la clase semántica de cada píxel y su profundidad.
- Inventario y organización de espacios: un sistema de captura con cámara RGB-D puede segmentar estancias y detectar categorías de objetos para tareas de auditoría de mobiliario o domótica.
- Automatización de tareas de limpieza robótica: el modelo distingue superficies (suelo, alfombras, muebles) para que un robot de limpieza adapte su comportamiento según el tipo de superficie detectada.
- Investigación en percepción 3D: sirve como baseline reproducible para comparar arquitecturas de segmentación RGB-D, dado que los pesos originales están disponibles y el código oficial es público.
- Preentrenamiento para tareas downstream: el encoder ResNet34-NBt1D incluido puede inicializar modelos de detección o clasificación en dominios de interiores con pocos datos etiquetados.

## Benchmarks y rendimiento

El autor del modelo reporta un único resultado en la model card, procedente de los autores originales:

| Métrica | Valor |
|---|---|
| mIoU (NYUv2 test) | 51,58 |

No se han publicado en la información disponible resultados adicionales de benchmarks (por ejemplo, comparativas con otras arquitecturas RGB-D, latencias o throughput). Para tablas completas de resultados, velocidades de inferencia y detalles de evaluación, la model card remite al README oficial del repositorio TUI-NICR/ESANet.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 47 millones de parámetros en FP32, los pesos ocupan aproximadamente 188 MB; con activaciones y buffers de inferencia a resolución típica de NYUv2 (640x480) el consumo se mantiene por debajo de 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; se puede ejecutar en RTX 3060, RTX 4090, A100 o H100 sin problema. El modelo está diseñado para eficiencia, por lo que también funciona en GPUs de gama media y en plataformas embebidas con GPU (Jetson).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2 GB de VRAM.
- Opciones de despliegue: el código oficial es PyTorch y se ejecuta mediante el repositorio TUI-NICR/ESANet. No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI, ya que estos están orientados a modelos de lenguaje. Se puede exportar a ONNX o TensorRT para optimización, aunque no se detalla en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el paper original aborda la eficiencia en tiempo real, pero no se incluyen cifras concretas en la model card.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otras arquitecturas de segmentación RGB-D (por ejemplo, FuseNet, RedNet o variantes de DeepLab aplicadas a NYUv2). La model card no incluye tabla comparativa. Por tanto, la comparativa se indica como no disponible.

| Modelo | Parámetros | Contexto | mIoU NYUv2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESANet R34-NBt1D (este) | 47,0 M | No aplica | 51,58 | Apache-2.0 | Hugging Face (espejo) y GitHub oficial |
| Alternativas RGB-D | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un espejo no oficial: los pesos son idénticos a los originales, pero el mantenimiento y la responsabilidad recaen en el usuario dronefreak, no en TU Ilmenau.
- El modelo está entrenado exclusivamente en NYUv2 (interiores), por lo que su rendimiento en escenas exteriores, industriales o con iluminación atípica puede degradarse notablemente.
- Requiere obligatoriamente un mapa de profundidad alineado con la imagen RGB; sin sensor de profundidad no es utilizable.
- Las 40 clases están fijadas por el dataset NYUv2; no reconoce categorías fuera de ese vocabulario y las clases poco representadas pueden tener bajo IoU.
- Riesgo de errores en bordes de objetos y en superficies reflectantes o transparentes, donde la profundidad es poco fiable.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda citar el paper original y respetar las condiciones del repositorio oficial.
- No incluye mecanismos de calibración de incertidumbre; en producción conviene añadir umbrales de confianza o posprocesado.
- No dispone de cuantizaciones oficiales publicadas; cualquier optimización (ONNX, TensorRT, FP16) debe validarse por el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/esanet-r34-nbt1d-nyuv2-scenenet
- Repositorio oficial de código: https://github.com/TUI-NICR/ESANet
- Paper (arXiv): https://arxiv.org/abs/2011.06961
- Dataset NYUv2 (espejo en el Hub): https://huggingface.co/datasets/dronefreak/NYUv2
- Resultados y pesos oficiales: https://github.com/TUI-NICR/ESANet#results--weights
