# ggufvault/cellgemma-e4b-i1-GGUF

## Resumen

Cellgemma-e4b-i1-GGUF es una cuantización en formato GGUF del modelo google/cellgemma-e4b, publicada por el usuario ggufvault. El modelo base es una especialización de google/gemma-4-E4B-it orientada a biología computacional: predicción de perturbaciones génicas, transcriptómica de célula única y modelado de expresión génica. Esta versión cuantizada emplea el método IQ4_NL con matrices de importancia (imatrix) generadas por llama.cpp, lo que permite ejecutar el modelo en hardware de consumo con una pérdida de precisión reducida.

El modelo conserva la arquitectura Gemma4ForCausalLM del original, con 7.730.531.626 parámetros totales y una ventana de contexto de 131.072 tokens. El repositorio ocupa 6,3 GB e incluye un único archivo GGUF de 6,31 GB, pensado para despliegue local mediante Ollama, llama.cpp, LM Studio, Jan o Open WebUI.

La relevancia de esta ficha radica en que permite a investigadores y desarrolladores ejecutar un modelo especializado en biología sin necesidad de infraestructura de datacenter, manteniendo la licencia Apache 2.0 del modelo original. No obstante, la información pública disponible sobre el modelo base y sobre esta cuantización es muy limitada: no hay benchmarks publicados, no se detallan idiomas soportados ni composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (gemma4_text) |
| Parametros totales | 7.730.531.626 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL (iMatrix, ~4,50 bpw); protección de tensores de salida/embedding en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Gemma4ForCausalLM, un transformer causal decoder-only de la familia Gemma 4. Esta cuantización no modifica la arquitectura: aplica cuantización no lineal IQ4_NL con matrices de importancia (imatrix) generadas por llama.cpp, manteniendo los tensores de salida y de embedding en Q8_0 para preservar la fidelidad en las capas más sensibles. El resultado es un archivo de 6,31 GB con aproximadamente 4,50 bits por peso, que según la model card supera en calidad a Q4_K_S con un tamaño similar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. La model card del cuantizador no detalla el proceso de entrenamiento del modelo original google/cellgemma-e4b; únicamente indica su linaje (google/gemma-4-E4B-it) y su orientación a tareas de biología computacional. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal más allá de lo que corresponde a la arquitectura Gemma 4 estándar.

## Capacidades

- Generación de texto y razonamiento general, heredadas de la familia Gemma 4.
- Capacidades especializadas en biología: predicción de perturbaciones génicas, análisis de transcriptómica de célula única y modelado de expresión génica (según los tags del repositorio).
- Soporte de tool calling / function calling a través de llama-server con la opción `--jinja`.
- Compatibilidad con flujos de agentes y razonamiento multi-paso mediante servidores OpenAI-compatibles.
- Capacidades multilingües: no documentadas en la información disponible.
- Modo thinking: no documentado en la información disponible.
- Visión y audio: no documentados en la información disponible.
- Ejecución local en CPU y GPU mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Predicción de perturbaciones génicas en investigación: el modelo puede recibir descripciones de experimentos de perturbación (knockout, sobreexpresión) y generar predicciones de cambios en la expresión génica, aprovechando su especialización en transcriptómica y su contexto de 131.072 tokens para incorporar múltiples genes o condiciones en una sola consulta.
- Análisis de datos de célula única: investigadores pueden introducir resúmenes de matrices de expresión single-cell y solicitar interpretaciones o agrupaciones funcionales, con la ventaja de ejecutarse localmente sobre datos sensibles sin enviarlos a la nube.
- Asistente de laboratorio en bioinformática: integrado vía llama-server con API OpenAI-compatible, puede actuar como backend de un chatbot interno que responda preguntas sobre protocolos, genes o resultados experimentales, con tool calling para consultar bases de datos externas.
- Generación de hipótesis biológicas: dado un conjunto de genes diferencialmente expresados, el modelo puede proponer mecanismos o vías relevantes, sirviendo como apoyo a la revisión bibliográfica.
- Procesamiento de literatura científica: con 128K de contexto, puede ingerir artículos completos o múltiples abstracts y extraer relaciones gen-fenotipo, facilitando revisiones sistemáticas.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 6,31 GB, cabe en GPUs como RTX 3060 de 12 GB o RTX 4070, permitiendo a grupos de investigación sin clúster ejecutar inferencia local con Ollama o LM Studio.
- Prototipado de pipelines de biología computacional: desarrolladores pueden validar flujos de extracción de entidades biomédicas o clasificación de textos científicos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~7,7 GB mínimos (6,31 GB del archivo más 1-2 GB de headroom para KV-cache según la model card).
- GPU recomendadas: NVIDIA con soporte cuBLAS (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100); AMD con rocBLAS; Apple Silicon con Metal.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4070 y superiores). En GPUs de 8 GB puede requerir offload parcial de capas a RAM del sistema.
- Opciones de despliegue: Ollama (`ollama run hf.co/ggufvault/cellgemma-e4b-i1-GGUF:IQ4_NL`), llama.cpp (`llama-cli` y `llama-server`), LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cellgemma-e4b-i1-GGUF (este) | 7,73B | 131.072 | Apache 2.0 | GGUF IQ4_NL | Cuantización de google/cellgemma-e4b, orientada a biología |
| google/cellgemma-e4b | 7,73B | 131.072 | Apache 2.0 | safetensors (presumiblemente) | Modelo base original, pesos completos |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | no disponible | Modelo de instrucciones del que deriva el base |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Gemma 4, es probable que herede los sesgos del modelo original, pero no se confirma.
- Riesgo de alucinación: no cuantificado; en dominios científicos especializados el riesgo de generar afirmaciones biológicas plausibles pero incorrectas es relevante y requiere validación experta.
- Limitaciones de contexto o idioma: el contexto es de 131.072 tokens, pero no se especifican los idiomas soportados; se desconoce el rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base google/cellgemma-e4b mantenga efectivamente esa licencia, ya que la model card del cuantizador la declara sin detallar los términos completos (el texto se corta en "Distributed under the ori...").
- La cuantización IQ4_NL introduce pérdida de precisión respecto a los pesos originales; para tareas científicas sensibles conviene validar contra el modelo base en safetensors.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación comunitaria.
- No se documentan resultados de benchmarks ni evaluaciones de calidad de la cuantización.
- El uso en producción requiere verificar el soporte de la arquitectura Gemma 4 en la versión de llama.cpp utilizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/cellgemma-e4b-i1-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Linaje upstream: https://huggingface.co/google/gemma-4-E4B-it
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Análisis de cuantizaciones GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
