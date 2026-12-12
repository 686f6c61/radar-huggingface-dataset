# constructelligence/painting-vision

## Resumen

Painting Vision Robotics Kit es un modelo de segmentación semántica de imágenes desarrollado por Constructelligence, una empresa de software de inteligencia para el sector de la construcción. Se trata de un fine-tuning de SegFormer-B2 sobre el checkpoint `nvidia/segformer-b2-finetuned-ade-512-512`, orientado específicamente a la percepción de robots autónomos de pintura y acabado de superficies. El modelo no se limita a devolver una máscara: forma parte de un kit que transforma la salida de segmentación en un plan de pintura ejecutable, con geometría de contornos, waypoints legibles por máquina y una rejilla de progreso de cobertura.

El problema que resuelve es concreto: los modelos de segmentación generales indican que hay una pared, pero un robot de pintura necesita saber qué píxeles son superficie pintable frente a rodapiés, ventanas, puertas e instalaciones; dónde están exactamente los límites y esquinas para no cruzar un borde; y cuándo la capa de pintura está completa. El checkpoint alojado (`best.pt`) es la variante de fachada, con clases de pared, ventana y cobertura de pintura sobre exteriores reales, mientras que el modelo de estado de pintura interior y sustrato (C2-cal) se encuentra en validación.

El modelo es deliberadamente ligero: el repositorio ocupa 0,1 GB y está pensado para ejecutarse en la CPU de un robot o en un acelerador pequeño, sin conexión. La licencia Apache-2.0 y la inclusión de herramientas de planificación, validación de profundidad, puerta de seguridad y utilidades de dataset lo hacen relevante para equipos que necesitan un pipeline completo de percepción a plan en robótica de construcción, no solo un modelo aislado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer-B2 (transformer jerárquico con decoder ligero); el kit también construye variantes MobileNetV3-Large y ResNet-50/101 DeepLabV3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 768 px en el checkpoint alojado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés; etiquetas y documentación) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`best.pt`) |
| Tarea | Segmentación semántica de imágenes (image-segmentation) |
| Modelo base | nvidia/segformer-b2-finetuned-ade-512-512 |
| Tamaño del repositorio | 0,1 GB |
| Cabezas de salida | Segmentación semántica de 10 clases + cabeza separada de material (drywall) |

## Arquitectura y entrenamiento

El checkpoint alojado es un SegFormer-B2, un transformer jerárquico con un decoder MLP ligero que produce mapas de segmentación a resolución de 768 píxeles. Sobre esta base, el kit define una cabeza semántica de diez clases (`other`, `wall_unpainted`, `wall_painted`, `wall_uncertain`, `skirting`, `switch/outlet`, `AC unit`, `door`, `window`, `wall_obstacle`) y una cabeza independiente de material de sustrato (drywall), de modo que el estado de pintura y el tipo de superficie se predicen por separado. La cobertura pintada se reporta como `wall_painted / (wall_painted + wall_unpainted)` con cotas inferior y superior que incorporan el área incierta, ofreciendo una estimación consciente de la confianza en lugar de un número falsamente preciso.

El kit incorpora además etapas de postproceso específicas del dominio: `window_postprocess` fusiona fragmentos divididos por parteluces, ajusta un rectángulo orientado de área mínima mediante rotating calipers (de modo que una ventana siga siendo una ventana a cualquier ángulo de visión) y filtra motas y formas no ventana por ratio de relleno y relación de aspecto. `robot_planner.py` convierte las máscaras en un plan ejecutable con polígono de contorno ordenado, esquinas, un plan de trazos con dos herramientas y waypoints legibles por máquina. El kit incluye validación cruzada con profundidad/LiDAR y una puerta de seguridad. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF/DPO, algo que no aplica de forma directa a un modelo de segmentación.

## Capacidades

- Segmentación semántica de diez clases sobre imágenes de paredes y fachadas, con distinción entre pared pintada, no pintada e incierta.
- Cabeza separada de material de sustrato (drywall), que permite desacoplar el estado de pintura del tipo de superficie.
- Detección robusta de ventanas como zonas de exclusión: fusión de fragmentos por parteluces, rectángulo orientado de área mínima y filtrado por relleno y relación de aspecto.
- Estimación de cobertura de pintura con cotas de confianza inferior y superior.
- Planificación de trazos para robot: contorno y esquinas ordenados, plan de dos herramientas y waypoints legibles por máquina.
- Validación cruzada de la geometría contra profundidad/LiDAR.
- Puerta de seguridad integrada en el pipeline de percepción a plan.
- Variantes de arquitectura alternativas (MobileNetV3-Large, ResNet-50/101 DeepLabV3) para distintos presupuestos de cómputo.
- Ejecución offline en CPU de robot o acelerador pequeño.
- No soporta tool calling, agentes ni razonamiento multi-step; no es un modelo de lenguaje.

