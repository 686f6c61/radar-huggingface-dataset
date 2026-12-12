# hilmau/face-id-mbf-triplet

## Resumen

MobileFaceNet · Triplet es un modelo de verificación y reconocimiento facial desarrollado por el usuario hilmau (hilelmshalom) como trabajo práctico final del proyecto face-id. Se basa en la arquitectura MobileFaceNet, una red convolucional ligera diseñada específicamente para tareas de reconocimiento facial en dispositivos con recursos limitados, y ha sido entrenada con función de pérdida de tripletas sobre el conjunto de datos CASIA-WebFace. El modelo produce embeddings de 512 dimensiones a partir de recortes faciales RGB alineados de 112 × 112 píxeles.

El modelo resuelve el problema de verificar si dos imágenes de rostros corresponden a la misma identidad, mediante la comparación de embeddings normalizados con similitud coseno. Su relevancia radica en que ofrece una implementación de referencia ligera y reproducible (semilla 0, selección por menor EER en validación) para investigación académica en verificación facial, con pesos compartidos junto a trazabilidad completa mediante artefactos de W&B y SHA-256.

No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica, al no ser un modelo de lenguaje) ni los idiomas soportados. El repositorio tiene un tamaño de 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileFaceNet (red convolucional ligera para reconocimiento facial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, `best.pt`) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`) |
| Dimension de embedding | 512 |
| Entrada | Caras RGB alineadas a 5 puntos, recortes de 112 × 112, píxeles normalizados a [−1, 1] |
| Funcion de perdida | Triplet loss |
| Dataset de entrenamiento | CASIA-WebFace (entrenamiento y validación) |
| Dataset de evaluación | LFW (conjunto de prueba) |
| Semilla | 0 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura MobileFaceNet, una variante de red convolucional profunda optimizada para reconocimiento facial eficiente en cómputo, pensada para despliegue en dispositivos con recursos limitados. La salida de la red es un vector de embedding de 512 dimensiones que codifica la identidad facial; la verificación se realiza aplicando normalización L2 y similitud coseno entre pares de embeddings.

El entrenamiento se llevó a cabo sobre CASIA-WebFace, utilizando la partición de validación por identidad del mismo conjunto para seleccionar el checkpoint con menor EER (Equal Error Rate). Se empleó triplet loss como función de pérdida, con semilla 0 para garantizar reproducibilidad. El modelo se evaluó sobre LFW como conjunto de prueba. La procedencia de los pesos está documentada mediante el artefacto de W&B `watch-wizards/face-recognition/mbf-triplet-afin-s0:v0` y un hash SHA-256 (`20a896e32a885150bb82dd4c0e82265159ef5d806aae9671028a6d864f141dac`) que permite verificar la integridad del archivo.

## Capacidades

- Verificación facial 1:1: determina si dos imágenes de rostros pertenecen a la misma identidad comparando embeddings con similitud coseno.
- Extracción de embeddings faciales de 512 dimensiones a partir de recortes alineados de 112 × 112 píxeles.
- Reconocimiento facial (implícito en la tarea de verificación, según los tags del repositorio).
- Funciona con caras RGB alineadas a cinco puntos, con normalización de píxeles a [−1, 1].
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües, de visión general ni de audio (específico para rostros).
- No dispone de modo de razonamiento (thinking mode).

## Casos de uso

- Control de acceso biométrico: el modelo puede verificar la identidad de un usuario comparando una captura en vivo con una imagen de referencia almacenada, usando la similitud coseno entre embeddings normalizados.
- Autenticación en aplicaciones móviles: gracias a la arquitectura MobileFaceNet, el modelo está pensado para ejecutarse en dispositivos con recursos limitados, lo que permite verificación facial local sin enviar datos a un servidor.
- Deduplicación de registros fotográficos: permite detectar imágenes del mismo rostro en bases de datos mediante comparación de embeddings, útil en gestión de archivos o censos.
- Investigación académica en verificación facial: sirve como línea base reproducible (semilla 0, selección por EER) para comparar con otras funciones de pérdida o arquitecturas en el marco del proyecto face-id.
- Verificación de identidad en procesos KYC: puede integrarse en pipelines de onboarding para comparar un selfie con la fotografía de un documento de identidad.
- Sistemas de asistencia en eventos o instalaciones: reconocimiento de participantes registrados comparando capturas con embeddings precalculados de referencia.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card menciona que LFW se usó como conjunto de prueba y que la selección del checkpoint se hizo por menor EER en la partición de validación por identidad de CASIA, pero no se proporcionan los valores concretos de EER, accuracy ni otras métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, pero al tratarse de MobileFaceNet (arquitectura ligera) se espera un consumo muy bajo, del orden de cientos de MB o menos en FP32.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja son más que suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer, e incluso es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo (carga mediante `faceid.train.models.load_backbone`), exportación a ONNX o TorchScript no documentada pero plausible; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileFaceNet · Triplet (hilmau) | no disponible | no aplica | EER no publicado | no disponible | Hugging Face |
| ArcFace (referencia) | no disponible | no aplica | no disponible | varía según implementación | Amplia |
| FaceNet (referencia) | no disponible | no aplica | no disponible | varía según implementación | Amplia |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparativa cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; los modelos entrenados con CASIA-WebFace pueden presentar sesgos demográficos heredados del dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos/negativos en la verificación facial, especialmente con imágenes de baja calidad o condiciones de iluminación adversas.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); requiere caras alineadas a cinco puntos y recortes de 112 × 112 píxeles con normalización específica.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar si se permite el uso comercial. La model card indica que los pesos se comparten para demostración académica e investigación, lo que sugiere restricciones para producción.
- Caveat para producción: el modelo fue entrenado y validado exclusivamente con CASIA-WebFace y evaluado en LFW; su generalización a dominios distintos (cámaras, etnias, edades, condiciones de iluminación) no está documentada.
- Dependencia de código externo: la carga de pesos requiere funciones del repositorio del proyecto (`faceid.train.models.load_backbone`) y la configuración de la variable `FR_ARCFACE_TORCH`, lo que añade acoplamiento a una implementación concreta.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni validación externa del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hilmau/face-id-mbf-triplet
- Repositorio del proyecto (código y preprocesado): https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d
- Resultados del proyecto (pérdidas): https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d/docs/resultados_perdidas.md
- Artefacto de W&B: https://wandb.ai/watch-wizards/face-recognition/artifacts/model/mbf-triplet-afin-s0/v0
- Dataset CASIA-WebFace en Hugging Face: https://huggingface.co/datasets/SaffalPoosh/casia_web_face
