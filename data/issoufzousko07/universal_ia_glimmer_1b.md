# issoufzousko07/Universal_IA_Glimmer_1B

## Resumen

Universal_IA_Glimmer_1B es un modelo de lenguaje causal de 1.047.345.664 parametros publicado por el usuario issoufzousko07 dentro de la serie abierta Universal IA. Se trata de un modelo destilado y podado estructuralmente a partir de Qwen/Qwen3-1.7B (inicializacion Minitron) y entrenado con destilacion de secuencias de meta-models/Muse-Glimmer-1.5-30B, con el objetivo de concentrar capacidades bilingues (ingles y frances), de generacion de codigo Python y de SQL en un peso de 2,09 GB en BF16, aproximadamente 28 veces menor que el modelo profesor de 30B.

El modelo utiliza la arquitectura nativa Qwen3ForCausalLM (18 capas, hidden_size 2048, MLP 4608, 16 cabezas de consulta y 8 de clave/valor con head_dim 128), por lo que no requiere codigo personalizado ni trust_remote_code, y es compatible con transformers, vLLM, SGLang, Ollama y llama.cpp/GGUF. Su relevancia radica en que ofrece una alternativa de bajo consumo para inferencia local y despliegue en el borde con licencia Apache 2.0, aunque con un presupuesto de recuperacion de entrenamiento limitado (14,7 millones de tokens densos en la etapa de recuperacion KL y 29.028 ejemplos en la SFT final).

