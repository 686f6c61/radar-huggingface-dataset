# jncraton/Qwen3.5-4B-ct2-int8

## Resumen

Qwen3.5-4B-ct2-int8 es una cuantizacion a int8 realizada por jncraton del modelo Qwen3.5-4B, un modelo multimodal de tipo imagen-a-texto desarrollado por Alibaba Qwen. El modelo original combina un codificador de vision con un modelo de lenguaje causal de 4.000 millones de parametros, disenado para tareas de razonamiento, generacion de codigo, comprension visual y agentes.

El modelo base emplea una arquitectura hibrida eficiente que combina Gated Delta Networks (atencion lineal) con atencion de tipo Gated Attention y capas Feed Forward, con una longitud de contexto nativa de 262.144 tokens extensible hasta 1.010.000. La variante publicada por jncraton pesa 4,2 GB en el repositorio y esta orientada a despliegue en formatos de cuantizacion int8 mediante la libreria transformers y el formato CT2 (CTranslate2).

La relevancia de esta ficha radica en que permite evaluar una variant cuantizada de un modelo multimodal de 4B con contexto extremadamente largo (262K-1M tokens) y licencia permisiva Apache 2.0, accesible mediante Transformers, vLLM, SGLang y KTransformers, lo que facilita su integracion en pipelines de produccion con requisitos moderados de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de vision; hibrida: Gated DeltaNet + Gated Attention + FFN |
| Parametros totales | 4B |
| Parametros activos | no disponible (no se indica que sea MoE en esta variante) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | int8 (CTranslate2 / CT2) |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base); no se detalla la cobertura para esta variante cuantizada |
| Licencia | Apache 2.0 |
| Formato de pesos | Repositorio transformers con pesos cuantizados int8 formato CT2; tamano del repo 4,2 GB |

## Arquitectura y entrenamiento

El modelo Qwen3.5-4B base es un modelo de lenguaje causal con codificador de vision, con 4.000 millones de parametros y dimension oculta de 2560. Consta de 32 capas con una disposicion hibrida de 8 bloques que alternan tres capas de (Gated DeltaNet -> FFN) y una capa de (Gated Attention -> FFN). Las capas Gated DeltaNet emplean 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Las capas Gated Attention usan 16 cabezas para Q y 4 para KV, con dimension de cabeza 256 y rostary embedding de dimension 64. El FFN tiene dimension intermedia 9216 y el tamano de vocabulario es 248.320 (embeddings atados a la salida). Se entreno con MTP (multi-step) y dispone de una innovacion de fusion temprana multimodal que, segun la model card, logra paridad intergeneracional con Qwen3 y supera a los modelos Qwen3-VL en razonamiento, codigo, agentes y comprension visual.

