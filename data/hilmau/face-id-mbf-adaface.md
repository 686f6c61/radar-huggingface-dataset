# hilmau/face-id-mbf-adaface

## Resumen

MobileFaceNet · AdaFace es un modelo de verificación y reconocimiento facial desarrollado por el usuario hilmau (hilelmshalom) como trabajo práctico final del proyecto académico face-id. Combina la arquitectura MobileFaceNet, una red convolucional ligera diseñada para la extracción eficiente de embeddings faciales, con la función de pérdida AdaFace, que pondera la dificultad de las muestras en función de su calidad de imagen. El modelo produce vectores de 512 dimensiones que se comparan mediante similitud coseno tras normalización L2.

El modelo se entrenó sobre CASIA-WebFace con semilla 0 y se seleccionó por el menor EER (Equal Error Rate) en la partición de validación por identidad de CASIA. Las evaluaciones reportadas emplean LFW como conjunto de prueba. Los pesos se publican para demostración académica e investigación, no para producción.

Su relevancia es limitada: se trata de un artefacto académico con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado, sin licencia especificada y con un repositorio de 0.0 GB (los pesos se distribuyen fuera del repo, como `best.pt`). No es un modelo de lenguaje ni un sistema multimodal generativo, sino un extractor de embeddings faciales de propósito específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileFaceNet (CNN ligera para reconocimiento facial) con pérdida AdaFace |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | `best.pt` (checkpoint PyTorch); no se indica safetensors ni GGUF |
| Entrada | caras RGB alineadas a 5 puntos, recortes de 112 × 112, píxeles normalizados a [−1, 1] |
| Salida | embedding de 512 dimensiones |
| Dataset de entrenamiento | CASIA-WebFace |
| Dataset de evaluación | LFW |
| Librería | pytorch |
| SHA-256 del artefacto | `5c07e44217d7a0663174f8ba2d0a0f704278675672fceea0a47b6a1c83572063` |

## Arquitectura y entrenamiento

El backbone es MobileFaceNet, una variante compacta de red convolucional pensada para reconocimiento facial en dispositivos con recursos limitados, que sustituye capas de pooling global por capas de pooling con pesos para preservar información espacial en rostros. Sobre ese backbone se aplica AdaFace como función de pérdida, un margen adaptativo basado en la calidad de la imagen que ajusta la dificultad de las muestras durante el entrenamiento.

El entrenamiento se realizó sobre CASIA-WebFace con semilla 0. La selección del checkpoint se hizo por el menor EER en la partición de validación por identidad de CASIA, y las evaluaciones se reportaron sobre LFW. La model card no detalla el número de tokens, épocas, tamaño de lote, aumentos de datos ni si hubo etapas de refinamiento adicionales; esa información no está disponible.

El artefacto publicado coincide con el artefacto de W&B `watch-wizards/face-recognition/mbf-adaface-afin-s0:v0`, lo que permite trazabilidad del experimento. El preprocesado (alineación a cinco puntos y normalización) es parte integral del pipeline y debe reproducirse exactamente para obtener embeddings comparables.

## Capacidades

- Extracción de embeddings faciales de 512 dimensiones a partir de recortes de 112 × 112.
- Verificación facial 1:1 mediante similitud coseno tras normalización L2 de los embeddings.
- Reconocimiento facial 1:N por comparación contra una galería de embeddings precalculados.
- Funciona como extractor de características congelado en pipelines de visión por computador.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras modalidades fuera del rostro.

## Casos de uso

