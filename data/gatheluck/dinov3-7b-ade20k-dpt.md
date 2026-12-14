# gatheluck/dinov3-7b-ade20k-dpt

## Resumen

DINOv3-7B ADE20K DPT es un modelo de segmentación semántica de imágenes publicado por el usuario gatheluck en Hugging Face. Se construye mediante fine-tuning del backbone de visión auto-supervisado facebook/dinov3-vit7b16-pretrain-lvd1689m, un Vision Transformer de aproximadamente 7.000 millones de parámetros con parches de 16x16, sobre el conjunto de datos ADE20K. La cabeza de segmentación emplea la arquitectura DPT (Dense Prediction Transformer), que reconstruye mapas de alta resolución a partir de los tokens del ViT.

El modelo resuelve la tarea de segmentación semántica densa (asignar una clase a cada píxel) y se enmarca en la línea de baselines de modelos de visión recogida en la tag vision-model-baselines. Su relevancia radica en que aplica un backbone de escala 7B, poco habitual en segmentación, lo que permite evaluar hasta qué punto el escalado de los modelos auto-supervisados tipo DINOv3 mejora las tareas densas frente a backbones más pequeños como ViT-L o ViT-H.

La información disponible es escasa: el repositorio ocupa 0,3 GB, no registra descargas ni likes, y el acceso está restringido (gated), requiriendo aceptar las condiciones de la licencia DINOv3 en Hugging Face. No se han publicado detalles sobre hiperparámetros de entrenamiento, resolución de entrada ni métricas de validación en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv3 ViT-7B/16) con cabeza de segmentación DPT |
| Parametros totales | aproximadamente 7.000 millones (backbone ViT-7B); total con DPT no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); resolución de entrada no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | dinov3-license (acceso restringido, requiere aceptación) |
| Formato de pesos | no disponible (repo de 0,3 GB, probablemente safetensors) |

## Arquitectura y entrenamiento

El modelo combina un backbone Vision Transformer DINOv3 de 7.000 millones de parámetros con parches de 16x16, preentrenado de forma auto-supervisada por Meta (facebook) sobre el dataset LVD-1689M, con una cabeza de segmentación DPT. DPT es una arquitectura de decodificador denso que reassembly los tokens del ViT en mapas de features a múltiples resoluciones y los fusiona progresivamente para producir una predicción por píxel a resolución completa. El fine-tuning se realiza sobre ADE20K, un benchmark estándar de segmentación semántica con 150 categorías de escenas interiores y exteriores.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la resolución de entrada, la función de pérdida, el uso de aumentos de datos ni si hubo etapas de ajuste adicionales. Tampoco se documentan innovaciones técnicas específicas más allá de la combinación DINOv3 + DPT, que sigue el patrón habitual de los baselines de segmentación sobre backbones auto-supervisados.

## Capacidades

- Segmentación semántica densa de imágenes: asigna una clase de ADE20K a cada píxel de la imagen de entrada.
- Extracción de features visuales de alta calidad gracias al backbone DINOv3 preentrenado de forma auto-supervisada.
- Predicción a resolución completa mediante la cabeza DPT, que reconstruye mapas densos desde los tokens del ViT.
- Capacidad de transferencia a otras tareas densas (detección, profundidad, segmentación de instancias) mediante fine-tuning, aunque no está verificada en la información disponible.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente visual.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión-lenguaje, audio ni otras capacidades multimodales.

## Casos de uso

- Segmentación de escenas para anotación automática: el modelo puede pre-etiquetar imágenes de interiores y exteriores con las 150 clases de ADE20K, reduciendo el coste de anotación manual en pipelines de datos.
- Preprocesado para robótica y navegación: generar mapas semánticos densos del entorno que alimenten módulos de planificación o percepción en robots móviles.
- Análisis de imágenes aéreas o de satélite: adaptando el modelo mediante fine-tuning a clases específicas del dominio, la cabeza DPT permite obtener máscaras densas de alta resolución.
- Edición y retoque de imágenes asistido: usar los mapas semánticos para segmentar regiones (cielo, vegetación, suelo, mobiliario) y aplicar ediciones selectivas por clase.
- Investigación en representaciones visuales: servir como baseline para estudiar el efecto del escalado del backbone (7B frente a ViT-L/H) en tareas densas.
- Automatización de control de calidad en imágenes industriales: segmentar componentes o defectos tras un fine-tuning específico sobre un dataset propio.
- Evaluación comparativa de backbones: punto de referencia para medir la ganancia de DINOv3-7B frente a alternativas más pequeñas en segmentación semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un backbone ViT de 7B en precisión fp16 requiere aproximadamente 14 GB solo para los pesos, más el estado de activaciones de la cabeza DPT y los mapas de alta resolución, lo que en la práctica exige GPUs de 24 GB o más para resoluciones moderadas.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en fp16; para resoluciones altas o lotes mayores se recomienda A100/H100.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con precisión fp16 y resolución moderada; en GPUs de 16 GB probablemente requiera cuantización o reducción de resolución, no documentada.
- Opciones de despliegue: PyTorch con Transformers o código propio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión densa).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-ade20k-dpt | ~7B (backbone) | resolución no disponible | Segmentación semántica ADE20K | dinov3-license (gated) | Hugging Face, acceso restringido |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | ~7B | resolución no disponible | Backbone auto-supervisado | dinov3-license | Hugging Face |
| Backbones DINOv2 ViT-L/14 con DPT | ~300M | resolución no disponible | Segmentación semántica | Apache 2.0 (DINOv2) | Hugging Face |
| Segment Anything (SAM) ViT-H | ~630M | resolución no disponible | Segmentación promptable | Apache 2.0 | Hugging Face / Meta |

La comparación con SAM no es directa: SAM es segmentación promptable (por puntos o cajas), mientras que este modelo es segmentación semántica cerrada sobre las 150 clases de ADE20K. Los backbones DINOv2 con DPT son la alternativa natural de menor tamaño y licencia más permisiva, aunque no se dispone de métricas comparativas en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar la licencia DINOv3 en Hugging Face antes de descargar los pesos.
- Licencia dinov3-license: no es una licencia permisiva estándar; es imprescindible revisar sus términos antes de cualquier uso comercial o redistribution.
- Modelo de dominio cerrado: la cabeza está entrenada sobre las 150 clases de ADE20K, por lo que no segmenta clases fuera de ese vocabulario sin fine-tuning adicional.
- Sin información sobre sesgos: no se documentan sesgos demográficos, geográficos ni de composición del dataset ADE20K en la información disponible.
- Riesgo de alucinación visual: como cualquier modelo denso, puede producir máscaras incorrectas o bordes imprecisos en escenas ambiguas u objetos poco representados.
- Sin datos de rendimiento: no hay métricas publicadas (mIoU, etc.), lo que impide validar su calidad frente a alternativas.
- Escala 7B: el coste computacional es elevado para una tarea densa y puede no justificarse frente a backbones más pequeños sin una ganancia medida.
- Sin soporte de lenguaje ni multimodalidad: no puede usarse para tareas de visión-lenguaje, captioning ni VQA.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-ade20k-dpt
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Paper DINOv3 (referencia del backbone): no disponible en la información proporcionada
- Paper DPT (Dense Prediction Transformer): no disponible en la información proporcionada
- Dataset ADE20K: no disponible en la información proporcionada
