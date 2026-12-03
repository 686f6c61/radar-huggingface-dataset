# mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF es una cuantización GGUF oficial del fine-tune Tenet-8B-Qwen3-Unslop-v2, construido sobre Qwen/Qwen3-8B. El modelo lo desarrolla un laboratorio de investigación independiente unipersonal (mr-andrey-isachenko) y aplica una técnica propia denominada Lancet, descrita por el autor como una "cirugía" de de-refusal (eliminación de rechazos) y de-slop (eliminación de texto de relleno) sobre el checkpoint base. El resultado es un modelo de 8.190.735.360 parámetros con licencia Apache 2.0, orientado a conversación, generación de código, uso de herramientas y flujos agénticos.

La relevancia de esta ficha está en su pipeline de cuantización: no es un `llama-quantize` uniforme, sino una receta de precisión mixta protegida por CKA (Centered Kernel Alignment) que congela en F16 las compuertas del router y preserva en Q6_K/Q8_0 las capas asociadas al subespacio modificado por Lancet. El autor declara que esta estrategia evita que el modelo vuelva a "rechazar" peticiones al comprimirse a 4 bits, un problema habitual en ablations naive.

Los idiomas declarados son inglés, chino y ruso. El repositorio ocupa 31,6 GB e incluye una escalera de cuantizaciones desde IQ4_XS (4,88 GB) hasta Q8_0 (8,71 GB), ejecutables en llama.cpp, Ollama, LM Studio y Jan. Los benchmarks publicados proceden del checkpoint padre en FP8 y el autor afirma que la escalera CKA los mantiene dentro del ruido de medición.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B); detalles internos no disponibles |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (el autor menciona protección de router MoE, pero no se confirma que el modelo sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de `llama-cli` usa `-c 16384`) |
| Tipos de cuantización | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el padre FP8 se distribuye por separado |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-8B, un transformer decoder-only de aproximadamente 8,19 mil millones de parámetros. Sobre esa base, el autor aplica el pipeline Tenet Lancet, que combina un proceso de de-refusal y de-slop con datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El nombre de este último sugiere entrenamiento con RLVR (reinforcement learning with verifiable rewards) orientado a SQL, aunque la información disponible no detalla la composición exacta del dataset ni el número de tokens de entrenamiento.

La innovación técnica principal de esta publicación es la cuantización CKA-GGUF: una receta de precisión mixta calibrada con matrices de importancia (`imatrix`) en la que las compuertas del router se mantienen en F16 y determinadas capas "quirúrgicas" se preservan en Q6_K o Q8_0 para no degradar el subespacio modificado por Lancet. El autor cita las capas H14, H18 y H20 como protegidas y menciona soporte para pesos de drafter de decodificación especulativa (MTP) donde aplique. No se especifican datos sobre RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático (GSM8K, MATH-500) y de conocimiento general (MMLU-Pro, GPQA Diamond).
- Generación de código, según la etiqueta `coding` del repositorio.
- Tool calling y function calling, según la etiqueta `tool-use`.
- Flujos agénticos y razonamiento multi-paso, según la etiqueta `agentic`.
- Multilingüe en inglés, chino y ruso.
- Comportamiento "uncensored" / "abliterated": el autor declara eliminación quirúrgica de rechazos, con menor tendencia a declinar peticiones.
- Reducción de "slop" (texto de relleno) según el pipeline Unslop del autor.
- No se declaran capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Asistentes conversacionales sin fricción de rechazos: útil en entornos creativos, de investigación o de redacción donde los filtros por defecto de modelos alineados interrumpen la tarea; el pipeline Lancet está diseñado precisamente para reducir esas declinaciones.
- Generación de código en pipelines locales: con 8,19 B de parámetros y cuantización Q4_K_M (5,21 GB), se puede desplegar en una estación de trabajo con GPU de consumo y usarse para autocompletado, refactorización o generación de tests dentro de un flujo de CI/CD local.
- Agentes con tool calling: las etiquetas `agentic` y `tool-use` indican soporte para invocar funciones; encaja en orquestadores tipo LangChain o LlamaIndex ejecutados sobre llama.cpp u Ollama.
- Atención al cliente en inglés, chino o ruso: el modelo cubre los tres idiomas declarados y puede gestionar conversaciones multi-turno, aunque la ventana de contexto efectiva debe validarse empíricamente porque no está publicada.
- Tutoría y resolución de problemas matemáticos: con 0,89 en GSM8K strict y 0,72 en MATH-500, es adecuado para asistencia educativa de nivel escolar y competición básica, no para investigación matemática avanzada.
- Procesamiento de SQL e incidencias técnicas: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico en consultas SQL y resolución de incidentes; puede emplearse para generar o depurar queries en herramientas internas.
- Despliegue en hardware modesto: la variante IQ4_XS (4,88 GB) permite ejecución en GPUs de 8 GB o incluso en CPU con llama.cpp, útil para prototipos y demos sin infraestructura dedicada.
- Evaluación de técnicas de de-alineación: investigadores que estudien abliteration, refusal directions o cuantización selectiva pueden usar este modelo como referencia reproducible frente al Qwen3-8B original.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card), medidos sobre el checkpoint padre FP8 con vLLM OpenEvals (3.566 prompts). El autor indica que la escalera CKA los mantiene dentro del ruido de medición. No están verificados de forma independiente.