La ficha recoge exclusivamente los datos publicados en la model card y en los metadatos del Hub; no se han publicado resultados de benchmarks comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, Qwen3ForCausalLM nativa (18 capas, hidden_size 2048, MLP 4608, 16Q/8KV, head_dim 128) |
| Parametros totales | 1.047.345.664 (1,047B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (2,09 GB); compatible con GGUF/llama.cpp y cuantizacion de vLLM, sin niveles concretos publicados |
| Idiomas soportados | Ingles (en), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con la arquitectura nativa Qwen3ForCausalLM. La inicializacion se realizo mediante poda estructurada guiada por activaciones (Minitron, "zero-bus-damage") sobre Qwen/Qwen3-1.7B: se preserva el 100% del bus residual (hidden_size = 2048), el 100% de los embeddings atados y del lm_head, y el 100% de las cabezas de atencion (16Q/8KV con q_norm y k_norm). Solo se podan las 10 capas intermedias con menor Block-Importance (de 28 a 18 capas, fijando las 2 primeras y las 2 ultimas) y el 25% menos activo de neuronas SwiGLU del MLP (de 6144 a 4608).

El entrenamiento se dividio en tres etapas ejecutadas en AMD Instinct MI300X. La etapa 1 es la transferencia de pesos estructurada de 1,72B a 1,047B. La etapa 2 es una recuperacion online con KL Top-64 y entropia cruzada conjunta (0,70 · T² · KL + 0,30 · CE) sobre 14,7 millones de tokens densos de FineWeb-Edu, OpenHermes-FR, instrucciones de codigo Python, consultas SQL y SmolTalk. La etapa 3 consiste en destilacion de secuencias desde Muse-Glimmer-1.5-30B (380 completaciones "gold" recolectadas del backbone BF16 del profesor en frances, ingles, Python y SQL, sobremuestreadas x5) combinada con pares ChatML multilingues, codigo y SQL, con mascara de perdida solo sobre el asistente, hasta una perdida SFT final de 0,93 y respuestas directas con enable_thinking=False. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles y frances con plantilla ChatML.
- Generacion de codigo Python (ejemplo publicado: funcion de primalidad) y consultas SQL.
- Respuestas directas sin modo de razonamiento extendido: la model card emplea enable_thinking=False y las etiquetas think no estan documentadas como soportadas en esta variante.
- Compatibilidad nativa con el ecosistema transformers sin trust_remote_code.
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no documentado; la model card advierte de errores en tareas de razonamiento complejo.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues adicionales fuera de en/fr: no documentadas.

## Casos de uso

- Asistente conversacional local bilingue (ingles/frances): el modelo gestiona dialogos cortos con plantilla ChatML y respuestas directas, adecuado para aplicaciones de escritorio o embebidas donde no se dispone de GPU de gran formato.
- Generacion de funciones Python en editores y asistentes de codigo: con 1.047B parametros y salida directa, se integra en extensiones de IDE o scripts de autocompletado con latencia baja en hardware consumer.
- Generacion y revision de consultas SQL: la model card muestra ejemplos de consultas de agregacion (ORDER BY revenue DESC LIMIT 5), util para asistentes de BI y herramientas de analitica internas.
- Clasificacion, resumen y reescritura de texto bilingue en pipelines por lotes: al caber en 2,09 GB en BF16, permite procesar volumenes altos en CPU o GPU modestas con vLLM u Ollama.
- Despliegue en el borde (edge AI): el modelo esta etiquetado explicitamente para edge-ai y puede ejecutarse en dispositivos con memoria limitada mediante llama.cpp/GGUF, donde un modelo de 30B no es viable.
- Prototipado rapido de asistentes especificos (soporte de primera linea, respuestas tecnicas en FR/EN): util como base para fine-tuning ligero o para pruebas de concepto antes de migrar a modelos mayores.
- Generacion de codigo SQL y Python en entornos aislados sin conexion, aprovechando la licencia Apache 2.0 y la ausencia de dependencias de codigo personalizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta datos de rendimiento de inferencia (throughput en BF16): 72 a 80 tokens/s en mediciones generales, 79,9 tokens/s en el ejemplo de Python y 74,3 tokens/s en el ejemplo de SQL. No se incluyen puntuaciones de MMLU, HumanEval, GSM8K ni de otros conjuntos, ni comparaciones numericas con modelos de referencia.

| Metrica | Valor |
|---|---|
| Throughput BF16 (general) | 72 - 80 tok/s |
| Throughput ejemplo Python | 79,9 tok/s |
| Throughput ejemplo SQL | 74,3 tok/s |
| Benchmarks academicos | no disponible |

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 2,09 GB para los pesos; sumando el estado del decodificador, la KV cache y los buffers de ejecucion, se situa en torno a 2,5-4 GB dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: el modelo fue entrenado en AMD Instinct MI300X, pero para inferencia basta cualquier GPU con al menos 4 GB de VRAM. Se puede ejecutar en RTX 3060, RTX 4060, RTX 4090, A10G, L4, A100 o H100 sin aprovechar plenamente las GPUs de gama alta.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM, y tambien en CPU via llama.cpp con cuantizaciones de 4 bits.
- Opciones de despliegue: transformers (con dtype bfloat16 y device_map="auto"), vLLM (vllm serve issoufzousko07/Universal_IA_Glimmer_1B --dtype bfloat16), SGLang, Ollama y llama.cpp/GGUF; tambien es compatible con text-generation-inference segun los tags del Hub.
- Latencia y throughput estimados: 72-80 tok/s en BF16 segun la model card; la latencia concreta no esta publicada. No se han detallado mediciones en cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / ecosistema | Benchmarks |
|---|---|---|---|---|---|
| Universal_IA_Glimmer_1B | 1.047B | no disponible | Apache 2.0 | safetensors, transformers, vLLM, llama.cpp, Ollama | no disponible (solo throughput 72-80 tok/s) |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible en esta ficha | Apache 2.0 | transformers, safetensors | no disponible en esta ficha |
| meta-models/Muse-Glimmer-1.5-30B (profesor) | 30.0B | no disponible | Apache 2.0 | runtime propio (muse_glimmer) | no disponible en esta ficha |

No se dispone de resultados de benchmarks ni de especificaciones de contexto para los tres modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y ecosistema de despliegue.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al no haberse publicado evaluaciones de sesgo ni de toxicidad, el usuario debe realizar sus propias pruebas antes de producción.
- Riesgo de alucinacion: la propia model card advierte de posibles errores aritmeticos o factuales en tareas de razonamiento multi-paso; recomienda verificar siempre las salidas y el codigo generado.
- Presupuesto de entrenamiento limitado: la recuperacion tras la poda uso 14,7 millones de tokens densos y la SFT final conto con 29.028 ejemplos, por lo que el conocimiento factual general puede ser escaso.
- Limitaciones de contexto e idioma: solo se documentan ingles y frances; la longitud de contexto no esta publicada, y la plantilla de ejemplo usa respuestas directas sin modo de razonamiento extendido (enable_thinking=False).
- Licencia: Apache 2.0 permisiva, compatible con uso comercial. El autor atribuye el modelo base Qwen/Qwen3-1.7B y el profesor Muse-Glimmer-1.5-30B (ambos aparentemente Apache 2.0 segun la model card).
- Caveat de disponibilidad: los metadatos del Hub muestran 0 descargas y 0 likes con fecha de creacion 2026-12-28, por lo que se trata de un modelo recien publicado y sin validacion independiente. El repo ocupa 53,3 GB, muy superior a los 2,09 GB del modelo BF16, lo que sugiere la presencia de artefactos adicionales (por ejemplo, pesos intermedios o checkpoints por etapa).
- No hay evidencia de soporte de tool calling ni de flujos de agentes, y no se mencionan cuantizaciones GGUF publicadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/issoufzousko07/Universal_IA_Glimmer_1B
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Video de presentacion citado en la model card: https://huggingface.co/issoufzousko07/Universal_IA_Glimmer_1B/resolve/main/assets/universal-ia-glimmer-1b-presentation.mp4
