# Anan-t123/industrial-defect-segmentation

## Resumen

`industrial-defect-segmentation` es un checkpoint de PyTorch para inferencia, publicado por el usuario Anan-t123, que implementa un modelo de segmentación semántica orientado a la detección de anomalías en superficies industriales. El modelo combina un backbone ConvNeXt V2 Tiny, preentrenado con el esquema `convnextv2_tiny.fcmae_ft_in22k_in1k`, con un decodificador FPN (Feature Pyramid Network) que produce máscaras de segmentación sobre cuatro clases de defecto (`defect_a`, `defect_b`, `defect_c`, `defect_d`).

El checkpoint tiene 28.638.084 parámetros en 218 tensores `float32` y ocupa 109,32 MB, lo que lo sitúa en el rango de modelos ligeros aptos para despliegue en hardware modesto. La entrada es una imagen en escala de grises de un solo canal, normalizada con media 0,3476 y desviación típica 0,1884.

La relevancia del modelo es limitada pero concreta: se trata de un artefacto de inferencia recuperado (el script de entrenamiento original no estaba disponible), lo que implica que la reconstrucción del decodificador FPN se basa en suposiciones de compatibilidad. Se guardó en la época 24 de 25, con una puntuación de validación ponderada histórica de 0,7674 y un Dice de primer plano de 0,6934. Es, por tanto, un modelo de nicho para inspección visual automatizada, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt V2 Tiny + FPN (Feature Pyramid Network) |
| Parametros totales | 28.638.084 (218 tensores float32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint en float32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (`convnext_inference.pt`) |

## Arquitectura y entrenamiento

El modelo emplea un backbone ConvNeXt V2 Tiny, una red convolucional moderna con bloques de convolución depthwise y arquitectura inspirada en transformers, inicializada desde los pesos `convnextv2_tiny.fcmae_ft_in22k_in1k` (preentrenamiento FCMAE sobre ImageNet-22k y ajuste fino sobre ImageNet-1k). Sobre este backbone se monta un decodificador FPN que agrega las características multi-escala para producir la segmentación por píxel de las cuatro clases de defecto. La entrada es una imagen de un solo canal (escala de grises), lo que reduce el cómputo respecto a modelos RGB.

Los detalles de entrenamiento son escasos: se conoce la normalización aplicada (media 0,3476, desviación 0,1884), el número de épocas (25, con el checkpoint guardado en la 24) y las métricas de validación (puntuación ponderada 0,7674, Dice de primer plano 0,6934). No se dispone de información sobre el volumen de datos, la composición del dataset, el uso de aumentación ni de técnicas de ajuste como RLHF o DPO (no aplicables a un modelo de segmentación). La nota del autor indica que el script de entrenamiento original no estaba disponible y que la reconstrucción del decodificador FPN se basa en suposiciones de compatibilidad, lo que introduce incertidumbre sobre la fidelidad exacta de la arquitectura respecto al modelo original.

## Capacidades

- Segmentación semántica por píxel de imágenes en escala de grises en cuatro clases de defecto (`defect_a`, `defect_b`, `defect_c`, `defect_d`).
- Detección de anomalías superficiales en entornos industriales (arañazos, manchas, grietas u otros defectos según la taxonomía del dataset de entrenamiento).
- Inferencia sobre imágenes de un solo canal, adecuada para cámaras industriales monocromas.
- Extracción de características multi-escala mediante FPN, lo que permite detectar defectos de distintos tamaños.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión RGB ni audio.

## Casos de uso

- Inspección de superficies metálicas en línea de producción: el modelo recibe imágenes de una cámara monocroma y genera una máscara por píxel que señala la ubicación de defectos, permitiendo al operario o a un sistema automático descartar piezas. Su tamaño de 28,6 M de parámetros facilita la inferencia en tiempo real sobre GPU de gama media.
- Control de calidad en fabricación de componentes electrónicos: segmentación de defectos en placas o carcasas, con las cuatro clases permitiendo clasificar el tipo de anomalía para enrutar la pieza a reparación o desecho.
- Monitorización de desgaste en maquinaria: análisis periódico de superficies de rodillos, engranajes o cintas transportadoras para detectar grietas o desgaste antes de que provoquen fallos.
- Automatización de la clasificación de defectos en lotes: integración del checkpoint en un pipeline de PyTorch que procese lotes de imágenes y genere informes de densidad de defectos por clase.
- Prototipado rápido de sistemas de visión artificial: al ser un checkpoint ligero y de inferencia, sirve como base para validar la viabilidad de un sistema de inspección antes de invertir en un modelo mayor o en anotación adicional.
- Despliegue en dispositivos de borde con GPU integrada: sus 109 MB y su entrada monocroma permiten ejecutarlo en estaciones de inspección con GPUs de consumo, reduciendo la dependencia de servidores centrales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de validación del propio entrenamiento: puntuación ponderada histórica de 0,7674 y Dice de primer plano de 0,6934 en la época 24 de 25. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de benchmarks de segmentación estándar (mIoU, Dice por clase, etc.) comparables con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 28,6 M de parámetros en float32 (109,32 MB de pesos), la VRAM necesaria es inferior a 1 GB para lotes pequeños; con un lote de 8 imágenes de resolución moderada (por ejemplo, 512×512) se estima un consumo de 1-2 GB, aunque no se dispone de mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se recomiendan RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput. El modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: PyTorch nativo (el checkpoint es un `.pt` de inferencia), exportación a TorchScript u ONNX para optimización, y serving mediante TorchServe o un backend propio. No se dispone de versiones GGUF ni de integración con llama.cpp u Ollama (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| industrial-defect-segmentation (este) | 28,6 M | Imagen 1 canal | Dice primer plano 0,6934 (validación propia) | no disponible | Hugging Face, 0 descargas |
| ConvNeXt V2 Tiny (backbone base) | ~28 M | Imagen RGB | Preentrenado en ImageNet-22k/1k; sin métricas de segmentación industrial | CC BY-NC 4.0 (según el modelo original de Facebook) | Hugging Face |
| Segmentación industrial genérica (p. ej. modelos U-Net o DeepLabv3) | 20-60 M | Imagen RGB o gris | Variable según dataset; no comparable sin benchmark común | variable | Hugging Face / torchvision |

No se dispone de una comparativa cuantitativa fiable con alternativas de la misma categoría, ya que no se han publicado benchmarks comunes ni se conocen modelos directamente comparables en el mismo dataset de defectos. La comparación con el backbone ConvNeXt V2 Tiny es solo arquitectónica, no de rendimiento en la tarea.

## Limitaciones y advertencias

- El checkpoint es de solo inferencia y fue recuperado sin el script de entrenamiento original; la reconstrucción del decodificador FPN se basa en suposiciones de compatibilidad, por lo que el comportamiento puede diferir del modelo entrenado original.
- La licencia no está disponible, lo que impide determinar si el uso comercial está permitido; es un riesgo legal importante para producción.
- El modelo solo acepta imágenes en escala de grises de un canal; no procesa RGB sin conversión previa.
- Las cuatro clases de defecto (`defect_a` a `defect_d`) no están descritas en la model card, por lo que se desconoce su semántica exacta y la taxonomía del dataset de entrenamiento.
- Riesgo de alucinación en el sentido de falsos positivos o negativos en la segmentación: el Dice de primer plano de 0,6934 indica un margen de error considerable; no se reportan métricas por clase ni matrices de confusión.
- No se dispone de información sobre sesgos del dataset (por ejemplo, condiciones de iluminación, tipos de material o cámaras empleadas), lo que limita la generalización a entornos distintos del de entrenamiento.
- El modelo no es un modelo de lenguaje: no soporta texto, tool calling ni agentes; cualquier uso en esos ámbitos es inadecuado.
- La fecha de creación del repositorio (2026-12-06) es posterior a la fecha actual en muchos contextos, lo que puede indicar un artefacto de metadatos; conviene verificar la integridad del checkpoint mediante el SHA-256 proporcionado (`aaa0e930feb7a0846659569378f410ce4358c833b6e25be04fe5de64a6769ab7`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anan-t123/industrial-defect-segmentation
- Repositorio de la aplicación de inferencia Streamlit: https://github.com/AnantVikram12/industrial-defect-inspector
- Modelo base ConvNeXt V2 Tiny (referencia del backbone): https://huggingface.co/facebook/convnextv2-tiny-22k-1k-224
