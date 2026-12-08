# cominder/iwin-base-patch4-window7-224-22k

## Resumen

Iwin Transformer (variante base, preentrenada en ImageNet-22K a 224×224) es un transformer de visión jerárquico desarrollado por Simin Huo y Ning Li, publicado en el repositorio de Hugging Face bajo la organización `cominder`. Su principal innovación es que prescinde de los embeddings de posición absolutos o relativos tradicionales, sustituyéndolos por un esquema de ventanas intercaladas que codifica la información espacial de forma implícita en la propia arquitectura. El modelo resuelve el problema de la clasificación de imágenes genérica, sirviendo como base de preentrenamiento para tareas posteriores de visión por computador.

Con 112,6 millones de parámetros y un tamaño de repositorio de 0,9 GB en formato safetensors, se sitúa en la misma liga que ViT-Base o Swin-Base. La ventana de atención es de 7×7 con parches de 4×4 sobre entradas de 224×224 píxeles, y el preentrenamiento se realizó sobre ImageNet-22K, lo que le otorga una representación más rica que los modelos entrenados solo en ImageNet-1K. Es relevante ahora porque propone una alternativa sin embeddings posicionales a las arquitecturas jerárquicas dominantes (Swin, ConvNeXt) y porque su licencia MIT facilita el uso comercial sin restricciones.

