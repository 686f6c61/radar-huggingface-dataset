# hilmau/face-id-iresnet34-arcface

## Resumen

El modelo `hilmau/face-id-iresnet34-arcface` es un extractor de embeddings faciales basado en una red residual de tipo IResNet con 34 capas, entrenada con la función de pérdida ArcFace para la tarea de verificación facial (face verification). Lo desarrolla el autor `hilmau` en el contexto de un trabajo práctico final denominado **face-id**, y se distribuye como un checkpoint de PyTorch (`best.pt`) alojado en Hugging Face con un tamaño de repositorio de aproximadamente 0,1 GB.

El modelo resuelve el problema clásico de verificación de identidad facial: dada una imagen de rostro, produce un vector de 512 dimensiones que puede compararse con otro mediante similitud coseno tras normalización L2. Se entrenó sobre el conjunto CASIA-WebFace con semilla 0 y se seleccionó por el menor EER (equal error rate) en la partición de validación por identidad de CASIA. Las evaluaciones reportadas por el autor se realizaron sobre LFW como conjunto de prueba.

Su relevancia es fundamentalmente académica y de investigación: se comparte como artefacto reproducible (con SHA-256 verificado y trazabilidad a un artefacto de Weights & Biases), no como un modelo listo para producción. No es un modelo de lenguaje ni un transformer generativo; es una CNN de visión para reconocimiento facial, por lo que muchas de las categorías habituales de una ficha de LLM (contexto, cuantización, tool calling) no aplican y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IResNet-34 (red residual de tipo ResNet adaptada a reconocimiento facial) con cabeza ArcFace |
| Parametros totales | no disponible (no se especifica el recuento en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no procesa secuencias de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en precisión de entrenamiento, `best.pt`) |
| Idiomas soportados | no aplica (entrada de imagen; no procesa texto) |
| Licencia | no disponible (la model card indica uso para demostración académica e investigación, sin licencia formal declarada) |
| Formato de pesos | PyTorch (`best.pt`, checkpoint de `torch.save`) |
| Dimension de embedding | 512 |
| Entrada | Imagen RGB alineada a 5 puntos, recorte 112 × 112, píxeles normalizados a [−1, 1] |
| Funcion de perdida | ArcFace |
| Dataset de entrenamiento | CASIA-WebFace (partición de validación por identidad de CASIA) |
| Dataset de evaluacion | LFW |
| Semilla | 0 |
| SHA-256 | `239fcd604f5e49bbd59ffb8f003c4de29b6e31c7df0b33349067fab984cf16d9` |

## Arquitectura y entrenamiento

La arquitectura es una IResNet-34, variante de ResNet empleada habitualmente en reconocimiento facial (familia de trabajos tipo ArcFace/InsightFace), con una cabeza de clasificación entrenada mediante la pérdida ArcFace, que añade un margen angular a la separación entre identidades en el espacio de embeddings. El modelo produce representaciones de 512 dimensiones y se usa en inferencia como extractor de características: se descarta la cabeza de clasificación y se comparan embeddings con similitud coseno tras normalización L2.

El entrenamiento se realizó sobre CASIA-WebFace con semilla 0, reservando una partición de validación por identidad de CASIA para la selección del checkpoint (criterio: menor EER). Las evaluaciones reportadas por el autor se hicieron sobre LFW como conjunto de prueba. La model card no detalla el número de tokens ni épocas, la composición exacta del dataset, ni si hubo aumentos de datos concretos; tampoco menciona innovaciones como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo. El preprocesado exige alineación facial a cinco puntos y recortes de 112 × 112 con normalización a [−1, 1], lo que es crítico para reproducir los resultados.

## Capacidades

- Extracción de embeddings faciales de 512 dimensiones a partir de imágenes RGB alineadas.
- Verificación facial uno a uno: comparación de dos rostros mediante similitud coseno sobre embeddings normalizados en L2.
- Identificación uno a muchos: búsqueda del vecino más cercano en una galería de embeddings (aunque el modelo no incluye índice de búsqueda).
- Reconocimiento facial en condiciones controladas, propio de un modelo entrenado en CASIA-WebFace.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la entrada de imagen facial.

## Casos de uso

