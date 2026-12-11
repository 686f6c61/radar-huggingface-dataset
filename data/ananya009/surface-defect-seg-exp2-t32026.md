# Ananya009/surface-defect-seg-exp2-t32026

## Resumen

El modelo `surface-defect-seg-exp2-t32026` es un conjunto de tres modelos de segmentación de imágenes orientados a la detección de defectos superficiales, publicado por el usuario Ananya009 en Hugging Face. Forma parte de un trabajo práctico de un curso (identificado como "DL GenAI T3 2026") y no constituye un modelo de lenguaje, sino un sistema de visión por computador para segmentación semántica binaria de defectos sobre imágenes en escala de grises de 128 x 800 píxeles. El repositorio contiene tres variantes entrenadas con enfoques distintos: una ResUNet desde cero, una U-Net con encoder ResNet50 preentrenado y una FPN con encoder ConvNeXtV2-Tiny preentrenado.

El objetivo del modelo es predecir máscaras para cuatro tipos de defectos superficiales, presumiblemente en un contexto de inspección industrial o control de calidad. La variante con mejor rendimiento según la validación del autor es `exp2_model3_fpn_convnextv2_tiny`, con un score compuesto de 0,768 (que pondera 0,7 el Dice sobre defectos y 0,3 la precisión sobre imágenes vacías). El repositorio ocupa 1,8 GB y cada modelo se distribuye como un state dict de PyTorch (`.pth`) acompañado de un fichero JSON de configuración con los hiperparámetros ajustados por clase de defecto.