El checkpoint está pensado como punto de partida para fine-tuning en tareas downstream (clasificación con pocas clases, detección, segmentación) más que como clasificador listo para producción, ya que su cabecera está configurada para las 21.843 clases de ImageNet-22K. La integración en `transformers` requiere `trust_remote_code=True` al no formar parte aún de la librería principal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Iwin Transformer (vision transformer jerárquico con ventanas intercaladas, sin embeddings de posición) |
| Parámetros totales | 112.603.601 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen 224×224 píxeles, parche 4×4, ventana 7×7) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no aplica (modelo de visión; no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Iwin Transformer es un transformer de visión jerárquico que elimina los embeddings de posición convencionales mediante un mecanismo de ventanas intercaladas (*interleaved windows*). En lugar de añadir sesgos posicionales aprendidos o relativos, la información espacial se preserva alternando la orientación y el desplazamiento de las ventanas de atención entre bloques consecutivos, de modo que la atención local cubre progresivamente vecindades distintas sin necesidad de codificar coordenadas explícitas. La configuración base emplea parches de 4×4 y ventanas de atención de 7×7 sobre resoluciones de 224×224, con una jerarquía de etapas que reduce la resolución espacial y aumenta el número de canales, al estilo de Swin.

El preentrenamiento se realizó sobre ImageNet-22K (aproximadamente 14 millones de imágenes y 21.843 clases), y este checkpoint corresponde a la resolución de 224×224. La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset más allá de ImageNet-22K, ni si se aplicaron técnicas de regularización como stochastic depth o mixup; tampoco se documenta el uso de RLHF/DPO, algo esperable al tratarse de un modelo puramente de visión supervisado. La innovación técnica destacable es la supresión de los embeddings de posición, que reduce el número de parámetros y evita la interpolación posicional al cambiar la resolución de entrada, un problema habitual en ViT al hacer fine-tuning a resoluciones distintas.

## Capacidades

- Clasificación de imágenes genérica: el modelo emite logits sobre las 21.843 clases de ImageNet-22K; la cabecera puede reemplazarse para fine-tuning en dominios específicos.
- Extracción de características visuales: los estados ocultos de las etapas intermedias sirven como backbone para detección, segmentación y tareas densas.
- Representaciones jerárquicas multiescala: la estructura por etapas permite obtener mapas de características a varias resoluciones, útil para tareas que requieren localización.
- Independencia de la resolución: al no usar embeddings de posición, el modelo es más robusto a cambios en el tamaño de entrada que los ViT clásicos, aunque este checkpoint está entrenado a 224×224.
- Sin soporte de tool calling, function calling ni agentes: es un modelo de visión puro, no genera texto ni razona de forma multi-paso.
- Sin capacidades multilingües ni de audio: la entrada es exclusivamente imagen.
- Sin modo *thinking* ni decodificación autoregresiva: la inferencia es un único forward pass.

## Casos de uso

- Fine-tuning para clasificación de imágenes de dominio específico: se sustituye la cabecera de 21.843 clases por una de N clases y se reentrena sobre el dataset propio (por ejemplo, defectos en línea de fabricación), aprovechando el preentrenamiento en ImageNet-22K para converger con menos datos etiquetados.
- Backbone en pipelines de detección de objetos: las características jerárquicas de las distintas etapas se conectan a cabeceras tipo FPN para localizar objetos en imágenes de vigilancia o inspección industrial.
- Segmentación semántica en imágenes médicas o de teledetección: los mapas multiescala permiten reconstruir máscaras a resolución completa mediante decodificadores ligeros, con la ventaja de que el modelo no impone una rejilla posicional fija.
- Etiquetado automático y curación de datasets: se usa el modelo preentrenado en 22K clases para preetiquetar grandes volúmenes de imágenes y reducir el coste de anotación manual antes de entrenar un clasificador especializado.
- Búsqueda visual por similitud: los embeddings globales (CLS token o pooling de la última etapa) sirven para indexar un catálogo de imágenes y recuperar visualmente similares en un motor de búsqueda interna.
- Moderación de contenido visual: clasificación de imágenes en categorías de riesgo mediante fine-tuning con un conjunto etiquetado reducido, desplegable en CPU o GPU modesta por el tamaño contenido del modelo.
- Investigación en arquitecturas sin embeddings posicionales: como referencia reproducible para comparar con Swin o ViT en experimentos de ablación, dado que el código de entrenamiento y evaluación es público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de exactitud top-1/top-5 en ImageNet-1K ni comparaciones numéricas con otros modelos; solo referencia el paper arXiv:2507.18405, cuyos resultados no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB para los pesos (112,6 M de parámetros × 4 bytes), más activaciones de una sola imagen a 224×224, que rondan unos cientos de MB; en la práctica cabe en cualquier GPU con 2 GB o más.
- VRAM estimada en fp16/bf16: alrededor de 0,23 GB para los pesos; el cuello de botella pasa a ser el batch y las activaciones, no el modelo.
- GPU recomendadas: para entrenamiento o fine-tuning, A100 (40/80 GB), H100 o RTX 4090 (24 GB) permiten batches grandes; para inferencia, cualquier GPU consumer desde una GTX 1650 (4 GB) en adelante es suficiente.
- Cabe en GPU consumer: sí, en todas las GPU modernas con al menos 4 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: `transformers` con `AutoModelForImageClassification` y `trust_remote_code=True`; exportación a ONNX o TorchScript para servir con ONNX Runtime o Triton; no hay soporte documentado en llama.cpp u Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño y la resolución de entrada, se espera un throughput alto en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iwin Transformer base (este) | 112,6 M | 224×224, parche 4, ventana 7 | ImageNet-22K | MIT | Hugging Face (`cominder`) |
| ViT-Base/16 | ~86 M | 224×224, parche 16 | ImageNet-21K o 1K | Apache 2.0 (según checkpoint) | Hugging Face, integrado en `transformers` |
| Swin Transformer Base | ~88 M | 224×224, parche 4, ventana 7 | ImageNet-22K | MIT | Hugging Face, integrado en `transformers` |
| ConvNeXt Base | ~89 M | 224×224 | ImageNet-22K | MIT | Hugging Face, integrado en `transformers` |

La comparación cuantitativa de rendimiento no está disponible: la información proporcionada no incluye exactitud top-1 en ImageNet-1K para Iwin, por lo que no es posible contrastar numéricamente con ViT, Swin o ConvNeXt. La diferencia estructural principal es la ausencia de embeddings de posición en Iwin frente a los sesgos posicionales relativos de Swin y los embeddings absolutos de ViT. Iwin requiere `trust_remote_code=True`, mientras que los tres alternativos están integrados en el núcleo de `transformers`.

## Limitaciones y advertencias

- No es un clasificador listo para uso directo: la cabecera está entrenada para 21.843 clases de ImageNet-22K; para cualquier aplicación real hay que hacer fine-tuning con una cabecera nueva.
- Requiere `trust_remote_code=True`: el modelo ejecuta código personalizado del autor, lo que implica revisar el código antes de desplegarlo en entornos de producción o con datos sensibles.
- Sesgos desconocidos: la model card no documenta análisis de sesgo; al entrenarse sobre ImageNet-22K, hereda los sesgos de representación de ese dataset (predominio de categorías occidentales, desequilibrios de clase y de contexto geográfico).
- Riesgo de alucinación trasladado al dominio visual: el modelo puede asignar con alta confianza una clase incorrecta ante imágenes fuera de distribución; no se documentan calibración ni temperaturas recomendadas.
- Limitaciones de resolución: el checkpoint está entrenado a 224×224; aunque la arquitectura sin embeddings de posición facilita otros tamaños, no se garantiza el rendimiento fuera de esa resolución sin fine-tuning.
- Sin documentación de cuantización: no hay pesos GGUF ni recetas de cuantización publicadas; el despliegue en entornos de muy bajos recursos requiere exportación propia.
- Licencia MIT: permite uso comercial y modificación sin restricciones, pero obliga a conservar el aviso de copyright y la licencia; conviene verificar la licencia del dataset ImageNet-22K si se redistribuyen derivados.
- Madurez limitada: 40 descargas y 0 likes en el momento de la consulta, y ausencia de benchmarks publicados en la información disponible; tratarlo como modelo de investigación más que como componente validado en producción.
- Idiomas no aplicables: al ser un modelo de visión, no procesa texto; cualquier requisito multilingüe debe resolverse en un sistema externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cominder/iwin-base-patch4-window7-224-22k
- Colección de checkpoints Iwin Transformer: https://huggingface.co/collections/cominder/iwin-transformer
- Paper (arXiv:2507.18405): https://arxiv.org/abs/2507.18405
- Repositorio de código de entrenamiento y evaluación: https://github.com/Cominder/Iwin-Transformer
