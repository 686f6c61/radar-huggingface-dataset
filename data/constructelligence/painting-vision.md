# constructelligence/painting-vision

## Resumen

Painting Vision Robotics Kit es un kit de percepción y planificación para robots autónomos de pintura y acabado de superficies, publicado por Constructelligence, empresa de software de inteligencia para construcción. No es un modelo de lenguaje: es un modelo de segmentación semántica de imágenes (pipeline `image-segmentation`) que, a partir de un único fotograma de cámara de una pared, devuelve la máscara de la superficie pintable, los elementos que no deben pintarse (ventanas, puertas, rodapiés, enchufes, unidades de aire acondicionado) y el sustrato, y entrega además una frontera de pared, esquinas, un plan de trazos con dos herramientas, waypoints legibles por máquina y una rejilla de progreso de pintura validada contra profundidad/LiDAR.

El checkpoint alojado, `best.pt`, es un SegFormer-B2 a 768 px especializado en fachadas reales; el kit incluye también alternativas DeepLabV3 con backbone MobileNetV3-Large y ResNet-50/101 para presupuestos de cómputo menores o mayores. Resuelve el problema específico de la robótica de construcción: saber exactamente dónde está la pared, dónde están las zonas de exclusión y cuándo la capa de pintura está completa, en lugar de limitarse a indicar que hay una pared en la escena.

La relevancia actual es doble: por un lado, el modelo es lo bastante compacto para ejecutarse offline en la CPU de un robot o en un acelerador pequeño, con la tubería completa de percepción a plan; por otro, se publica bajo licencia Apache-2.0 con un conjunto de herramientas de planificación geométrica, validación de profundidad, puerta de seguridad y utilidades de dataset acompañadas de suite de tests. El modelo de producción de la empresa es una versión separada y de mayor tamaño que no se publica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SegFormer-B2 (checkpoint alojado `best.pt`); variantes DeepLabV3 con MobileNetV3-Large y ResNet-50/101 vía `models.py --arch` |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 768 px en el checkpoint alojado) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés; etiquetas y documentación) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`best.pt`); tamaño del repo 0.1 GB |

## Arquitectura y entrenamiento

El checkpoint alojado es un SegFormer-B2 que opera sobre imágenes de 768 px y actúa como modelo de fachadas: segmenta pared, ventanas y cobertura de pintura en exteriores reales. La familia de modelos combina una cabeza semántica de diez clases (`other`, `wall_unpainted`, `wall_painted`, `wall_uncertain`, `skirting`, `switch/outlet`, `AC unit`, `door`, `window`, `wall_obstacle`) con una cabeza separada de material de sustrato (por ejemplo, placa de yeso), de modo que el estado de pintura y el tipo de superficie se predicen de forma independiente. La cobertura pintada se reporta como `wall_painted / (wall_painted + wall_unpainted)` con cotas inferior y superior que incorporan el área de pared incierta, es decir, una estimación consciente de la confianza en lugar de un número falsamente preciso.

El kit incorpora etapas de posprocesado específicas: `window_postprocess` fusiona fragmentos partidos por parteluces, ajusta un rectángulo orientado de área mínima mediante rotating calipers (de modo que una ventana sigue siendo una ventana a cualquier ángulo de visión) y filtra motas y formas no ventana por ratio de relleno y relación de aspecto, produciendo geometría de exclusión completa y regularizada. El planificador de pintura `robot_planner.py` convierte la máscara en un plan ejecutable. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF/DPO; la model card menciona un modelo interior de estado de pintura y sustrato (C2-cal) en validación, con clases de interior propias.

## Capacidades

- Segmentación semántica de diez clases sobre imágenes de paredes, con cabeza adicional de material de sustrato.
- Detección y regularización geométrica de ventanas como zonas de exclusión críticas para la seguridad, con fusión de fragmentos por parteluces y ajuste de rectángulo orientado.
- Estimación de cobertura de pintura con cotas de confianza que incorporan área incierta.
- Extracción de frontera de pared y esquinas para que el rodillo o cabezal de pulverización no cruce un borde.
- Planificación de trazos con dos herramientas y margen de holgura física, con elevación sobre obstáculos.
- Generación de waypoints legibles por máquina para el planificador downstream del robot.
- Rejilla de progreso de pintura en vivo a partir de observaciones repetidas, para decidir cuándo detenerse.
- Validación cruzada contra profundidad/LiDAR y puerta de seguridad incluida en el kit.
- Ejecución offline en CPU de robot o acelerador pequeño; alternativas de backbone para distintos presupuestos de cómputo.
- No soporta tool calling, agentes conversacionales ni capacidades multilingües: es un modelo de visión específico de dominio.

## Casos de uso

