# divyaka5/surface-defect-seg-t32026

## Resumen

Surface defect segmentation (DL GenAI T3 2026) es un conjunto de tres modelos de segmentación semántica orientados a la detección de defectos superficiales en imágenes de inspección industrial. Lo publica el usuario divyaka5 en Hugging Face, aparentemente como entrega de un curso o proyecto de formación en IA generativa (la nomenclatura "T3 2026" sugiere una tercera tarea de un programa). El problema que aborda es el control de calidad visual automatizado: predecir máscaras de cuatro tipos de defecto sobre imágenes en escala de grises de 128 x 800 píxeles.

El repositorio contiene tres variantes con enfoques de complejidad creciente: un U-Net miniatura entrenado desde cero, un U-Net con encoder ResNet-34 preentrenado y un FPN con encoder ConvNeXt-Small preentrenado. Cada modelo se distribuye como un state dict de PyTorch (.pth) acompañado de un fichero JSON de configuración con el umbral de decisión y el área mínima por clase ajustados. El mejor modelo según la validación del autor es el FPN con ConvNeXt-Small, con un score compuesto de 0,7589.

Es relevante como referencia práctica de un pipeline de segmentación de defectos con post-procesado por umbral y filtrado de área, y como comparativa entre entrenamiento desde cero y fine-tuning de encoders preentrenados en un dominio industrial de imágenes alargadas y de un solo canal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres variantes: U-Net miniatura desde cero; U-Net con encoder ResNet-34; FPN con encoder ConvNeXt-Small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 128 x 800 píxeles en escala de grises) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | state dict de PyTorch (.pth) más fichero JSON de configuración por modelo |
| Tarea | Segmentación de imagen (image-segmentation) con 4 tipos de defecto |
| Resolución de entrada | 128 x 800, escala de grises |
| Tamaño del repositorio | 1,6 GB |
| Descargas | 0 |
| Likes | 1 |

## Arquitectura y entrenamiento

El repositorio agrupa tres arquitecturas de segmentación. La primera, model1_tiny_unet, es un U-Net de capacidad reducida entrenado desde cero, pensado como línea base. La segunda, model2_unet_resnet34, combina un decoder U-Net con un encoder ResNet-34 preentrenado. La tercera, model3_fpn_convnext_small, emplea una Feature Pyramid Network sobre un encoder ConvNeXt-Small preentrenado. Las dos últimas aprovechan pesos de visión preentrenados, lo que explica en gran medida la mejora de rendimiento frente a la línea base.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el número de épocas, la función de pérdida ni si se aplicaron técnicas de aumento de datos o balanceo de clases. La model card únicamente documenta el esquema de evaluación: un score compuesto definido como 0,7 veces el Dice sobre defectos más 0,3 veces la accuracy en imágenes vacías (sin defecto). Cada modelo incluye además un umbral de probabilidad y un área mínima por clase ajustados para el post-procesado de las máscaras, un detalle relevante para reproducir la inferencia.

## Capacidades

- Segmentación semántica de cuatro tipos de defecto superficial sobre imágenes en escala de grises de 128 x 800 píxeles.
- Detección de imágenes sin defecto mediante la métrica de empty accuracy, pensada para evitar falsos positivos en lotes de producción.
- Post-procesado configurable por clase: umbral de probabilidad y área mínima mínima por tipo de defecto.
- Tres niveles de coste computacional (U-Net miniatura, U-Net con ResNet-34, FPN con ConvNeXt-Small) para elegir según recursos disponibles.
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es un modelo puramente visual.
- No se documentan capacidades de visión general (detección de objetos, captioning, VQA); el alcance es la segmentación de defectos.

## Casos de uso

