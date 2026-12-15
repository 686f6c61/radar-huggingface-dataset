# alphaedge-ai/gemma-3-1b-it-ben-32768

## Resumen

`alphaedge-ai/gemma-3-1b-it-ben-32768` es una variante podada (trimmed) de `google/gemma-3-1b-it` optimizada para bengalí mediante la reducción del vocabulario del tokenizador de 262.144 a 32.768 tokens. El autor, alphaedge-ai, aplica la técnica de trimming descrita por Loïck Bourdois y colaboradores en el blog de Hugging Face, eliminando los tokens poco frecuentes en bengalí y conservando los relevantes para ese idioma. El resultado es un modelo un 26,43 % más pequeño en número de parámetros (735.644.800 frente a 999.885.952) y con una huella de memoria notablemente reducida, lo que facilita su despliegue en entornos con recursos limitados.

El modelo mantiene la arquitectura `gemma3_text` del original (transformer decoder-only con atención por ventanas deslizantes y contexto largo) y se distribuye en formato safetensors con pesos en precisión completa o cuantizable. Al estar especializado en bengalí, su rendimiento en otros idiomas puede degradarse significativamente, ya que los tokens no bengalíes fueron eliminados del vocabulario. La licencia es Gemma Terms of Use, heredada del modelo base de Google, y el modelo no está afiliado ni respaldado por Google.

La relevancia de esta ficha radica en que muestra una estrategia práctica de compresión de vocabulario para modelos pequeños orientados a idiomas de bajos recursos, reduciendo el coste de inferencia sin reentrenar el modelo desde cero. Es una opción interesante para desarrolladores que necesiten desplegar un modelo de 1B en hardware modesto con foco exclusivo en bengalí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`) |
| Parametros totales | 735.644.800 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no especificada) |
| Idiomas soportados | Bengalí (`bn`) |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de Gemma 3, un transformer decoder-only con mecanismos de atención local y global por ventanas deslizantes, diseñado para manejar contextos largos con un coste computacional reducido. El modelo base `google/gemma-3-1b-it` fue entrenado por el equipo de Gemma (Google) con datos multilingües y ajustado con instrucciones (instruction tuning), tal como se describe en el informe técnico arXiv:2503.19786.

La modificación de alphaedge-ai consiste en una poda del vocabulario (trimming) guiada por frecuencia de tokens en bengalí. Se utilizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens del vocabulario original son relevantes en bengalí y eliminar el resto. El vocabulario se reduce de 262.144 a 32.768 tokens (una reducción del 87,50 %), lo que elimina 264.241.152 parámetros de la matriz de embeddings y de la capa de salida, reduciendo el tamaño total del modelo en un 26,43 %. No se especifica si hubo un proceso de reajuste fino posterior al trimming ni detalles sobre el número de tokens de entrenamiento adicionales.

## Capacidades

- Generación de texto en bengalí con formato conversacional (chat template aplicado con `apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredadas del ajuste de instrucciones del modelo base Gemma 3 1B.
- Generación de código y matemáticas básicas, aunque limitadas por el tamaño de 1B parámetros y por la poda del vocabulario (los tokens de código y símbolos matemáticos no bengalíes pueden haber sido eliminados).
- Capacidad multilingüe muy restringida: solo bengalí está garantizado; otros idiomas pueden fallar por ausencia de tokens.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido (thinking mode) en la información proporcionada.
- No se documenta soporte de visión, audio ni otras modalidades.

## Casos de uso