- Pintura autónoma de fachadas exteriores: el modelo segmenta pared pintable frente a ventanas y elementos, y el planificador genera trazos que respetan las zonas de exclusión con margen de holgura, evitando que el cabezal de pulverización cruce una ventana.
- Robot de pintura de interiores sobre placa de yeso: la cabeza de sustrato distingue el material y la cabeza semántica identifica rodapiés, enchufes y puertas, de modo que el robot no pinta elementos que deben quedar limpios.
- Estimación de cobertura y criterio de parada: la rejilla de progreso acumulada sobre observaciones repetidas permite al robot decidir cuándo la capa está completa, con cotas de confianza en lugar de un porcentaje único.
- Control de calidad en obra: la máscara de pared pintada frente a no pintada y las zonas inciertas permiten generar informes de avance de pintura por estancia o fachada a partir de capturas de cámara.
- Validación de percepción con profundidad/LiDAR: el validador de profundidad incluido cruza la segmentación con la nube de puntos para descartar máscaras inconsistentes antes de que el plan se ejecute, como puerta de seguridad.
- Prototipado e investigación en robótica de construcción: el kit completo (planificador, validador, puerta de seguridad y utilidades de dataset) con suite de tests permite reproducir la tubería de percepción a plan en laboratorio antes de desplegar en un robot real.
- Integración en sistemas de inspección de edificios: la detección regularizada de ventanas y la frontera de pared sirven para medir superficies pintables y planificar presupuestos de material.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente), sobre el split de test retenido de `painting_vision`, subconjunto de fachadas reales de 76 imágenes, para el checkpoint alojado `best.pt` (SegFormer-B2, 768 px):

| Métrica | Valor |
|---|---|
| mIoU (other/wall/window, fachadas reales) | 0.7717 |
| IoU de `wall_painted` (fachadas reales) | 0.838 |
| IoU de `window` (fachadas reales) | 0.642 |
| Recall de `window` (fachadas reales) | 0.861 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos de segmentación (por ejemplo, SegFormer o DeepLabV3 genéricos) ni métricas del modelo interior C2-cal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 0.1 GB y el checkpoint es SegFormer-B2 a 768 px, por lo que la huella es reducida y apta para aceleradores pequeños.
- El autor indica que el modelo es lo bastante compacto para ejecutarse en la CPU de un robot de pintura o en un acelerador pequeño, offline.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría esperar ejecución en GPUs de consumo, pero no se confirma.
- Cabe en GPU de consumo: no confirmado explícitamente; el tamaño del repo (0.1 GB) y la arquitectura SegFormer-B2 sugieren que sí, sin dato oficial.
- Opciones de despliegue: PyTorch (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación. El kit incluye scripts de planificación, validación de profundidad y puerta de seguridad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| painting-vision (Constructelligence) | SegFormer-B2 + cabezas de dominio | no disponible | 768 px | mIoU 0.7717 en fachadas reales (declarado) | Apache-2.0 | Hugging Face |
| SegFormer-B2 genérico | Segmentación semántica general | no disponible en la información | resolución variable | no disponible | según checkpoint | Amplia |
| DeepLabV3 (ResNet-50/101) | Segmentación semántica general | no disponible en la información | resolución variable | no disponible | según checkpoint | Amplia |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada; la comparación se limita a arquitectura y licencia.

## Limitaciones y advertencias

- Es un modelo de visión específico de dominio (pintura y acabado de superficies), no un modelo de lenguaje: no genera texto, no razona de forma conversacional ni soporta tool calling.
- El checkpoint alojado es un modelo de fachadas; el modelo interior de estado de pintura y sustrato (C2-cal) está en validación y sus métricas no se reportan.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El conjunto de evaluación de fachadas reales es pequeño (76 imágenes), lo que limita la robustez estadística de las métricas.
- El IoU de ventana (0.642) es notablemente inferior al de pared pintada (0.838); aunque el recall de ventana es alto (0.861), la precisión geométrica de las zonas de exclusión es menor y requiere la validación con profundidad/LiDAR incluida.
- Riesgo de alucinación en el sentido de máscaras incorrectas en escenas fuera de distribución (iluminación, ángulos, materiales no vistos); el área de pared incierta se reporta explícitamente para mitigarlo.
- Idioma: solo inglés en etiquetas y documentación.
- Licencia Apache-2.0 permite uso comercial del kit publicado, pero los modelos de producción de mayor tamaño y multimodales (RGB + profundidad/LiDAR) no se publican y son un tier separado.
- Para producción en robot real es necesario integrar el planificador con el control del robot y validar la puerta de seguridad en el entorno concreto de obra.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/painting-vision
- Constructelligence: https://constructelligence.co/
- Herramientas y modelos open source: https://constructelligence.co/open-source/
- Benchmark ConstructBench AI: https://constructelligence.co/constructbench/
- Todos los modelos en Hugging Face: https://huggingface.co/constructelligence
