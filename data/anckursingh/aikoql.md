# anckursingh/aikoql

## Resumen

aikoql es un modelo de clasificación de tokens (token classification) desarrollado por anckursingh como componente del sistema AIKOQL, una herramienta de búsqueda en memoria. Se trata de un fine-tuning de DistilBERT-base-cased con una única clase de entidad genérica ("any named entity"), etiquetada con el esquema BIO (outside, begin, inside). Su función no es la extracción de entidades para consumo directo, sino el etiquetado de entidades dentro de memorias almacenadas, de modo que una búsqueda pueda seguir una entidad compartida entre dos memorias y alcanzar un segundo documento al que las palabras de la consulta no llegarían por sí solas.

El modelo resuelve un problema concreto de recuperación multi-hop: la búsqueda léxica o semántica convencional falla cuando la respuesta requiere encadenar entidades entre pasajes. Con 65,2 millones de parámetros y un peso de repositorio de 0,3 GB, es un componente ligero pensado para ejecutarse en CPU mediante Rust (candle), sin que el texto salga de la máquina, con una latencia aproximada de 22 ms por pasaje.

Es relevante por su enfoque pragmático: en lugar de entrenar un extractor de entidades de propósito general con OntoNotes o CoNLL, el autor mide el impacto en recuperación (recall@10) sobre los conjuntos multi-hop de HippoRAG, y publica tanto las mejoras como los casos en los que no las hay. La versión v0 se entrenó únicamente con un corpus derivado de HotpotQA, y el autor documenta explícitamente sus límites.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), fine-tuning para token classification |
| Parametros totales | 65.193.219 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo procesa pasajes en fragmentos de ~1.000 caracteres, máximo 24 fragmentos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | distilbert/distilbert-base-cased |
| Esquema de etiquetas | BIO: outside, begin, inside (una sola clase de entidad genérica) |
| Pipeline | token-classification |
| Librería | transformers |
| Tamano del repo | 0,3 GB |
| Descargas | 86 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo es un DistilBERT-base-cased, un transformer encoder destilado de BERT con 6 capas y 65,2 millones de parámetros, adaptado mediante fine-tuning a una tarea de token classification con tres etiquetas BIO que representan una única categoría genérica de "cualquier entidad nombrada". No se trata, por tanto, de un NER con tipos (persona, organización, lugar), sino de un detector binario de menciones de entidad con delimitación begin/inside.

El entrenamiento consistió en 3 épocas sobre listas de entidades generadas por un LLM (DeepSeek) para 4.896 párrafos del distractor setting de HotpotQA (texto de Wikipedia; preguntas 0-499 de un shuffle con semilla de la partición de validación). Las entidades propuestas por el profesor que no aparecían literalmente en el texto se descartaron de las etiquetas. La v0 se entrenó exclusivamente con esa fuente. No se documenta el uso de RLHF ni DPO, ni se detalla la composición completa del dataset más allá de esa procedencia.

## Capacidades

- Etiquetado de menciones de entidad nombrada en texto inglés con esquema BIO (outside, begin, inside).
- Detección de entidades genéricas sin tipado: no distingue entre persona, lugar u organización.
- Integración como componente de memoria en AIKOQL: etiqueta cada memoria al almacenarse y permite seguir entidades compartidas entre memorias durante la búsqueda.
- Ejecución local en CPU mediante Rust (candle), sin envío de texto a servicios externos.
- Procesamiento de pasajes largos por fragmentación en piezas de aproximadamente 1.000 caracteres, con un máximo de 24 piezas por pasaje.
- No soporta tool calling, function calling, razonamiento multi-step, visión ni audio: es un clasificador de tokens, no un modelo generativo.

## Casos de uso

- Búsqueda en memoria personal o corporativa: el modelo etiqueta las entidades de cada memoria almacenada y permite que una consulta alcance documentos relacionados a través de entidades compartidas, incluso cuando las palabras de la pregunta no aparecen en el documento objetivo. Es el caso de uso nativo del sistema AIKOQL.
- Recuperación multi-hop sobre corpus tipo Wikipedia: adecuado para pipelines de question answering que requieren encadenar dos o más pasajes, con mejoras documentadas de recall@10 en HotpotQA, 2WikiMultiHopQA y MuSiQue.
- Enriquecimiento de índices de búsqueda: añadir metadatos de entidad a un índice existente para habilitar filtros o expansiones de consulta por entidad sin depender de servicios externos de NER.
- Procesamiento de documentos con requisitos de privacidad: al ejecutarse en CPU y en local, encaja en entornos donde el texto no puede salir de la máquina, como expedientes internos o documentación sensible.
- Preprocesado ligero en pipelines de RAG: etiquetar pasajes antes de la indexación para construir grafos de entidades que complementen la búsqueda vectorial.
- Prototipado y experimentación académica: como baseline barato y reproducible para estudiar el efecto del entity linking en la recuperación, dado que el autor publica tablas comparativas y scripts en el repositorio.
- Sistemas con recursos limitados: al ocupar 0,3 GB y ejecutarse en CPU con ~22 ms por pasaje, puede desplegarse en servidores sin GPU o en dispositivos de borde para tareas de etiquetado en inglés.