- Verificación de identidad en control de acceso: el modelo extrae el embedding del rostro capturado y lo compara con el embedding de referencia almacenado; si la similitud coseno supera un umbral calibrado, se concede el acceso. Adecuado por su salida de 512 dimensiones y su entrenamiento específico en verificación.
- Autenticación en aplicaciones móviles o web: integrado en un pipeline que alinea la cara a cinco puntos, recorta a 112 × 112 y normaliza a [−1, 1] antes de inferencia; el modelo es ligero (repo de 0,1 GB) y puede ejecutarse en CPU o GPU modesta.
- Deduplicación de rostros en bases de datos de imágenes: generar embeddings de un conjunto de fotos y agrupar por similitud coseno para detectar la misma persona repetida. Útil en tareas de curación de datasets.
- Investigación en reconocimiento facial: servir como baseline reproducible (semilla 0, SHA-256 verificado, artefacto de W&B) para comparar variantes de pérdida, arquitectura o preprocesado.
- Prototipos de sistemas de asistencia presencial: identificación de personas registradas en entornos controlados (oficina, evento) para personalizar la interacción, siempre con consentimiento y cumplimiento normativo.
- Evaluación académica de métricas de verificación: usar el checkpoint para reproducir curvas ROC, EER y tasas de aceptación falsa sobre LFW u otros conjuntos, dado que el autor documenta los resultados del proyecto.

## Benchmarks y rendimiento

La model card menciona que las evaluaciones reportadas se realizaron sobre LFW como conjunto de prueba y que el checkpoint se seleccionó por el menor EER en la partición de validación por identidad de CASIA, pero no incluye cifras numéricas de accuracy, EER, TAR@FAR ni de otros benchmarks en la información disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un IResNet-34 con entrada de 112 × 112 y salida de 512 dimensiones requiere del orden de cientos de MB en FP32, aunque no se dispone de una cifra oficial en la model card.
- GPU recomendadas: cualquier GPU moderna es suficiente; para lotes grandes se recomienda una RTX 3090/4090, A100 o H100, pero el modelo es lo bastante pequeño para GPUs de gama media.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos unos pocos GB de VRAM; también es viable en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo (carga de `best.pt` mediante `faceid.train.models.load_backbone`), exportación a TorchScript u ONNX no documentada pero técnicamente posible; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Embedding | Dataset de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hilmau/face-id-iresnet34-arcface | IResNet-34 + ArcFace | 512 | CASIA-WebFace | no disponible (uso académico/investigación) | Hugging Face, 0 descargas |
| InsightFace (familia ArcFace, p. ej. iresnet100) | IResNet-100 + ArcFace | 512 | MS1MV2/MS1MV3, Glint360K | MIT (código) / uso no comercial en algunos pesos | Repositorio InsightFace |
| FaceNet (Inception-ResNet-v1) | Inception-ResNet | 128 | MS-Celeb-1M / VGGFace2 | MIT (código) | TensorFlow, ampliamente disponible |
| Dlib face recognition (ResNet-34) | ResNet-34 | 128 | no disponible | Boost (código) | dlib |

La comparativa con InsightFace, FaceNet y dlib es orientativa: no se dispone de cifras de rendimiento del modelo `hilmau` para comparar numéricamente con estas alternativas. El modelo de `hilmau` es de menor escala (34 capas) frente a los iresnet100 de InsightFace, y su licencia no está formalmente declarada, lo que limita su uso comercial frente a alternativas con licencia explícita.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento sobre CASIA-WebFace (dataset de celebridades asiáticas y occidentales) puede introducir sesgos demográficos en la precisión por género, etnia y edad; no se documentan análisis de equidad.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la verificación; el umbral debe calibrarse por caso de uso.
- Limitaciones de contexto o idioma: no aplica a texto; la principal limitación es la dependencia de un preprocesado estricto (alineación a cinco puntos, recorte 112 × 112, normalización a [−1, 1]). Sin este preprocesado, el rendimiento se degrada.
- Restricciones de licencia para uso comercial: la model card indica que los pesos se comparten para demostración académica e investigación, sin licencia formal declarada; no se autoriza explícitamente el uso comercial.
- Caveats para producción: el modelo no incluye detección ni alineación facial; hay que aportarlas externamente. No se documentan tasas de error absolutas ni umbrales recomendados. Es un artefacto académico con 0 descargas y 0 likes, sin validación comunitaria. El uso de reconocimiento facial está sujeto a normativa de protección de datos (RGPD en la UE), que exige base legal, consentimiento y evaluación de impacto.
- Trazabilidad: el checkpoint está vinculado a un artefacto de W&B con SHA-256, lo que facilita la reproducibilidad, pero no garantiza soporte ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hilmau/face-id-iresnet34-arcface
- Repositorio del proyecto (código y preprocesado): https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d
- Resultados del proyecto (pérdidas): https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d/docs/resultados_perdidas.md
- Artefacto de Weights & Biases: https://wandb.ai/watch-wizards/face-recognition/artifacts/model/r34-arcface-afin-s0/v0
- Dataset CASIA-WebFace en Hugging Face: https://huggingface.co/datasets/SaffalPoosh/casia_web_face
