# cortex-ai-nova/breast-cancer-detector-3

## Resumen

Breast-cancer-detector-3 es un modelo de clasificación de imágenes basado en Vision Transformer (ViT), publicado por el usuario cortex-ai-nova como fine-tuning del checkpoint Parveshiiii/breast-cancer-detector, que a su vez parte de google/vit-base-patch16-224-in21k. Su propósito es clasificar imágenes de ecografía mamaria en tres clases: benigno, maligno y normal. El modelo resuelve una tarea de apoyo al cribado oncológico: dar una segunda opinión automatizada a radiólogos y oncólogos sobre imágenes de ultrasonido, reduciendo carga de trabajo y contribuyendo a la detección temprana.

Técnicamente es un ViT-base con parches de 16x16 y resolución de entrada de 224x224, con 85,8 millones de parámetros totales y un tamaño de repositorio de 0,3 GB en formato safetensors. La licencia es Apache 2.0, lo que permite uso comercial y modificación. El modelo se distribuye con pipeline image-classification y está pensado exclusivamente como herramienta asistencial, nunca como solución diagnóstica autónoma.

La relevancia actual del checkpoint radica en su procedencia: el autor original donó el modelo a Hugging Face Science para apoyar la investigación abierta en IA médica, y esta variante concreta se publica como fine-tuning sobre el dataset público gymprathap/Breast-Cancer-Ultrasound-Images-Dataset. No obstante, el modelo tiene cero descargas y cero likes en el momento de la ficha, y no se han publicado métricas propias específicas de esta revisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-base, patch 16, resolución 224) |
| Parámetros totales | 85.800.963 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer estándar de tipo ViT-base: divide la imagen de entrada de 224x224 en parches de 16x16 píxeles, los proyecta linealmente y los procesa con bloques de auto-atención multicabeza. Parte del checkpoint google/vit-base-patch16-224-in21k, preentrenado en ImageNet-21k, y se ha fine-tuneado sobre el modelo Parveshiiii/breast-cancer-detector, especializado en ecografía mamaria.

El entrenamiento se realizó sobre el dataset gymprathap/Breast-Cancer-Ultrasound-Images-Dataset, con aproximadamente 1.578 imágenes PNG de ecografía mamaria de mujeres de 25 a 75 años, de las cuales se usaron unas 1.500 para entrenamiento. Se aplicó un 20% de ruido intencionado como aumento de datos para mejorar la robustez frente a variaciones de calidad de imagen. El entrenamiento duró 12 épocas, con una pérdida de validación final de 0,2248 y una precisión de validación del 94,46%. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, al tratarse de un clasificador de imágenes y no de un modelo generativo.

## Capacidades

- Clasificación de imágenes de ecografía mamaria en tres clases: benigno (0), maligno (1) y normal (2).
- Detección de patrones compatibles con malignidad en imágenes de ultrasonido limpio, sin anotaciones ni superposiciones.
- Generalización a datos externos: en el dataset as-cle-bert/breastcanc-ultrasound-class (647 imágenes, solo benigno/maligno) alcanzó una precisión del 96,12% y una sensibilidad del 93,81% para la clase maligna.
- Robustez frente a ruido y variaciones de calidad de imagen, gracias al aumento de datos con 20% de ruido durante el entrenamiento.
- Integración en pipelines de visión por computadora vía PyTorch y la API de inferencia de Hugging Face.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente de clasificación visual.

## Casos de uso

- Segunda opinión en cribado de cáncer de mama: el modelo clasifica una ecografía limpia en benigno, maligno o normal, y el radiólogo lo usa como confirmación adicional antes de emitir un informe. Es adecuado porque su precisión de validación del 94,46% y su sensibilidad del 93,81% en datos externos ofrecen una señal de apoyo razonable.
- Triaje de estudios en servicios de radiología: integrado en un sistema de gestión de imágenes, permite priorizar las ecografías clasificadas como malignas para revisión urgente, reduciendo el tiempo hasta el diagnóstico en casos sospechosos.
- Investigación en IA médica: sirve como línea base reproducible para experimentos de clasificación de ecografía mamaria, ya que parte de un ViT-base público y un dataset documentado, y su licencia Apache 2.0 facilita la comparación y la extensión.
- Docencia y formación de residentes: el modelo puede usarse en entornos educativos para mostrar cómo un sistema de visión clasifica imágenes de ecografía y discutir sus aciertos y errores frente a la lectura humana.
- Desarrollo de demos clínicas: su tamaño de 0,3 GB y su naturaleza ViT-base permiten desplegarlo en una demo Gradio o Streamlit en pocos minutos, como ya hizo el autor original con su Space público.
- Preprocesamiento en pipelines de investigación oncológica: clasificar automáticamente grandes lotes de ecografías en benigno/maligno/normal para estratificar cohortes antes de análisis estadísticos o de entrenamiento de modelos más complejos.
- Validación de calidad de datasets: detectar imágenes mal etiquetadas o fuera de distribución en conjuntos de ecografía mamaria, usando las predicciones del modelo como señal de revisión manual.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del modelo base y de la evaluación externa reportada por el autor original. No se han publicado benchmarks específicos de esta revisión cortex-ai-nova/breast-cancer-detector-3.