- Control de calidad en línea de producción: el modelo genera máscaras de defectos sobre imágenes de 128 x 800 píxeles capturadas por cámaras lineales, y el post-procesado por umbral y área mínima descarta falsos positivos antes de activar el rechazo de pieza.
- Inspección de superficies metálicas o textiles: la resolución alargada 128 x 800 encaja con escaneos de bandas continuas, donde el FPN con ConvNeXt-Small ofrece el mejor Dice de los tres modelos (0,6822).
- Triaje por niveles de criticidad: desplegar primero el U-Net miniatura en el borde para un filtrado rápido y derivar solo las imágenes dudosas al FPN con ConvNeXt-Small, reduciendo coste de cómputo.
- Generación de datasets etiquetados: usar las máscaras predichas como preetiquetado para revisión humana, aprovechando la empty accuracy de 0,9379 del mejor modelo para separar automáticamente imágenes limpias.
- Monitorización de deriva en líneas de fabricación: comparar la tasa de defectos segmentados por clase a lo largo del tiempo para detectar cambios en el proceso, con el umbral y área mínima por clase ya calibrados en la configuración.
- Evaluación comparativa de arquitecturas en un dominio industrial concreto: el repositorio sirve como referencia reproducible de la diferencia entre entrenar desde cero (score 0,6062) y usar encoders preentrenados (0,7589), útil para justificar decisiones de diseño en nuevos proyectos.
- Prototipado rápido en investigación: los tres state dicts y sus configuraciones permiten reproducir la validación del autor sin reentrenar, como punto de partida para fine-tuning con datos propios.

## Benchmarks y rendimiento

Resultados de validación publicados por el autor (score = 0,7 x Dice en defectos + 0,3 x accuracy en imágenes vacías):

| Modelo | val_score | val_f1 | val_acc | val_dice | val_empty_acc |
|---|---|---|---|---|---|
| model3_fpn_convnext_small | 0,758879 | 0,779887 | 0,930515 | 0,682151 | 0,937913 |
| model2_unet_resnet34 | 0,704880 | 0,725242 | 0,900380 | 0,617530 | 0,908696 |
| model1_tiny_unet | 0,606153 | 0,565949 | 0,804125 | 0,520019 | 0,807130 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos externos de segmentación de defectos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (1,6 GB para tres modelos) y las arquitecturas empleadas, el FPN con ConvNeXt-Small es el más exigente y el U-Net miniatura el más ligero.
- GPU recomendadas: no especificadas por el autor. Por el tamaño de entrada (128 x 800) y las arquitecturas, una GPU consumer de gama media debería ser suficiente para inferencia por lotes; para entrenamiento conviene una GPU con al menos 8-16 GB de VRAM, aunque este dato no está confirmado.
- Cabe en GPU consumer: probablemente sí para los tres modelos en inferencia, dado el reducido tamaño de entrada y el tamaño del repositorio, pero no hay medición publicada.
- Opciones de despliegue: los pesos son state dicts de PyTorch, por lo que requieren cargar la definición de arquitectura correspondiente en PyTorch. No se distribuyen en GGUF, ONNX ni otros formatos listos para vLLM, llama.cpp, Ollama o TGI (estas herramientas no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Score de validación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| model3_fpn_convnext_small (este repo) | FPN + ConvNeXt-Small | 128 x 800 gris | 0,7589 | no disponible | Hugging Face |
| model2_unet_resnet34 (este repo) | U-Net + ResNet-34 | 128 x 800 gris | 0,7049 | no disponible | Hugging Face |
| model1_tiny_unet (este repo) | U-Net miniatura | 128 x 800 gris | 0,6062 | no disponible | Hugging Face |

No se dispone de información sobre modelos externos comparables de segmentación de defectos superficiales con los que contrastar parámetros, contexto o licencia. La comparativa se limita a las tres variantes del propio repositorio.

## Limitaciones y advertencias

- No se especifica la licencia, por lo que no se puede confirmar el uso comercial ni la redistribución de los pesos.
- El modelo está entrenado para una resolución y modalidad concretas (128 x 800, escala de grises); usarlo con otras resoluciones o imágenes en color requiere adaptación y probablemente reentrenamiento.
- Solo cubre cuatro tipos de defecto; defectos no vistos durante el entrenamiento no se detectarán de forma fiable.
- El rendimiento se reporta únicamente sobre el conjunto de validación del autor; no hay evaluación en test independiente ni en dominios distintos, por lo que el riesgo de sobreajuste al dataset original es alto.
- El Dice en defectos del mejor modelo es 0,6822, lo que indica margen de mejora en la localización precisa de máscaras; no es adecuado para aplicaciones donde un error de segmentación tenga consecuencias críticas sin revisión humana.
- No hay información sobre sesgos, composición del dataset ni procedencia de las imágenes, lo que impide evaluar su representatividad.
- El repositorio tiene 0 descargas y 1 like, sin validación externa de la comunidad.
- Al ser state dicts sin código de definición de arquitectura incluido en la información disponible, la reproducibilidad depende de reconstruir correctamente cada red.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de falsos positivos o negativos en la segmentación, mitigado parcialmente por el umbral y el área mínima configurables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divyaka5/surface-defect-seg-t32026
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
