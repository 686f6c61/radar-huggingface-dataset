# codingFriends/multilingual-e5-small-coreml

## Resumen

`codingFriends/multilingual-e5-small-coreml` es una conversión a Core ML del modelo de embeddings de frases `intfloat/multilingual-e5-small`, publicada por el usuario codingFriends para su uso en la aplicación macOS Synpose. No se trata de un modelo nuevo ni de un fine-tuning: es el mismo encoder de la familia E5, empaquetado en formato `mlprogram` compilado para ejecutarse en Apple Silicon, con pesos en FP16 y un tamaño de repositorio de 0,3 GB.

El modelo original de Microsoft (intfloat) es un transformer encoder de tipo BERT pequeño, con 384 dimensiones de embedding y una ventana fija de 512 tokens. Su función es producir representaciones vectoriales densas para búsqueda semántica, recuperación de información y clustering de textos, con soporte multilingüe. La conversión mantiene la licencia MIT del original y expone una interfaz mínima: `input_ids` y `attention_mask` de entrada, y un único tensor `embedding` de salida.

Su relevancia es acotada pero práctica: permite ejecutar un embedder multilingüe en el Neural Engine de macOS 15 sin dependencias de Python ni de frameworks de inferencia pesados, lo que simplifica el despliegue de recuperación semántica local en aplicaciones de escritorio. Al tener cero descargas y un solo like, es un artefacto de nicho orientado a un caso de uso concreto, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT pequeño (modelo base `intfloat/multilingual-e5-small`) |
| Parametros totales | no disponible (el modelo base E5-small ronda los 118 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (forma de entrada fija `[1, 512]`) |
| Tipos de cuantizacion | FP16 (pesos del `mlprogram`); no se documentan otras variantes |
| Idiomas soportados | no disponibles en la model card; el modelo base E5 es multilingüe |
| Licencia | MIT |
| Formato de pesos | Core ML `mlprogram` compilado (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del `multilingual-e5-small` de intfloat: un encoder transformer bidireccional de tamaño pequeño que genera embeddings de 384 dimensiones. El pooling aplicado en la conversión es la media de los vectores de token bajo la máscara de atención, que es el pooling estándar de E5. La salida no está normalizada, por lo que el consumidor debe aplicar normalización L2 si va a usar similitud coseno.

La conversión a Core ML se realizó con el script `scripts/export_embedder_coreml.py` del repositorio Synpose, partiendo de la revisión `614241f622f53c4eeff9890bdc4f31cfecc418b3` del modelo original. El resultado es un `mlprogram` en FP16 que se ejecuta casi por completo en el Neural Engine de macOS 15. No se aporta información sobre el entrenamiento original (número de tokens, composición del corpus, uso de RLHF) más allá de lo que documenta la model card del modelo base, que no se incluye en la información proporcionada.

Una particularidad operativa importante: los prefijos de E5 (`query: ` para consultas y `passage: ` para textos) no se añaden automáticamente, sino que debe hacerlo el integrador antes de tokenizar. Omitirlos degrada la calidad de los embeddings.

## Capacidades

- Generación de embeddings de frases de 384 dimensiones para búsqueda semántica y recuperación densa.
- Similitud semántica entre pares de textos y detección de duplicados.
- Clustering y clasificación no supervisada de documentos a partir de sus vectores.
- Soporte multilingüe heredado del modelo base E5 (la model card de la conversión no detalla la lista de idiomas).
- Ejecución en el Neural Engine de Apple Silicon mediante Core ML, con entrada de máscara de atención para manejar texto con padding.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un encoder de embeddings.
- No incluye modo de razonamiento ni decodificación especulativa.

## Casos de uso

- Búsqueda semántica local en aplicaciones macOS: indexar documentos del usuario y recuperar los pasajes más relevantes con similitud coseno, aprovechando que el modelo corre en el Neural Engine sin servidor.
- Deduplicación de contenido en una app de notas: generar embeddings de cada nota y agrupar las que superan un umbral de similitud para sugerir fusiones.
- Clasificación de tickets o correos por temática: calcular el embedding de cada mensaje y asignarlo al centroide más cercano de un conjunto de categorías previamente etiquetado.
- Recomendación de artículos o recursos: comparar el embedding de la consulta del usuario con el de un catálogo de elementos y ordenar por afinidad semántica.
- Detección de similitud entre lenguajes en un pipeline multilingüe: emparejar textos en distintos idiomas (por ejemplo, una consulta en castellano con documentación en inglés) usando el espacio compartido de E5.
- Filtrado previo en un sistema RAG de escritorio: recuperar los fragmentos candidatos con este embedder ligero y reservar un modelo mayor solo para la generación, reduciendo el coste computacional.
- Agrupación de reseñas o feedback: generar embeddings de comentarios y aplicar clustering para descubrir temas recurrentes sin etiquetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la conversión no incluye métricas de recuperación (MTEB, BEIR) ni comparaciones con el modelo original; solo describe la interfaz de entrada/salida y el hecho de que se ejecuta casi por completo en el Neural Engine.

## Requisitos de hardware

- Diseñado para Apple Silicon con macOS 15; requiere el runtime de Core ML y el Neural Engine para el rendimiento previsto.
- El repositorio ocupa 0,3 GB, coherente con un encoder pequeño en FP16; la huella en memoria es reducida en comparación con modelos generativos.
- No está pensado para GPU NVIDIA ni para despliegue en servidores x86 convencionales; el formato `mlprogram` no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Entrada fija de `[1, 512]` en int32: no admite batching dinámico ni secuencias más largas sin reexportar el modelo.
- No se documentan latencias ni throughput concretos; al ejecutarse en el Neural Engine, la latencia esperada es de milisegundos por texto en equipos Apple Silicon, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `codingFriends/multilingual-e5-small-coreml` | no disponible (base E5-small) | 512 tokens | Core ML `mlprogram` FP16 | MIT | Hugging Face, 0 descargas |
| `intfloat/multilingual-e5-small` (original) | no disponible en la informacion | 512 tokens | safetensors / PyTorch | MIT | Hugging Face, ampliamente usado |
| `intfloat/multilingual-e5-base` | no disponible en la informacion | 512 tokens | safetensors / PyTorch | MIT | Hugging Face |

La comparación se limita al modelo base y a su variante `base`, ya que no se dispone de datos de benchmarks ni de otros conversores Core ML en la información proporcionada. La diferencia principal frente al original es el formato de despliegue (Core ML frente a PyTorch/safetensors) y la pérdida de flexibilidad (entrada fija, sin batching dinámico).

## Limitaciones y advertencias

- Es un encoder de embeddings, no un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- La ventana está fijada a 512 tokens con forma `[1, 512]`; textos más largos deben truncarse y los más cortos rellenarse con máscara a 0.
- Los prefijos `query: ` y `passage: ` deben añadirse manualmente; su omisión reduce la calidad de la recuperación.
- La salida no está normalizada; hay que aplicar normalización L2 antes de usar similitud coseno.
- Solo funciona en el ecosistema Apple (macOS 15, Core ML, Neural Engine); no es portable a otros runtimes.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática en la model card de la conversión; se heredan los del modelo base E5, que no se detallan en la información disponible.
- La licencia MIT permite uso comercial, pero conviene verificar los términos del modelo base original antes de redistribuir.
- El repositorio tiene cero descargas y un solo like: es un artefacto de nicho sin validación comunitaria documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codingFriends/multilingual-e5-small-coreml
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Revisión del modelo base usada en la conversión: `614241f622f53c4eeff9890bdc4f31cfecc418b3`
- Script de conversión: `scripts/export_embedder_coreml.py` en el repositorio Synpose (no se proporciona URL)
- Aplicación Synpose: no disponible
