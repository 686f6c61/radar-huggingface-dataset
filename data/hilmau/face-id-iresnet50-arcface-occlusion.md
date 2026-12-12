# hilmau/face-id-iresnet50-arcface-occlusion

## Resumen

IResNet-50 con cabeza ArcFace es un modelo de verificación facial desarrollado por el autor hilmau (usuario hilelmshalom) como trabajo práctico final del proyecto académico face-id. Resuelve la tarea de comparar dos recortes de cara para determinar si pertenecen a la misma identidad, produciendo embeddings de 512 dimensiones sobre los que se aplica similitud coseno. Su particularidad es que fue entrenado con aumento de oclusión, lo que lo orienta a escenarios donde parte del rostro está cubierto (mascarillas, gafas, manos, etc.).

El modelo se basa en la arquitectura IResNet-50 (una ResNet profunda adaptada al reconocimiento facial) con la función de pérdida ArcFace, un enfoque de metric learning con margen angular ampliamente utilizado en el estado del arte del reconocimiento facial. Se entrenó sobre CASIA-WebFace con semilla 0 y se seleccionó por el menor EER en la partición de validación por identidad de CASIA; las evaluaciones reportadas usan LFW como conjunto de prueba.

Es relevante ahora por dos motivos: por un lado, la oclusión facial es un problema práctico real en sistemas de control de acceso y verificación, y por otro, la publicación de pesos con trazabilidad (SHA-256 y artefacto de W&B) facilita la reproducibilidad académica. El repositorio ocupa 0,2 GB y los pesos se distribuyen en formato PyTorch (`best.pt`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IResNet-50 con cabeza ArcFace |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 112 × 112) |
| Tipos de cuantizacion | no disponible (pesos en precisión original PyTorch) |
| Idiomas soportados | no aplica (modelo de visión, sin componente textual) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`) |
| Dimension del embedding | 512 |
| Entrada | cara RGB alineada a 5 puntos, recorte 112 × 112, píxeles normalizados a [−1, 1] |
| Dataset de entrenamiento | CASIA-WebFace (SaffalPoosh/casia_web_face) |
| Dataset de evaluación | LFW |
| SHA-256 de los pesos | bc91d7364c044570db6375bb18093d62782d9414b1bf7a5ee79e8f3a11a1eb3f |

## Arquitectura y entrenamiento

La red troncal es IResNet-50, una variante de ResNet-50 con bloques residuales preactivados y modulaciones (BN/SE según la configuración del proyecto) adaptada al reconocimiento facial. Sobre el vector de rasgos se aplica una cabeza ArcFace, que añade un margen angular aditivo a la pérdida softmax para forzar una mayor separación entre identidades en el espacio de embeddings. La salida es un vector de 512 dimensiones que se normaliza con L2 y se compara mediante similitud coseno.

El entrenamiento se realizó sobre CASIA-WebFace con semilla 0, con aumento de oclusión (el nombre del artefacto, `r50-arcface-occ-r50-afin-s0`, sugiere oclusión más afinado sobre la misma semilla). La selección del checkpoint se hizo por el menor EER en la partición de validación por identidad de CASIA, y las evaluaciones reportadas usan LFW como conjunto de prueba. La model card no detalla el número de tokens (no aplica), la composición exacta del dataset, ni si hubo etapas de refinamiento adicionales más allá de lo indicado.

## Capacidades

- Verificación facial uno a uno: dado un par de recortes de cara, devuelve un score de similitud coseno a partir de embeddings L2-normalizados de 512 dimensiones.
- Reconocimiento facial uno a muchos (identificación): permite comparar un embedding contra una galería de embeddings registrados.
- Robustez a oclusión parcial: el aumento de oclusión durante el entrenamiento está pensado para mantener el rendimiento cuando parte del rostro está cubierto.
- Extracción de embeddings reutilizables: los vectores de 512 dimensiones pueden indexarse en bases vectoriales para búsqueda por similitud.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo thinking, visión general (solo caras), audio ni generación de texto.

## Casos de uso

- Control de acceso con oclusión parcial: en entornos donde el usuario lleva mascarilla o gafas, el modelo compara el recorte de cara contra el embedding registrado del empleado; el aumento de oclusión del entrenamiento está diseñado específicamente para este escenario.
- Verificación de identidad en aplicaciones móviles: el modelo recibe recortes de 112 × 112 alineados a 5 puntos, un tamaño manejable para inferencia en dispositivo o en servidor, y devuelve un score coseno que se compara contra un umbral configurable.
- Deduplicación de registros fotográficos: extraer embeddings de una base de retratos y agrupar por similitud coseno para detectar duplicados o identidades repetidas.
- Autenticación en kioscos o tornos: el modelo puede integrarse en un pipeline de captura, alineación a 5 puntos y verificación contra una galería local, con la ventaja de que los pesos ocupan solo 0,2 GB.
- Búsqueda en galerías de personas: indexar embeddings de 512 dimensiones en una base vectorial (FAISS, Milvus) para búsqueda por similitud en aplicaciones de investigación o forense con las cautelas legales correspondientes.
- Evaluación comparativa de pérdidas en investigación: el proyecto face-id publica resultados de pérdidas en `docs/resultados_perdidas.md`, de modo que el modelo sirve como baseline reproducible para comparar ArcFace frente a otras funciones de pérdida en condiciones de oclusión.
- Prototipos académicos de verificación facial: al estar los pesos publicados con SHA-256 y artefacto de W&B, es adecuado para reproducir experimentos y auditar el pipeline de entrenamiento.

## Benchmarks y rendimiento

La model card indica que las evaluaciones reportadas usan LFW como conjunto de prueba y que la selección del checkpoint se hizo por el menor EER en la partición de validación por identidad de CASIA, pero no incluye cifras numéricas de accuracy, EER ni de otros benchmarks en la información disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 0,2 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer con al menos 2 GB de VRAM en precisión FP32.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 3060, RTX 4090, A100 y H100; para inferencia en lote de embeddings, una RTX 4090 o A100 ofrece mayor throughput.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas, dado el tamaño reducido del checkpoint (0,2 GB).
- Opciones de despliegue: PyTorch nativo cargando `best.pt` con `faceid.train.models.load_backbone`; exportación a ONNX o TorchScript para servir con ONNX Runtime o Triton; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Embedding | Dataset de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hilmau/face-id-iresnet50-arcface-occlusion | IResNet-50 + ArcFace | 512 | CASIA-WebFace | no disponible | Pesos en HF (`best.pt`) |
| InsightFace (buffalo_l, ArcFace R50) | ResNet-50 + ArcFace | 512 | MS1M / Glint360K (según variante) | MIT (código) / uso no comercial en algunos pesos | Pesos en Model Zoo de InsightFace |
| Facenet-PyTorch (InceptionResnetV1) | Inception-ResNet-v1 | 512 / 128 | VGGFace2 / CASIA-WebFace | MIT | Pesos en PyTorch Hub y HF |
| Arc2Face / otros ArcFace R50 | ResNet-50 + ArcFace | 512 | MS1MV2 / MS1MV3 | variable | Pesos en HF |

La comparativa se limita a arquitecturas y disponibilidad; no se dispone de cifras de rendimiento comparables para este modelo concreto en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: la model card indica que los pesos se comparten para demostración académica e investigación, pero no declara una licencia formal; antes de un uso comercial debe contactarse con el autor.
- Sesgos demográficos: entrenado únicamente sobre CASIA-WebFace, un dataset con distribución demográfica limitada; el rendimiento puede degradarse en grupos subrepresentados.
- Riesgo de falsos positivos y negativos: como todo sistema de verificación biométrica, requiere calibración de umbral y evaluación sobre datos propios antes de producción.
- Dependencia del preprocesado: exige caras alineadas a 5 puntos y recortes de 112 × 112 con normalización [−1, 1]; un pipeline de alineación distinto puede degradar el rendimiento.
- Oclusión: aunque se entrenó con aumento de oclusión, no se documentan métricas específicas de rendimiento bajo oclusión en la información disponible.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe usarse para tareas de NLP.
- Trazabilidad limitada: solo se publica el checkpoint final; no se detallan hiperparámetros completos, composición exacta del dataset ni curvas de entrenamiento más allá del artefacto de W&B.
- Consideraciones legales y éticas: el reconocimiento facial está sujeto a regulación específica (RGPD, AI Act en la UE); su uso requiere base legal, evaluación de impacto y consentimiento según el contexto.

## Enlaces

- Hugging Face: https://huggingface.co/hilmau/face-id-iresnet50-arcface-occlusion
- Código y preprocesado del proyecto: https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d
- Resultados de pérdidas del proyecto: https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d/docs/resultados_perdidas.md
- Artefacto de W&B: https://wandb.ai/watch-wizards/face-recognition/artifacts/model/r50-arcface-occ-r50-afin-s0/v0
- Dataset CASIA-WebFace en Hugging Face: https://huggingface.co/datasets/SaffalPoosh/casia_web_face