## Casos de uso

- Robot autónomo de pintura de fachadas: el checkpoint de fachada segmenta pared, ventana y cobertura sobre exteriores reales, y el planificador convierte las máscaras en trazos con margen de holgura física, adecuado para cabezales de rodillo o pulverización.
- Estimación de progreso de pintura en obra: la rejilla de cobertura y las cotas de confianza permiten al robot decidir cuándo detenerse en lugar de repetir pasadas innecesarias.
- Detección de zonas de exclusión en exteriores: la etapa de postproceso de ventanas entrega geometría regularizada y completa, crítica para no pintar marcos, cristales ni instalaciones.
- Pintura interior con estado de sustrato: la cabeza de drywall permite adaptar el comportamiento de la pintura al tipo de superficie, una vez validado el modelo C2-cal.
- Integración en pipelines de inspección de edificios: la segmentación de rodapiés, puertas, interruptores y unidades de aire acondicionado sirve para inventariar elementos y planificar tareas de acabado.
- Prototipado en robótica de construcción con hardware limitado: al ejecutarse offline en CPU o acelerador pequeño, permite validar el pipeline completo de percepción a plan antes de invertir en modelos mayores.
- Validación de percepción contra sensores de profundidad: el validador de profundidad/LiDAR del kit permite comprobar la coherencia geométrica de las máscaras en entornos reales.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente) sobre el split de test retenido de `painting_vision`, subconjunto de fachadas reales de 76 imágenes:

| Metrica | Valor |
|---|---|
| mIoU (other/wall/window, fachadas reales) | 0,7717 |
| IoU wall_painted (fachadas reales) | 0,838 |
| IoU window (fachadas reales) | 0,642 |
| Recall window (fachadas reales) | 0,861 |

No se han publicado en la información disponible resultados comparativos con otros modelos de segmentación ni métricas sobre el modelo interior C2-cal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB y el modelo está pensado para CPU de robot o acelerador pequeño.
- GPU recomendadas: no disponibles; por el tamaño del checkpoint, cabe en GPUs de consumo como RTX 3060 o superiores, aunque el autor no lo especifica.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio y la arquitectura SegFormer-B2, pero no confirmado en la información disponible.
- Opciones de despliegue: PyTorch (`best.pt`) y el kit de Python incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| painting-vision (este modelo) | no disponible (SegFormer-B2) | 768 px | Segmentación de fachadas y planificación de pintura | Apache-2.0 | Hugging Face |
| nvidia/segformer-b2-finetuned-ade-512-512 | no disponible | 512 px | Segmentación semántica general (ADE20K) | no disponible en la información | Hugging Face |
| DeepLabV3 (ResNet-50/101) | no disponible | variable | Segmentación semántica general | no disponible en la información | Disponible en torchvision y variantes |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el modelo base y las variantes DeepLabV3 se incluyen como referencia arquitectónica, no como comparación de rendimiento.

## Limitaciones y advertencias

- El checkpoint alojado es la variante de fachada; el modelo de estado de pintura interior y sustrato (C2-cal) está en validación y sus resultados no se reportan aquí.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El modelo es una versión "lite" de investigación y evaluación; los modelos de producción de Constructelligence son una tier separada y más grande, no publicada.
- No se publican modelos mayores con backbones más grandes ni entrada multimodal RGB + profundidad/LiDAR.
- El IoU de ventana (0,642) es notablemente inferior al de pared pintada (0,838), lo que indica mayor dificultad en la detección precisa de ventanas pese al buen recall (0,861).
- El modelo está documentado en inglés y entrenado para ese contexto; no se declaran capacidades multilingües.
- Al ser un modelo de segmentación, no genera texto ni razona; no debe evaluarse con métricas de lenguaje.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos de fachadas y paredes.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre su composición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/painting-vision
- Constructelligence: https://constructelligence.co/
- Herramientas y modelos open source: https://constructelligence.co/open-source/
- ConstructBench AI benchmark: https://constructelligence.co/constructbench/
- Todos los modelos en Hugging Face: https://huggingface.co/constructelligence
- Modelo base: https://huggingface.co/nvidia/segformer-b2-finetuned-ade-512-512
