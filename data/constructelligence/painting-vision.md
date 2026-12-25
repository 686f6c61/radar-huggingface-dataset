# constructelligence/painting-vision

## Resumen

Painting Vision Robotics Kit es un paquete de percepción y planificación open source publicado por Constructelligence, orientado a robots autónomos de pintura y acabado de superficies. Su componente principal es un modelo de segmentación semántica basado en SegFormer-B2 (con punto de partida en `nvidia/segformer-b2-finetuned-ade-512-512`), entrenado para distinguir superficies pintables, elementos de protección y huecos en fachadas reales, y para estimar la cobertura de pintura por capa.

El objetivo no es solo devolver una máscara: el kit convierte la segmentación en una planificación ejecutable que incluye el polígono de contorno de la pared, esquinas, un plan de trazos con dos herramientas, waypoints legibles por máquina y una rejilla de progreso de pintura, con validación cruzada mediante profundidad o LiDAR. Está pensado para ejecutarse en el CPU de un robot o en un acelerador pequeño, sin conexión a la nube.

Es relevante porque la mayoría de segmentadores genéricos indican que una pared está presente, pero no resuelven las decisiones críticas para un robot pintor: qué píxeles son pintables frente a rodapiés, marcos y aberturas, cuál es el límite exacto de la pared y cuándo la capa está completa. Con 0,1 GB de peso en el repositorio y licencia Apache 2.0, es un punto de partida práctico para investigación y evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SegFormer-B2 (transformer jerárquico con cabezal de segmentación); el kit también permite construir variantes DeepLabV3 con MobileNetV3-Large y ResNet-50/101 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 768 px en el checkpoint alojado) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`) |
| Pipeline | image-segmentation |
| Clases de segmentación | 10 clases (`other`, `wall_unpainted`, `wall_painted`, `wall_uncertain`, `skirting`, `switch/outlet`, `AC unit`, `door`, `window`, `wall_obstacle`) más cabezal independiente de material (drywall) |
| Resolución de entrada del checkpoint alojado | 768 px |
| Fecha de creación | 2026-10-02 |
| Última actualización | 2026-12-18 |

## Arquitectura y entrenamiento

El modelo alojado (`best.pt`) es un SegFormer-B2 ajustado sobre `nvidia/segformer-b2-finetuned-ade-512-512` y especializado en fachadas: segmenta pared, ventana y resto, y estima cobertura de pintura en exteriores reales. El kit define además una familia de modelos con un cabezal semántico de diez clases y un cabezal separado para el material del sustrato (por ejemplo, drywall), de modo que el estado de pintura y el tipo de superficie se predicen de forma independiente. La cobertura pintada se calcula como `wall_painted / (wall_painted + wall_unpainted)` con cotas inferior y superior que incorporan el área incierta, evitando cifras falsamente precisas.

El repositorio incluye etapas de postprocesado y planificación: `window_postprocess` fusiona fragmentos partidos por parteluz, ajusta un rectángulo orientado de área mínima mediante rotating calipers (manteniendo la forma de ventana con independencia del ángulo de visión) y filtra ruido y formas no compatibles por ratio de relleno y relación de aspecto. `robot_planner.py` transforma las máscaras en un plan ejecutable con polígono de contorno ordenado, esquinas y plan de trazos con margen de holgura física, con validación mediante profundidad/LiDAR y una pasarela de seguridad. No se dispone de datos sobre volumen de tokens, composición del dataset de entrenamiento ni si se emplearon RLHF o DPO.

## Capacidades

- Segmentación semántica de diez clases sobre imágenes de pared y fachada: pared sin pintar, pintada, incierta, rodapié, interruptor o enchufe, unidad de aire acondicionado, puerta, ventana y obstáculo.
- Cabezal independiente de material del sustrato, orientado a detectar drywall y otros soportes.
- Estimación de cobertura de pintura con intervalos de confianza que incluyen el área incierta.
- Postprocesado robusto de ventanas: fusión de fragmentos, rectángulo orientado mínimo y filtrado geométrico.
- Generación de plan de pintura: polígono de contorno, esquinas, plan de trazos con dos herramientas y waypoints legibles por máquina.
- Rejilla de progreso de pintura en vivo a partir de observaciones repetidas.
- Validación cruzada con profundidad o LiDAR y pasarela de seguridad.
- Variantes de arquitectura intercambiables (SegFormer-B2, DeepLabV3 con MobileNetV3-Large, ResNet-50 y ResNet-101) para ajustar el presupuesto de cómputo.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de percepción puramente visual.

## Casos de uso

- Planificación de trazos para robot pintor de interiores: el modelo segmenta la pared y los elementos de protección, y `robot_planner.py` genera un polígono de contorno con esquinas y un plan de trazos con dos herramientas y margen de holgura, de modo que el cabezal no cruza bordes.
- Pintura de fachadas exteriores con protección de ventanas: el postprocesado de ventanas fusiona fragmentos y ajusta un rectángulo orientado, lo que permite usar las ventanas como geometría de exclusión fiable con independencia del ángulo de cámara; el recall de ventana declarado en fachadas reales es 0,861.
- Estimación de avance y decisión de parada: la rejilla de progreso y la fórmula de cobertura con cotas permiten determinar cuándo una capa está completa y cuándo conviene repasar zonas inciertas, útil para robots que trabajan por pasadas.
- Detección de sustrato antes de aplicar producto: el cabezal de material (drywall) permite ajustar parámetros de aplicación o elegir imprimación, separando el estado de pintura del tipo de superficie.
- Integración en robots con presupuesto de cómputo limitado: el checkpoint es un SegFormer-B2 de 0,1 GB que puede ejecutarse en el CPU del robot o en un acelerador pequeño, sin conexión a la nube, lo que encaja en entornos de obra con conectividad escasa.
- Control de calidad de acabados en inspección: a partir de una o varias imágenes se obtiene la cobertura pintada frente a sin pintar y las zonas marcadas como inciertas, lo que sirve para generar informes de avance por estancia o fachada.
- Validación con sensores de profundidad en pipelines de robótica: las máscaras se cruzan con LiDAR o profundidad para descartar detecciones inconsistentes, reduciendo falsos positivos en obstáculos y huecos.
- Evaluación e investigación en robótica de la construcción: el kit incluye herramientas de dataset y una batería de tests, lo que lo hace utilizable como referencia reproducible para comparar métodos de segmentación aplicados a pintura.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, sobre el split de test reservado de `painting_vision`, subconjunto de fachadas reales (76 imágenes), con el checkpoint alojado `best.pt` (SegFormer-B2, 768 px). Las métricas están marcadas como no verificadas (`verified: false`).

| Métrica | Valor | Conjunto |
|---|---|---|
| mIoU (other/wall/window) | 0,7717 | fachadas reales, 76 imágenes |
| IoU de pared pintada (`wall_painted`) | 0,838 | fachadas reales, 76 imágenes |
| IoU de ventana | 0,642 | fachadas reales, 76 imágenes |
| Recall de ventana | 0,861 | fachadas reales, 76 imágenes |

No se han publicado resultados de benchmarks en la información disponible para el modelo de interiores (C2-cal), que según la model card está en validación, ni comparativas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB, coherente con un SegFormer-B2 ejecutable en CPU y en aceleradores pequeños.
- GPU recomendadas: no disponibles en la documentación; por el tamaño del checkpoint, un SegFormer-B2 a 768 px cabe holgadamente en GPUs de consumo como RTX 3060 o superiores, y se ejecuta sin problema en A100, H100 o L4 si se procesan lotes.
- GPU de consumo: sí, cabe en GPUs consumer actuales; el autor indica que el kit está pensado para ejecutarse en el CPU de un robot o en un acelerador pequeño, offline.
- Opciones de despliegue: pesos PyTorch (`best.pt`) con código propio del kit; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| constructelligence/painting-vision (`best.pt`) | Segmentación semántica de fachadas (SegFormer-B2) | no disponible (repositorio de 0,1 GB) | Entrada de 768 px | mIoU 0,7717; IoU pared 0,838; recall ventana 0,861 en 76 imágenes de fachada | Apache 2.0 | Hugging Face |
| nvidia/segformer-b2-finetuned-ade-512-512 | Segmentación semántica general (ADE20K) | no disponible en esta ficha | Entrada de 512 px | Modelo base del ajuste; no se reportan métricas aquí | no disponible en esta ficha | Hugging Face |
| Variantes DeepLabV3 incluidas en el kit (MobileNetV3-Large, ResNet-50/101) | Segmentación semántica | no disponible | no disponible | no disponible | Apache 2.0 (kit) | Código del kit |

No hay en la información proporcionada comparativas de rendimiento frente a otros modelos de segmentación de fachadas o de robótica de pintura.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el modelo está entrenado con datos de fachadas e interiores y su comportamiento fuera de esos dominios no está caracterizado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de segmentaciones incorrectas en bordes, ventanas parcialmente ocluidas o texturas de pared poco habituales; la estimación de cobertura incluye cotas de incertidumbre precisamente para mitigar una precisión engañosa.
- Cobertura de dominio: el checkpoint alojado corresponde a fachadas y solo cubre pared, ventana y resto; el modelo de interiores con diez clases y cabezal de sustrato (C2-cal) está en validación y no está disponible como checkpoint publicado.
- Idiomas: el modelo es visual y solo está etiquetado para inglés; no hay soporte multilingüe más allá de lo que afecte a etiquetas o documentación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card indica que se trata de un modelo "lite" liberado para investigación y evaluación, y que los modelos de producción de la compañía son una categoría separada de mayor tamaño.
- Modelo de tier abierto: no se publican los modelos mayores con backbones más grandes ni la variante multimodal RGB más profundidad/LiDAR.
- Verificación: las métricas del `model-index` están marcadas como no verificadas por un tercero; conviene reproducirlas sobre datos propios antes de usarlas como criterio de aceptación en producción.
- Producción: el kit incluye una pasarela de seguridad y validación con profundidad/LiDAR, pero el comportamiento del planificador debe validarse en el robot concreto y con las condiciones de obra reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/painting-vision
- Repositorio del kit en Hugging Face: https://huggingface.co/constructelligence/painting-vision-robotics-kit
- Sitio de Constructelligence: https://constructelligence.co/?utm_source=huggingface&utm_medium=model_card&utm_campaign=painting-vision-robotics-kit
- Herramientas y modelos open source: https://constructelligence.co/open-source/?utm_source=huggingface&utm_medium=model_card&utm_campaign=painting-vision-robotics-kit
- ConstructBench AI benchmark: https://constructelligence.co/constructbench/?utm_source=huggingface&utm_medium=model_card&utm_campaign=painting-vision-robotics-kit
- Todos los modelos en Hugging Face: https://huggingface.co/constructelligence
- Modelo base: https://huggingface.co/nvidia/segformer-b2-finetuned-ade-512-512
- Imagen de resultados: https://huggingface.co/constructelligence/painting-vision-robotics-kit/resolve/main/figures/painting-results.png