| Métrica | Valor |
|---|---|
| Precisión de validación (12 épocas, dataset propio) | 94,46% |
| Pérdida de validación final | 0,2248 |
| Precisión en dataset externo (as-cle-bert/breastcanc-ultrasound-class, 647 imágenes) | 96,12% |
| Precisión (maligno) en dataset externo | 94,26% |
| Sensibilidad / recall (maligno) en dataset externo | 93,81% |
| Predicciones "normal" en dataset externo solo de lesiones | 3 (0,46%) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, al no ser un modelo de texto.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,35 GB solo para pesos (85,8 M de parámetros), más overhead de activaciones; en la práctica cabe en cualquier GPU con 2 GB o más.
- VRAM estimada en FP16: alrededor de 0,18 GB para pesos, con un consumo total inferior a 1 GB incluyendo activaciones para lotes pequeños.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son más que suficientes. También funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU con latencias aceptables para uso no interactivo.
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers con pipeline image-classification, Hugging Face Inference API, Gradio o Streamlit para demos, y exportación a ONNX para entornos de producción.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo, se espera latencia de milisegundos por imagen en GPU moderna y de decenas a cientos de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cortex-ai-nova/breast-cancer-detector-3 | 85,8 M | Clasificación de ecografía mamaria (3 clases) | Imagen 224x224 | Apache 2.0 | Hugging Face |
| Parveshiiii/breast-cancer-detector (modelo base) | 85,8 M (ViT-base) | Clasificación de ecografía mamaria (3 clases) | Imagen 224x224 | no disponible en la información | Hugging Face |
| google/vit-base-patch16-224-in21k (preentrenamiento) | 85,8 M | Clasificación de imágenes genérica | Imagen 224x224 | Apache 2.0 | Hugging Face |
| hugging-science/Breast-Cancer-Detector-v2 | no disponible | Clasificación de ecografía mamaria | Imagen | no disponible | Hugging Face |

La comparativa se limita a la familia ViT-base y a variantes del mismo detector, ya que no se dispone de datos de otros clasificadores médicos de ecografía mamaria en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es un dispositivo médico ni sustituye el juicio de un radiólogo o clínico; su uso debe ser exclusivamente asistencial y con revisión profesional.
- Solo es válido para ecografía mamaria; no debe usarse con mamografía, MRI, CT ni otras modalidades.
- No admite imágenes con anotaciones, texto superpuesto, calipers ni artefactos; la entrada debe ser una ecografía limpia.
- No está diseñado para casos pediátricos ni para ecografías de otras regiones anatómicas.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos: aunque la sensibilidad reportada para maligno es del 93,81%, existe un porcentaje de lesiones malignas no detectadas y de benignas clasificadas como malignas.
- El dataset de entrenamiento es pequeño (unas 1.500 imágenes) y procede de una única fuente, lo que puede limitar la generalización a poblaciones, equipos de ecografía y protocolos de adquisición distintos.
- El modelo tiene cero descargas y cero likes, y no se han publicado métricas específicas de esta revisión; la evaluación reportada corresponde al modelo base del autor original.
- La licencia Apache 2.0 permite uso comercial, pero el uso clínico real puede estar sujeto a regulación sanitaria (por ejemplo, marcado CE o aprobación FDA) que el modelo no cumple por sí mismo.
- No se documentan sesgos demográficos ni de otro tipo; el dataset original incluye mujeres de 25 a 75 años, sin información sobre diversidad étnica o geográfica.
- No hay información sobre cuantización, por lo que no se puede garantizar el comportamiento en formatos distintos de safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/breast-cancer-detector-3
- Modelo base en Hugging Face: https://huggingface.co/Parveshiiii/breast-cancer-detector
- Preentrenamiento ViT: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset de entrenamiento: https://huggingface.co/datasets/gymprathap/Breast-Cancer-Ultrasound-Images-Dataset
- Dataset de evaluación externa: https://huggingface.co/datasets/as-cle-bert/breastcanc-ultrasound-class
- Blog del autor original: https://parveshiiii.github.io/blogs/breast-cancer-detector/
- Demo en vivo: https://huggingface.co/spaces/Parveshiiii/breast-cancer-detection
- Nueva versión donada a Hugging Face Science: https://huggingface.co/hugging-science/Breast-Cancer-Detector-v2
