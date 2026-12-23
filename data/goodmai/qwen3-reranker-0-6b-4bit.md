# goodmai/Qwen3-Reranker-0.6B-4bit

## Resumen

Qwen3-Reranker-0.6B-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen/Qwen3-Reranker-0.6B, un re-ranker de texto basado en un transformer causal de 0,6 mil millones de parámetros. La conversión la publica el usuario goodmai, partiendo de la versión cuantizada de mlx-community, y está orientada a su ejecución en Apple Silicon mediante la librería MLX y la aplicación Basalt.

El modelo resuelve el problema de la reordenación de resultados en pipelines de recuperación de información: dado un par (consulta, documento), devuelve una puntuación de relevancia calculada como la probabilidad softmax del token "yes" frente a "no" en la última posición del prompt. Es relevante porque permite ejecutar un cross-encoder de calidad en hardware de consumo Apple con un peso en disco de unos 331 MB, sin necesidad de GPU dedicada.

Al tratarse de una cuantización de un modelo base publicado por el equipo Qwen, hereda la licencia Apache 2.0 del original y la arquitectura transformer causal de Qwen3, pero no incluye información propia sobre datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (cross-encoder para ranking) |
| Parametros totales | 0,6B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Affine 4-bit, group_size=64 (~4,5 bits por peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de la familia Qwen3 utilizado como re-ranker de tipo cross-encoder. La puntuación de relevancia de un par (consulta, documento) se obtiene construyendo un prompt con instrucción, consulta y documento, y aplicando softmax sobre los logits de los tokens "no" y "yes" en la última posición; el valor resultante para "yes" es la puntuación de relevancia. El prompt incluye etiquetas think vacías antes de la respuesta, lo que indica que el modelo base se entrenó con modo de razonamiento de Qwen3.

La cuantización se realizó con mlx-lm 0.31.3 aplicando cuantización affine de 4 bits con group_size=64, lo que da aproximadamente 4,5 bits por peso y un tamaño en disco de unos 331 MB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Re-ranking de texto: puntúa pares (consulta, documento) como cross-encoder con salida yes/no convertida a probabilidad.
- Recuperación aumentada (RAG): reordena candidatos devueltos por un retriever previo.
- Clasificación binaria de relevancia mediante el prompt de instrucción configurable.
- Ejecución en Apple Silicon mediante MLX, sin dependencias de CUDA.
- Integración con sentence-transformers y la pipeline text-ranking de Hugging Face.
- Servido local mediante Basalt con API compatible con OpenAI, Anthropic y MCP.
- No se documentan capacidades de generación abierta, visión, audio ni tool calling; el uso previsto es exclusivamente de ranking.

## Casos de uso

- Re-ranking en pipelines RAG: tras recuperar los N documentos más similares con un retriever vectorial, el modelo puntúa cada par (consulta, fragmento) y reordena los resultados antes de pasarlos al LLM generador, mejorando la precisión de las respuestas.
- Búsqueda semántica en aplicaciones de escritorio para macOS: al ejecutarse en MLX sobre Apple Silicon con 331 MB en disco, puede integrarse en aplicaciones nativas Swift que necesiten reordenar resultados localmente sin conexión.
- Filtrado de candidatos en sistemas de preguntas y respuestas: el modelo descarta pasajes irrelevantes asignando probabilidades bajas de "yes", reduciendo el ruido que llega al modelo generador.
- Evaluación de calidad de recuperación: sirve para medir la relevancia de un conjunto de documentos frente a consultas de prueba en tareas de benchmarking interno de motores de búsqueda.
- Asistente de documentación técnica local: combinado con un LLM servido por Basalt, permite consultar manuales o bases de conocimiento internas priorizando los fragmentos más relevantes.
- Clasificación de tickets o incidencias: con una instrucción adecuada, el modelo puntúa si un texto cumple un criterio descrito en la consulta, útil para triaje ligero en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: unos 331 MB de pesos en disco; en ejecución en Apple Silicon se requiere memoria unificada suficiente para cargar los pesos más el contexto, del orden de 1 GB o menos para secuencias cortas.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para GPU NVIDIA, aunque el modelo base Qwen3-Reranker-0.6B puede ejecutarse en ellas con otras cuantizaciones.
- Cabe en cualquier Mac con Apple Silicon; también en GPUs de consumo si se usa la versión original o una cuantización GGUF del modelo base.
- Opciones de despliegue: MLX (mlx-lm), Basalt v0.11.0 o superior con `basalt serve --rerank-model`, y sentence-transformers para la versión original. No se documenta soporte directo de vLLM, llama.cpp u Ollama para esta cuantización MLX concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| goodmai/Qwen3-Reranker-0.6B-4bit | 0,6B | No disponible | MLX 4-bit | Apache 2.0 | Cuantización MLX para Apple Silicon |
| Qwen/Qwen3-Reranker-0.6B | 0,6B | No disponible | safetensors | Apache 2.0 | Modelo base original, precisión completa |
| mlx-community/Qwen3-Reranker-0.6B-4bit | 0,6B | No disponible | MLX 4-bit | Apache 2.0 | Origen de la conversión; misma cuantización |
| BAAI/bge-reranker-base | ~278M | 512 tokens | safetensors | MIT | Re-ranker cross-encoder popular; datos de contexto y rendimiento no verificados aquí |

## Limitaciones y advertencias

- Al ser una cuantización de 4 bits, puede perder algo de precisión frente al modelo base en tareas de ranking finas; no hay benchmarks publicados que cuantifiquen esa pérdida.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño real de los pesos.
- La model card no documenta idiomas soportados ni longitud de contexto; conviene validar ambos en el caso de uso concreto.
- Riesgo de alucinación no aplica en el sentido generativo, pero la puntuación yes/no depende fuertemente del formato exacto del prompt (prefijo, sufijo y etiquetas think); desviarse de la receta reduce la fiabilidad.
- La licencia Apache 2.0 permite uso comercial, pero cada repositorio de Basalt puede tener su propia licencia de pesos según advierte la propia model card.
- El modelo está orientado a Apple Silicon con MLX; en otros entornos habrá que recurrir al modelo base o a otras cuantizaciones.
- No se han publicado resultados de benchmarks para esta versión cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Qwen3-Reranker-0.6B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Origen de la conversión MLX: https://huggingface.co/mlx-community/Qwen3-Reranker-0.6B-4bit
- Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Lanzador web de Basalt: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3-Reranker-0.6B-4bit&role=rerank
- Sitio de Basalt: https://bas-alt.vercel.app
- Índice de agentes (llms.txt): https://bas-alt.vercel.app/llms.txt
- Índice en ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
