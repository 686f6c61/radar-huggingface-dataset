# lajithomas/food-router-modernbert

## Resumen

food-router-modernbert es un modelo de clasificación de texto obtenido por ajuste fino (fine-tuning) de ModernBERT-large, publicado por el usuario lajithomas en Hugging Face. El modelo base, unsloth/ModernBERT-large, es una variante del ModernBERT de Answer.AI y LightOn, una arquitectura encoder-only que moderniza BERT con atención rotatoria (RoPE), activaciones GeGLU, normalización previa y ventanas de atención local combinadas con atención global. El ajuste fino se realizó con la librería Unsloth, que según la model card permite entrenar aproximadamente el doble de rápido.

El modelo tiene 395.835.396 parámetros y está orientado a la tarea de clasificación de texto, con la etiqueta "food-router" en su nombre, lo que sugiere un uso como enrutador o clasificador dentro de un dominio de alimentación o gastronomía, aunque la model card no documenta las etiquetas ni el conjunto de datos de entrenamiento. Su relevancia práctica reside en que ofrece un encoder compacto y eficiente para tareas de clasificación con contexto largo, con licencia Apache 2.0 y pesos en safetensors.

No obstante, la información publicada es mínima: la model card es una plantilla genérica de Unsloth sin métricas, sin descripción del dataset y sin ejemplos de uso. El modelo registra cero descargas y cero "likes" en el momento de la consulta, y está etiquetado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ModernBERT) |
| Parametros totales | 395.835.396 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ModernBERT-large soporta hasta 8192 tokens en el modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT-large, un transformer encoder-only que sustituye la codificación posicional absoluta de BERT por embeddings posicionales rotatorios (RoPE), emplea activaciones GeGLU en lugar de GeLU, usa pre-normalización y combina capas de atención local con capas de atención global para manejar secuencias largas de forma eficiente. El modelo base fue preentrenado por Answer.AI y LightOn sobre un corpus de billones de tokens, con una mezcla de datos web, código y texto científico.

El ajuste fino lo realizó lajithomas partiendo de unsloth/ModernBERT-large mediante la librería Unsloth, que aplica optimizaciones de memoria y velocidad en el entrenamiento. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, las etiquetas de clasificación ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un encoder de clasificación). Tampoco se documenta ninguna innovación técnica adicional más allá de las propias del modelo base.

## Capacidades

- Clasificación de texto: tarea principal declarada en el pipeline del modelo (text-classification), orientada a asignar una categoría a una entrada de texto.
- Enrutamiento o categorización dentro de un dominio específico (por el nombre "food-router"), presumiblemente para decidir la ruta o categoría de una consulta relacionada con alimentación.
- Procesamiento de secuencias largas: hereda la ventana de contexto extendida de ModernBERT-large (hasta 8192 tokens en el modelo base), adecuada para clasificar documentos extensos.
- Inferencia eficiente: al ser un encoder de ~396 millones de parámetros, es más ligero que los modelos generativos de tamaño comparable.
- Compatibilidad con text-generation-inference y text-embeddings-inference según las etiquetas del repositorio.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio.
- Capacidad multilingüe: no disponible; el modelo está etiquetado solo para inglés.

## Casos de uso

- Clasificación de consultas en un asistente culinario: el modelo puede etiquetar una consulta entrante (receta, ingrediente, técnica, restaurante) y enrutarla al módulo correspondiente, aprovechando su naturaleza de clasificador especializado.
- Enrutamiento en un chatbot de alimentación: dado un mensaje del usuario, asignar una categoría para decidir qué flujo de conversación activar, con baja latencia por el tamaño compacto del encoder.
- Moderación o filtrado de contenido gastronómico: clasificar reseñas o comentarios en categorías predefinidas antes de su publicación.
- Etiquetado de catálogos de recetas: procesar descripciones largas de recetas y asignarles categorías (tipo de plato, dieta, dificultad) gracias al contexto extendido del modelo base.
- Análisis de reseñas de restaurantes: clasificar automáticamente opiniones en temáticas (servicio, comida, precio) para agregar métricas de satisfacción.
- Preprocesado en pipelines de búsqueda: usar las representaciones del encoder para clasificar documentos antes de indexarlos o recuperarlos.
- Clasificación de tickets de soporte en empresas de reparto o restauración: enrutar incidencias a los equipos adecuados según su contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB de pesos (395,8 M de parámetros × 4 bytes), más memoria para activaciones y batch.
- VRAM estimada en fp16/bf16: alrededor de 0,8 GB de pesos, holgadamente dentro de cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; también funciona en CPU para cargas moderadas.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2-4 GB de VRAM según el tamaño de batch.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y text-embeddings-inference según las etiquetas; también es viable exportarlo a ONNX o cuantizarlo para CPU.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de ~396 M de parámetros, se espera una latencia baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lajithomas/food-router-modernbert | 395,8 M | no disponible (base: 8192) | Clasificación de texto | Apache 2.0 | Hugging Face |
| unsloth/ModernBERT-large (base) | ~395 M | 8192 | Encoder general (MLM, embeddings) | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-large | ~395 M | 8192 | Encoder general | Apache 2.0 | Hugging Face |
| google-bert/bert-large-uncased | ~340 M | 512 | Encoder general | Apache 2.0 | Hugging Face |

La comparación con el modelo base y con BERT-large es la más directa: food-router-modernbert es un ajuste fino de ModernBERT-large y conserva su tamaño y licencia, mientras que BERT-large ofrece un contexto mucho menor (512 tokens). No se dispone de datos de rendimiento del ajuste fino que permitan compararlo empíricamente con alternativas.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, las etiquetas de salida ni las métricas de evaluación, por lo que no es posible verificar su calidad ni su comportamiento real.
- Riesgo de alucinación y de clasificaciones erróneas fuera de la distribución de entrenamiento, especialmente si se usa en dominios distintos al previsto ("food-router").
- El modelo está etiquetado únicamente para inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos conocidos: no disponibles; al derivar de un modelo preentrenado en datos web, puede heredar sesgos de ese corpus.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene conservar los avisos de licencia y atribución correspondientes.
- El repositorio tiene cero descargas y cero "likes", sin validación por parte de la comunidad; no se recomienda su uso en producción sin una evaluación propia.
- No se especifica la longitud de contexto efectiva del ajuste fino; aunque el modelo base soporta 8192 tokens, el ajuste podría haberse realizado con secuencias más cortas.
- La etiqueta "text-generation-inference" en el repositorio es engañosa para un encoder de clasificación y puede inducir a error en el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lajithomas/food-router-modernbert
- Modelo base: https://huggingface.co/unsloth/ModernBERT-large
- ModernBERT original (Answer.AI): https://huggingface.co/answerdotai/ModernBERT-large
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