- Control de acceso presencial: el modelo genera un embedding del rostro capturado y lo compara por similitud coseno contra la plantilla registrada del usuario, con umbral calibrado sobre el EER de validación.
- Verificación de identidad en aplicaciones móviles: al ser un backbone MobileFaceNet, su coste computacional es bajo y puede ejecutarse en el dispositivo sin enviar la imagen a un servidor.
- Deduplicación de registros fotográficos: indexar embeddings de una base de imágenes y agrupar por similitud para detectar la misma persona repetida.
- Etiquetado asistido de galerías de imágenes: comparar cada rostro detectado contra un conjunto de referencia y proponer etiquetas para revisión humana.
- Pruebas de concepto académicas: servir de línea base reproducible (semilla 0, artefacto W&B con SHA-256) para comparar variantes de pérdida o backbone en cursos e investigaciones.
- Detección de suplantación en flujos de onboarding: como señal auxiliar de coincidencia facial, siempre con revisión humana y con consentimiento explícito del usuario.
- Evaluación comparativa de funciones de pérdida: el proyecto documenta resultados de pérdidas en `docs/resultados_perdidas.md`, lo que permite reutilizar el checkpoint como referencia en experimentos de AdaFace frente a ArcFace u otras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card indica únicamente que el checkpoint se seleccionó por el menor EER en la partición de validación por identidad de CASIA y que LFW se usó en las evaluaciones reportadas, pero no incluye las cifras de EER, accuracy ni tasas de verificación. El enlace a `docs/resultados_perdidas.md` del repositorio del proyecto es el lugar donde podrían consultarse esos resultados, fuera del alcance de esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño típico de MobileFaceNet, el checkpoint es pequeño y cabe holgadamente en GPUs de consumo, pero no se confirma con datos del autor.
- GPU recomendadas: no disponibles; un backbone MobileFaceNet suele ejecutarse en CPU y en GPUs de gama baja, pero el autor no publica requisitos.
- Cabe en GPU de consumo: previsiblemente sí, dado el diseño de MobileFaceNet, aunque no está verificado en la model card.
- Opciones de despliegue: carga mediante `faceid.train.models.load_backbone` del repositorio del proyecto, con la variable `FR_ARCFACE_TORCH` configurada según el README. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Embedding | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hilmau/face-id-mbf-adaface | MobileFaceNet + AdaFace | 512 dim | CASIA-WebFace | no disponible | Hugging Face, 0 descargas |
| InsightFace (ArcFace, buffalo_l) | ResNet / MobileFaceNet + ArcFace | 512 dim | MS1M, Glint360K y otros | MIT (según paquete) | Paquete ampliamente usado |
| Facenet-PyTorch (InceptionResnetV1) | Inception-ResNet + Triplet/Softmax | 512 dim | VGGFace2, CASIA-WebFace | MIT | PyTorch Hub / GitHub |
| Dlib face recognition | ResNet de 29 capas | 128 dim | Dataset propio | Boost | dlib |

La comparación se ofrece a nivel cualitativo porque la model card no publica métricas que permitan un contraste numérico con estas alternativas. InsightFace y Facenet-PyTorch cuentan con ecosistemas de despliegue, licencias claras y evaluaciones publicadas; el modelo de hilmau carece de esos elementos y debe tratarse como artefacto académico.

## Limitaciones y advertencias

- Licencia no especificada: no hay autorización explícita para uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Modelo académico sin mantenimiento declarado: cero descargas y cero likes en el momento de la consulta, lo que dificulta la validación comunitaria.
- Sin pipeline declarado en Hugging Face: la integración requiere cargar el checkpoint manualmente con el código del proyecto.
- Dependencia estricta del preprocesado: alineación a cinco puntos, recorte 112 × 112 y normalización a [−1, 1]; desviarse de este pipeline degrada los embeddings.
- Sesgos demográficos probables: entrenado solo con CASIA-WebFace, cuya distribución de identidades, etnias, edades y géneros no está documentada en la model card; el rendimiento puede ser desigual entre grupos.
- Riesgo de falsos positivos y negativos: no se publican curvas ROC, EER ni umbrales calibrados, por lo que el umbral de decisión debe calibrarse con datos propios.
- Alucinación no aplica en el sentido generativo, pero sí existe riesgo de coincidencias espurias en similitud coseno con galerías grandes.
- Restricciones legales: el reconocimiento facial está sujeto a normativas de protección de datos (RGPD en la UE) que exigen base legal, consentimiento y evaluación de impacto; el uso en vigilancia puede estar prohibido.
- Sin soporte multilingüe ni de texto: no debe emplearse fuera de tareas de visión sobre rostros.
- Procedencia verificable: el SHA-256 del artefacto permite comprobar integridad, pero no garantiza calidad ni idoneidad para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hilmau/face-id-mbf-adaface
- Código y preprocesado del proyecto: https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d
- Resultados de pérdidas del proyecto: https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d/docs/resultados_perdidas.md
- Artefacto de W&B: https://wandb.ai/watch-wizards/face-recognition/artifacts/model/mbf-adaface-afin-s0/v0
- Dataset CASIA-WebFace en Hugging Face: https://huggingface.co/datasets/SaffalPoosh/casia_web_face
