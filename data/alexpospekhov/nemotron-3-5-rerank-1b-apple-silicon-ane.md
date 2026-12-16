# alexpospekhov/Nemotron-3.5-Rerank-1B-Apple-Silicon-ANE

## Resumen

Nemotron-3.5-Rerank-1B-Apple-Silicon-ANE es una conversión nativa para Apple Neural Engine (ANE) del cross-encoder de reranking NVIDIA Nemotron-3.5-Rerank-1B, publicada por el usuario alexpospekhov. El modelo original, desarrollado por NVIDIA, resuelve la fase de reordenación en pipelines de recuperación aumentada por generación (RAG): dada una consulta y un conjunto de pasajes candidatos, asigna una puntuación de relevancia a cada par consulta-pasaje. Esta conversión elimina por completo el uso de la GPU Metal y ejecuta el 100 % de las operaciones en el Neural Engine de los chips Apple Silicon.

La relevancia de esta ficha radica en que permite ejecutar un reranker de 1 000 millones de parámetros íntegramente en local sobre hardware de consumo Apple, con una latencia mediana de 47,22 ms por par en un M3 Max y una fidelidad numérica prácticamente idéntica al modelo FP32 original (coseno de 0,999986). Incluye dos variantes: una compilada con Core ML 9 y cuantización LUT8 (878,6 MB de cuerpo) y otra con Core AI en FP16 (1 748,3 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en backbone Ministral3 de 16 capas con cabeza lineal de relevancia (`score.weight`) |
| Parametros totales | 1B (aproximadamente 1 000 millones, según nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (secuencia estática fijada en la exportación AOT) |
| Tipos de cuantizacion | LUT8 (paletización k-means de 8 bits, grupo 32) y FP16 |
| Idiomas soportados | Multilingüe |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | Core ML (`.mlpackage`), Core AI (`.h15c.aimodelc`), sidecar FP16 con mmap para la tabla de embeddings |
| Libreria | coreml |
| Tamano del repo | 3,2 GB |
| Modelo base | nvidia/Nemotron-3.5-Rerank-1B-BF16 |
| Pipeline | text-ranking |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de texto: procesa conjuntamente la consulta y el pasaje como una única secuencia y produce un logit escalar de relevancia. El backbone es Ministral3 de 16 capas de transformer, derivado de `mistralai/Ministral-3-3B-Instruct-2512-BF16`, con una tabla de embeddings de 131 072 × 2 048 y una cabeza lineal de puntuación. En la conversión a ANE, esa tabla de embeddings se externalizó a un sidecar binario FP16 de 536,9 MB (512 MiB) con memoria mapeada zero-copy para evitar operaciones gather de gran tamaño en el Neural Engine. Las 16 capas se reescribieron en un layout nativo de ANE basado en convoluciones 1×1 BC1S, con tablas RoPE precalculadas y longitud de secuencia estática de 256.

La cuantización LUT8 aplicada con Core ML 9 usa paletización k-means agrupada por canal con tamaño de grupo 32, y se verificó que el grafo resultante contiene 909 operaciones ANE, 0 operaciones GPU y 0 operaciones CPU mediante `MLComputePlan`. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; esos datos corresponden a la model card de NVIDIA y no están incluidos en la información proporcionada.

## Capacidades

- Reordenación de pasajes para RAG: puntúa pares consulta-pasaje y devuelve un logit de relevancia.
- Cross-encoding conjunto de consulta y documento (no es un modelo bi-encoder).
- Soporte multilingüe según la etiqueta de idioma del modelo.
- Ejecución 100 % en Apple Neural Engine, sin uso de GPU Metal ni CPU para las operaciones del cuerpo del modelo.
- Dos variantes de precisión: LUT8 (más rápida y ligera) y FP16 Core AI (mayor fidelidad numérica).
- No se ha documentado soporte de tool calling, function calling, agentes, modo de razonamiento ni capacidades de visión en la información disponible. La model card indica que esta exportación cubre únicamente la rama de cross-encoder de texto; el reranking de imágenes requiere pesos de visión de Rerank-1B no incluidos.

## Casos de uso

- Reordenación en pipelines RAG locales: tras una primera recuperación vectorial o léxica, el modelo puntúa los 10-50 pasajes candidatos para reordenarlos antes de pasarlos al LLM generador. Su ventana de 256 tokens obliga a fragmentar documentos largos, pero encaja con chunks típicos de RAG.
- Asistente de búsqueda documental en macOS/iOS: aplicaciones nativas que aprovechan el Neural Engine para reordenar resultados sin consumir GPU ni batería de forma significativa, con latencias de ~47 ms por par.
- Búsqueda semántica en dispositivos con privacidad: al ejecutarse completamente en local, el contenido de las consultas y los documentos no sale del dispositivo, lo que lo hace adecuado para entornos sanitarios, jurídicos o corporativos con requisitos de confidencialidad.
- Sistemas de preguntas y respuestas sobre base de conocimiento: combinado con un embedder como Nemotron-3-Embed-1B LUT8, ambos cuerpos ANE ocupan 1,76 GB en disco y permiten montar un pipeline completo de recuperación y reordenación en un Mac.
- Filtrado de resultados en motores de búsqueda internos: el modelo puede descartar pasajes con logit bajo antes de la generación, reduciendo coste y alucinaciones del LLM posterior.
- Evaluación y anotación de relevancia a escala: para conjuntos de pares consulta-documento en tareas de benchmarking o curación de datasets, con throughput de 50,65 ms por par en el build LUT8.
- Aplicaciones de escritorio con requisitos de baja latencia interactiva: la variante LUT8 reduce la latencia mediana a 47,22 ms (p10 de 46,98 ms), adecuada para reordenación en tiempo real mientras el usuario escribe.

## Benchmarks y rendimiento

Los datos medidos en M3 Max (48 GB de memoria unificada, macOS 27.3 RC) comparan las dos variantes de la conversión contra PyTorch FP32 en 48 pares deterministas consulta-pasaje:

| Variante | Tamano del cuerpo (MB) | Latencia standalone (ms) | Coseno FP64 | SNR (dB) |
|---|---:|---:|---:|---:|
| Core ML 9 ANE LUT8 | 878,6 | 47,22 | 0,999986 | 36,86 |
| Core AI ANE FP16 | 1 748,3 | 104,20 | 0,999995 | 50,10 |

La variante LUT8 reduce el tamaño del cuerpo 1,99× y la latencia mediana 2,21× respecto a FP16. En 48 pares en vivo, LUT8 corre a 50,65 ms/par frente a 88,04 ms/par de FP16 (1,74× más rápida). No se han publicado resultados de benchmarks de tareas estándar (MMLU, BEIR, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el cuerpo LUT8 ocupa 878,6 MB más un sidecar de embeddings de 536,9 MB (1,42 GB en total); el cuerpo FP16 ocupa 1 748,3 MB más el mismo sidecar. El repositorio completo pesa 3,2 GB.
- GPU recomendadas: no aplica GPU; el modelo se ejecuta en el Apple Neural Engine de chips Apple Silicon (M-series).
- Compatibilidad: Core ML 9 LUT8 requiere macOS 15 o superior; el bundle Core AI FP16 `.h15c.aimodelc` está dirigido a M3 Max (h15c, macOS 27.3+, con `USE_OS_COREAI=1`).
- Cabe en hardware de consumo Apple Silicon con memoria unificada suficiente para el sidecar y el runtime de Core ML; los datos medidos son de un M3 Max con 48 GB.
- Opciones de despliegue: Core ML (`coremltools` con `ComputeUnit.CPU_AND_NE`) y Core AI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 47,22 ms mediana por par (LUT8 standalone), 50,65 ms/par en pares en vivo, 104,20 ms (FP16 standalone), 88,04 ms/par (FP16 en vivo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Rerank-1B-Apple-Silicon-ANE (este) | 1B | 256 tokens | 100 % ANE, Core ML/Core AI | OpenMDW-1.1 | Hugging Face (29 descargas) |
| nvidia/Nemotron-3.5-Rerank-1B-BF16 | 1B | No disponible en la informacion | GPU/CPU con PyTorch | OpenMDW-1.1 | Hugging Face |
| Nemotron-3-Embed-1B LUT8 (citado como pareja) | 1B | No disponible en la informacion | 100 % ANE | No disponible en la informacion | Hugging Face (coleccion del autor) |

No se dispone de datos comparativos de rendimiento frente a otros rerankers en la información proporcionada.

## Limitaciones y advertencias

- El uso de `add_special_tokens=True` (inyección de BOS/EOS) o el separador antiguo v1 de pregunta/pasaje colapsa silenciosamente los logits de relevancia sin lanzar error; hay que formatear los pares como `query: {q}\n\npassage: {d}` con `add_special_tokens=False`.
- La secuencia estática está fijada en 256 tokens; los documentos más largos requieren troceado o una exportación AOT separada de 512 tokens.
- Solo se exporta la rama de cross-encoder de texto; el reranking multimodal de imágenes necesita los pesos de visión de Rerank-1B, que no son intercambiables con la torre de visión de Embed-1B sin verificar los pesos.
- La variante Core AI FP16 está dirigida específicamente a M3 Max (h15c); su portabilidad a otros chips no está documentada.
- Riesgo de alucinación y sesgos: no se han documentado en la información disponible; al ser un reranker y no un generador, el riesgo se limita a puntuaciones de relevancia sesgadas según los datos de entrenamiento del modelo original.
- La licencia OpenMDW-1.1 impone condiciones propias; conviene revisar el texto completo antes de uso comercial.
- El repositorio tiene solo 29 descargas y 0 likes, lo que indica un nivel de validación comunitario muy bajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexpospekhov/Nemotron-3.5-Rerank-1B-Apple-Silicon-ANE
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-BF16
- Repositorio GitHub: https://github.com/alexpospekhov/nemo-retriever-apple-silicon
- Coleccion del autor: https://huggingface.co/collections/alexpospekhov/nvidia-nemotron-retriever-on-apple-neural-engine-6b1e413f1c25be2686605b4d
- Paper: https://huggingface.co/papers/2612.02850
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