El entrenamiento incluye pre-entrenamiento y post-entrenamiento, con escala de RL sobre entornos de millones de agentes y una infraestructura de entrenamiento multimodal con cerca de un 100% de eficiencia respecto al entrenamiento solo de texto. La variante ct2-int8 es una cuantizacion post-entrenamiento a int8 aplicada por jncraton sobre los pesos del modelo base, orientada a reducir el consumo de memoria y gestionar el despliegue con CTranslate2/Transformers. Los detalles exactos de la calibracion y la degradacion de precision introducida por la cuantizacion no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en dominios generales, STEM y conocimiento factual (benchmarks MMLU-Pro, MMLU-Redux).
- Comprension de imagenes y texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y tareas imagen-a-texto.
- Generacion de codigo y soporte de agentes segun las metricas del modelo base (no se detalla el detalle de tool calling para esta variante).
- Capacidad multilingue amplia: 201 idiomas y dialectos en el modelo base.
- Contexto extremadamente largo: 262.144 tokens nativos, extensible hasta 1.010.000, adecuado para documentacion extensa y conversaciones multi-turno largas.
- Modo conversacional y razonamiento de multiples pasos segun la model card del base.
- Integracion con Transformers, vLLM, SGLang y KTransformers (segun model card del base).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno muy largas gracias a su ventana de 262.144 tokens nativos, manteniendo el historial completo de interacciones sin truncamiento.
- Analisis de documentacion extensa con imagenes: combinando el codificador de vision y el contexto de 262K, permite procesar informes, planos o capturas junto con texto largo en una misma llamada.
- Generacion de codigo asistida en produccion: como modelo multimodal, puede interpretar diagramas y capturas de interfaces para generar o corregir codigo, integrándose en pipelines de CI/CD con despliegue mediante vLLM o SGLang.
- Razonamiento sobre tablas y figuras: para tareas de extraccion y analisis de datos visuales en documentos tecnicos y financieros, aprovechando la fusion temprana multimodal.
- Agentes con multiples pasos: la model card del base indica RL escalado con entornos de millones de agentes y soporte de agentes; adecuado para flujos de automatizacion con herramientas.
- Evaluacion de conocimiento y STEM a gran escala: util como modelo de referencia en pipelines de investigacion por su tamano de 4B y contexto largo, reduciendo costes de despliegue comparado con modelos de mayor tamano.
- Despliegue en entornos con GPU de memoria moderada: la cuantizacion int8 reduce el footprint a 4,2 GB en disco, facilitando la ejecucion en infraestructura con 8-16 GB de VRAM.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al modelo base Qwen3.5-4B (no especificamente a la variante ct2-int8). No se han publicado resultados de benchmarks en la informacion disponible para la version cuantizada.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible | no disponible |

Nota: la tabla se muestra parcialmente en la informacion proporcionada y se trunca tras MMLU-Redux; no hay datos adicionales disponibles de otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. A partir del tamano del repositorio de 4,2 GB en int8, la inferencia probablemente requiera alrededor de 4-6 GB de VRAM, pero al ser un modelo multimodal con codificador de vision, la VRAM agregada del codificador y el estado de la atencion de largo contexto no esta cuantificada en la informacion.
- GPU recomendadas: no disponible en la informacion proporcionada. Dado el tamano de 4B en int8, en principio puede desplegarse en GPU consumer modernas, pero no se especifica lista de modelos recomendados.
- Si cabe en GPU consumer: probablemente si en modelos con 8-16 GB de VRAM, aunque no hay confirmacion en la model card.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y KTransformers (segun model card del base). La variante ct2-int8 sugiere soporte CTranslate2/Removable.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay informacion directa que permita comparar esta variante cuantizada con alternativas cuantizadas equivalentes. La model card del base incluye comparacion con:

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 4B | 262K-1M | 79,1 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | 9B | 262K-1M (segun base) | 82,5 | Apache 2.0 | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 74,8 | no disponible | no disponible |
| Qwen3-Next-80B-A3B-Thinking | 80B (A3B) | no disponible | 82,7 | no disponible | no disponible |

Los datos de licencia y disponibilidad de los modelos comparables de terceros no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: el modelo base, al entrenarse con datos web a gran escala, puede presentar sesgos sociales y culturales; la model card no documenta mitigaciones especificas.
- Alucinacion: no hay informacion sobre tasas de alucinacion para esta variante cuantizada; el proceso de cuantizacion int8 puede introducir degradacion adicional en precision numerica y razonamiento.
- Contexto e idioma: aunque el base soporta 201 idiomas, no hay garantias documentadas de rendimiento uniforme en todos ellos; ademas, el contexto extremo de 262K-1M puede aumentar el coste computacional de la atencion de forma significativa no cuantificada.
- Licencia: Apache 2.0 permite uso comercial, pero la model card remite a la LICENSE del repositorio Qwen/Qwen3.5-4B; conviene revisar dicha licencia para restricciones adicionales no cubiertas por la etiqueta.
- Caveat de produccion: la variante ct2-int8 tiene 0 descargas y 0 likes en el momento de la informacion; su calidad de cuantizacion, validacion y compatibilidad de pipeline no estan verificadas por el autor de la model card original y no hay benchmarks propios.
- No se dispone de informacion sobre tool calling, function calling ni agentes especifica para esta variante cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/jncraton/Qwen3.5-4B-ct2-int8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
