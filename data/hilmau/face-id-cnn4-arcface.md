# hilmau/face-id-cnn4-arcface

## Resumen

`hilmau/face-id-cnn4-arcface` es un modelo de verificación y reconocimiento facial basado en una red convolucional de cuatro bloques con cabeza ArcFace, desarrollado por el autor `hilmau` como trabajo práctico final del proyecto académico `face-id`. El modelo resuelve la tarea de comparar dos caras y determinar si pertenecen a la misma identidad mediante la extracción de embeddings de 512 dimensiones y similitud coseno tras normalización L2. Se entrenó sobre el conjunto CASIA-WebFace con semilla 0, seleccionando el checkpoint con menor EER en la partición de validación por identidad de CASIA, y se evaluó sobre LFW.

Es un modelo pequeño y de propósito específico, orientado a demostración académica e investigación más que a producción a gran escala. No es un modelo de lenguaje ni un sistema multimodal: es un extractor de características faciales puro. Su relevancia radica en que sirve como referencia reproducible para pipelines de verificación facial con preprocesado estándar (alineación a cinco puntos, recortes de 112 × 112, normalización a [−1, 1]) y como artefacto auditable, ya que el autor publica el SHA-256 del archivo y el enlace al artefacto de W&B de origen.

El repositorio tiene un tamaño de 0.0 GB según la información de Hugging Face, lo que sugiere que los pesos (`best.pt`) pueden no estar efectivamente subidos o que el tamaño no se ha reportado correctamente. No hay pipeline declarado, ni idiomas, ni licencia especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de cuatro bloques convolucionales con cabeza ArcFace |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 112 × 112 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`), artefacto de W&B `tiny-arcface-afin-s0:v0` |
| Dimension de embedding | 512 |
| Entrada | caras RGB alineadas a cinco puntos, recortes 112 × 112, píxeles en [−1, 1] |
| Dataset de entrenamiento | CASIA-WebFace (SaffalPoosh/casia_web_face) |
| Dataset de evaluacion | LFW (como conjunto de prueba) |
| SHA-256 del artefacto | `5d7e58fbbf41c409587f5bd1285149aa8953e8dc85cbabbb1c56761fcffcd737` |

## Arquitectura y entrenamiento

La arquitectura es una CNN de cuatro bloques convolucionales ("cnn4") que actúa como backbone de extracción de características, seguida de una cabeza ArcFace para el entrenamiento con margen angular. El modelo produce un vector de 512 dimensiones por cara. El preprocesado es el estándar en reconocimiento facial moderno: alineación a cinco puntos faciales, recorte a 112 × 112 píxeles y normalización de píxeles al rango [−1, 1]. Para verificar un par de caras se aplica normalización L2 a ambos embeddings y se calcula la similitud coseno.

El entrenamiento se realizó sobre CASIA-WebFace, usando una partición de validación por identidad del mismo conjunto para seleccionar el checkpoint con menor EER. La semilla empleada fue 0. No se especifica en la información disponible el número de tokens (no aplica), el número exacto de imágenes, el número de épocas, la función de pérdida auxiliar, el optimizador ni si hubo aumentos de datos más allá del preprocesado descrito. La evaluación reportada usa LFW como conjunto de prueba. El autor publica el enlace a los resultados del proyecto en el repositorio de GitHub, pero los valores numéricos de EER, accuracy en LFW u otras métricas no se incluyen en la información proporcionada.

## Capacidades

- Extracción de embeddings faciales de 512 dimensiones a partir de recortes alineados de 112 × 112.
- Verificación facial 1:1 mediante similitud coseno entre embeddings normalizados con L2.
- Reconocimiento facial 1:N por comparación contra una galería de embeddings (implícito en el uso de ArcFace, aunque no se documenta explícitamente en la model card).
- Funcionamiento sobre caras RGB alineadas a cinco puntos; no se documenta robustez a caras no alineadas.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta generación de texto, código, matemáticas, visión general ni audio.
- No es multilingüe: no procesa lenguaje.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Verificación de identidad en control de acceso: dado un par de imágenes de una persona, alinear a cinco puntos, recortar a 112 × 112, normalizar a [−1, 1], extraer embeddings con el backbone y decidir acceso si la similitud coseno supera un umbral calibrado sobre LFW o un conjunto propio.
- Deduplicación de rostros en un archivo fotográfico: extraer embeddings de todas las caras detectadas y agrupar por similitud coseno para eliminar duplicados o agrupar fotos por persona.
- Búsqueda de rostros en una galería pequeña: indexar embeddings de 512 dimensiones y recuperar los más cercanos a una consulta mediante búsqueda por similitud coseno.
- Prototipado académico y docencia: usar el modelo como referencia reproducible en asignaturas de visión por computador, con preprocesado estándar y código público en GitHub.
- Baseline para experimentos de pérdidas métricas: comparar ArcFace frente a otras cabezas (CosFace, SphereFace) manteniendo el mismo backbone cnn4 y el mismo protocolo de validación por identidad.
- Validación de pipelines de preprocesado: comprobar que la detección y alineación a cinco puntos funciona correctamente, ya que el modelo es sensible a la alineación y al recorte 112 × 112.
- Auditoría de artefactos: verificar la integridad del archivo `best.pt` mediante el SHA-256 publicado antes de desplegarlo en un entorno de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se evaluó sobre LFW y que el checkpoint se seleccionó por menor EER en la validación por identidad de CASIA, y enlaza a los resultados del proyecto en GitHub, pero no incluye cifras concretas de EER, accuracy ni curvas ROC en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0.0 GB reportado) y la arquitectura cnn4 con embeddings de 512 dimensiones, es presumible que sea un modelo muy ligero, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible. Por el perfil típico de una cnn4 para caras de 112 × 112, cualquier GPU consumer moderna (GTX 1060 en adelante, RTX 3060, RTX 4090) debería ser suficiente, pero es una estimación no confirmada por el autor.
- Cabe en GPU consumer: presumiblemente sí, dado el tamaño reducido del backbone, aunque no se confirma.
- Opciones de despliegue: PyTorch nativo cargando `best.pt` con `faceid.train.models.load_backbone` desde el repositorio del proyecto. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hilmau/face-id-cnn4-arcface` | no disponible | 112 × 112, embedding 512 | CASIA-WebFace, ArcFace | no disponible | Hugging Face + W&B |
| ArcFace (InsightFace, ResNet-100) | ~65 M (ResNet-100) | 112 × 112, embedding 512 | MS1MV2 / Glint360K | MIT (InsightFace) | Público |
| FaceNet (Inception-ResNet-v1) | ~23 M | 160 × 160, embedding 128 | VGGFace2 / MS-Celeb | MIT (implementaciones) | Público |
| SphereFace | ~24 M (ResNet-20/64) | 112 × 112, embedding 512 | CASIA-WebFace | MIT (implementaciones) | Público |

