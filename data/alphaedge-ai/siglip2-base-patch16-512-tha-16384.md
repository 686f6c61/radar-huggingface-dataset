# alphaedge-ai/siglip2-base-patch16-512-tha-16384

## Resumen

`siglip2-base-patch16-512-tha-16384` es una versión podada (*trimmed*) del codificador visión-lenguaje `google/siglip2-base-patch16-512`, publicada por el usuario `alphaedge-ai`. El modelo aplica una reducción de vocabulario específica para tailandés (`th`), pasando de 256.000 a 16.384 tokens, lo que reduce el número de parámetros un 48,97% (de 375.823.874 a 191.798.786) y el tamaño en disco a 0,8 GB. La tarea declarada es clasificación de imágenes zero-shot y similitud texto-imagen mediante `sentence-transformers`.

La relevancia de esta versión radica en el ahorro de memoria y almacenamiento para despliegues centrados en tailandés, manteniendo la arquitectura SigLIP 2 del modelo original. El procedimiento de poda se documenta en el blog de Hugging Face sobre *trimming* y se apoya en un conjunto de minería de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Al eliminar tokens poco frecuentes en tailandés, el modelo pierde cobertura multilingüe y queda optimizado exclusivamente para ese idioma.

El modelo se distribuye bajo licencia Apache 2.0 en formato `safetensors` y con integración en las librerías `transformers` y `sentence-transformers`. No es un modelo generativo: produce embeddings de imagen y texto para tareas de recuperación, clasificación y similitud multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje basado en transformer, patch size 16, resolución 512) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings; ventana de texto limitada por el tokenizador, no especificada en la información) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | tailandés (`th`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del codificador `google/siglip2-base-patch16-512`, un transformer de dos torres (imagen y texto) entrenado con objetivos de contraste y mejoras de comprensión semántica, localización y características densas descritas en el paper arXiv:2502.14786. La modificación respecto al original consiste en una poda de vocabulario: se seleccionan 16.384 tokens relevantes para tailandés y se recortan las filas correspondientes de la matriz de embeddings del torre de texto, reduciendo el vocabulario un 93,60% y los parámetros un 48,97%.

El proceso de selección de tokens se realizó mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, siguiendo el método de *trimming* documentado en el blog de Hugging Face. No se indica en la información disponible si hubo reentrenamiento adicional tras la poda, ni detalles sobre datos de preentrenamiento, RLHF o DPO del modelo base. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia poda de vocabulario.

## Capacidades

- Clasificación de imágenes zero-shot: asigna etiquetas candidatas en tailandés a una imagen dada y devuelve puntuaciones de probabilidad.
- Similitud texto-imagen: genera embeddings alineados para imágenes y textos, permitiendo búsqueda y recuperación multimodal.
- Codificación de imágenes en embeddings vectoriales mediante `SentenceTransformer.encode`.
- Codificación de textos en tailandés en el mismo espacio semántico que las imágenes.
- Soporte de pipeline `zero-shot-image-classification` en `transformers`.
- Integración con `sentence-transformers` para cálculo de similitudes por coseno.
- Capacidad multilingüe limitada: solo tailandés; el resto de idiomas puede degradarse por la poda de tokens.
- No dispone de generación de texto, razonamiento, tool calling, agentes ni modos de pensamiento.

## Casos de uso

- Clasificación automática de imágenes en catálogos tailandeses: el modelo permite etiquetar productos o contenidos con categorías en tailandés sin necesidad de entrenamiento supervisado, usando el pipeline zero-shot con etiquetas candidatas.
- Búsqueda multimodal en aplicaciones en tailandés: se generan embeddings de imágenes y consultas textuales para recuperar imágenes relevantes por similitud coseno, con un modelo de 0,8 GB apto para despliegues ligeros.
- Moderación de contenido visual con etiquetas personalizadas: permite definir categorías en tailandés (por ejemplo, tipos de contenido) y clasificar imágenes nuevas sin reentrenar.
- Organización de archivos fotográficos: agrupación y etiquetado semiautomático de imágenes mediante similitud texto-imagen, útil en herramientas de gestión documental en tailandés.
- Sistemas de recomendación visual: cálculo de similitud entre descripciones de producto en tailandés e imágenes para ranking de resultados.
- Filtrado de datasets de visión: clasificación zero-shot para depurar o anotar grandes volúmenes de imágenes con etiquetas en tailandés antes de entrenar otros modelos.
- Integración en pipelines de accesibilidad: descripción y clasificación de imágenes para interfaces en tailandés, aprovechando el menor consumo de memoria frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo podado "debería comportarse de forma similar al original" con 16.384 tokens, pero no aporta métricas cuantitativas de evaluación (por ejemplo, Recall@K, precisión zero-shot o comparativas con el modelo base).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 0,8 GB en safetensors (191,8 M de parámetros); en FP32 rondaría 0,8 GB de pesos, y en FP16/BF16 aproximadamente 0,4 GB, más overhead de activaciones y del codificador de imagen.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y servidores de inferencia compatibles con modelos de embeddings; no se documentan variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-tha-16384 | 191.798.786 | 16.384 | tailandés | Apache 2.0 | zero-shot image classification / embeddings |
| google/siglip2-base-patch16-512 | 375.823.874 | 256.000 | multilingüe | Apache 2.0 | zero-shot image classification / embeddings |
| Otros modelos SigLIP 2 podados | no disponible | no disponible | según poda | Apache 2.0 | zero-shot image classification / embeddings |

La comparativa principal es frente al modelo base: esta versión reduce parámetros un 48,97% y vocabulario un 93,60%, a cambio de perder cobertura multilingüe y quedar restringida al tailandés. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está optimizado exclusivamente para tailandés; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens no frecuentes en tailandés.
- No se han publicado benchmarks que confirmen que el rendimiento se mantiene respecto al modelo original tras la poda.
- Riesgo de alucinación en clasificación: al ser un modelo de similitud, puede asignar etiquetas incorrectas cuando las categorías candidatas no se corresponden con el contenido visual.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia.
- No es un modelo generativo: no produce texto libre, por lo que no sirve para tareas de generación, razonamiento o agentes.
- La información sobre cuantizaciones, latencia y contexto textual no está disponible; conviene validar el comportamiento en producción antes de adoptarlo.
- El modelo fue creado y actualizado en fechas posteriores a 2026 según los metadatos del Hub; verificar la vigencia de la información antes de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-tha-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Imagen de estadísticas del modelo: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/siglip2-base-patch16-512-16384.png
