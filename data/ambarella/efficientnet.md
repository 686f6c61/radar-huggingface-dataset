# Ambarella/EfficientNet

## Resumen

Ambarella/EfficientNet es un repositorio de Hugging Face publicado por Ambarella que distribuye artefactos binarios de clasificación de imágenes basados en la familia EfficientNet-Lite, derivada de EfficientNet (Tan y Le, 2019). En concreto, la model card describe EfficientNet-Lite0, una variante móvil y para IoT de EfficientNet optimizada para inferencia eficiente en CPU móviles, GPU y Edge TPU, con modificaciones que mejoran la cuantización y la compatibilidad con hardware.

El repositorio no contiene pesos en formatos estándar de PyTorch (safetensors o .pth), sino binarios precompilados específicos para los SoC de videovigilancia y edge de Ambarella (N1-655, X7, CV7, CV72 y CV75), en dos variantes de compresión: Activation_fp16 y Amba_optimized. La resolución de entrada es 3x224x224 y el modelo se entrenó sobre ImageNet, usando como referencia la implementación `timm.models.efficientnet_lite0` y los pesos `efficientnet_lite0.ra_in1k`.

Su relevancia es acotada: no es un modelo de propósito general para desarrolladores que trabajen con frameworks de IA habituales, sino un paquete de despliegue para hardware Ambarella con el SDK Cooper (versión 3.0.0) y Cooper Foundry (versión 3.0). El repositorio tiene un tamaño de 0.0 GB según la ficha de Hugging Face, 46 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN EfficientNet-Lite0 (EfficientNet sin módulos squeeze-and-excitation, Swish sustituido por ReLU6, stem y head fijos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 3x224x224) |
| Tipos de cuantizacion | Activation_fp16 y Amba_optimized (compresión propietaria de Ambarella); no se detalla el esquema de cuantización de pesos |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | no disponible |
| Formato de pesos | binarios propietarios `.bin` por dispositivo (n1-655, x7, cv7, cv72, cv75); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

EfficientNet-Lite0 es una red convolucional de la familia EfficientNet obtenida mediante scaling compuesto de profundidad, anchura y resolución. La variante Lite elimina los módulos squeeze-and-excitation, sustituye la activación Swish por ReLU6 y mantiene fijos el stem y el head en todas las variantes escaladas, con el objetivo de reducir latencia y facilitar la cuantización post-entrenamiento. La entrada es una imagen RGB de 3x224x224.

Según la model card, la implementación de referencia es `timm.models.efficientnet_lite0` y los pesos originales son `efficientnet_lite0.ra_in1k`, entrenados sobre ImageNet con augmentación RandAugment (`ra`). No se especifica el número de tokens ni de imágenes de entrenamiento, la composición del dataset más allá de ImageNet, ni si hubo etapas de ajuste fino adicionales por parte de Ambarella. Los artefactos publicados son binarios ya compilados para los SoC de Ambarella, con dos modos de compresión: Activation_fp16 (activaciones en fp16) y Amba_optimized (optimización propietaria).

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet a resolución 224x224.
- Inferencia en dispositivos edge de Ambarella (N1-655, X7, CV7, CV72, CV75) mediante el SDK Cooper 3.0.0 y Cooper Foundry 3.0.
- Ejecución con activaciones en fp16 o con el formato optimizado de Ambarella.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de visión generativo ni de etiquetas think; es un clasificador discriminativo.

## Casos de uso

