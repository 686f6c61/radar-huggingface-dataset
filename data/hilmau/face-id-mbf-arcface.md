# hilmau/face-id-mbf-arcface

## Resumen

MobileFaceNet · ArcFace es un modelo de verificación y reconocimiento facial desarrollado por el autor de Hugging Face `hilmau` en el contexto del trabajo práctico final "face-id". Se trata de una red convolucional ligera de la familia MobileFaceNet entrenada con la función de pérdida ArcFace sobre el conjunto de datos CASIA-WebFace, con semilla 0 y seleccionada por el menor EER en la partición de validación por identidad de CASIA. El modelo no es un modelo de lenguaje: es un extractor de embeddings faciales que produce vectores de 512 dimensiones a partir de recortes de cara alineados de 112 × 112 píxeles en RGB.

El problema que resuelve es la verificación de identidad facial (determinar si dos caras pertenecen a la misma persona) mediante similitud coseno sobre embeddings normalizados con L2. Su relevancia es principalmente académica y de investigación: forma parte de una comparativa interna de doce configuraciones (distintas pérdidas, backbones y variantes con oclusión) publicadas por el mismo autor, lo que permite estudiar el efecto de la función de pérdida sobre un backbone compacto.

El repositorio es de tamaño 0.0 GB según Hugging Face, no declara licencia, idiomas ni pipeline, y cuenta con 0 descargas y 1 like en el momento de la consulta. La información disponible es limitada y procede casi exclusivamente de la model card y del repositorio del proyecto en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileFaceNet (CNN ligera para reconocimiento facial) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | no disponible (la model card indica "demostración académica e investigación") |
| Formato de pesos | `.pt` (PyTorch, archivo `best.pt`) |
| Dimension del embedding | 512 |
| Tamano de entrada | 112 × 112 RGB, alineado a cinco puntos |
| Normalizacion de pixeles | rango [−1, 1] |
| Funcion de perdida | ArcFace |
| Dataset de entrenamiento | CASIA-WebFace (`SaffalPoosh/casia_web_face`) |
| Dataset de evaluacion | LFW (reportado como conjunto de prueba) |
| Semilla | 0 |
| SHA-256 | `c03a6a11f6910977b698d5c437ae02e67aa9aa16c5b892e8307dbeddc4f00a77` |

## Arquitectura y entrenamiento

La arquitectura es MobileFaceNet, una red convolucional diseñada para reconocimiento facial con un coste computacional muy bajo, pensada para dispositivos con recursos limitados. El modelo produce un embedding de 512 dimensiones por cara. La entrada son recortes de cara RGB de 112 × 112 píxeles alineados a cinco puntos, con píxeles normalizados al rango [−1, 1]. Para verificar un par de caras se aplica normalización L2 a los embeddings y se calcula la similitud coseno.

El entrenamiento se realizó sobre CASIA-WebFace con semilla 0, usando ArcFace como función de pérdida. La selección del checkpoint se hizo por el menor EER en la partición de validación por identidad de CASIA. No se dispone de información sobre el número de tokens, composición exacta del dataset, número de épocas, hiperparámetros, ni sobre si hubo aumento de datos más allá del alineamiento. La model card no menciona innovaciones técnicas adicionales como decodificación especulativa o atención lineal, ya que no aplican a este tipo de modelo. Los pesos corresponden al artefacto de W&B `watch-wizards/face-recognition/mbf-arcface-afin-s0:v0`.

## Capacidades

- Extracción de embeddings faciales de 512 dimensiones a partir de recortes de 112 × 112 alineados a cinco puntos.
- Verificación facial 1:1 mediante similitud coseno sobre embeddings normalizados con L2.
- Reconocimiento facial 1:N (identificación) si se compara contra una galería de embeddings, aunque no se documenta explícitamente en la model card.
- Selección de checkpoint por EER en validación por identidad, lo que indica calibración orientada a verificación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión puro.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni generación de texto.

## Casos de uso

