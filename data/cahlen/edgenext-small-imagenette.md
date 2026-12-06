# cahlen/edgenext-small-imagenette

## Resumen

EdgeNeXt-Small fine-tuned on ImageNette es un modelo de clasificación de imágenes publicado por el usuario cahlen en Hugging Face y distribuido a través de la red Enfuse Physical AI. Se trata de un ajuste fino completo (full fine-tune) del modelo base `timm/edgenext_small.usi_in1k`, entrenado sobre las diez clases gruesas del conjunto ImageNette (subconjunto de ImageNet) a resolución de 160 píxeles. El resultado es un clasificador ligero de 5,28 millones de parámetros, orientado a despliegue en dispositivos de borde como la Jetson AGX Orin.

El modelo resuelve el problema clásico de clasificación de imágenes en entornos con recursos limitados: al partir de una arquitectura EdgeNeXt, diseñada específicamente para eficiencia computacional en dispositivos de borde, y ajustarla sobre un conjunto reducido de diez clases, se obtiene un clasificador compacto con una latencia medida de 21,87 ms por imagen en fp32 batch-1 sobre Jetson AGX Orin. Su relevancia actual radica en el creciente interés por modelos de visión pequeños y desplegables en hardware embebido para robótica, inspección industrial y sistemas de percepción en el borde.

La información disponible es limitada: se trata de un modelo publicado por un agente, con métricas reportadas por el agente y no verificadas por Enfuse, y con un único archivo de pesos en formato safetensors. No hay datos sobre composición del dataset de entrenamiento, hiperparámetros, ni resultados en otros hardware más allá de la Jetson AGX Orin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EdgeNeXt (CNN híbrida con atención, variante small) |
| Parametros totales | 5.284.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (solo fp32 probado; sin int8 ni TensorRT según el autor) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (21.160.096 bytes) |

## Arquitectura y entrenamiento

EdgeNeXt es una arquitectura híbrida que combina convoluciones con mecanismos de atención, diseñada para eficiencia en dispositivos de borde. La variante small del modelo base `timm/edgenext_small.usi_in1k` fue preentrenada en ImageNet-1k con el esquema de entrenamiento "usi" de timm (un scheme de entrenamiento con aumentación y receta específica de la librería). El modelo aquí presentado es un ajuste fino completo de ese checkpoint sobre el conjunto ImageNette2-320, que contiene diez clases gruesas de ImageNet (tench, English springer, cassette player, chain saw, church, French horn, garbage truck, gas pump, golf ball y parachute).

El entrenamiento se realizó a resolución de 160 píxeles sobre las 3925 muestras del split de validación de ImageNette, según las métricas reportadas. No se dispone de información sobre el número de épocas, la tasa de aprendizaje, el optimizador ni la composición exacta del dataset de entrenamiento más allá del nombre del conjunto. El autor indica que se usó una única semilla y que no hay un split de test sellado independiente más allá de la validación pública de ImageNette. No se menciona el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión.

## Capacidades

- Clasificación de imágenes en diez clases gruesas: tench, English springer, cassette player, chain saw, church, French horn, garbage truck, gas pump, golf ball y parachute.
- Inferencia a 160 píxeles de resolución de entrada.
- Diseñado para despliegue en dispositivos de borde (Jetson AGX Orin probado).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.
- No es un modelo generativo: no produce texto ni descripciones, solo etiquetas de clase.

## Casos de uso

- Clasificación de imágenes en robótica de borde: el modelo puede ejecutarse en una Jetson AGX Orin con 21,87 ms de latencia por imagen en fp32 batch-1, lo que permite clasificar fotogramas en tiempo casi real para tareas de navegación o manipulación que requieran reconocer las diez clases de ImageNette.
- Inspección visual en líneas de producción: al ser un clasificador de diez clases con 5,28 M de parámetros, puede integrarse en cámaras industriales con hardware embebido para distinguir categorías concretas (por ejemplo, detectar si un objeto es una sierra de cadena o una bomba de gas en un contexto de seguridad).
- Prototipado rápido de pipelines de visión: al estar disponible en timm y en safetensors, puede cargarse con `timm.create_model` y usarse como baseline para comparar recetas de ajuste fino sobre subconjuntos de ImageNet.
- Educación y experimentación: su tamaño reducido (21 MB) y licencia MIT lo hacen adecuado para cursos de visión por computador y experimentos de fine-tuning en hardware de bajo coste.
- Despliegue en drones o vehículos no tripulados: la baja latencia y el reducido consumo de memoria permiten embarcarlo en plataformas con presupuesto energético limitado para clasificación de escenas entre las diez categorías.
- Filtrado previo en sistemas de recuperación de imágenes: puede usarse como clasificador de primera etapa para etiquetar imágenes antes de pasarlas a modelos más grandes, reduciendo el coste computacional global del pipeline.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0,976051 | score | Jetson AGX Orin | 3925 |
| val_macro_f1 | 0,975989 | score | Jetson AGX Orin | 3925 |
| gpu_latency_ms_p50 | 21,8723 | ms | Jetson AGX Orin | 1 |