La comparativa es orientativa: los parámetros de los modelos alternativos son aproximados y dependen de la implementación. El modelo de `hilmau` se distingue por ser un artefacto académico pequeño y reproducible, no por superar a los modelos de referencia de InsightFace o FaceNet en precisión a gran escala.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al entrenarse solo con CASIA-WebFace, es probable que herede sesgos demográficos y de iluminación del conjunto, pero el autor no los reporta.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo equivalente es la falsa aceptación o rechazo en verificación, que depende del umbral elegido y no se calibra en la información disponible.
- Limitaciones de contexto o idioma: no aplica contexto de lenguaje; la limitación real es que solo funciona con caras alineadas a cinco puntos y recortes 112 × 112, y no se documenta robustez ante oclusiones, poses extremas o baja resolución.
- Restricciones de licencia para uso comercial: la licencia no está especificada en la información disponible. El autor indica que los pesos se comparten para demostración académica e investigación, lo que sugiere que el uso comercial no está autorizado explícitamente. Además, el uso de CASIA-WebFace puede conllevar restricciones adicionales de uso académico.
- Caveat de producción: el repositorio reporta 0.0 GB de tamaño y 0 descargas, lo que hace recomendable verificar la integridad y disponibilidad de `best.pt` mediante el SHA-256 publicado antes de cualquier uso. No hay pipeline declarado en Hugging Face.
- El modelo no incluye detección ni alineación facial: el usuario debe aportar el preprocesado (detección de cinco puntos y recorte) por su cuenta.
- No se documenta el número de parámetros ni el rendimiento medido, lo que dificulta evaluar su idoneidad frente a alternativas consolidadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hilmau/face-id-cnn4-arcface
- Repositorio del proyecto (código y preprocesado): https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d
- Resultados del proyecto (pérdidas): https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d/docs/resultados_perdidas.md
- Artefacto de W&B: https://wandb.ai/watch-wizards/face-recognition/artifacts/model/tiny-arcface-afin-s0/v0
- Dataset CASIA-WebFace en Hugging Face: https://huggingface.co/datasets/SaffalPoosh/casia_web_face