La relevancia de este modelo es limitada fuera del contexto académico del que procede: no hay información sobre licencia, idiomas, datos de entrenamiento ni publicación de benchmarks formales más allá de las métricas de validación internas. Se trata, por tanto, de un artefacto de experimentación que puede servir como referencia para pipelines de segmentación de defectos, pero no de un modelo listo para producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres variantes: ResUNet (desde cero), U-Net con encoder ResNet50, FPN con encoder ConvNeXtV2-Tiny |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 128 x 800 píxeles en escala de grises) |
| Tipos de cuantizacion | no disponible (pesos en precisión original, presumiblemente FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (state dict de PyTorch) + JSON de configuración |

## Arquitectura y entrenamiento

El repositorio agrupa tres arquitecturas de segmentación semántica. La primera, `exp2_model1_resunet`, es una ResUNet implementada desde cero (el autor indica que la clase está en `scratch_resunet.py`). La segunda, `exp2_model2_unet_resnet50`, emplea una U-Net con encoder ResNet50 preentrenado. La tercera, `exp2_model3_fpn_convnextv2_tiny`, combina una Feature Pyramid Network con un encoder ConvNeXtV2-Tiny preentrenado, y es la que obtiene mejores métricas de validación. Las tres trabajan sobre imágenes de 128 x 800 píxeles en un único canal (escala de grises) y predicen máscaras para cuatro clases de defecto.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el número de épocas, la función de pérdida exacta ni si se aplicaron técnicas de aumento de datos. Tampoco se documenta si hubo ajuste fino de hiperparámetros más allá de los "números ajustados por clase de defecto" que se guardan en los JSON de configuración. No se menciona el uso de RLHF, DPO ni ninguna innovación técnica destacable (decodificación especulativa, atención lineal, etc.), lo cual es esperable al tratarse de un modelo de visión y no de lenguaje.

## Capacidades

- Segmentación semántica de imágenes en escala de grises de 128 x 800 píxeles.
- Predicción de máscaras para cuatro tipos de defectos superficiales.
- Detección de imágenes sin defecto (la métrica `empty_acc` mide la precisión sobre casos vacíos).
- Tres variantes con distinto equilibrio entre coste computacional y precisión.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni agentes.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo "thinking", visión general, audio ni otras capacidades especiales más allá de la segmentación.

## Casos de uso

- Inspección visual automatizada en líneas de fabricación: el modelo puede segmentar defectos superficiales en imágenes de 128 x 800 píxeles capturadas por cámaras industriales, permitiendo clasificar y localizar anomalías en piezas metálicas, textiles o cerámicas.
- Control de calidad en producción de superficies planas: útil para detectar rayones, manchas o grietas sobre materiales laminares, donde la ventana de 128 x 800 se ajusta a tiras o bandas estrechas.
- Preprocesado para sistemas de clasificación de defectos: las máscaras generadas pueden alimentar un segundo modelo que decida la severidad del defecto o la acción correctiva.
- Análisis de imágenes médicas o microscópicas en escala de grises: aunque el modelo está entrenado para defectos industriales, su arquitectura de segmentación puede adaptarse mediante fine-tuning a otros dominios con imágenes de proporciones similares.
- Investigación académica y reproducción de experimentos: el repositorio incluye tres variantes y configuraciones, lo que facilita comparar el impacto de encoders preentrenados frente a entrenamiento desde cero.
- Prototipado rápido de pipelines de segmentación: al estar los pesos en `.pth` y las configuraciones en JSON, se puede integrar en scripts de PyTorch para validar la viabilidad de un caso de uso antes de invertir en un modelo mayor.
- Docencia y formación en visión por computador: sirve como ejemplo práctico de comparación entre ResUNet, U-Net con ResNet50 y FPN con ConvNeXtV2-Tiny en una tarea de segmentación real.

## Benchmarks y rendimiento

El autor publica métricas de validación internas para las tres variantes. El score compuesto se define como `0,7 * dice sobre defectos + 0,3 * precisión sobre imágenes vacías`.

| Modelo | val_score | val_f1 | val_acc | val_dice | val_empty_acc |
|---|---|---|---|---|---|
| exp2_model3_fpn_convnextv2_tiny | 0,768168 | 0,785580 | 0,947453 | 0,687794 | 0,955706 |
| exp2_model2_unet_resnet50 | 0,732249 | 0,745896 | 0,925790 | 0,645564 | 0,934515 |
| exp2_model1_resunet | 0,687789 | 0,663958 | 0,876610 | 0,604978 | 0,881014 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo. Tampoco se ofrecen comparaciones con otros modelos de segmentación de defectos de la literatura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 1,8 GB e incluye tres modelos, por lo que cada variante individual probablemente ocupa entre 100 y 500 MB en FP32, lo que sugiere que cabe en GPUs consumer modestas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería ser suficiente para inferencia en FP32; una RTX 3060, RTX 4060 o superior es más que adecuada.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas modernas (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: al ser pesos `.pth` de PyTorch, el despliegue natural es mediante scripts de PyTorch/TorchScript; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión de este tipo). Se podría exportar a ONNX o TensorRT manualmente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| surface-defect-seg-exp2-t32026 | Segmentación de defectos (3 variantes) | no disponible | 128 x 800 px, escala de grises | no disponible | Hugging Face |
| Segment Anything (SAM) | Segmentación general | ~600 M (ViT-H) | 1024 x 1024 px, RGB | Apache 2.0 | Pública |
| Mask R-CNN (torchvision) | Segmentación de instancias | ~44 M (ResNet50-FPN) | Variable, RGB | BSD-3 | Pública |
| U-Net clásica (implementaciones varias) | Segmentación semántica | ~7-30 M según variante | Variable | Variable | Pública |

La comparación es orientativa: SAM y Mask R-CNN son modelos generales no especializados en defectos superficiales, mientras que este repositorio está ajustado a una tarea concreta con imágenes en escala de grises de proporciones muy específicas. No se dispone de benchmarks comunes para una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Licencia no especificada: no se puede garantizar el uso comercial sin consultar al autor.
- Sin información sobre el dataset de entrenamiento: se desconoce la procedencia de las imágenes, el equilibrio entre clases de defecto y posibles sesgos.
- Riesgo de sobreajuste al dominio: las imágenes de 128 x 800 en escala de grises limitan la generalización a otros formatos, resoluciones o imágenes en color.
- Métricas de validación internas únicamente: no hay evaluación en test independiente ni comparación con líneas base externas.
- El score compuesto pondera artificialmente la precisión sobre imágenes vacías (0,3), lo que puede inflar el rendimiento aparente en datasets con muchos casos sin defecto.
- Sin documentación sobre robustez frente a ruido, iluminación variable o defectos no vistos durante el entrenamiento.
- Alucinaciones: en segmentación, el equivalente sería predecir máscaras en regiones sin defecto; la métrica `empty_acc` sugiere que este riesgo existe y debe monitorizarse.
- No apto para producción sin validación adicional en el dominio objetivo.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Ananya009/surface-defect-seg-exp2-t32026
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
