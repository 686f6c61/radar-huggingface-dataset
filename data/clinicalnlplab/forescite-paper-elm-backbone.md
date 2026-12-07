# clinicalnlplab/ForeSCITE-paper-elm-backbone

## Resumen

ForeSCITE-paper-elm-backbone es un modelo de embeddings derivado de `meta-llama/Meta-Llama-3-8B-Instruct`, publicado por el laboratorio clinicalnlplab como parte del trabajo ForeSCITE. No se trata de un modelo generativo estándar: es un backbone de embeddings con una cabeza de proyección de dimensión 1024, pensado para producir representaciones vectoriales de textos biomédicos y clínicos. El repositorio contiene únicamente el backbone inicial; el adaptador LoRA entrenado se distribuye por separado.

El modelo conserva la arquitectura transformer decoder-only de Llama 3 8B (8.040.753.152 parámetros según los pesos en safetensors) y se inicializa a partir del checkpoint instruct de Meta. La innovación no está en la arquitectura sino en el uso: convertir un LLM de 8B en un encoder de embeddings mediante la clase `LlamaForEmbeddingLM` definida en el código del paper, que debe cargarse antes de invocar `from_pretrained`.

Es relevante para investigadores que trabajen en recuperación de información clínica, similitud semántica entre documentos médicos o pipelines de RAG especializados en dominio sanitario, y que quieran partir de un backbone Llama 3 ya adaptado a la tarea de embedding. El repositorio es de diciembre de 2026, no registra descargas ni likes, y está sujeto a la licencia comunitaria de Llama 3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), adaptado a embedding con `LlamaForEmbeddingLM` |
| Parámetros totales | 8.040.753.152 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Llama 3 community license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone parte de `meta-llama/Meta-Llama-3-8B-Instruct`, un transformer decoder-only con 8.040 millones de parámetros. Sobre esa base se aplica una modificación de la cabeza para producir embeddings de tamaño 1024, implementada en la clase `LlamaForEmbeddingLM` del repositorio de código del paper. El checkpoint publicado corresponde al directorio `initial_llama3_8b_instruct_elm_model`, es decir, el estado inicial antes del entrenamiento del adaptador LoRA, que se aloja en un repositorio independiente.

La model card no detalla el volumen de tokens de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de alineación adicionales (RLHF, DPO) más allá de las ya presentes en el checkpoint instruct de origen. Tampoco se especifica la estrategia de pooling ni la función de pérdida empleada para el ajuste de embeddings. Toda esa información debe consultarse en el paper ForeSCITE y en el repositorio de código asociado, no incluidos en la información disponible.

## Capacidades

- Generación de embeddings de dimensión 1024 para textos, orientada a tareas de similitud semántica y recuperación.
- Representación de documentos biomédicos y clínicos, dado el contexto del laboratorio que lo publica.
- Base para ajuste fino mediante LoRA: el adaptador entrenado se distribuye por separado y se aplica sobre este backbone.
- Compatibilidad con la librería transformers y con text-generation-inference según los tags del repositorio.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el checkpoint base Llama 3 soporta varios idiomas, pero no se documenta el comportamiento del modelo adaptado.

## Casos de uso

- Recuperación de información clínica: indexar notas clínicas, informes y artículos biomédicos como vectores de 1024 dimensiones y alimentar un sistema RAG con búsqueda semántica sobre corpus sanitarios.
- Deduplicación de registros médicos: calcular similitud coseno entre embeddings de pacientes o documentos para detectar duplicados y variantes de un mismo informe.
- Clasificación de textos clínicos por similitud: usar los embeddings como características de entrada para clasificadores ligeros de especialidad médica, gravedad o tipo de documento.
- Búsqueda semántica en bases de conocimiento biomédicas: construir un índice vectorial de terminología y literatura para que herramientas internas recuperen pasajes relevantes ante consultas en lenguaje natural.
- Agrupamiento de cohortes: agrupar historiales o resúmenes de casos por similitud de representación para exploración y análisis retrospectivo.
- Base para ajuste fino con LoRA en tareas específicas: partir de este backbone y entrenar el adaptador publicado para una tarea concreta de recuperación o ranking, reduciendo el coste frente a entrenar desde cero.
- Evaluación de pipelines de embeddings: servir como referencia frente a encoders dedicados (por ejemplo, modelos tipo BERT clínico) para medir si un backbone Llama adaptado mejora la calidad de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: alrededor de 16 GB solo para los pesos (8.040 millones de parámetros), más memoria para activaciones y el índice de embeddings.
- En cuantización de 8 bits: aproximadamente 8-9 GB de VRAM; en 4 bits, en torno a 4-5 GB, aunque no se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: A100 40 GB o H100 para lotes grandes y throughput alto; RTX 4090 (24 GB) suficiente para inferencia en fp16 con lotes moderados.
- GPU de consumo: cabe en RTX 3090/4090 en fp16 y en GPUs de 8-12 GB si se cuantiza, siempre que la implementación de `LlamaForEmbeddingLM` lo permita.
- Opciones de despliegue: transformers con la clase personalizada del paper; text-generation-inference aparece en los tags, aunque su idoneidad para un modelo de embeddings no está documentada. vLLM, llama.cpp u Ollama: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForeSCITE-paper-elm-backbone | 8.040 M | no disponible | Embedding sobre Llama 3 | Llama 3 community | Hugging Face (repo público, sin descargas) |
| Meta-Llama-3-8B-Instruct | 8.030 M | 8.192 tokens (según model card original de Meta) | Generativo instruct | Llama 3 community | Hugging Face, ampliamente adoptado |
| Encoders clínicos dedicados (p. ej. BioBERT, PubMedBERT) | 110-340 M | 512 tokens típicamente | Encoder de embeddings | MIT o similar según modelo | Hugging Face |

La comparación con encoders clínicos dedicados es cualitativa: no hay datos de benchmarks de este checkpoint que permitan afirmar superioridad en tareas de recuperación. Frente a Llama 3 8B Instruct, la diferencia principal es la cabeza de embedding de 1024 dimensiones y el uso previsto (representación, no generación).

## Limitaciones y advertencias

- Es un backbone sin el adaptador LoRA entrenado: usarlo directamente sin el adaptador puede dar embeddings de calidad inferior a la esperada para tareas clínicas.
- Requiere cargar la clase `LlamaForEmbeddingLM` desde el repositorio de código del paper antes de `from_pretrained`; no funciona con `AutoModel` estándar sin ese paso.
- La licencia Llama 3 community impone restricciones de uso comercial y obligaciones de atribución; el autor indica además que el repositorio debería estar gated.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe específicos de este checkpoint.
- No hay información sobre la longitud de contexto efectiva tras la adaptación a embeddings; asumir la del modelo base puede ser incorrecto.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria ni resultados publicados en la información disponible.
- El tamaño del repo (32,2 GB) es superior al de los pesos en fp16, lo que sugiere posibles copias adicionales de pesos; conviene revisar los archivos antes de descargar.
- Para producción en dominio clínico, es imprescindible validar la calidad de los embeddings con datos propios y considerar requisitos regulatorios de privacidad (datos de pacientes).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clinicalnlplab/ForeSCITE-paper-elm-backbone
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Licencia Llama 3: https://llama.meta.com/llama3/license
- Paper y repositorio de código de ForeSCITE: no disponible en la información proporcionada
