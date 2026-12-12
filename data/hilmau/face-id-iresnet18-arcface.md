# hilmau/face-id-iresnet18-arcface

## Resumen

IResNet-18 con cabeza ArcFace es un modelo de verificación y reconocimiento facial desarrollado por el usuario hilmau como trabajo práctico final del proyecto académico face-id. Se trata de una red residual de tipo IResNet con 18 capas de profundidad, entrenada sobre el conjunto CASIA-WebFace y evaluada sobre LFW, que produce embeddings faciales de 512 dimensiones sobre recortes alineados de 112 × 112 píxeles.

El modelo resuelve la tarea de verificación facial (determinar si dos imágenes corresponden a la misma identidad) mediante una función de pérdida ArcFace, que añade un margen angular a la softmax tradicional para mejorar la separabilidad entre identidades. Es relevante como referencia ligera y reproducible para pipelines de reconocimiento facial en entornos con recursos limitados, aunque su alcance es fundamentalmente académico y de investigación.

El artefacto se publica con pesos en formato PyTorch (`best.pt`), un SHA-256 verificable y trazabilidad hacia un artefacto de Weights & Biases. No se especifican la licencia, los idiomas ni el pipeline en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IResNet-18 con cabeza ArcFace (CNN residual) |
| Parametros totales | no disponible (arquitectura de 18 capas; el recuento exacto no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 112 × 112 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`) |
| Dimension del embedding | 512 |
| Entrada | Caras RGB alineadas a 5 puntos, 112 × 112, normalizadas a [−1, 1] |
| Dataset de entrenamiento | CASIA-WebFace |
| Dataset de evaluacion | LFW |
| SHA-256 de los pesos | `bb2f5d13f40596b2475e08d08414fca87e8c7d718ef6443d9174ffe881ab9778` |

## Arquitectura y entrenamiento

El modelo emplea una red residual IResNet de 18 capas como extractor de características, seguida de una cabeza de clasificación con pérdida ArcFace. Esta función de pérdida introduce un margen angular aditivo sobre el ángulo entre el embedding y el vector de peso de cada identidad, lo que fuerza una mayor separación angular entre clases y mejora la discriminación en verificación de pares. La salida es un vector de 512 dimensiones que, tras normalización L2, permite calcular similitud coseno entre dos caras.

El entrenamiento se realizó sobre CASIA-WebFace con semilla 0, usando una partición de validación por identidad del propio CASIA para seleccionar el checkpoint con menor EER. La evaluación reportada se hizo sobre LFW. No se detallan en la información disponible el número de épocas, el tamaño del lote, la composición exacta del dataset ni si se aplicaron aumentos de datos más allá del alineamiento a cinco puntos. El artefacto publicado coincide con el artefacto de W&B `watch-wizards/face-recognition/r18-arcface-afin-s0:v0`.

## Capacidades

- Extracción de embeddings faciales de 512 dimensiones a partir de recortes alineados de 112 × 112 píxeles en RGB.
- Verificación facial 1:1 mediante similitud coseno tras normalización L2 de los embeddings.
- Reconocimiento facial 1:N por comparación contra una galería de embeddings precalculados.
- Alineamiento facial previo a la inferencia mediante cinco puntos de referencia (requerido por el pipeline).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de procesamiento de audio o vídeo de forma nativa.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.
- Inferencia en CPU y GPU mediante PyTorch; el modelo es lo suficientemente pequeño para ejecutarse en hardware de consumo.

## Casos de uso

- Control de acceso en edificios: el modelo genera embeddings de los rostros capturados por una cámara y los compara contra una galería de empleados registrados, usando similitud coseno con un umbral calibrado sobre validación. Su tamaño reducido permite desplegarlo en un equipo de borde.
- Verificación de identidad en aplicaciones móviles: comparar una selfie con una foto del documento de identidad, aplicando alineamiento a cinco puntos y normalización a [−1, 1] antes de la inferencia. Adecuado por su bajo coste computacional.
- Deduplicación de rostros en archivos fotográficos: extraer embeddings de todas las caras detectadas en un lote de imágenes y agrupar por similitud coseno para eliminar duplicados o agrupar por persona.
- Etiquetado asistido de datasets de investigación: precalcular embeddings sobre un conjunto de caras y proponer etiquetas de identidad para revisión humana, acelerando la anotación.
- Sistemas de asistencia en eventos: registro de asistentes mediante verificación facial en el punto de entrada, con comparación contra la galería de inscritos y umbral ajustable según la tasa de falsos positivos aceptable.
- Pruebas de concepto y docencia: servir como referencia reproducible de un pipeline ArcFace completo (alineamiento, backbone IResNet, pérdida angular, evaluación EER) para cursos de visión por computador.
- Detección de suplantación en verificaciones remotas: combinar el embedding con un umbral de similitud para marcar pares sospechosos que requieran revisión manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo se seleccionó por el menor EER en la partición de validación por identidad de CASIA y que se evaluó sobre LFW, pero no se incluyen los valores numéricos de EER, accuracy ni de otros benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un modelo IResNet-18 en precisión FP32 ocupa del orden de decenas de MB de pesos, por lo que cabe holgadamente en cualquier GPU de consumo. El valor exacto no está disponible.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch nativo (carga con `faceid.train.models.load_backbone`), exportación a TorchScript u ONNX no documentada pero viable; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión.
- Latencia y throughput estimados: no disponibles. Por el tamaño del backbone, se espera latencia de milisegundos por imagen en GPU y de decenas de milisegundos en CPU, aunque no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Entrada | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hilmau/face-id-iresnet18-arcface | IResNet-18 + ArcFace | no disponible | 112 × 112 | 512 | no disponible | Hugging Face (repo 0.1 GB) |
| InsightFace (buffalo_l, w600k_r50) | ResNet-50 + ArcFace | no disponible en esta ficha | 112 × 112 | 512 | MIT (según distribución de InsightFace) | Hugging Face / pip |
| Facenet-PyTorch (InceptionResnetV1) | Inception-ResNet-v1 | no disponible en esta ficha | 160 × 160 | 512 | MIT | PyTorch Hub / pip |
| Arc2Face / otros ArcFace académicos | IResNet de 18 a 100 capas | variable | 112 × 112 | 512 | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo (EER en LFW) para este modelo en la información proporcionada, por lo que la comparación se limita a arquitectura, formato y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado sobre CASIA-WebFace, un dataset con sesgos demográficos documentados en la literatura; el rendimiento puede degradarse en identidades subrepresentadas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la verificación; el umbral de similitud debe calibrarse sobre datos propios.
- Limitaciones de contexto o idioma: no aplica contexto textual; el modelo solo procesa caras alineadas a cinco puntos en 112 × 112. Caras no alineadas, oclusiones, baja resolución o ángulos extremos degradan la calidad del embedding.
- Restricciones de licencia para uso comercial: la licencia no está disponible en los metadatos ni en la model card; no debe asumirse uso comercial sin confirmación del autor.
- Caveat de procedencia: los pesos se comparten para demostración académica e investigación según la model card, lo que sugiere un alcance no comercial.
- Dependencia del pipeline: requiere la función `load_backbone` del repositorio del proyecto y la configuración `FR_ARCFACE_TORCH`; no es un modelo autónomo con pipeline declarado en Hugging Face.
- Reproducibilidad: la model card indica semilla 0 y un SHA-256 verificable, pero no se documentan hiperparámetros de entrenamiento ni el umbral de decisión recomendado.
- Consideraciones legales y éticas: el reconocimiento facial está sujeto a regulación (RGPD en la UE, AI Act) y requiere base legal, consentimiento y evaluación de impacto en muchos contextos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hilmau/face-id-iresnet18-arcface
- Repositorio del proyecto (código y preprocesado): https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d
- Resultados del proyecto: https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d/docs/resultados_perdidas.md
- Artefacto de Weights & Biases: https://wandb.ai/watch-wizards/face-recognition/artifacts/model/r18-arcface-afin-s0/v0
- Dataset CASIA-WebFace en Hugging Face: https://huggingface.co/datasets/SaffalPoosh/casia_web_face
