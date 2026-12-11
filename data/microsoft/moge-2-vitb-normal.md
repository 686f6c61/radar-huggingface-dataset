# microsoft/moge-2-vitb-normal

## Resumen

MoGe-2 (microsoft/moge-2-vitb-normal) es un modelo de estimacion de profundidad (depth estimation) desarrollado por Microsoft, publicado en Hugging Face bajo licencia MIT. Se construye sobre el backbone facebook/dinov2-base, un Vision Transformer (ViT) de 86 millones de parametros preentrenado de forma auto-supervisada, que actua como extractor de caracteristicas visuales. El modelo se presenta como un fine-tuning de DINOv2 para la tarea de prediccion de mapas de profundidad a partir de una unica imagen.

La relevancia de MoGe-2 radica en su propuesta de estimacion de profundidad monoculo con salida densa, una tarea fundamental para reconstruccion 3D, robotica, realidad aumentada y generacion de contenido. Al partir de DINOv2, el modelo hereda representaciones visuales robustas y generalizables, lo que permite un ajuste eficiente para la tarea de profundidad con un coste de entrenamiento reducido frente a entrenar desde cero.

El repositorio tiene un tamano de 0,4 GB, coherente con un ViT-Base (aproximadamente 86 M de parametros en el backbone) mas una cabeza de prediccion de profundidad. La model card publicada es minima y no incluye detalles sobre datos de entrenamiento, resolucion de entrada, rango de profundidad ni metricas de evaluacion, por lo que buena parte de las especificaciones tecnicas deben considerarse no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base) como backbone (DINOv2) con cabeza de estimacion de profundidad |
| Parametros totales | no disponible (backbone DINOv2-Base: ~86 M; total no confirmado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de imagen no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,4 GB; probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

MoGe-2 emplea una arquitectura de vision basada en transformer. El backbone es facebook/dinov2-base, un ViT-Base de 12 capas y 86 millones de parametros entrenado por Meta con objetivos auto-supervisados (DINO + iBOT) sobre un corpus de imagenes a gran escala. Sobre este backbone, Microsoft anade una cabeza de prediccion que produce un mapa de profundidad denso por pixel a partir de una imagen de entrada. La combinacion de un extractor de caracteristicas preentrenado con una cabeza especifica de tarea es un patron habitual en vision por computador y reduce la necesidad de grandes volumenes de datos anotados con profundidad.

No se dispone de informacion en la model card sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, la resolucion de entrada, el rango de profundidad modelado (absoluta o relativa), ni sobre el uso de tecnicas como RLHF o DPO (no aplicables a un modelo de vision). Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible a partir de las fuentes proporcionadas.

## Capacidades

- Estimacion de profundidad monoculo densa: genera un mapa de profundidad por pixel a partir de una unica imagen RGB.
- Extraccion de caracteristicas visuales: hereda del backbone DINOv2 representaciones robustas y generalizables.
- Reconstruccion 3D implicita: la profundidad estimada puede usarse como base para generar nubes de puntos o mallas.
- Procesamiento por imagen individual: pipeline de depth-estimation, sin soporte documentado de video o secuencias.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingues ni de generacion de texto.
- No se documentan modos especiales como thinking mode, vision-language, audio ni deteccion de objetos.

## Casos de uso

- Reconstruccion 3D a partir de imagenes: usar el mapa de profundidad predicho para generar nubes de puntos o mallas en pipelines de fotogrametria, aprovechando la salida densa del modelo sobre el backbone DINOv2.
- Robotica y navegacion: estimar la distancia a obstaculos en tiempo real desde una camara monoculo, como entrada para planificacion de movimiento o evitacion de colisiones.
- Realidad aumentada: colocar objetos virtuales de forma coherente con la geometria de la escena estimando la profundidad de la imagen de la camara.
- Edicion de imagen y efectos de desenfoque: generar mapas de profundidad para aplicar desenfoque selectivo (bokeh) o separar primer plano y fondo en postproduccion.
- Generacion de contenido 3D: usar la profundidad como condicionamiento en pipelines de image-to-3D o de sintesis de nuevas vistas.
- Analisis de escenas en industria: inspeccion visual y medicion aproximada de distancias en entornos controlados, como estimacion de volumenes o deteccion de obstaculos.
- Preprocesado para modelos multimodales: proporcionar informacion geometrica a sistemas que combinan vision y lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un ViT-Base (~86 M de parametros) se estima un consumo moderado, del orden de 1-2 GB en fp32 para el backbone, mas la memoria de activaciones segun la resolucion de imagen (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM deberia poder ejecutar un ViT-Base; GPU de datacenter (A100, H100) solo necesarias para procesamiento por lotes a gran escala.
- Compatibilidad con GPU de consumo: previsiblemente si, en tarjetas como RTX 3060, RTX 4060 o superiores, dado el tamano reducido del backbone (no confirmado).
- Opciones de despliegue: al ser un modelo de vision con pesos en el hub, puede servirse con PyTorch/TorchScript, ONNX Runtime o frameworks de inferencia de vision; no se documenta soporte especifico para vLLM, llama.cpp u Ollama (orientados a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microsoft/moge-2-vitb-normal | no disponible (~86 M backbone) | Estimacion de profundidad monoculo | no disponible | MIT | Hugging Face |
| facebook/dinov2-base | ~86 M | Extraccion de caracteristicas visuales (base del anterior) | no aplica | no disponible en la informacion | Hugging Face |
| Depth Anything (variantes ViT) | no disponible en la informacion | Estimacion de profundidad monoculo | no disponible | no disponible en la informacion | Hugging Face |
| MiDaS (variantes) | no disponible en la informacion | Estimacion de profundidad monoculo | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a categoria y licencia.

## Limitaciones y advertencias

- Model card minima: no se documentan datos de entrenamiento, resolucion de entrada, rango de profundidad ni metricas, lo que dificulta evaluar su robustez en dominios concretos.
- Riesgo de sesgo: al entrenarse sobre datasets de imagenes no especificados, puede heredar sesgos de dominio (interiores frente a exteriores, iluminacion, geografia) y degradarse en escenas atipicas.
- Ambiguedad de escala: la profundidad monoculo suele ser relativa o estar afectada por ambiguedad de escala; no se confirma si el modelo produce profundidad metrica absoluta.
- Sin soporte de lenguaje ni tool calling: no es adecuado para tareas de texto, agentes o razonamiento multi-paso.
- Licencia MIT: permite uso comercial y modificacion con atribucion; conviene revisar las condiciones del backbone DINOv2 subyacente, cuya licencia no se detalla en la informacion proporcionada.
- Para produccion: validar el modelo en el dominio objetivo antes de desplegarlo, dado que no hay benchmarks publicados que respalden su rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/microsoft/moge-2-vitb-normal
- Modelo base DINOv2: https://huggingface.co/facebook/dinov2-base
- Sitio de Microsoft: https://www.microsoft.com/
