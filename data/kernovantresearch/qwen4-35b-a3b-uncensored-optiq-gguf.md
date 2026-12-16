# kernovantresearch/Qwen4-35B-A3B-Uncensored-OptiQ-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-OptiQ-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B-Uncensored de AtomicChat, realizada por el proyecto OptiQ (Kernovant Research). Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a generación de texto e imagen-texto (pipeline image-text-to-text), con una variante "uncensored" que elimina las restricciones de contenido del modelo base.

La relevancia de esta ficha radica en que el archivo GGUF resultante (35,6 GiB en cuantización AD-Q4_K_M) es más pequeño que el Q4_K_M oficial de AtomicChat y, según el autor, mantiene mayor fidelidad respecto al modelo bf16 original: 7,2 veces más probabilidad de que una respuesta completa siga la trayectoria del modelo completo y un 19 % menos de cambios de token con alta confianza. El modelo está pensado para ejecutarse en llama.cpp (tanto la versión vanilla como la build de OptiQ) y soporta entrada multimodal mediante un proyector de visión separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4exp) con proyecciones state-space |
| Parámetros totales | 35B (20.480.458.752 parámetros en pesos completos según metadatos del Hub) |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantización | AD-Q4_K_M (principal), PLE q8_0 (opcional para tabla de embeddings), mmproj F16 (proyector de visión) |
| Idiomas soportados | no disponibles (el autor indica evaluación en 25 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE denominada `qwen4exp`, que combina expertos enrutados (routed experts) con un experto compartido (shared expert) y proyecciones de tipo state-space. Los expertos enrutados representan el 92 % de los pesos de los bloques (sin contar la tabla de embeddings por capa). El modelo base es Qwen4-35B-A3B-Uncensored de AtomicChat, una variante sin censura del Qwen4-35B-A3B.

La cuantización OptiQ se realizó partiendo del bf16 original de AtomicChat, con una receta derivada de su AD-Q4_K_M oficial pero con tres modificaciones: los expertos de las capas 0 a 2 bajan un paso (gate y up en q4_K, down en q5_K), la proyección down de los expertos de las capas 36 a 39 se mantiene en q8_0, y `token_embd` y `output` pasan a q6_K en lugar de q8_0. El proceso de búsqueda se calibró con el corpus Pansophia (`balanced-5mb`) de Kernovant Research junto con el vocabulario completo del modelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en múltiples idiomas (evaluado en 25 idiomas según el autor).
- Generación de código, matemáticas, traducción, extracción de información y redacción.
- Capacidades de visión: entrada image-text-to-text mediante el proyector `mmproj-Qwen4-35B-A3B-F16.gguf` (0,84 GiB), validado en imágenes con formas, texto y gráficos con números.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "uncensored": elimina las restricciones de contenido del modelo base.
- Ejecución en llama.cpp vanilla y en la build de OptiQ.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para autocompletado, revisión y generación de tests, aprovechando su capacidad de código y su formato GGUF para despliegue en llama.cpp.
- Asistente de análisis de documentos e imágenes: con el proyector de visión (`--mmproj`) puede procesar capturas, gráficos y documentos escaneados para extraer texto y datos numéricos, como valida el autor en gráficos con números impresos.
- Traducción y procesamiento multilingüe: el autor lo evaluó en 25 idiomas, lo que lo hace adecuado para tareas de traducción, extracción y redacción en entornos multilingües.
- Atención al cliente automatizada: con 8.192 tokens de contexto en el ejemplo de ejecución, puede gestionar conversaciones multi-turno; conviene verificar la longitud máxima real de contexto antes de producción.
- Razonamiento matemático y extracción estructurada: útil para tareas de cálculo, extracción de campos y resolución de problemas, según las categorías evaluadas por el autor (maths, extraction).
- Despliegue en hardware con VRAM limitada: la tabla de embeddings por capa (segundo shard, 20,5B parámetros a 5,5 bits) puede mantenerse en memoria de CPU (`-ot "per_layer_token_embd.weight=CPU"`), permitiendo ejecutar el modelo cuando las GPU no tienen memoria suficiente.
- Investigación sobre cuantización: el modelo sirve como referencia para estudiar fidelidad de cuantizaciones GGUF frente a bf16, con métricas de perplexity y divergencia KL publicadas por el autor.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al modelo bf16 (no benchmarks estándar como MMLU o HumanEval):

| Métrica | bf16 | OptiQ AD-Q4_K_M | Stock Q4_K_M |
|---|---|---|---|
| Perplexity WikiText-2 | 7,5013 | 7,5023 | 7,4964 |
| Probabilidad de mantener la trayectoria del modelo completo | referencia | 7,2x respecto al stock (según el autor) | referencia |
| Cambios de token con alta confianza | referencia | 19 % menos que el stock | referencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo principal ocupa 22,5 GiB y el segundo shard (tabla de embeddings) 13,1 GiB, total 35,6 GiB. Con el shard de embeddings en CPU (`-ot "per_layer_token_embd.weight=CPU"`), la VRAM necesaria se reduce a aproximadamente 22,5 GiB más overhead.
- GPU recomendadas: no disponible de forma explícita; por tamaño, se requiere al menos una GPU con 24 GB (RTX 3090/4090) si el shard de embeddings va en CPU, o ~36-40 GB en GPU para cargar todo (A100 40GB, A6000, H100).
- Cabe en GPU consumer: sí, en RTX 3090/4090 con el shard de embeddings en CPU; no cabe completo en GPU consumer de 24 GB.
- Opciones de despliegue: llama.cpp (vanilla o build de OptiQ) mediante `llama-server`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de ejecución usa `-ngl 99 -c 8192`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-OptiQ-GGUF (AD-Q4_K_M) | 35B totales / 3B activos | no disponible | Perplexity WikiText-2 7,5023; 7,2x más fiel que stock según autor | apache-2.0 | GGUF, 35,6 GiB |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (AD-Q4_K_M) | 35B totales / 3B activos | no disponible | Perplexity WikiText-2 7,4964; referencia de comparación | apache-2.0 | GGUF, ~35,9 GiB |
| Qwen4-35B-A3B-Uncensored (bf16) | 35B totales / 3B activos | no disponible | Referencia de fidelidad (perplexity 7,5013) | apache-2.0 | bf16, ~105 GiB |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: como todo modelo de lenguaje, puede generar contenido incorrecto; el autor no publica tasas de alucinación.
- Sesgos: la variante "uncensored" elimina restricciones de contenido, lo que aumenta el riesgo de generar contenido sensible, ofensivo o inapropiado; requiere filtrado y políticas de uso en producción.
- Contexto: la longitud máxima de contexto no está documentada; el ejemplo usa 8.192 tokens, por lo que no debe asumirse una ventana mayor sin verificar.
- Idiomas: aunque el autor menciona evaluación en 25 idiomas, no se detalla la lista ni el rendimiento por idioma.
- Licencia: apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de AtomicChat y de Qwen.
- Cuantización: la tabla de embeddings por capa está a 5,5 bits (q5_0) en el shard por defecto; existe una variante q8_0 opcional (20,3 GiB) para mayor fidelidad.
- Visión: las mediciones de calidad publicadas son solo de texto; las capacidades de visión se validaron cualitativamente en imágenes con formas, texto y gráficos.
- Despliegue: requiere llama.cpp con soporte para la arquitectura `qwen4exp`; la build de OptiQ añade la opción `--ple` para sustituir la tabla de embeddings.

## Enlaces

- Hugging Face: https://huggingface.co/kernovantresearch/Qwen4-35B-A3B-Uncensored-OptiQ-GGUF
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio OptiQ: https://github.com/srose69/optiq
- Documentación de calidad de OptiQ: https://github.com/srose69/optiq/blob/main/docs/optiq-quality.md
- Dataset Pansophia: https://huggingface.co/datasets/kernovantresearch/pansophia