- Atención al cliente en bengalí: el modelo puede gestionar conversaciones multi-turno en bengalí con un coste de memoria reducido, adecuado para despliegues en servidores modestos o en el borde (edge) donde el modelo original de 1B no cabría con holgura.
- Generación de contenido editorial en bengalí: redacción de resúmenes, artículos o descripciones de productos en bengalí, aprovechando la reducción de vocabulario para acelerar la inferencia en GPUs consumer.
- Chatbots educativos para hablantes de bengalí: asistencia en tareas escolares o explicaciones de conceptos en bengalí, con la ventaja de un modelo de 735M parámetros que puede ejecutarse en una RTX 3060 o incluso en CPU con cuantización.
- Traducción asistida bengalí-inglés en pipelines ligeros: aunque el vocabulario está orientado al bengalí, el modelo puede usarse como componente de traducción en entornos con restricciones de memoria, siempre que se valide la calidad en inglés.
- Prototipado rápido de aplicaciones NLP en bengalí: investigadores que necesiten iterar sobre prompts y evaluar comportamiento conversacional sin cargar el modelo completo de 1B, gracias al menor tamaño del repositorio (1,5 GB).
- Despliegue en dispositivos con memoria limitada: integración en aplicaciones móviles o embebidas mediante llama.cpp u Ollama (si se generan pesos GGUF a partir de los safetensors), donde el ahorro del 26,43 % en parámetros es crítico.
- Filtrado y clasificación de texto bengalí: uso del modelo para tareas de moderación o etiquetado en bengalí, aprovechando su ventana de contexto (no documentada) y su bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en fp16/bf16 (735M parámetros × 2 bytes), y alrededor de 0,8 GB en cuantización de 8 bits o 0,4 GB en 4 bits (estimación basada en el número de parámetros; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16, como RTX 3050, RTX 3060, GTX 1660; para cuantización 4 bits, GPUs integradas o incluso CPU con suficiente RAM.
- Cabe en GPU consumer: sí, en la mayoría de GPUs consumer modernas (RTX 3060, RTX 4060, RTX 4090) y en GPUs de portátil con 4 GB o más.
- Opciones de despliegue: transformers (safetensors), text-generation-inference (endpoints_compatible según tags), y potencialmente llama.cpp u Ollama si se convierten los pesos a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-ben-32768` | 735.644.800 | No disponible | Bengalí | Gemma Terms of Use | Hugging Face (39 descargas) |
| `google/gemma-3-1b-it` | 999.885.952 | No disponible en esta ficha | Multilingüe | Gemma Terms of Use | Hugging Face (oficial) |
| `google/gemma-3-1b-it` (trimming a otros idiomas) | Variable según idioma | No disponible | Según idioma objetivo | Gemma Terms of Use | Hugging Face (comunidad) |

La comparativa se limita al modelo base original y a otras variantes de trimming de la comunidad, ya que no se dispone de datos de benchmarks ni de modelos directamente comparables en la información proporcionada. La principal diferencia frente al original es el tamaño (26,43 % menor) y la especialización en bengalí, a costa de perder capacidades multilingües.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Gemma 3 1B, no evaluados específicamente en bengalí en la información disponible.
- Riesgo de alucinación: presente, como en cualquier modelo de 1B parámetros; la poda del vocabulario puede aumentar errores en contextos no bengalíes.
- Limitaciones de idioma: el modelo está optimizado exclusivamente para bengalí; su rendimiento en otros idiomas puede ser muy pobre o nulo debido a la eliminación de tokens no bengalíes del vocabulario.
- Restricciones de licencia: uso comercial permitido bajo los Gemma Terms of Use, que incluyen obligaciones de atribución y restricciones de uso (prohibición de usos dañinos, requisitos de cumplimiento). El modelo no está afiliado ni respaldado por Google.
- Caveats para producción: no se han publicado benchmarks ni evaluaciones de calidad; la reducción de vocabulario puede afectar a la tokenización de texto mixto bengalí-inglés; no se proporcionan pesos cuantizados listos para usar; el número de descargas (39) y likes (0) sugiere una adopción muy limitada y poca validación comunitaria.
- Longitud de contexto no documentada en la información proporcionada; no asumir el contexto largo de Gemma 3 sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-ben-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introducción a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe técnico Gemma 3 (arXiv): https://arxiv.org/abs/2503.19786
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