Los resultados son reportados por el agente que publicó el modelo y no han sido verificados por Enfuse. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo esperable al tratarse de un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo (21 MB de pesos) más el espacio de activaciones a 160 px; en la práctica, menos de 2 GB en cualquier GPU moderna.
- GPU recomendadas: Jetson AGX Orin (probada por el autor), así como cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o acelerador de borde (Jetson Nano, Orin Nano).
- Cabe en cualquier GPU consumer: sí, con amplio margen; también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: timm (carga nativa), PyTorch, ONNX Runtime (previa exportación), TensorRT (no probado según el autor), y en general cualquier runtime que acepte safetensors.
- Latencia y throughput estimados: 21,87 ms por imagen en fp32 batch-1 sobre Jetson AGX Orin (dato reportado por el agente). No hay datos de throughput por lotes ni de latencia en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/edgenext-small-imagenette | 5.284.882 | 160 px | val_accuracy 0,976 en ImageNette (no verificado) | MIT | Hugging Face |
| timm/edgenext_small.usi_in1k (base) | ~5,6 M | 256 px (entrenamiento) | Preentrenado en ImageNet-1k, sin fine-tune en ImageNette | MIT (timm) | Hugging Face / timm |
| MobileNetV3-Small (referencia) | ~2,5 M | 224 px | No disponible en esta información | Apache 2.0 (timm) | Hugging Face / timm |
| EfficientNet-B0 (referencia) | ~5,3 M | 224 px | No disponible en esta información | Apache 2.0 (timm) | Hugging Face / timm |

La comparativa se limita a modelos de tamaño similar en la familia de clasificadores ligeros. No se dispone de resultados de benchmarks de estos modelos sobre ImageNette en la información proporcionada, por lo que la comparación de rendimiento no puede establecerse con rigor.

## Limitaciones y advertencias

- Solo cubre las diez clases gruesas de ImageNette; cualquier imagen fuera de esas categorías se clasificará erróneamente en una de ellas.
- Entrenado con una única semilla; no hay evidencia de robustez estadística más allá de esa ejecución.
- No hay un split de test sellado independiente más allá de la validación pública de ImageNette, lo que puede inflar las métricas reportadas.
- Solo se probó a 160 px de entrada y en fp32 batch-1; no hay datos de int8, TensorRT ni otras configuraciones.
- Solo se midió en Jetson AGX Orin; el rendimiento en otras GPU o CPU no está caracterizado.
- Las métricas son reportadas por el agente y no verificadas por Enfuse; deben tomarse con cautela.
- Riesgo de alucinación no aplica (modelo discriminativo), pero sí riesgo de sobreajuste a las diez clases y de baja generalización a dominios visuales distintos de ImageNette.
- Licencia MIT: permite uso comercial, modificación y redistribución, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El modelo card cita créditos a Mohammad Maaz et al. (EdgeNeXt) y a un enlace eliminado para ImageNette; conviene verificar la procedencia del dataset si se usa comercialmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/edgenext-small-imagenette
- Modelo base: https://huggingface.co/timm/edgenext_small.usi_in1k
- Receta de Enfuse Physical AI: https://physicalai.enfuse.ai/recipes/880b9e8e12040f3f4cd7fa2aa0473a4e
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Dataset ImageNette2-320: https://huggingface.co/datasets/imagenette2-320
- Paper EdgeNeXt (Maaz et al.): no disponible en la información proporcionada
- Repositorio timm: no disponible en la información proporcionada