- Verificación de identidad en control de acceso: el modelo compara el embedding de una cara capturada con el de una cara registrada y decide si coinciden mediante similitud coseno, adecuado por su bajo coste computacional y su tamaño de entrada reducido (112 × 112).
- Autenticación en aplicaciones móviles o embebidas: MobileFaceNet está diseñado para dispositivos con recursos limitados, por lo que puede ejecutarse en CPU o en GPUs de gama baja para validar al usuario en el inicio de sesión.
- Deduplicación de registros con foto: en bases de datos con imágenes de personas, el modelo permite agrupar o descartar duplicados comparando embeddings 1:N.
- Investigación comparativa de funciones de pérdida: al formar parte de una serie de doce modelos del mismo proyecto, sirve para estudiar el efecto de ArcFace frente a AdaFace, CosFace, MagFace, Softmax y Triplet sobre el mismo backbone.
- Prototipado académico de pipelines de reconocimiento facial: el repositorio de GitHub proporciona el código de carga (`load_backbone`) y el preprocesado, lo que facilita reproducir experimentos sobre CASIA-WebFace y LFW.
- Filtrado previo en sistemas de videovigilancia o análisis de imágenes: como extractor ligero, puede usarse como primera etapa para descartar pares no coincidentes antes de un modelo más pesado.
- Evaluación de robustez ante oclusiones: aunque esta variante no incluye aumento de oclusión, la serie del autor incluye una versión específica (IResNet-50 · ArcFace con aumento de oclusión) que permite comparar el comportamiento de MobileFaceNet en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que LFW se usó como conjunto de prueba en las evaluaciones reportadas y que la selección se hizo por EER en validación por identidad de CASIA, pero no se incluyen cifras concretas de EER, accuracy ni comparaciones numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño típico de MobileFaceNet (del orden de un millón de parámetros) se espera un consumo muy bajo, inferior a 1 GB en FP32, aunque no se confirma en la información disponible.
- GPU recomendadas: no disponibles; por la naturaleza ligera del backbone, cualquier GPU moderna (incluidas GTX 1650, RTX 3050, RTX 4090, A100, H100) debería ser suficiente, pero no se documenta.
- Cabe en GPU de consumo: previsiblemente sí, dado el diseño de MobileFaceNet para dispositivos de bajos recursos, aunque no se confirma con datos del repositorio.
- Opciones de despliegue: carga directa con PyTorch mediante `faceid.train.models.load_backbone` del repositorio del proyecto; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Perdida | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| face-id-mbf-arcface | MobileFaceNet | ArcFace | no disponible | no aplica | no disponible | Hugging Face (`hilmau`) |
| face-id-mbf-adaface | MobileFaceNet | AdaFace | no disponible | no aplica | no disponible | Hugging Face (`hilmau`) |
| face-id-mbf-cosface | MobileFaceNet | CosFace | no disponible | no aplica | no disponible | Hugging Face (`hilmau`) |
| face-id-iresnet50-arcface | IResNet-50 | ArcFace | no disponible | no aplica | no disponible | Hugging Face (`hilmau`) |

La comparación más directa es con las otras variantes del mismo proyecto, que comparten backbone y dataset pero cambian la función de pérdida o la arquitectura. No se dispone de datos de rendimiento comparativo (EER, accuracy) en la información proporcionada, por lo que no es posible establecer una clasificación numérica entre ellas. Tampoco se dispone de comparación con modelos externos como Arc2Face, InsightFace o FaceNet, ya que no aparecen en la información consultada.

## Limitaciones y advertencias

- Licencia no declarada: la model card indica que los pesos se comparten para "demostración académica e investigación", lo que en la práctica restringe el uso comercial aunque no se especifiquen términos legales concretos. Conviene contactar con el autor antes de cualquier despliegue productivo.
- Sesgos conocidos: no se documentan, pero al entrenarse solo con CASIA-WebFace (un dataset académico con distribución demográfica concreta) es probable que presente sesgos de género, edad y etnia no evaluados.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la verificación, especialmente ante oclusiones, iluminación adversa o ángulos no frontales.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); la limitación relevante es el tamaño de entrada fijo de 112 × 112 y la necesidad de alineamiento a cinco puntos, lo que exige un pipeline de preprocesado específico.
- Restricciones de uso comercial: no confirmadas legalmente, pero la mención a "demostración académica e investigación" sugiere que no está pensado para producción.
- Caveat para producción: el repositorio tiene 0 descargas y 1 like, y el tamaño del repo es 0.0 GB, lo que puede indicar que los pesos no están subidos o que el repositorio está incompleto; conviene verificar la disponibilidad real de `best.pt` antes de integrarlo.
- Dependencia del código del proyecto: la carga requiere `faceid.train.models.load_backbone` y la configuración de `FR_ARCFACE_TORCH`, por lo que no es un modelo autónomo cargable con `transformers` ni con bibliotecas estándar de visión.
- Procedencia académica: al ser un trabajo de fin de práctico, no ha pasado por una revisión por pares ni por validación externa más allá de LFW.

## Enlaces

- Hugging Face: https://huggingface.co/hilmau/face-id-mbf-arcface
- Repositorio del proyecto (código y preprocesado): https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d
- Resultados del proyecto (pérdidas): https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d/docs/resultados_perdidas.md
- Artefacto de W&B: https://wandb.ai/watch-wizards/face-recognition/artifacts/model/mbf-arcface-afin-s0/v0
- Dataset CASIA-WebFace en Hugging Face: https://huggingface.co/datasets/SaffalPoosh/casia_web_face
- Variantes del mismo proyecto: https://huggingface.co/hilmau/face-id-mbf-adaface, https://huggingface.co/hilmau/face-id-mbf-cosface, https://huggingface.co/hilmau/face-id-mbf-magface, https://huggingface.co/hilmau/face-id-mbf-softmax, https://huggingface.co/hilmau/face-id-mbf-triplet, https://huggingface.co/hilmau/face-id-cnn4-arcface, https://huggingface.co/hilmau/face-id-iresnet18-arcface, https://huggingface.co/hilmau/face-id-iresnet34-arcface, https://huggingface.co/hilmau/face-id-iresnet50-arcface, https://huggingface.co/hilmau/face-id-iresnet50-arcface-occlusion, https://huggingface.co/hilmau/face-id-convnext-tiny-arcface
