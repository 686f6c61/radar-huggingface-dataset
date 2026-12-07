# cominder/iwin-base-patch4-window7-224

## Resumen

Iwin Transformer (variante base, entrenada en ImageNet-1K a 224×224) es un transformer de visión jerárquico desarrollado por Simin Huo y Ning Li (organización Cominder) que elimina por completo los embeddings posicionales. El modelo se presenta en el paper arXiv:2507.18405 y este checkpoint concreto corresponde a la configuración base con parches de 4×4 y ventanas de atención de 7×7 sobre entradas de 224 píxeles.

El problema que aborda es la dependencia de los embeddings posicionales (absolutos o relativos) en los vision transformers jerárquicos, que limita la generalización a resoluciones distintas de la de entrenamiento y complica el diseño arquitectónico. Iwin propone un esquema de ventanas intercaladas que codifica la información espacial de forma implícita en el propio mecanismo de atención, manteniendo una estructura piramidal con mapas de características a varias escalas.

Con 91,2 millones de parámetros, licencia MIT y un peso de repositorio de 0,7 GB, es un modelo de clasificación de imágenes de tamaño medio, pensado para tareas de visión por computador donde se requiera un backbone jerárquico sin sesgo posicional explícito. Su relevancia actual radica en la novedad arquitectónica y en la licencia permisiva, aunque su adopción es todavía muy limitada (37 descargas en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Iwin Transformer, vision transformer jerárquico con ventanas intercaladas y sin embeddings posicionales |
| Parametros totales | 91.241.576 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224×224) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precisión original) |
| Idiomas soportados | no aplica (clasificación de imágenes; sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | image-classification |
| Dataset de entrenamiento | ImageNet-1K |
| Tamaño de parche / ventana | patch 4, window 7 |
| Resolución de entrada | 224×224 |
| Requiere código remoto | sí (`trust_remote_code=True`) |
| Repositorio | 0,7 GB |

## Arquitectura y entrenamiento

Iwin Transformer es un transformer de visión jerárquico que construye representaciones multiescala, al estilo de Swin, pero sustituye el esquema de ventanas desplazadas y los embeddings posicionales relativos por un mecanismo de ventanas intercaladas. La idea central es que la información de posición se recupera a través de la propia estructura de atención intercalada, de modo que el modelo no necesita parámetros dedicados a codificar coordenadas espaciales. Esto debería facilitar la transferencia a resoluciones de entrada distintas de la de preentrenamiento, aunque la model card no documenta experimentos específicos de generalización a resolución variable.

En cuanto al entrenamiento, el checkpoint se ha entrenado para clasificación sobre ImageNet-1K, con parches de 4×4 y ventanas de atención de 7×7 sobre imágenes de 224×224. La model card no detalla el número de tokens vistos, la composición exacta del dataset más allá de ImageNet-1K, ni si se aplicaron etapas de ajuste fino adicionales. Tampoco se documentan innovaciones de inferencia como decodificación especulativa, atención lineal o destilación. El código de entrenamiento y evaluación está publicado en el repositorio de GitHub del autor.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K.
- Extracción de características visuales jerárquicas multiescala (backbone potencial para detección y segmentación, aunque no se documenta fine-tuning en esas tareas).
- Funcionamiento sin embeddings posicionales, lo que en principio reduce la dependencia de la resolución de entrenamiento.
- Integración con la API de Transformers mediante `AutoImageProcessor` y `AutoModelForImageClassification` con código remoto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación automática de imágenes en pipelines de catalogación: el modelo asigna una de las 1.000 clases de ImageNet-1K a cada imagen, útil para etiquetado preliminar de grandes volúmenes de fotos en sistemas de gestión documental o archivos digitales.
- Backbone para fine-tuning en dominios específicos: al ser un transformer jerárquico de 91 M de parámetros con licencia MIT, se puede reentrenar la cabeza de clasificación sobre datasets propios (medicina, industria, agricultura) partiendo de los pesos preentrenados.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes subidas por usuarios para detectar categorías problemáticas antes de un análisis más profundo con modelos mayores.
- Extracción de características para búsqueda visual por similitud: los mapas de características multiescala sirven como embeddings para indexar imágenes y recuperar vecinos cercanos en un motor de búsqueda visual.
- Prototipado e investigación en arquitecturas sin embeddings posicionales: útil como baseline reproducible para comparar con Swin, DeiT o ConvNeXt en experimentos académicos sobre sesgos posicionales.
- Preetiquetado en anotación de datasets: generar etiquetas automáticas sobre ImageNet-1K para acelerar la revisión humana en proyectos de curación de datos.
- Despliegue en entornos con recursos moderados: con 91 M de parámetros y pesos de 0,7 GB, cabe en GPUs de consumo para inferencia por lotes de imágenes a 224×224.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 | 83,5 | Dato reportado en la model card para esta variante base |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, transferencia a detección o segmentación, robustness) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,4-0,5 GB solo para pesos, más activaciones; en la práctica menos de 2 GB para lotes pequeños a 224×224.
- VRAM estimada en FP16/BF16: alrededor de 0,2 GB para pesos; inferior a 1,5 GB con activaciones para lotes moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Para inferencia a gran escala, A100/H100 permiten lotes grandes.
- Cabe holgadamente en GPU de consumo: sí, en GTX 1650 (4 GB), RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; exportación a ONNX o TorchScript no documentada; no hay pesos GGUF publicados para llama.cpp ni integración verificada con vLLM o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño (91 M de parámetros) se espera un throughput alto en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iwin Transformer base (este) | 91,2 M | Imagen 224×224 | ImageNet-1K top-1: 83,5 | MIT | Hugging Face, requiere código remoto |
| Swin Transformer base (referencia de la misma categoría) | ~88 M | Imagen 224×224 | no disponible en esta ficha | MIT | Integrado en Transformers |
| DeiT base | ~86 M | Imagen 224×224 | no disponible en esta ficha | Apache 2.0 | Integrado en Transformers |
| ConvNeXt base | ~89 M | Imagen 224×224 | no disponible en esta ficha | MIT | Integrado en Transformers |

No se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación numérica de rendimiento no puede completarse. La diferencia principal de Iwin frente a Swin y DeiT es la ausencia de embeddings posicionales y el esquema de ventanas intercaladas; frente a ConvNeXt, la naturaleza puramente atencional del backbone.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente en ImageNet-1K: las 1.000 clases limitan su uso directo a ese vocabulario; cualquier otra taxonomía requiere fine-tuning.
- Riesgo de sesgos heredados de ImageNet-1K: desequilibrios demográficos, geográficos y de representación de categorías presentes en el dataset original.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de distribución o ambiguas; no hay calibración documentada.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe evaluarse como tal.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- No está integrado en el núcleo de Transformers, por lo que la API puede cambiar y no se beneficia de las optimizaciones estándar de la librería.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ), lo que limita el despliegue en CPU o en hardware muy restringido sin trabajo adicional.
- Licencia MIT: permisiva para uso comercial, pero sin garantías ni soporte del autor.
- Adopción muy baja (37 descargas, 0 likes): escasa validación independiente de los resultados reportados.
- No se documentan experimentos de robustez, generalización a otras resoluciones ni transferencia a detección o segmentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cominder/iwin-base-patch4-window7-224
- Paper: https://arxiv.org/abs/2507.18405
- Colección de checkpoints Iwin Transformer: https://huggingface.co/collections/cominder/iwin-transformer
- Código de entrenamiento y evaluación: https://github.com/Cominder/Iwin-Transformer
- Dataset de entrenamiento: https://huggingface.co/datasets/imagenet-1k
