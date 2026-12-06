# masahiroid/Skill-Venus-Embedding-0.6B-GGUF-20261206T234921

## Resumen

Skill-Venus-Embedding-0.6B es un modelo de embeddings de texto desarrollado originalmente por inclusionAI, orientado a la recuperación de "skills" (procedimientos y conocimientos estructurados) a partir de consultas de agentes. Esta ficha cubre la derivación GGUF publicada por el usuario masahiroid, que convierte los pesos originales a formato llama.cpp en dos precisiones: F16 y Q8_0. El modelo produce vectores normalizados de 1.024 dimensiones y no es un modelo conversacional: su único propósito es la extracción de características (feature-extraction).

La relevancia de esta conversión radica en que permite ejecutar el modelo de embeddings en llama.cpp, con soporte para servidor de embeddings compatible con la API de OpenAI (`/v1/embeddings`), lo que facilita su integración en pipelines de recuperación (RAG) sin depender de Transformers ni de GPUs dedicadas. Con 595.776.512 parámetros reales (según safetensors del modelo base), el modelo es lo bastante pequeño para ejecutarse en hardware de consumo.

La arquitectura se basa en Qwen3 (según los tags del repositorio), con atención causal y pooling de último token. El autor de la conversión advierte explícitamente de que no se han reevaluado las afirmaciones de entrenamiento del modelo original ni se han ejecutado benchmarks generales de recuperación; la validación se limita a pruebas numéricas y a un conjunto de recuperación muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 (atención causal, pooling de último token, normalización L2) |
| Parametros totales | 595.776.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Máximo upstream de 8.192 tokens; la conversión solo se probó con entradas cortas |
| Tipos de cuantizacion | F16 y Q8_0 (Q4_K_M descartado por fallo en la validación numérica) |
| Idiomas soportados | No disponible (la validación incluyó fixtures en inglés y japonés, pero no se declara cobertura lingüística) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (model-f16.gguf, model-Q8_0.gguf) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Qwen3 con 595,8 millones de parámetros, adaptado para extracción de embeddings mediante atención causal y pooling de último token, seguido de normalización L2 para producir vectores de 1.024 dimensiones. El prefijo de consulta recomendado es una instrucción fija de recuperación de skills, y los documentos (skills) deben formatearse como `name | description | body`, eliminando el front matter YAML.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original; esa información corresponde a la model card de inclusionAI, que no se ha incluido en la información proporcionada. La conversión GGUF no reentrena el modelo: solo modifica la precisión de almacenamiento de los tensores y el formato de fichero, partiendo de la revisión `33d060aee1b6f08623f4b65586d3aa74aabab74a` del modelo base. El proceso de conversión fue `convert_hf_to_gguf.py` con `--outtype f16`, seguido de `llama-quantize` a Q8_0.

## Capacidades

- Generación de embeddings de texto de 1.024 dimensiones, normalizados para similitud coseno.
- Recuperación de skills o procedimientos a partir de consultas de agentes, con un prefijo de instrucción específico.
- Soporte de servidor de embeddings compatible con la API de OpenAI (`POST /v1/embeddings`) mediante `llama-server`.
- Ejecución en llama.cpp con soporte de Qwen3 para embeddings (se requiere una build reciente).
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento: es exclusivamente un modelo de embeddings.
- Capacidades multilingües no declaradas; la validación del autor incluyó texto en inglés y japonés, pero sin evaluación de calidad de recuperación por idioma.

## Casos de uso

- Recuperación de skills para agentes: el modelo está diseñado para que un agente consulte una base de procedimientos (skills) y recupere los más relevantes, usando el prefijo de instrucción y el formato `name | description | body`. Su tamaño reducido permite ejecutarlo junto al agente en la misma máquina.
- RAG ligero en producción: al exponerse como servidor compatible con la API de OpenAI, puede integrarse en pipelines existentes de recuperación aumentada sin cambiar el cliente, con una latencia en caliente de ~18-20 ms por petición corta en Apple M2 Pro.
- Indexación de documentación técnica: genera embeddings de fragmentos de documentación para búsqueda semántica; el límite upstream de 8.192 tokens permite indexar secciones largas, aunque la conversión no se validó a esa longitud.
- Búsqueda semántica en aplicaciones de escritorio: con un consumo de RSS de ~0,97 GB en Q8_0, cabe en equipos con 16 GB de memoria unificada y puede desplegarse localmente sin GPU dedicada.
- Clasificación y deduplicación de textos: los embeddings normalizados permiten agrupar o comparar documentos por similitud coseno en tareas de deduplicación de catálogos o FAQs.
- Prototipado de sistemas de recomendación de contenido: comparar la consulta del usuario con descripciones de ítems mediante similitud coseno, aprovechando la baja latencia para responder en tiempo real.
- Filtrado previo en pipelines de agentes: usar el modelo como primera etapa de recuperación (retrieval) antes de un reranker o de un LLM generador, reduciendo el coste computacional del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo es de embeddings y no aplica. El autor de la conversión proporciona únicamente validaciones numéricas y un test de recuperación reducido:

| Medición | F16 | Q8_0 |
|---|---:|---:|
| Similitud coseno mínima vs. fuente (4 fixtures EN/JA) | 0,99999947 | 0,99904990 |
| Similitud coseno mínima de vectores (16 entradas del test de recuperación) | 0,99999898 | 0,99933288 |
| Top-1 coincidente con la fuente (8 consultas) | 8/8 | 8/8 |
| Arranque del servidor | 4,61 s | 3,55 s |
| Primera petición | 43,15 ms | 55,43 ms |
| Mediana en caliente (15 peticiones cortas) | 19,79 ms | 18,57 ms |
| p95 en caliente | 48,70 ms | 41,54 ms |
| RSS del proceso muestreado | 1,53 GB | 0,97 GB |

El autor advierte de que el test de recuperación (8 consultas, 8 descripciones) es demasiado pequeño para sostener afirmaciones generales de calidad, y que no se trata de SkillBench-Venus, SkillRet ni un benchmark de recuperación estándar. Las mediciones se realizaron en un Apple M2 Pro con 16 GB de memoria unificada y macOS 27.2.1.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 639.150.656 bytes (~0,6 GB) y el F16 1.197.629.696 bytes (~1,1 GB); el RSS medido fue de 0,97 GB (Q8_0) y 1,53 GB (F16), sin contar las asignaciones completas de GPU Metal.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre es suficiente; el autor lo probó en Apple Silicon (M2 Pro). Para servidores, una T4, L4 o RTX 3060 en adelante es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM, y también en CPU.
- Opciones de despliegue: llama.cpp con `llama-server --embedding --pooling last` (build reciente con soporte Qwen3 embeddings); también puede usarse vía Ollama si se importa el GGUF, o mediante bindings de llama.cpp.
- Latencia y throughput: mediana en caliente de ~18,5-19,8 ms por petición corta y p95 de ~41-49 ms en M2 Pro con un solo slot; el throughput no se reporta explícitamente, pero con un solo slot y estas latencias se sitúa en decenas de peticiones por segundo en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Skill-Venus-Embedding-0.6B (esta conversión) | 595,8 M | 8.192 (upstream) | GGUF F16/Q8_0 | Apache 2.0 | Especializado en recuperación de skills; validación limitada |
| inclusionAI/Skill-Venus-Embedding-0.6B (original) | 595,8 M | 8.192 | Safetensors | Apache 2.0 | Modelo fuente en Transformers; benchmarks upstream no incluidos en esta información |
| Otros modelos de embeddings de ~0,6B (p. ej., familias Qwen3-Embedding o BGE) | ~0,6 B | Variable | Safetensors/GGUF | Variable | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de datos de rendimiento comparativo verificados con alternativas en la información proporcionada; la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- No es un modelo conversacional ni de generación: solo produce embeddings; no admite chat template ni token EOS.
- La validación de la conversión se limita a entradas cortas; no se ha verificado la calidad ni el rendimiento a la longitud máxima de 8.192 tokens.
- El test de recuperación es de 8 consultas y 8 descripciones, insuficiente para sostener afirmaciones generales de precisión.
- No se ha evaluado la calidad de recuperación en idiomas distintos del inglés y el japonés (fixtures del autor), ni en datasets de producción.
- Riesgo de alucinación no aplica directamente (no genera texto), pero la recuperación puede devolver skills irrelevantes si la consulta no sigue el prefijo de instrucción recomendado.
- La cuantización Q4_K_M fue descartada por fallar un fixture numérico; no se incluye en el repositorio.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la conversión no implica endorsement de inclusionAI; deben respetarse la atribución y la licencia original.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; es una publicación reciente y sin validación comunitaria.
- El repositorio no declara idiomas soportados; la cobertura multilingüe es desconocida.

## Enlaces

- Repositorio Hugging Face de la conversión: https://huggingface.co/masahiroid/Skill-Venus-Embedding-0.6B-GGUF-20261206T234921
- Modelo base: https://huggingface.co/inclusionAI/Skill-Venus-Embedding-0.6B
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
