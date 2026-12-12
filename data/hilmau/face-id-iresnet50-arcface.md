# hilmau/face-id-iresnet50-arcface

## Resumen

IResNet-50 con cabecera ArcFace es un modelo de verificación y reconocimiento facial desarrollado por el usuario hilmau (repositorio `hilelmshalom/face-id`) como trabajo práctico final de un proyecto académico de identificación facial. El modelo parte de una arquitectura IResNet-50 (una ResNet con mejoras específicas para reconocimiento facial) y se entrena con la función de pérdida ArcFace sobre el conjunto de datos CASIA-WebFace, con semilla 0 y selección del checkpoint por el menor EER en la partición de validación por identidad.

El modelo no genera texto ni es un modelo de lenguaje: es un extractor de embeddings faciales. Recibe caras RGB alineadas a cinco puntos en recortes de 112 × 112 píxeles con normalización a [−1, 1] y produce vectores de 512 dimensiones. La verificación de pares se realiza aplicando normalización L2 y similitud coseno entre embeddings.

Es relevante como referencia reproducible de un pipeline completo de reconocimiento facial (entrenamiento, validación por identidad, evaluación en LFW y publicación de pesos con trazabilidad SHA-256 y artefacto de W&B), aunque su alcance es estrictamente académico y de investigación, y su licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IResNet-50 con cabecera ArcFace |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`) |
| Dimension de embedding | 512 |
| Resolucion de entrada | 112 × 112, caras RGB alineadas a 5 puntos, normalizadas a [−1, 1] |
| Dataset de entrenamiento | CASIA-WebFace (entrenamiento y validación) |
| Dataset de evaluación | LFW (conjunto de prueba reportado) |
| SHA-256 de los pesos | `197672977c27d2dc2e97dec8d9bbdf19cb119dfe13854b3301bac0c9dc412e78` |
| Tamano del repo | 0.2 GB |

## Arquitectura y entrenamiento

La arquitectura es una IResNet-50, una variante de ResNet-50 adaptada al reconocimiento facial (con modificaciones en los bloques residuales habituales en esta familia de modelos). Sobre el backbone se aplica una cabecera ArcFace, que introduce un margen angular en la función de pérdida softmax para mejorar la separabilidad entre identidades en el espacio de embeddings. La salida es un vector de 512 dimensiones por cara.

El entrenamiento se realizó sobre CASIA-WebFace con semilla 0. La selección de checkpoint se hizo por el menor EER en una partición de validación por identidad de CASIA, lo que evita fuga de identidades entre entrenamiento y validación. Las evaluaciones reportadas usan LFW como conjunto de prueba. El modelo se publica con trazabilidad completa: el archivo coincide con el artefacto de W&B `watch-wizards/face-recognition/r50-arcface-afin-s0:v0` y se documenta su SHA-256. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo aumentos de datos o técnicas adicionales de regularización.

## Capacidades

- Extracción de embeddings faciales de 512 dimensiones a partir de recortes de 112 × 112 alineados a cinco puntos.
- Verificación facial 1:1 mediante normalización L2 y similitud coseno entre embeddings.
- Reconocimiento facial 1:N por comparación contra una galería de embeddings (implícito en el uso de embeddings normalizados).
- Entrenamiento con margen angular (ArcFace), orientado a discriminar identidades cercanas.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo thinking, visión general (solo caras), audio ni otras modalidades.

## Casos de uso

- Control de acceso biométrico: comparar el embedding de la cara capturada en el momento con el enrollment del usuario y aplicar un umbral de similitud coseno para conceder o denegar acceso. Adecuado por su embedding compacto de 512 dimensiones y su entrenamiento con margen angular.
- Verificación de identidad en onboarding remoto: comparar una selfie con la foto del documento de identidad, usando la alineación a cinco puntos y la normalización a [−1, 1] para estandarizar la entrada.
- Deduplicación de registros con foto: detectar identidades duplicadas en bases de datos de clientes o empleados calculando la similitud coseno entre todos los pares de embeddings.
- Búsqueda en galerías de imágenes: indexar embeddings normalizados y recuperar las caras más similares a una consulta mediante búsqueda por similitud vectorial (por ejemplo, FAISS).
- Prototipado académico y reproducción de experimentos: servir como baseline reproducible para comparar pérdidas (ArcFace frente a otras) y pipelines de alineación en investigación de reconocimiento facial.
- Etiquetado asistido de datasets faciales: proponer identidades candidatas para imágenes no etiquetadas y que un humano valide los pares por encima de un umbral.
- Detección de suplantación en auditorías internas: revisar pares de imágenes sospechosas comparando embeddings y marcando coincidencias por encima del umbral configurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que LFW se usó como conjunto de prueba en las evaluaciones reportadas y enlaza a `docs/resultados_perdidas.md` del repositorio, pero no se incluyen cifras numéricas (accuracy, EER, TAR@FAR) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repo (0.2 GB) y una IResNet-50, la inferencia en FP32 requiere del orden de 1-2 GB de VRAM, incluyendo overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060 o superior es suficiente para inferencia por lotes.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas (GTX 1650 en adelante).
- Opciones de despliegue: PyTorch nativo cargando `best.pt` con `faceid.train.models.load_backbone`; exportación a ONNX o TorchScript no documentada en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Embedding | Dataset de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hilmau/face-id-iresnet50-arcface | IResNet-50 + ArcFace | 512 | CASIA-WebFace | no disponible | Hugging Face (0 descargas) |
| InsightFace (buffalo_l, ArcFace) | Varias (ResNet, MobileFaceNet) + ArcFace | 512 | MS1M, Glint360K y otros | MIT (código), pesos con condiciones | GitHub, pip |
| FaceNet | Inception-ResNet-v1 | 128 | VGGFace2, MS-Celeb-1M | MIT (implementaciones) | TensorFlow, varias reimplementaciones |
| Arc2Face / modelos de la familia ArcFace | ResNet + ArcFace | 512 | MS-Celeb-1M | variable | Hugging Face |

La comparativa es orientativa: no se dispone de cifras de rendimiento de este modelo para comparar con las alternativas, y las licencias de los pesos de referencia varían según la distribución.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; contactar con el autor antes de cualquier despliegue en producción.
- Modelo académico con 0 descargas y 0 likes: sin validación externa ni mantenimiento conocido.
- Sesgos potenciales: CASIA-WebFace tiene una distribución demográfica limitada; el rendimiento puede degradarse en grupos subrepresentados (edad, etnia, iluminación, accesorios).
- Riesgo de falsos positivos y negativos: no se documentan umbrales recomendados ni curvas ROC/DET en la información disponible.
- Dependencia del preprocesado: requiere alineación a cinco puntos y recortes de 112 × 112; un pipeline de detección/alineación distinto al del entrenamiento puede degradar la precisión.
- Sin soporte de caras no alineadas, perfiles extremos, oclusiones severas o imágenes de baja resolución.
- Consideraciones legales y éticas: el reconocimiento facial está regulado en varias jurisdicciones (RGPD, AI Act); su uso requiere base legal, consentimiento y evaluaciones de impacto.
- No es un modelo de lenguaje: no admite prompts, tool calling ni generación de texto; cualquier uso en esos contextos es inadecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hilmau/face-id-iresnet50-arcface
- Repositorio del proyecto (código y preprocesado): https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d
- Resultados del proyecto (pérdidas): https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d/docs/resultados_perdidas.md
- Artefacto de W&B: https://wandb.ai/watch-wizards/face-recognition/artifacts/model/r50-arcface-afin-s0/v0
- Dataset CASIA-WebFace en Hugging Face: https://huggingface.co/datasets/SaffalPoosh/casia_web_face
