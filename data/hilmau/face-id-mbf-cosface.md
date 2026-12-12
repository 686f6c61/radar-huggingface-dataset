# hilmau/face-id-mbf-cosface

## Resumen

face-id-mbf-cosface es un modelo de verificación y reconocimiento facial desarrollado por el usuario hilmau (hilelmshalom) como artefacto del trabajo práctico final del proyecto face-id. Se basa en la arquitectura MobileFaceNet y emplea la función de pérdida CosFace para el entrenamiento, una combinación habitual en sistemas de reconocimiento facial ligeros que buscan un equilibrio entre precisión y coste computacional. El modelo se entrenó sobre el conjunto de datos CASIA-WebFace con semilla 0 y se seleccionó por presentar el menor EER (Equal Error Rate) en la partición de validación por identidad de CASIA.

La relevancia de este modelo es limitada y de carácter académico: se comparte para demostración e investigación, no como un servicio listo para producción. No dispone de pipeline declarado en Hugging Face, no se especifica licencia y el repositorio tiene un tamaño de 0.0 GB, lo que sugiere que los pesos se distribuyen como un único archivo `best.pt` en lugar de un conjunto completo de artefactos.

El modelo recibe caras RGB alineadas a cinco puntos en recortes de 112 × 112 píxeles, con normalización de píxeles al rango [−1, 1], y produce embeddings de 512 dimensiones. La verificación de un par de caras se realiza aplicando normalización L2 a los vectores y calculando la similitud coseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileFaceNet (red neuronal convolucional ligera para reconocimiento facial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (procesa imágenes, no texto) |
| Licencia | no disponible |
| Formato de pesos | `best.pt` (PyTorch) |
| Dimensión del embedding | 512 |
| Tamaño de entrada | 112 × 112 píxeles, RGB, alineación a 5 puntos |
| Normalización de entrada | píxeles en [−1, 1] |
| Función de pérdida | CosFace |
| Dataset de entrenamiento | CASIA-WebFace (semilla 0) |
| Dataset de evaluación | LFW (conjunto de prueba reportado) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura MobileFaceNet, una red convolucional diseñada específicamente para reconocimiento facial en dispositivos con recursos limitados. Esta arquitectura sustituye las capas de pooling global tradicionales por una capa de pooling global depthwise y utiliza bloques residuales invertidos, lo que reduce el número de parámetros y operaciones manteniendo una capacidad de representación adecuada para tareas de verificación facial.

El entrenamiento se realizó sobre CASIA-WebFace con semilla 0, y el checkpoint se seleccionó por el menor EER en la partición de validación por identidad de CASIA. La función de pérdida empleada es CosFace, un margen angular aditivo sobre la similitud coseno que busca aumentar la separabilidad entre identidades en el espacio de embeddings. El modelo produce vectores de 512 dimensiones que, tras normalización L2, se comparan mediante similitud coseno para decidir si dos caras pertenecen a la misma identidad. No se dispone de información sobre el número de tokens, composición detallada del dataset, ni sobre si se aplicaron técnicas de aumento de datos o refinamiento adicional.

## Capacidades

- Verificación facial 1:1: determina si dos imágenes de caras corresponden a la misma persona comparando embeddings de 512 dimensiones mediante similitud coseno.
- Reconocimiento facial 1:N: permite identificar una cara comparándola contra una galería de embeddings previamente calculados.
- Extracción de embeddings faciales: genera representaciones vectoriales normalizables en L2 para su uso en índices de similitud.
- Procesamiento de caras alineadas a cinco puntos en recortes de 112 × 112 píxeles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de visión, no un LLM).
- No dispone de capacidades multilingües ni de procesamiento de texto.
- No se documentan capacidades especiales como modo thinking, visión general, audio u otras.

## Casos de uso

