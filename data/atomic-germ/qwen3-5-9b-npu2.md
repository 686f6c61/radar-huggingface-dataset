# Atomic-Germ/Qwen3.5-9B-NPU2

## Resumen

Qwen3.5-9B-NPU2 es una publicacion derivada del modelo Qwen3.5-9B de Alibaba Qwen, subida por el usuario Atomic-Germ bajo licencia Apache 2.0. Se trata de un modelo causal multimodal (texto e imagen) de 9.000 millones de parametros, construido sobre una arquitectura hibrida que combina capas de atencion lineal Gated DeltaNet con capas de atencion completa con compuertas, organizadas en un patron de 8 bloques de repeticion. El repositorio ocupa 8,7 GB en formato Transformers y declara compatibilidad con vLLM, SGLang y KTransformers.

El modelo base resuelve el problema de unificar comprension visual y lenguaje en una sola pila de parametros mediante entrenamiento de fusion temprana sobre tokens multimodales, de modo que iguala o supera a los modelos Qwen3-VL en razonamiento, codigo, agentes y comprension visual. Su contexto nativo es de 262.144 tokens, extensible hasta 1.010.000, y declara soporte para 201 idiomas y dialectos. La relevancia actual reside en que ofrece capacidades multimodales y de contexto largo en un tamano de 9B, ejecutable en hardware de gama alta de consumo con cuantizacion.

La variante NPU2 no incluye documentacion propia mas alla de la model card heredada del modelo base; no se detalla que modificacion concreta introduce el autor ni si los pesos fueron reempaquetados, destilados o adaptados para aceleradores NPU. Con 27 descargas y ningun "like" en el momento de la consulta, es una publicacion de baja traccion y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con vision encoder: Gated DeltaNet (atencion lineal) + Gated Attention, con MTP (multi-token prediction) |
| Parametros totales | 9B |
| Parametros activos | no disponible (la model card no declara configuracion MoE para esta variante de 9B) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato Hugging Face Transformers (repo de 8,7 GB) |

Detalles arquitectonicos declarados: dimension oculta 4096, 32 capas, embedding de tokens de 248.320 (con padding), FFN de dimension intermedia 12.288. Gated DeltaNet con 32 cabezas lineales para V y 16 para QK, dimension de cabeza 128. Gated Attention con 16 cabezas para Q y 4 para KV, dimension de cabeza 256, RoPE de dimension 64. Salida LM de 248.320 (con padding).

## Arquitectura y entrenamiento

La arquitectura es un transformer causal hibrido con encoder de vision. El layout declarado es 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), es decir, tres capas de atencion lineal por cada capa de atencion completa en cada uno de los ocho bloques. Este diseno busca reducir el coste del contexto largo: las capas Gated DeltaNet escalan de forma lineal con la longitud de secuencia, mientras que las capas de atencion completa, en proporcion 1:3, preservan la capacidad de recuperacion exacta. El modelo incorpora ademas multi-token prediction (MTP) entrenado con varios pasos, lo que habilita decodificacion especulativa nativa y mejora el throughput.

El entrenamiento consta de preentrenamiento y postentrenamiento. La model card menciona fusion temprana sobre tokens multimodales, escalado de reinforcement learning sobre entornos con millones de agentes y distribuciones de tareas progresivamente complejas, y una infraestructura de entrenamiento asincrona para RL con orquestacion de entornos a gran escala. No se especifican el numero exacto de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otro metodo de alineamiento concreto. Tampoco se detalla el proceso de creacion de la variante NPU2 por parte de Atomic-Germ.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto de forma conjunta (pipeline image-text-to-text).
- Razonamiento, codigo y matematicas: la model card declara paridad cross-generacional con Qwen3 y mejora sobre Qwen3-VL en benchmarks de razonamiento, codigo y agentes.
- Comprension visual: descripcion de imagenes, respuesta a preguntas sobre documentos visuales y extraccion de informacion.
- Contexto largo: ventana nativa de 262.144 tokens, con extension declarada hasta 1.010.000, adecuada para repositorios de codigo, audiolibros o expedientes completos.
- Soporte multilingue amplio: 201 idiomas y dialectos declarados.
- Capacidades de agente: la model card menciona entrenamiento RL sobre entornos multiagente y tareas de varios pasos.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque la orientacion a agentes del modelo base lo hace probable.
- Modo thinking: la model card no detalla el uso de etiquetas think para esta variante; no confirmado.
- Inferencia de alto throughput: arquitectura hibrida y MTP orientados a baja latencia.

## Casos de uso