## Benchmarks y rendimiento

Los resultados publicados miden recuperación (passage recall@10) a través de AIKOQL sobre los tres conjuntos multi-hop de HippoRAG, con 1.000 preguntas cada uno, comparando entity linking frente a solo el reranker:

| Conjunto | Recall@10 con entity linking | Recall@10 solo reranker |
|---|---|---|
| HotpotQA | 95,2% | 92,2% |
| 2WikiMultiHopQA | 89,5% | 73,1% |
| MuSiQue | 68,8% | 63,8% |

Las diferencias son significativas con p < 0,0001 en los tres casos, y las dos primeras posiciones del ranking apenas cambian. En LongMemEval-S (120 preguntas) no hubo diferencia significativa: evidencia completa en top-5 del 89,2% frente al 92,5% del reranker solo (2 preguntas mejor y 6 peor, p = 0,29). Con un lector fijo, la mejora de recall no se tradujo en respuestas significativamente mejores (F1 57,9 frente a 57,4; intervalo del 95% de -0,5 a +1,4 sobre 3.000 preguntas). Las extracciones propias de HippoRAG con LLM (GPT-4o-mini, Llama-3.3-70B) quedaron a 0,2 puntos de este tagger en recall@5 sobre MuSiQue.

No se calculó precisión de etiquetado (no hay puntuación CoNLL ni OntoNotes). No se han publicado resultados de benchmarks de NER estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (65,2 millones de parámetros, ~260 MB de pesos); no requiere GPU.
- GPU recomendadas: no necesarias; cualquier GPU consumer sirve para acelerar el procesado por lotes, pero el diseño apunta a CPU.
- Cabe en cualquier GPU consumer y en CPU convencional; el autor reporta ~22 ms por pasaje en CPU con Rust (candle).
- Opciones de despliegue: el uso previsto es a través de AIKOQL (`aikoql model install anckursingh/aikoql` y arranque del servidor; `--entity-model none` lo desactiva). Al ser un modelo de transformers con safetensors, también puede cargarse con la librería transformers estándar; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ~22 ms por pasaje en CPU según el autor; no se publican cifras de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aikoql (este modelo) | 65,2 M | no disponible (fragmentos de ~1.000 caracteres) | Token classification, entidad genérica BIO | Apache-2.0 | Hugging Face |
| distilbert-base-cased (base) | 65,2 M | 512 tokens | Modelo base, sin fine-tuning para NER | Apache-2.0 | Hugging Face |
| Extracciones de HippoRAG con GPT-4o-mini / Llama-3.3-70B | no disponible | no disponible | Entity extraction para recuperación | propietaria / variable | API / Hugging Face |

La comparación relevante que publica el autor es frente a las extracciones de entidades de HippoRAG con LLM: en recall@5 sobre MuSiQue, este tagger queda a 0,2 puntos de GPT-4o-mini y Llama-3.3-70B, con un coste computacional muy inferior. No se dispone de comparación con extractores NER especializados (spaCy, Stanza, GLiNER) en la información proporcionada.

## Limitaciones y advertencias

- Idioma y dominio: entrenado en inglés y principalmente con texto de estilo Wikipedia; el texto informal o con mucho código no se evaluó más allá de la comprobación con LongMemEval.
- Etiquetas genéricas: las entidades son las que el LLM profesor (DeepSeek) consideró entidad; puede omitir entidades raras y etiquetar frases genéricas como entidades.
- Sin métricas de etiquetado: no se calculó precisión NER (CoNLL, OntoNotes), por lo que no se conoce su calidad intrínseca como extractor.
- Beneficio dependiente del escenario: en LongMemEval-S no hubo mejora significativa, y la mejora de recall no se tradujo en mejor F1 con un lector fijo; conviene validar en el dominio objetivo antes de adoptarlo.
- Fragmentación: los pasajes se leen en piezas de ~1.000 caracteres, con un máximo de 24 piezas, lo que limita el procesamiento de documentos muy largos.
- Licencia: los pesos se publican como Apache-2.0 por decisión del propietario del proyecto AIKOQL, pero las etiquetas de entrenamiento provienen de DeepSeek sobre texto de HotpotQA (CC BY-SA 4.0); el autor advierte que un usuario downstream debe evaluar esas fuentes por sí mismo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y negativos en la detección de entidades, que se propagan a la recuperación.
- Adopción limitada: 86 descargas y 1 like en el momento de la consulta; es un componente joven (v0) y ligado a un ecosistema concreto (AIKOQL).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anckursingh/aikoql
- Repositorio AIKOQL: https://github.com/anckursingh/aikoql
- Modelo base: https://huggingface.co/distilbert/distilbert-base-cased
- Tablas completas de comparación (referenciadas en la model card): docs/HIPPORAG-COMPARISON.md y benchmarks/results/ dentro del repositorio de AIKOQL
- Dataset de origen (HotpotQA): no se proporciona enlace directo en la información disponible