- Control de acceso físico: el modelo puede verificar la identidad de un empleado comparando una captura en vivo con un embedding previamente enrolado, gracias a su arquitectura ligera y a la entrada de 112 × 112 píxeles que reduce el coste de captura.
- Autenticación en aplicaciones móviles: al ser una MobileFaceNet, el coste computacional es bajo y el modelo puede ejecutarse en dispositivos con recursos limitados para verificación 1:1 en el propio terminal.
- Deduplicación de registros con foto: permite detectar si dos entradas de una base de datos con imágenes faciales corresponden a la misma persona calculando similitud coseno entre embeddings normalizados.
- Organización de galerías fotográficas: agrupa imágenes por identidad comparando los vectores de 512 dimensiones generados para cada cara detectada y alineada.
- Verificación de identidad en procesos de onboarding: puede servir como componente de un pipeline de KYC comparando una selfie con la foto de un documento, siempre que se respeten las limitaciones de licencia y privacidad.
- Investigación académica en reconocimiento facial: sirve como baseline reproducible para comparar funciones de pérdida (CosFace frente a ArcFace u otras) sobre CASIA-WebFace con particiones de validación por identidad.
- Evaluación de robustez y sesgo: permite estudiar el comportamiento del modelo en distintos subgrupos demográficos usando LFW u otros conjuntos de prueba, dado que se comparte para investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que LFW se usó en las evaluaciones reportadas como conjunto de prueba y que el checkpoint se seleccionó por el menor EER en la partición de validación por identidad de CASIA, pero no se incluyen valores numéricos de EER, accuracy ni de otros benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de una MobileFaceNet, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, incluso en GPUs integradas o en CPU para inferencia por lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no se requiere A100 ni H100 para inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en dispositivos móviles o sistemas embebidos.
- Opciones de despliegue: PyTorch nativo (carga mediante `faceid.train.models.load_backbone` del repositorio del proyecto); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| face-id-mbf-cosface | MobileFaceNet + CosFace | no disponible | no aplica | no disponible | Hugging Face (`best.pt`) |
| ArcFace (InsightFace) | ResNet / MobileFaceNet + ArcFace | variable según backbone | no aplica | MIT (InsightFace) | Repositorio InsightFace |
| FaceNet | Inception-ResNet / MTCNN | ~23M (Inception-ResNet-v1) | no aplica | MIT (implementaciones) | TensorFlow / PyTorch |
| Dlib face recognition | ResNet de 29 capas | ~6.7M | no aplica | Boost | dlib |

No se dispone de datos de rendimiento comparativo (EER, accuracy en LFW) para face-id-mbf-cosface en la información proporcionada, por lo que la comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo demográfico; los modelos entrenados en CASIA-WebFace suelen presentar sesgos de rendimiento entre grupos étnicos, de género y de edad.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero existe riesgo de falsos positivos y falsos negativos en la verificación, especialmente con imágenes de baja calidad, oclusiones o variaciones extremas de iluminación y pose.
- Limitaciones de contexto o idioma: el modelo requiere caras alineadas a cinco puntos en recortes de 112 × 112 píxeles; no procesa texto ni imágenes generales.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no se puede confirmar que el uso comercial esté permitido; debe contactarse con el autor antes de cualquier despliegue en producción.
- Caveat para producción: el modelo se comparte para demostración académica e investigación; no hay pipeline declarado, no hay garantías de mantenimiento y el repositorio tiene un tamaño de 0.0 GB, lo que sugiere que solo se publica el checkpoint.
- Privacidad y cumplimiento: el uso de reconocimiento facial está sujeto a regulaciones como el RGPD en la Unión Europea; es responsabilidad del integrador evaluar la base legal y los requisitos de consentimiento.
- Procedencia: el archivo coincide con el artefacto de W&B `watch-wizards/face-recognition/mbf-cosface-afin-s0:v0` con SHA-256 `1950526708bee2a67759356f0a793c91447a5b13e82d434f94c25da7ca0a5b78`; conviene verificar la integridad antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hilmau/face-id-mbf-cosface
- Código y preprocesado del proyecto: https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d
- Resultados del proyecto (pérdidas): https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d/docs/resultados_perdidas.md
- Artefacto de W&B: https://wandb.ai/watch-wizards/face-recognition/artifacts/model/mbf-cosface-afin-s0/v0
- Dataset CASIA-WebFace en Hugging Face: https://huggingface.co/datasets/SaffalPoosh/casia_web_face