- Analisis de documentacion tecnica escaneada: el modelo puede recibir imagenes de planos, diagramas o PDFs renderizados junto con preguntas en texto y devolver respuestas estructuradas, aprovechando el encoder de vision y el contexto de 262.144 tokens para procesar varios documentos en una sola pasada.
- Revision de codigo en repositorios grandes: con contexto extensible hasta 1.010.000 tokens, es viable cargar modulos completos o varios ficheros y solicitar auditorias de seguridad, refactorizaciones o explicaciones de flujo de control sin truncar.
- Atencion al cliente multimodal: gestion de conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos de producto; la ventana larga permite mantener el historial completo de la sesion y el contexto de la cuenta.
- Extraccion de datos de facturas y formularios: pipeline image-text-to-text para transcribir campos a JSON, adecuado por el soporte nativo de imagenes y por el coste de inferencia contenido de un modelo de 9B.
- Asistente de investigacion multilingue: resumen y comparacion de articulos en distintos idiomas gracias a los 201 idiomas declarados, con capacidad de mantener el hilo entre documentos largos.
- Agente automatizado con herramientas: integracion en orquestadores de agentes para tareas de varios pasos (consulta de APIs, lectura de ficheros, generacion de informes), apoyandose en el entrenamiento RL sobre entornos multiagente declarado por el autor.
- Despliegue en aceleradores NPU: la denominacion NPU2 sugiere un empaquetado orientado a hardware con unidad de procesamiento neuronal; encajaria en entornos de borde o servidores con NPUs dedicadas, aunque el autor no documenta el procedimiento.

## Benchmarks y rendimiento

Resultados declarados en la model card del modelo base para Qwen3.5-9B frente a alternativas:

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible en el extracto | no disponible en el extracto |

El extracto disponible de la model card se interrumpe durante la fila de MMLU-Redux, por lo que no se pueden reproducir el resto de resultados (HumanEval, GSM8K, benchmarks visuales) sin inventar cifras. No se han publicado resultados de benchmarks especificos de la variante NPU2 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 18 GB solo para pesos (9B x 2 bytes), mas overhead de activaciones y cache KV; en la practica 20-24 GB para contexto moderado.
- Cuantizacion a 8 bits: alrededor de 9-10 GB de pesos; a 4 bits, alrededor de 5-6 GB, aunque el autor no publica ficheros GGUF ni cuantizaciones verificadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para contexto largo sin cuantizar; RTX 4090 (24 GB) para BF16 con contexto moderado o cuantizacion.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion agresiva, en GPUs de 8-12 GB; el contexto de 262.144 tokens exige mucha mas memoria por la cache KV y probablemente no sea viable en consumer sin tecnicas de offload.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y KTransformers segun la model card; llama.cpp y Ollama no estan confirmados para esta arquitectura hibrida.
- Latencia y throughput: no disponibles. La arquitectura Gated DeltaNet y el MTP estan disenados para reducir latencia en contexto largo, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (base) | 9B | 262.144 (ext. 1.010.000) | 82,5 | Apache 2.0 | Hugging Face, vLLM, SGLang |
| Qwen3.5-9B-NPU2 | 9B | no documentado de forma independiente | no disponible | Apache 2.0 | Hugging Face (27 descargas) |
| Qwen3.5-4B | 4B | no disponible en el extracto | 79,1 | Apache 2.0 | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B totales (3B activos) | no disponible en el extracto | 80,9 | Apache 2.0 | Hugging Face |
| GPT-OSS-20B | 20B | no disponible en el extracto | 74,8 | no disponible en el extracto | no disponible en el extracto |

La comparacion se limita a los datos del extracto; no se dispone de resultados de la variante NPU2 ni de especificaciones propias que la diferencien del modelo base.

## Limitaciones y advertencias

- La variante NPU2 no documenta que cambios introduce respecto a Qwen3.5-9B; no hay garantia de que el comportamiento coincida con el modelo base.
- Sin validacion comunitaria: 27 descargas y 0 "like" en la fecha de consulta; no hay evaluaciones independientes.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de extraccion de datos de imagenes y en contextos muy largos donde la recuperacion puede degradarse.
- Sesgos no evaluados: la model card no publica analisis de sesgo ni de seguridad para esta variante.
- Idiomas: se declaran 201 idiomas, pero no se aportan metricas por idioma; el rendimiento en lenguas minoritarias puede ser desigual.
- Contexto extendido: la extension hasta 1.010.000 tokens no equivale a recuperacion fiable en toda la ventana; el coste de memoria de la cache KV crece con la longitud.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y cualquier restriccion adicional del autor de la variante.
- Compatibilidad de despliegue: la arquitectura hibrida con Gated DeltaNet puede no estar soportada en todas las versiones de llama.cpp, Ollama o TGI; verificar antes de integrar en produccion.
- Formato de pesos: solo se declara safetensors en Transformers; no hay GGUF ni cuantizaciones oficiales publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atomic-Germ/Qwen3.5-9B-NPU2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