- Clasificación de objetos en cámaras IP y sistemas de videovigilancia: el modelo se despliega como binario en los SoC CV72 o CV75 de Ambarella para etiquetar fotogramas a 224x224 dentro del propio dispositivo, sin enviar vídeo a la nube.
- Detección de presencia y filtrado de eventos en grabadores NVR: usar EfficientNet-Lite0 como clasificador de segundo nivel sobre recortes generados por un detector, aprovechando la variante Amba_optimized para reducir el consumo energético en el N1-655.
- Automatización industrial con inspección visual: clasificación de piezas o defectos en cámaras inteligentes basadas en X7, donde la latencia baja y la compatibilidad con fp16 son críticas.
- Wearables y dispositivos IoT con cámara: la arquitectura Lite (sin SE, con ReLU6) está diseñada para CPU móviles y Edge TPU, lo que permite ejecutar clasificación en dispositivos con presupuesto térmico y de memoria muy limitado.
- Prototipado de pipelines de visión en edge: usar los binarios como referencia para validar el flujo Cooper Foundry antes de entrenar y compilar un clasificador propio con más clases.
- Indexado y etiquetado automático de archivos de imagen en sistemas embebidos: clasificación previa de capturas para organizar o filtrar contenido sin conexión a internet.
- Benchmark de cuantización en hardware Ambarella: comparar el rendimiento y la precisión de Activation_fp16 frente a Amba_optimized en el mismo SoC para decidir la configuración de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión top-1/top-5 en ImageNet, latencia ni throughput para ninguno de los dispositivos listados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo está pensado para NPU/SoC de Ambarella, no para GPU de propósito general; el consumo de memoria en GPU no se documenta.
- GPU recomendadas: no aplica; el despliegue previsto es en SoC Ambarella N1-655, X7, CV7, CV72 y CV75.
- Compatibilidad con GPU de consumo: no disponible. No se publican pesos en safetensors ni en formato compatible con PyTorch estándar, por lo que no se puede cargar directamente en una RTX 4090 u otra GPU consumer sin reconvertir.
- Opciones de despliegue: SDK Cooper 3.0.0 y Cooper Foundry 3.0 de Ambarella. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje y no aplicables a este clasificador).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ambarella/EfficientNet (EfficientNet-Lite0) | no disponible | Imagen 3x224x224 | no disponible | no disponible | Binarios `.bin` para SoC Ambarella |
| EfficientNet-Lite0 (timm, `efficientnet_lite0.ra_in1k`) | no disponible en la información | Imagen 3x224x224 | no disponible | no disponible | Pesos `.pth` en releases de pytorch-image-models |
| EfficientNet-B0 original (Tan y Le, 2019) | no disponible en la información | Imagen 3x224x224 | no disponible | no disponible | Implementaciones en timm y TensorFlow |
| MobileNetV3 (referencia cualitativa) | no disponible en la información | Imagen 3x224x224 | no disponible | no disponible | Múltiples repositorios públicos |

La comparativa se limita a disponibilidad y formato, ya que la información proporcionada no incluye parámetros ni métricas de rendimiento de ninguno de los modelos citados. EfficientNet-Lite0 de timm es la fuente directa de los pesos utilizados por Ambarella; la diferencia principal es que Ambarella publica binarios compilados por dispositivo en lugar de pesos entrenables.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del repositorio ni de los binarios, lo que impide determinar si el uso comercial está permitido. Es un bloqueo para producción hasta aclararlo con el autor.
- Los binarios `.bin` son específicos de cada SoC de Ambarella y de las versiones Cooper 3.0.0 / Cooper Foundry 3.0; no son portables a GPU, CPU genéricas ni a otros aceleradores.
- No se publican pesos en safetensors ni en PyTorch estándar, por lo que no se puede reentrenar, hacer fine-tuning ni inspeccionar el modelo desde los frameworks habituales sin partir de los pesos originales de timm.
- El modelo clasifica únicamente las 1000 clases de ImageNet; cualquier aplicación con clases propias requiere reentrenamiento sobre los pesos base de EfficientNet-Lite0.
- No hay métricas de precisión publicadas para las variantes cuantizadas (Activation_fp16 y Amba_optimized), por lo que se desconoce la degradación respecto al modelo en punto flotante.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en dominios alejados de ImageNet (iluminación adversa, oclusiones, clases no representadas).
- La model card no documenta sesgos del dataset ImageNet ni limitaciones por demografía, resolución o condiciones de captura.
- El repositorio presenta un tamaño de 0.0 GB y solo 46 descargas en la fecha de consulta, lo que sugiere un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Ambarella/EfficientNet
- Paper original de EfficientNet: https://arxiv.org/abs/1905.11946
- Implementación de referencia en timm: https://github.com/pprp/timm/blob/master/timm/models/efficientnet.py
- Pesos originales efficientnet_lite0.ra_in1k: https://github.com/rwightman/pytorch-image-models/releases/download/v0.1-weights/efficientnet_lite0_ra-37913777.pth
- Dataset ImageNet: https://image-net.org
