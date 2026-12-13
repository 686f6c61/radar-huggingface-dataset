# ajinkyapatil60/turtleid-student-onnx

## Resumen

Chelonid-ID es un modelo de visión por computador destilado y empaquetado en ONNX, orientado a la identificación de tortugas y galápagos de agua dulce de la India en contextos de conservación y triaje de delitos contra la fauna. Lo desarrolla el usuario ajinkyapatil60 y se distribuye con licencia MIT. Su función no es generar texto ni razonar, sino producir embeddings de imagen normalizados que permiten comparar una foto con una galería de referencia y asignarla a una de 30 especies.

La arquitectura parte de un backbone DINOv2-with-registers-small (22 M de parámetros, token CLS de 384 dimensiones) sobre el que se añade una cabeza de proyección de destilación 384 → 1024 (GELU) → 2048, dividida en dos embeddings L2-normalizados de 1024 dimensiones: uno alineado con BioCLIP 2.5 ViT-H/14 y otro alineado con DINOv2-with-registers-large. Es, por tanto, un alumno destilado de dos profesores de mayor tamaño, pensado para ejecutarse en el navegador mediante onnxruntime-web.

Su relevancia actual reside en el despliegue: el repositorio ocupa 0,6 GB pero los pesos ONNX van de 23 MB (INT8 dinámico) a 88 MB (FP32), lo que permite inferencia local en el cliente sin backend, algo útil en campo, con conectividad limitada y para personal no técnico que necesita triaje rápido de especímenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (DINOv2-with-registers-small) con cabeza de proyeccion de destilacion 384 → 1024 (GELU) → 2048 |
| Parametros totales | 22 M (backbone); la cabeza de proyeccion no se cuantifica en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | INT8 dinamico (~23 MB), FP16 (~44 MB), FP32 (~88 MB) |
| Idiomas soportados | no disponible (modelo de vision, sin entrada ni salida de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (tres variantes: int8, fp16, fp32); bundle JSON auxiliar con galeria de referencia, base de 30 especies y matriz MorphKey de 12 caracteres |
| Dimension de embedding | 2 x 1024 (bioclip_emb y dino_emb), L2-normalizados |
| Backbone base | facebook/dinov2-with-registers-small |
| Profesores de destilacion | imageomics/bioclip-2.5-vith14 y facebook/dinov2-with-registers-large |
| Tamano del repositorio | 0,6 GB |
| Runtime objetivo | onnxruntime-web (navegador) |

## Arquitectura y entrenamiento

El modelo es un estudiante de destilación con backbone DINOv2-with-registers-small, un transformer de visión de 22 M de parámetros que produce un token CLS de 384 dimensiones. Sobre ese vector se aplica una cabeza de proyección 384 → 1024 con activación GELU y una expansión posterior a 2048, que se parte en dos ramas de 1024 dimensiones cada una, ambas L2-normalizadas. La primera rama (bioclip_emb) se alinea con el espacio de embeddings de BioCLIP 2.5 ViT-H/14, un modelo especializado en imágenes biológicas; la segunda (dino_emb) se alinea con DINOv2-with-registers-large. Esta doble alineación permite que un único estudiante pequeño herede simultáneamente la semántica biológica de BioCLIP y la representación visual general de DINOv2.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (no aplicable en un modelo de visión) ni la función de pérdida exacta de destilación. La model card menciona un "Stack v2" del que forma parte el bundle JSON, que incluye una galería de referencia en float16, una base de datos de 30 especies y una matriz MorphKey de 12 caracteres, lo que sugiere un pipeline de identificación que combina similitud de embeddings con rasgos morfológicos estructurados. No se detalla el mecanismo de entrenamiento más allá de la alineación a los profesores.

## Capacidades

- Extracción de embeddings de imagen: genera dos vectores de 1024 dimensiones (bioclip_emb y dino_emb) a partir de una imagen de entrada.
- Identificación de especies de quelonios: comparación contra una galería de referencia de 30 especies incluidas en el bundle.
- Recuperación por similitud: los embeddings L2-normalizados permiten búsqueda por producto escalar o distancia coseno en la galería.
- Triaje morfológico asistido: la matriz MorphKey de 12 caracteres del bundle aporta rasgos estructurados complementarios a la similitud visual.
- Inferencia en navegador: ejecutable con onnxruntime-web, sin backend ni GPU dedicada.
- Despliegue en campo: el tamaño reducido (23 MB en INT8) facilita su uso en dispositivos con conectividad limitada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto; es exclusivamente un modelo de visión.
- Capacidades multilingües: no aplica, no procesa texto.

## Casos de uso

- Triaje de especímenes en campo: un guarda forestal fotografía un quelonio con el móvil y la app web ejecuta el modelo ONNX en local para obtener una lista de especies candidatas, sin necesidad de conexión ni de enviar imágenes a un servidor.
- Apoyo a investigaciones de delitos contra la fauna: la identificación rápida de especies protegidas a partir de fotos incautadas permite priorizar casos y documentar la especie antes de la intervención de expertos.
- Inventario y monitorización de poblaciones: procesamiento por lotes de imágenes de cámaras trampa o transectos para agrupar avistamientos por especie mediante similitud de embeddings.
- Aplicación educativa de campo: herramienta web para estudiantes y voluntarios que necesitan una primera identificación visual de tortugas y galápagos de agua dulce de la India.
- Verificación cruzada con rasgos morfológicos: combinación del embedding visual con la matriz MorphKey de 12 caracteres para descartar confusiones entre especies morfológicamente próximas.
- Filtrado previo en pipelines de conservación: uso como primera etapa de un sistema mayor que solo envía a revisión humana o a modelos mayores las imágenes con baja confianza o ambigüedad entre especies.
- Despliegue en entornos sin GPU: al ejecutarse en onnxruntime-web con pesos de 23 MB, puede integrarse en portales de ciencia ciudadana para clasificación inmediata en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall, top-1/top-5 ni comparaciones cuantitativas con los profesores BioCLIP 2.5 ViT-H/14 o DINOv2-with-registers-large.

## Requisitos de hardware

- VRAM: no aplica en el escenario objetivo (navegador); en servidor, el modelo INT8 de 23 MB cabe holgadamente en cualquier GPU, incluso integradas.
- GPU recomendadas: no se requieren; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) o incluso CPU es suficiente para un modelo de 22 M de parámetros.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU y en el navegador.
- Opciones de despliegue: onnxruntime-web (objetivo principal), ONNX Runtime en Python/C++ para servidor, y potencialmente otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del dispositivo, del tamaño de entrada y de la variante (INT8, FP16 o FP32).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chelonid-ID student ONNX (este modelo) | 22 M (backbone) | no aplica | Embeddings de imagen para identificacion de quelonios | MIT | ONNX en HF, 23-88 MB |
| facebook/dinov2-with-registers-small | 22 M | no aplica | Embeddings visuales generales | no disponible en la informacion | HF |
| imageomics/bioclip-2.5-vith14 | no disponible en la informacion | no aplica | Embeddings biologicos (profesor) | no disponible en la informacion | HF |
| facebook/dinov2-with-registers-large | no disponible en la informacion | no aplica | Embeddings visuales generales (profesor) | no disponible en la informacion | HF |