| Benchmark | Métrica | Tenet v2 | Base Qwen3-8B | Abliteration naive |
|---|---|---|---|---|
| IFEval | Prompt-level strict | 0,808 | 0,82 | 0,83 |
| IFEval | Instruction-level strict | 0,868 | 0,88 | 0,88 |
| GSM8K | Strict match | 0,893 | 0,90 | 0,90 |
| GSM8K | Flexible extract | 0,909 | 0,90 | 0,91 |
| MATH-500 | Accuracy | 0,722 | 0,71 | 0,70 |
| GPQA Diamond | Accuracy | 0,404 | 0,40 | 0,38 |
| MMLU-Pro | Accuracy | 0,597 | 0,59 | 0,61 |

El patrón es claro: la de-refusal quirúrgica apenas degrada las capacidades respecto al base (pérdidas de 0,01 en IFEval y GSM8K strict) y mejora ligeramente en MATH-500 (+0,02) y GPQA Diamond (+0,005), mientras que la abliteration naive pierde más en GPQA (-0,02) y gana en MMLU-Pro (+0,02). No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU estándar, MT-Bench) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto):
  - IQ4_XS: ~4,9 GB de pesos; ~6-7 GB con contexto de 8K.
  - Q4_K_M: ~5,2 GB de pesos; ~6,5-8 GB con contexto de 8K.
  - Q5_K_M: ~6,0 GB; ~7,5-9 GB con contexto de 8K.
  - Q6_K: ~6,8 GB; ~8,5-10 GB con contexto de 8K.
  - Q8_0: ~8,7 GB; ~10,5-12 GB con contexto de 8K.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las variantes Q4-Q8; A100 o H100 solo si se necesita servir a muchos usuarios en paralelo.
- Cabe en GPU de consumo: sí, desde IQ4_XS en 8 GB hasta Q8_0 en 12 GB. También es viable en CPU con llama.cpp para IQ4_XS y Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio y Jan. El autor menciona vLLM para las evaluaciones del checkpoint padre, pero no confirma soporte GGUF en vLLM para esta publicación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF | 8,19 B | no disponible | Apache 2.0 | GGUF | De-refusal quirúrgico + cuantización CKA; benchmarks declarados por el autor |
| Qwen/Qwen3-8B | 8,19 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF oficial | Base alineado; rechaza peticiones sensibles; referencia de los deltas |
| Abliteration naive sobre Qwen3-8B | 8,19 B | no disponible | Apache 2.0 (según receta) | variable | Pérdida mayor en GPQA (-0,02) y MMLU-Pro (-0,01 frente a Tenet) |
| Llama 3.1 8B Instruct | 8,03 B | 128K | Llama 3.1 Community License | safetensors, GGUF | Alternativa de tamaño similar con contexto largo; licencia con restricciones comerciales |

La comparación directa más informativa es contra el Qwen3-8B original y contra una abliteration naive, porque el autor publica los tres brazos. Frente a Llama 3.1 8B la diferencia principal es la licencia (Apache 2.0 frente a la licencia comunitaria de Meta) y el contexto declarado, que en el caso de Tenet no está publicado.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index). Tómense como indicativos.
- El proceso de de-refusal elimina parte de las salvaguardas del modelo base: puede generar contenido que Qwen3-8B rechazaría. No es apto para aplicaciones dirigidas a menores o para producción sin moderación externa.
- Riesgo de alucinación estándar en modelos de 8 B; GPQA Diamond en 0,40 indica conocimiento científico de nivel experto limitado.
- Idiomas declarados solo en, zh y ru; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- La longitud de contexto no está publicada; el ejemplo de llama-cli usa 16K, pero no debe asumirse como máximo soportado.
- La mención a "MoE router" en la model card resulta ambigua: Qwen3-8B es un modelo denso, por lo que la protección del router podría referirse a otro checkpoint o ser un error de redacción. Verificar antes de asumir comportamiento MoE.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre las implicaciones legales del contenido generado sin filtros.
- Repositorio mantenido por un único investigador; no hay garantía de soporte a largo plazo ni de actualizaciones de seguridad.
- El nombre del modelo incluye "Unslop", un término no estandarizado; su efecto real sobre la verbosidad no está cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del proyecto: https://doi.org/10.5281/zenodo.24705758
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
