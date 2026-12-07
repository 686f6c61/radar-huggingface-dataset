# dronefreak/emsanet-r34-nbt1d-nyuv2

## Resumen

EMSANet (ResNet34-NBt1D) es un modelo de segmentación semántica e instancias para escenas interiores que trabaja con entradas RGB-D (imagen en color más mapa de profundidad). Lo desarrolla el grupo de Neuroinformática y Robótica Cognitiva de la TU Ilmenau (Daniel Seichter et al.) y se presentó en el paper "Efficient Multi-Task RGB-D Scene Analysis for Indoor Environments" (IJCNN 2022). El repositorio aquí descrito es un espejo no oficial creado por el usuario dronefreak que redistribuye los pesos originales en formato safetensors junto con un `config.json`.

El modelo resuelve el análisis multi-tarea de una escena interior en una sola pasada: segmentación semántica de 40 clases, segmentación de instancias y panóptica, estimación de orientación de instancias y clasificación de la escena. Su arquitectura combina dos codificadores ResNet34-NBt1D (uno para RGB y otro para profundidad) con fusión basada en atención, lo que le permite explotar la complementariedad entre apariencia visual y geometría.

Con 64,3 millones de parámetros y un tamaño de repositorio de 0,6 GB, es un modelo compacto pensado para robótica móvil y sistemas embebidos donde el coste computacional importa. Es relevante ahora porque ofrece una alternativa ligera y de licencia Apache-2.0 frente a modelos de segmentación más pesados, y porque el espejo en Hugging Face facilita su descarga y uso con el código oficial sin depender de Google Drive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EMSANet: dos codificadores ResNet34-NBt1D (RGB y profundidad) con fusión basada en atención |
| Parametros totales | 64.311.874 (64,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), PyTorch (`r34_NBt1D.pth`), checkpoint de encoder ImageNet (`pretrained/imagenet_r34_NBt1D.pth`) |

## Arquitectura y entrenamiento

EMSANet es una red neuronal convolucional multi-tarea con dos ramas de codificación independientes: una para la imagen RGB y otra para el mapa de profundidad, ambas basadas en ResNet34-NBt1D. Las características de ambas ramas se combinan mediante un mecanismo de fusión basado en atención, y sobre esa representación fusionada se despliegan cabeceras específicas para cada tarea (semántica, instancias, panóptica, orientación y clasificación de escena). Los codificadores se inicializan con pesos preentrenados en ImageNet, lo que acelera la convergencia y mejora la generalización.

El entrenamiento se realizó sobre el dataset NYUv2, con 40 clases semánticas de interiores. La model card no detalla el número de tokens ni la composición exacta del dataset más allá de la referencia a NYUv2, ni indica si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de segmentación). La innovación principal es la eficiencia: un diseño multi-tarea que comparte cómputo entre tareas y mantiene un tamaño de 64,3 M de parámetros, adecuado para despliegue en plataformas con recursos limitados.

## Capacidades

- Segmentación semántica de escenas interiores con 40 clases (muebles, superficies, objetos, etc.).
- Segmentación de instancias y segmentación panóptica (combinación de semántica e instancias).
- Estimación de orientación de instancias (ángulo de los objetos en el plano).
- Clasificación de escena (predicción de la categoría global de la habitación).
- Procesamiento conjunto de RGB y profundidad (RGB-D) con fusión por atención.
- Ejecución multi-tarea en una sola pasada, compartiendo codificadores.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingües no aplicables.

## Casos de uso

- Robótica móvil de interior: el modelo proporciona segmentación semántica y de instancias en tiempo real a partir de la cámara RGB-D del robot, permitiendo navegación consciente de obstáculos y manipulación de objetos. Su tamaño de 64,3 M lo hace viable en hardware embebido.
- Asistencia a personas con discapacidad visual: un sistema portátil con cámara RGB-D puede usar EMSANet para identificar objetos, muebles y superficies, y generar descripciones o avisos de obstáculos en el entorno doméstico.
- Realidad aumentada y mapeo semántico: integración en pipelines de SLAM denso para enriquecer mapas 3D con etiquetas semánticas e instancias, útil en aplicaciones de interior como planificación de espacios o inventario.
- Automatización del hogar: un robot doméstico puede detectar y clasificar objetos (sillas, mesas, electrodomésticos) y su orientación para tareas de recogida o limpieza.
- Análisis de escenas para accesibilidad y seguridad: evaluación de riesgos en entornos interiores (detección de obstáculos, superficies irregulares) mediante la combinación de profundidad y semántica.
- Investigación en visión por computador: modelo de referencia ligero para experimentos de segmentación multi-tarea RGB-D, con pesos reproducibles y licencia permisiva.
- Prototipado rápido en industria: inspección de entornos interiores (almacenes, oficinas) para inventario o control de calidad, aprovechando la segmentación panóptica y la clasificación de escena.

## Benchmarks y rendimiento

Resultados reportados por los autores en la model card:

| Metrica | Valor |
|---|---|
| mIoU (semantica) | 50,97 |
| PQ (panoptica) | 43,56 |
| RQ | 52,20 |
| SQ | 82,48 |
| orientation MAAE | 16,38 |
| scene bAcc | 76,46 |

No se han publicado en la informacion disponible resultados comparativos adicionales con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 64,3 M de parámetros en FP32, los pesos ocupan aproximadamente 257 MB; con activaciones y entradas RGB-D de resolución típica (por ejemplo, 640x480), la VRAM necesaria se sitúa en torno a 1-2 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; funciona en NVIDIA GTX 1650, RTX 3050, RTX 4090, A100, H100, etc.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con 4 GB o más; también puede ejecutarse en CPU para inferencia no crítica.
- Opciones de despliegue: el código oficial de EMSANet (PyTorch) es la vía principal; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo). Se puede exportar a TorchScript u ONNX para optimización.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el paper original reporta velocidades de inferencia, pero no se incluyen aquí.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EMSANet (ResNet34-NBt1D) | 64,3 M | no aplica | Segmentacion RGB-D multi-tarea | Apache-2.0 | Hugging Face (espejo) y GitHub oficial |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo no oficial: los pesos son idénticos a los originales, pero el mantenimiento y soporte dependen del autor del espejo, no de TU Ilmenau.
- Entrenado exclusivamente en NYUv2 (40 clases de interiores); el rendimiento puede degradarse en dominios diferentes (exteriores, escenas industriales no representadas, iluminación atípica).
- Requiere entrada RGB-D alineada; sin mapa de profundidad de calidad, la fusión por atención pierde eficacia.
- Riesgo de errores en clases poco representadas o en objetos ocluidos; la segmentación de instancias puede fallar en aglomeraciones.
- No es un modelo generativo ni de lenguaje: no soporta tool calling, agentes ni razonamiento; no debe evaluarse con benchmarks de texto.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda citar el paper original y verificar los términos del repositorio oficial.
- La model card no detalla sesgos específicos del dataset NYUv2 (posible sesgo hacia entornos domésticos occidentales), por lo que se recomienda validar en el dominio de despliegue.
- No se han publicado en la información disponible datos de cuantización ni de latencia, lo que limita la planificación de producción.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/emsanet-r34-nbt1d-nyuv2
- Paper (arXiv): https://arxiv.org/abs/2207.04526
- Repositorio oficial: https://github.com/TUI-NICR/EMSANet
- Dataset NYUv2 (espejo): https://huggingface.co/datasets/dronefreak/NYUv2
- DOI del paper: https://doi.org/10.1109/IJCNN55064.2022.9892852
