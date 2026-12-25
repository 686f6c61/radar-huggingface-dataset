# jncraton/Qwen3.5-2B-ct2-int8

## Resumen

El modelo `jncraton/Qwen3.5-2B-ct2-int8` es una conversión cuantizada a INT8, en formato CTranslate2 (ct2), de los pesos post-entrenados de Qwen3.5-2B, publicado por el usuario jncraton bajo licencia Apache 2.0. Hereda por tanto la arquitectura, el conocimiento y las capacidades del modelo base de la familia Qwen3.5, desarrollada por Alibaba Qwen Team.

Qwen3.5-2B es un modelo causal multimodal (texto e imagen) de 2.000 millones de parámetros con una longitud de contexto nativa de 262.144 tokens. Combina capas de atención lineal Gated DeltaNet con atención con compuerta (Gated Attention) en un patrón híbrido, lo que reduce el coste computacional respecto a un transformer estándar con contexto equivalente.

La relevancia de esta variante concreta radica en su formato: al estar cuantizado a INT8 con CTranslate2, reduce el tamaño de los pesos a aproximadamente 1,9 GB, permitiendo su despliegue en entornos de inferencia con requisitos de memoria moderados y baja latencia, pensado para prototipado y desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet + Gated Attention |
| Parametros totales | 2B |
| Parametros activos | no disponible (no se indica que sea MoE en la información proporcionada) |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | no disponible (el modelo base declara cobertura de 201 idiomas y dialectos) |
| Licencia | apache-2.0 |
| Formato de pesos | CTranslate2 (ct2); el modelo base en Transformers (safetensors) |

## Arquitectura y entrenamiento

Qwen3.5-2B emplea una arquitectura híbrida con 24 capas y dimensión oculta de 2048. El layout es 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)). Las capas Gated DeltaNet usan atención lineal con 16 cabezas para Q/K y 16 para V (dimensión de cabeza 128), mientras que la Gated Attention emplea 8 cabezas para Q y 2 para KV (dimensión 256) con RoPE de dimensión 64. El token embedding tiene 248.320 entradas (con padding) acoplado a la salida LM, y el FFN tiene dimensión intermedia 6144. El modelo incluye visión por codificador de imagen y ha sido entrenado con multi-token prediction (MTP) multi-paso.

Según la model card del autor, el entrenamiento combina pre-entrenamiento y post-entrenamiento con fusión temprana multimodal y RL a gran escala en entornos multigente. No se dispone de detalles sobre el número de tokens de entrenamiento ni la composición exacta del dataset. Esta variante concreta es una conversión externa de los pesos, no el modelo oficial.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento y etiquetas think.
- Capacidades multimodales de imagen-texto a texto (pipeline `image-text-to-text`).
- Generación y comprensión de código y matemáticas.
- Comprensión visual de imágenes.
- Capacidad multilingüe amplia (el modelo base declara 201 idiomas).
- Soporte de tool calling y de tareas de agentes según la documentación del modelo base.
- Contexto largo de hasta 262.144 tokens.

## Casos de uso

- Prototipado de chatbots conversacionales multimodales: permite integrar texto e imágenes en la misma conversación con un modelo de 2B parámetros sobre hardware modesto.
- Procesado de documentos largos: gracias a sus 262.144 tokens de contexto, puede resumir o extraer información de documentos extensos sin segmentar.
- Análisis de imágenes en pipelines de investigación: clasificación y descripción de imágenes integradas junto a texto.
- Aprendizaje y experimentación: el tamaño reducido y la cuantización INT8 facilitan ejecuciones rápidas en entornos de desarrollo.
- Tareas específicas de fine-tuning a partir de la base Qwen3.5-2B-Base, ya que la model card prevé este uso.
- Evaluación de despliegues en CTranslate2: permiten medir latencia y rendimiento en CPU o GPU con un formato optimizado.
- Generación de respuestas con contexto extenso en aplicaciones de atención al cliente, aprovechando la ventana de contexto nativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para esta variante cuantizada INT8. La model card del autor incluye resultados del modelo base Qwen3.5-2B en modo instruct no-thinking:

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69.6 | 40.2 | 55.3 | 29.7 |
| MMLU-Redux | 84.2 | 64.4 | 69.2 | 48.5 |
| C-Eval | 80.2 | 61.0 | 65.2 | 46.4 |

## Requisitos de hardware

- VRAM estimada: los pesos INT8 ocupan aproximadamente 1,9 GB; con KV cache y overhead de inferencia se recomienda un mínimo de 3-4 GB para contextos moderados, y más para el contexto máximo de 262.144 tokens.
- GPU recomendadas: modelos como NVIDIA RTX 4090, A100 o H100 sobran para este tamaño; la carga cabe incluso en GPU consumer de gama media.
- Despliegue: al estar en CTranslate2, puede ejecutarse con el runtime de CTranslate2 y con llamadas que lo soporten; el modelo base también es compatible con Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput: no disponible (no hay datos publicados para esta cuantización).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jncraton/Qwen3.5-2B-ct2-int8 (este) | 2B | 262.144 | Apache 2.0 | Hugging Face (CTranslate2) |
| Qwen/Qwen3.5-2B-Base | 2B | 262.144 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | 1.7B | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B | 0.8B | 262.144 | Apache 2.0 | Hugging Face |

El modelo base Qwen3.5-2B obtiene 55,3 en MMLU-Pro frente a 40,2 de Qwen3-1.7B y 29,7 de Qwen3.5-0.8B, según los datos de la model card.

## Limitaciones y advertencias

- La cuantización INT8 a CTranslate2 puede degradar ligeramente la precisión respecto a los pesos originales de safetensors.
- El tamaño de 2B limita el rendimiento en tareas de razonamiento complejo comparado con modelos de mayor escala.
- Riesgo de alucinación inherente a los modelos generativos; conviene validar las salidas en producción.
- No hay información específica sobre idiomas ni evaluación de sesgos de esta variante cuantizada.
- Es una conversión comunitaria, no oficial de Qwen; para producción se recomienda validar en el entorno destino.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse el cumplimiento de la licencia del modelo base (enlace en la model card).

## Enlaces

- Hugging Face: https://huggingface.co/jncraton/Qwen3.5-2B-ct2-int8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Qwen Chat: https://chat.qwen.ai
