# maayans/stella_en_1.5B_v5__ratio-all

## Resumen

`maayans/stella_en_1.5B_v5__ratio-all` es un modelo de embeddings de frases (retriever denso) desarrollado por el usuario maayans, obtenido mediante fine-tuning de `NovaSearch/stella_en_1.5B_v5` (1.5B parámetros, arquitectura basada en Qwen2) sobre los pares de entrenamiento del dataset RATIO (Retrieval Across Typed Ideation Operations). Resuelve un problema concreto de recuperación de literatura científica: recuperar pasajes que no solo sean similares a una consulta, sino que cumplan una operación de ideación específica —**Address** (abordar un problema), **Broaden** (generalizar) o **Specify** (concretar)— indicada mediante una instrucción al inicio de la consulta.

La relevancia del modelo radica en que unifica en un único checkpoint los tres retrievers por operación que el paper de RATIO evalúa por separado, superando a cada uno de ellos en su respectiva operación. Aun así, el propio autor indica que el retriever `maayans/modernbert-embed-large__ratio-all` obtiene puntuaciones superiores en las tres operaciones y es el recomendado para RATIO. El modelo está orientado a inglés, se distribuye con licencia MIT y requiere cargar código remoto (`trust_remote_code=True`) porque conserva el código de modelado y tokenización de Qwen2 fijado a una revisión concreta del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen2 (código de modelado de `NovaSearch/stella_en_1.5B_v5`, revisión `7817065102fd9e1b031fe874e910c01f40b2f001`) |
| Parametros totales | 1.543.268.864 (~1.5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de uso fija `max_seq_length = 512` |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `sentence-transformers`; repo de 6.2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `NovaSearch/stella_en_1.5B_v5`, un encoder de 1.5B parámetros con arquitectura Qwen2 adaptada a sentence-transformers. El fine-tuning se realiza sobre los pares de entrenamiento de las tres operaciones de ideación del dataset `maayans/RATIO` (Address, Broaden y Specify), de modo que la operación deseada se comunica mediante una instrucción incluida en el prefijo de la consulta. El formato de entrada es estricto y debe respetarse byte a byte: la consulta usa `Instruct: <instrucción de la operación>\nQuery: <frase>` (con un único salto de línea entre instrucción y `Query: `, y un espacio final tras `Query:`), mientras que los documentos candidatos llevan el prefijo `document: `. A diferencia del modelo base, no se debe pasar `prompt_name="s2p_query"` ni `prompt_name="s2s_query"`, ya que la instrucción de operación sustituye a los prompts integrados de Stella.

La innovación técnica principal es el uso de instrucciones por operación para condicionar el espacio de embeddings: la misma consulta produce representaciones distintas según se pida recuperar un pasaje que aborde el problema, lo generalice o lo concrete. El repositorio incluye copias fijadas de `modeling_qwen.py` y `tokenization_qwen.py` (licencia MIT) y los ficheros `config.json` y `tokenizer_config.json` apuntan a esas copias, por lo que la carga ejecuta únicamente el código del propio repositorio. El modelo se guardó con sentence-transformers 5.4.0 y transformers 4.48.2; versiones anteriores de sentence-transformers pueden no cargarlo. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de embeddings de frases y similitud semántica (pipeline `sentence-similarity`), con puntuaciones de similitud coseno.
- Recuperación densa condicionada por instrucción en tres operaciones de ideación: Address, Broaden y Specify.
- Recuperación orientada a literatura científica: los pares de entrenamiento provienen del dataset RATIO.
- Seguimiento de instrucciones en el prefijo de consulta, con formatos de entrada fijos para consulta y documento.
- Soporte multilingüe: limitado a inglés (`en`).
- Tool calling / function calling: no disponible; es un modelo de embeddings, no un modelo generativo.
- Agentes y razonamiento multi-paso: no aplica directamente; puede usarse como componente de recuperación en pipelines de agentes.
- Capacidades especiales: no se mencionan modo de razonamiento, visión ni audio.

## Casos de uso

- **Revisión de literatura científica asistida por operaciones de ideación**: dado un enunciado que describe un problema o limitación, recuperar pasajes que lo aborden (Address); dado un enunciado concreto, recuperar generalizaciones (Broaden); dado un enunciado general, recuperar instancias específicas (Specify). El modelo permite usar un único checkpoint para las tres operaciones en lugar de tres retrievers separados.
- **Generación de ideas de investigación**: integrar el retriever en un sistema que, a partir de una hipótesis o limitación detectada, recupere evidencia que la aborde, la generalice o la concrete, alimentando un pipeline de ideación con pasajes relevantes del corpus científico.
- **Búsqueda semántica en corpus de artículos**: indexar pasajes científicos con el prefijo `document: ` y consultar con los prefijos de instrucción para recuperar fragmentos según la intención de búsqueda, con `max_seq_length = 512` en el ejemplo oficial.
- **Construcción de grafos de conocimiento científico**: usar las tres operaciones para enlazar problemas con soluciones, afirmaciones específicas con principios generales y principios con casos concretos, facilitando la conexión entre nodos de un grafo.
- **Sistemas RAG especializados en literatura científica**: emplear el modelo como retriever en un pipeline de recuperación aumentada, con la ventaja de que la instrucción de operación permite ajustar el tipo de pasaje recuperado sin reentrenar.
- **Evaluación y comparación de retrievers**: servir como referencia en experimentos de recuperación condicionada por instrucción frente a retrievers por operación o a `modernbert-embed-large__ratio-all`, que el autor señala como recomendado por obtener mejores puntuaciones.
- **Priorización de lecturas**: dado un resumen o limitación de un proyecto, recuperar pasajes que la aborden para orientar la búsqueda de trabajos relacionados.

## Benchmarks y rendimiento

El autor afirma que el modelo supera a los tres retrievers separados por operación de Stella-en-1.5B-v5 en cada operación, y que `maayans/modernbert-embed-large__ratio-all` obtiene puntuaciones superiores en las tres operaciones. Sin embargo, no se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 1.5B parámetros en precisión completa (fp32) requiere del orden de 6 GB solo para pesos; en fp16/bf16, unos 3 GB; en cuantizaciones de 8 bits o 4 bits, aproximadamente 1.5-2 GB y 1 GB respectivamente (estimaciones generales, no confirmadas para este checkpoint).
- **GPU recomendadas**: no disponible en la información proporcionada.
- **GPU de consumo**: no disponible en la información proporcionada; por tamaño (1.5B parámetros), es plausible que quepa en GPU de consumo con cuantización, pero no hay confirmación del autor.
- **Opciones de despliegue**: `sentence-transformers` 5.4.0 con transformers 4.48.2 y `trust_remote_code=True` (probado por el autor); etiqueta `text-embeddings-inference` y `endpoints_compatible` en el Hub, lo que indica compatibilidad con Text Embeddings Inference y endpoints de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en RATIO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `maayans/stella_en_1.5B_v5__ratio-all` | ~1.5B | No disponible (ejemplo con 512) | Supera a los tres retrievers por operación de Stella-en-1.5B-v5; inferior a `modernbert-embed-large__ratio-all` en las tres operaciones | MIT | Hugging Face |
| `maayans/modernbert-embed-large__ratio-all` | No disponible | No disponible | Puntuaciones superiores en las tres operaciones; recomendado por el autor | No disponible | Hugging Face |
| Retrievers por operación de Stella-en-1.5B-v5 | ~1.5B | No disponible | Inferiores al modelo `ratio-all` en cada operación | No disponible | No disponible |
| `NovaSearch/stella_en_1.5B_v5` (base) | ~1.5B | No disponible | No disponible | MIT (según el propio modelo) | Hugging Face |

## Limitaciones y advertencias

- **Solo inglés**: el modelo está entrenado y etiquetado para inglés (`en`); su uso en castellano u otros idiomas no está respaldado.
- **Formato de entrada estricto**: los prefijos de consulta y documento deben copiarse byte a byte; cualquier desviación (espacios, saltos de línea, prefijos incorrectos) puede degradar la recuperación. No debe usarse `prompt_name="s2p_query"` ni `prompt_name="s2s_query"`.
- **Código remoto**: requiere `trust_remote_code=True`; el repositorio fija copias de `modeling_qwen.py` y `tokenization_qwen.py` de una revisión concreta del modelo base, por lo que la carga ejecuta código del propio repositorio.
- **Compatibilidad de versiones**: guardado con sentence-transformers 5.4.0 y transformers 4.48.2; versiones anteriores de sentence-transformers pueden no cargarlo.
- **Rendimiento inferior al recomendado**: el autor indica que `modernbert-embed-large__ratio-all` obtiene mejores puntuaciones en las tres operaciones y es el retriever recomendado para RATIO.
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero la recuperación puede devolver pasajes semánticamente próximos que no cumplan realmente la operación solicitada; no hay métricas publicadas que cuantifiquen este riesgo.
- **Licencia MIT**: permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las licencias del modelo base y del código incluido.
- **Datos de benchmarks ausentes**: no hay resultados numéricos publicados en la información disponible, lo que dificulta la comparación objetiva.
- **Poca adopción**: 2 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maayans/stella_en_1.5B_v5__ratio-all
- Modelo base: https://huggingface.co/NovaSearch/stella_en_1.5B_v5
- Revisión fijada del modelo base: https://huggingface.co/NovaSearch/stella_en_1.5B_v5/tree/7817065102fd9e1b031fe874e910c01f40b2f001
- Dataset RATIO: https://huggingface.co/datasets/maayans/RATIO
- Retriever recomendado: https://huggingface.co/maayans/modernbert-embed-large__ratio-all
- Paper (arXiv, según metadatos): arxiv:2608.27394