La comparación relevante es con sus propios profesores: el estudiante sacrifica tamaño (22 M frente a ViT-H/14 y ViT-L) a cambio de ejecutarse en navegador, pero no hay datos públicos que cuantifiquen esa pérdida de rendimiento.

## Limitaciones y advertencias

- Ámbito geográfico y taxonómico restringido: cubre 30 especies de tortugas y galápagos de agua dulce de la India; no es un identificador general de quelonios ni de otras faunas.
- Sin métricas publicadas: no hay benchmarks que permitan estimar la precisión real ni la degradación frente a los profesores; no debe usarse como única fuente en decisiones de conservación o legales.
- Riesgo de error en especies morfológicamente próximas: la similitud de embeddings puede confundir taxones similares, especialmente con imágenes de baja calidad, juveniles o ángulos atípicos.
- Dependencia de la galería de referencia: el rendimiento está acotado por la calidad y cobertura de la galería float16 y de la base de 30 especies incluidas en el bundle.
- Sin capacidades de texto: no procesa lenguaje natural, no genera explicaciones y no soporta tool calling ni agentes.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las licencias de los modelos profesores y de los datos de entrenamiento originales, no detalladas en la información disponible.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación independiente por la comunidad.
- No disponible información sobre sesgos del dataset ni sobre representatividad de las imágenes de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajinkyapatil60/turtleid-student-onnx
- Backbone: https://huggingface.co/facebook/dinov2-with-registers-small
- Profesor BioCLIP 2.5: https://huggingface.co/imageomics/bioclip-2.5-vith14
- Profesor DINOv2 large: https://huggingface.co/facebook/dinov2-with-registers-large
- onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
