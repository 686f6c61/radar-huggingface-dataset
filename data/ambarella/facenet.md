# Ambarella/Facenet

## Resumen

FaceNet es un modelo de aprendizaje métrico profundo para reconocimiento y verificación facial. Proyecta una imagen de rostro en un espacio de embeddings compacto en el que la distancia entre vectores corresponde directamente a la similitud entre caras. El modelo original se presentó en el artículo "FaceNet: A Unified Embedding for Face Recognition and Clustering" (2015), y esta versión concreta publicada por Ambarella emplea un backbone MobileNetV1 como extractor de características.

La versión de Ambarella está orientada a reconocimiento facial en tiempo real sobre hardware de borde, con implementaciones precompiladas y optimizadas para sus chips de procesamiento de imagen y visión (N1-655, X7, CV7, CV72 y CV75). El modelo procesa entradas de resolución 3x160x160 y se distributed como ficheros binarios específicos para cada plataforma mediante el SDK Cooper (versiones 3.0.0 y Cooper Foundry 3.0).

Su relevancia actual reside en que demuestra la exportación de un modelo clásico de reconocimiento facial a NPUs de borde, con ficheros optimizados por dispositivo, lo que permite escenarios de identificación y control de acceso sin depender de servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV1 como backbone de FaceNet (metric learning) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | Amba_optimized (compresión propietaria para NPU; no especificada) |
| Idiomas soportados | no disponible (modelo de reconocimiento facial, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ficheros binarios propietarios (.bin) para NPU; librería pytorch declarada |

## Arquitectura y entrenamiento

FaceNet es un framework de aprendizaje métrico que entrena una red neuronal para embeber imágenes de caras en un espacio euclídeo de baja dimensión. Las distancias entre embeddings representan la similitud facial: caras de la misma identidad quedan próximas y caras de distintas identidades, separadas. El entrenamiento clásico de FaceNet utiliza una función de pérdida de tripletas con minería de tripletas, sobre datasets de millones de identidades. La versión publicada aquí sustituye el backbone original por MobileNetV1, una CNN ligera basada en convoluciones separables en profundidad, pensada para inferencia en dispositivos con recursos limitados.

No se especifican en la información disponible los datos de entrenamiento, número de tokens (no aplica al ser visión), composición del dataset ni si hubo fases de RLHF/DPO. Las entradas que produce el modelo corresponden a imágenes de resolución 3x160x160. Ambarella distribuye además ficheros binarios específicos compilados y optimizados mediante su SDK Cooper, lo que indica una adaptación para ejecución en NPU de sus familias de SoC.

## Capacidades

- Extracción de embeddings faciales para reconocimiento y verificación de identidad.
- Cálculo de similitud facial mediante distancias en el espacio de embeddings.
- Clasificación y agrupamiento (clustering) de rostros.
- Verificación uno-a-uno y reconocimiento uno-a-muchos.
- Inferencia en tiempo real sobre hardware embebido y de borde (devices Ambarella N1-655, X7, CV7, CV72, CV75).
- Procesamiento de entrada a resolución 3x160x160.
- No soporta generación de texto, código, matemáticas, tool calling, agentes ni capacidades multilingües al no ser un modelo de lenguaje.

## Casos de uso

- Control de acceso en dispositivos de borde: el modelo extrae el embedding de las caras capturadas por la cámara del dispositivo y las compara con una base local de identidades registradas, sin depender de servicios en la nube. Es adecuado porque está diseñado para NPU de bajo consumo.
- Autenticación biométrica en dispositivos móviles o empotrados: FaceNet permite verificar la identidad del usuario en el momento del desbloqueo calculando la distancia entre el embedding de la captura y el almacenado previamente.
- Sistemas de videovigilancia con identificación en tiempo real: el modelo procesa fotogramas en streaming sobre NPUs Ambarella y agrupa o empareja rostros frente a una galería conocida.
- Agrupación de imágenes por identidad en archivos fotográficos: usando los embeddings generados, se pueden clusterizar grandes colecciones de imágenes y organizarlas automáticamente por personas.
- Verificación de identidad en procesos de registro: comparar la imagen de un documento de identidad con una captura en directo para confirmar que corresponden a la misma persona.
- Detección de presencia autorizada en entornos industriales o de retail: integración en cámaras con chip Ambarella para contar o autorizar el paso de personas a zonas restringidas.
- Análisis de flujos de personas: uso de embeddings para deduplicar o contar visitantes únicos en un espacio sin identificar personalmente, mediante clustering de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en NPU Ambarella: los ficheros optimizados están preparados para los SoC N1-655, X7, CV7, CV72 y CV75.
- El backbone MobileNetV1 y la resolución 3x160x160 indican un modelo ligero apto para hardware de borde de bajo consumo; no se especifica VRAM porque las variantes distribuidas son binarias para NPU.
- Versión PyTorch: puede ejecutarse en GPU o CPU convencionales, pero no se publican requisitos concretos de VRAM.
- No se especifican tasas de latencia ni throughput.
- El SDK Cooper 3.0.0 y Cooper Foundry 3.0 son las herramientas indicadas para desplegar estos binarios optimizados.

## Comparativa con modelos similares

| Modelo | Backbone | Uso principal | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ambarella/Facenet (esta ficha) | MobileNetV1 | Reconocimiento facial en NPU Ambarella | no disponible | Hugging Face (27 descargas) |
| FaceNet original (Schroff et al., 2015) | Inception / CNN profunda | Reconocimiento facial | no especificada en la información | Paper y código público de referencia |
| facenet-pytorch (bubbliiiing) | MobileNetV1 / otros | Implementación de referencia | no especificada en la información | GitHub |

No se dispone de más modelos comparables fiables en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no se puede confirmar la posibilidad de uso comercial. Debe verificarse antes de desplegar en producción.
- El modelo se distribuye como binarios optimizados para NPUs concretas de Ambarella; su uso fuera de esos SoC requiere la versión PyTorch y no está garantizado el rendimiento ni la compatibilidad.
- Es un modelo de visión diseñado exclusivamente para reconocimiento facial; no sirve para tareas de generación de texto, razonamiento ni procesamiento de lenguaje.
- No se han publicado benchmarks ni métricas de precisión en la información disponible, por lo que no es posible evaluar su rendimiento frente a otros modelos de reconocimiento facial.
- Los datos de entrenamiento y las características del dataset no están documentados, lo que dificulta analizar sesgos o cobertura demográfica del modelo.
- Los modelos de reconocimiento facial pueden presentar sesgos de precisión entre distintos grupos demográficos, condiciones de iluminación, ángulos y calidad de imagen; deben validarse en el dominio concreto de uso.
- El uso de reconocimiento facial está sujeto a normativa de protección de datos (por ejemplo, RGPD en la Unión Europea) y exige base legal y consentimiento cuando corresponda.
- La resolución de entrada es fija a 3x160x160; imágenes de mayor tamaño deben reescalarse, lo que puede afectar a la precisión.
- El tamaño del repositorio es 0.0 GB y el número de descargas es muy bajo, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ambarella/Facenet
- Artículo original FaceNet: https://arxiv.org/abs/1503.03832
- Implementación de referencia FaceNet MobileNetV1: https://github.com/bubbliiiing/facenet-pytorch
- Pesos originales FaceNet MobileNetV1: https://pan.baidu.com/s/1K20hyxU_UgSej1eZWih0Ag (código de extracción: anv6)
- Fichero optimizado N1-655: https://huggingface.co/Ambarella/Facenet/blob/main/n1-655_facenet_mobilenet_amba_optimized.bin
- Fichero optimizado X7: https://huggingface.co/Ambarella/Facenet/blob/main/x7_facenet_mobilenet_amba_optimized.bin
- Fichero optimizado CV7: https://huggingface.co/Ambarella/Facenet/blob/main/cv7_facenet_mobilenet_amba_optimized.bin
- Fichero optimizado CV72: https://huggingface.co/Ambarella/Facenet/blob/main/cv72_facenet_mobilenet_amba_optimized.bin
- Fichero optimizado CV75: https://huggingface.co/Ambarella/Facenet/blob/main/cv75_facenet_mobilenet_amba_optimized.bin
