# goodmai/Qwen3.8-27B-PV-MACaQ-3bit-Affine-MLX

## Resumen

goodmai/Qwen3.8-27B-PV-MACaQ-3bit-Affine-MLX es una cuantizacion de 3 bits con esquema affine PV-MACaQ del modelo base Qwen/Qwen3.8-27B, publicada por el usuario goodmai. El proceso parte de la variante de 8 bits de mlx-community y aplica una rotacion Walsh-Hadamard por bloques de 64, un pre_scale optimo y un pulido de tipo clip/V-step, con el objetivo de reducir el peso del modelo a 13,02 GB repartidos en tres shards y poder ejecutarlo en Macs de Apple Silicon con 24 GB de memoria unificada.

El modelo se distribuye en formato MLX (safetensors) y esta pensado para servirse con Basalt, un runtime en Swift 6.4 sobre MLX que expone APIs compatibles con OpenAI, Anthropic y MCP. La cuantizacion afecta a 496 modulos del backbone en 3 bits affine (grupo 64, H64), mientras que embed_tokens y lm_head se mantienen en 4 bits affine (grupo 64) y 686 modulos de vision, normalizaciones y conv1d permanecen en BF16.

Su relevancia actual radica en que permite ejecutar un modelo de 27B parametros en hardware de consumo Apple con una perdida de calidad medida: el SQNR medio frente a la version de 8 bits pasa de 13,98 dB con cuantizacion RTN de 3 bits a 15,54 dB con PV-MACaQ, lo que equivale a una reduccion del error cuadratico medio del 29,5 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; incluye modulos de vision, normalizaciones y conv1d) |
| Parametros totales | 27B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine PV-MACaQ (grupo 64, H64) en 496 modulos del backbone; 4-bit affine (grupo 64) en embed_tokens y lm_head; BF16 en 686 modulos de vision, normas y conv1d |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica que cada repositorio de pesos lleva su propia licencia) |
| Formato de pesos | MLX safetensors (3 shards, 13,02 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del modelo base Qwen/Qwen3.8-27B, no un entrenamiento nuevo. La arquitectura subyacente es la del modelo base, un transformer con componentes de vision, normalizaciones y convoluciones 1D. La cuantizacion se aplica de forma selectiva: el backbone se comprime a 3 bits affine con rotacion Walsh-Hadamard por bloques de 64 y un factor pre_scale optimo, seguido de un pulido clip/V-step; las capas de embedding y la cabeza de salida se mantienen en 4 bits affine con grupo 64; y los modulos de vision, normalizaciones y conv1d se conservan en BF16 para preservar su precision.

La innovacion tecnica principal es el esquema PV-MACaQ, que combina la rotacion Walsh-Hadamard con la optimizacion del pre_scale y el pulido posterior para reducir el error de cuantizacion frente a la cuantizacion RTN de 3 bits. Segun la model card, el SQNR medio frente a la version de 8 bits sube de 13,98 dB a 15,54 dB, con una reduccion del MSE del 29,5 %. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion, segun el pipeline declarado (text-generation) y el tag conversational.
- Capacidades de vision, inferidas de la presencia de 686 modulos de vision, normalizaciones y conv1d en BF16.
- Razonamiento, codigo y matematicas: no disponible en la informacion proporcionada; dependen del modelo base Qwen3.8-27B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidad especial: cuantizacion de 3 bits optimizada para Apple Silicon con 24 GB, servida mediante Basalt con APIs OpenAI, Anthropic y MCP.

## Casos de uso

- Inferencia local en Macs de Apple Silicon con 24 GB de memoria unificada: el modelo ocupa 13,02 GB en tres shards, por lo que cabe en el presupuesto de memoria de un Mac de 24 GB y se sirve con Basalt mediante el comando basalt serve --model goodmai/Qwen3.8-27B-PV-MACaQ-3bit-Affine-MLX --rest.
- Servidor local compatible con OpenAI: Basalt expone /v1/*, lo que permite sustituir llamadas a la API de OpenAI por un endpoint local en herramientas y SDK existentes sin cambiar el codigo cliente.
- Integracion con clientes Anthropic: el endpoint /v1/messages permite usar el modelo con herramientas que hablan el protocolo de Anthropic, util en flujos de desarrollo con SDK de Anthropic.
- Orquestacion de agentes mediante MCP: basalt serve --mcp expone el modelo como servidor MCP, adecuado para conectar herramientas y agentes que consumen el protocolo Model Context Protocol.
- Despliegue con decodificacion especulativa y KV cache de 4 bits: el comando de la model card usa --speculative-lookup y --kv-bits 4, lo que reduce la memoria de la cache KV y acelera la generacion en hardware Apple.
- Evaluacion de tecnicas de cuantizacion: el modelo sirve como referencia para comparar PV-MACaQ de 3 bits frente a RTN de 3 bits y frente a la version de 8 bits, con metricas de SQNR y MSE ya publicadas.
- Procesamiento de imagenes combinado con texto: la presencia de modulos de vision en BF16 permite tareas multimodales, aunque no se detallan capacidades concretas en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de calidad de cuantizacion:

| Metrica | RTN 3-bit | PV-MACaQ 3-bit |
|---|---|---|
| SQNR medio (vs 8-bit) | 13,98 dB | 15,54 dB |
| Reduccion de MSE | referencia | -29,5 % |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,02 GB de pesos en tres shards; con KV cache de 4 bits (--kv-bits 4) el consumo adicional es menor, aunque no se proporciona una cifra exacta.
- GPU recomendadas: Apple Silicon con 24 GB de memoria unificada, segun la model card ("fast 24 GB Apple Silicon Macs").
- Cabe en GPU de consumo: si, en Macs de Apple Silicon de 24 GB; no se indica compatibilidad con GPUs NVIDIA ni con CUDA.
- Opciones de despliegue: Basalt (Swift 6.4 / MLX) con basalt serve; el formato MLX safetensors no es directamente compatible con vLLM, llama.cpp, Ollama o TGI segun la informacion disponible.
- Latencia y throughput: no disponible; la model card menciona decodificacion especulativa (--speculative-lookup) y KV cache de 4 bits como opciones de rendimiento, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3.8-27B-PV-MACaQ-3bit-Affine-MLX | 27B (no verificado) | no disponible | 3-bit PV-MACaQ + 4-bit embed/lm_head + BF16 vision/norms | no disponible | MLX safetensors, 13,02 GB, 229 descargas |
| mlx-community/Qwen3.8-27B-8bit | 27B (no verificado) | no disponible | 8-bit | no disponible | MLX, referenciado como origen de la cuantizacion |
| Qwen/Qwen3.8-27B | 27B (no verificado) | no disponible | BF16 (modelo base) | no disponible | Hugging Face, modelo base |

No se dispone de datos de rendimiento de tareas para comparar estos modelos; la unica comparacion cuantitativa disponible es la del SQNR frente a la version de 8 bits.

## Limitaciones y advertencias

- La cuantizacion de 3 bits introduce perdida de calidad frente al modelo de 8 bits y al modelo base; el SQNR medio frente a 8 bits es de 15,54 dB, lo que implica degradacion medible aunque reducida respecto a RTN.
- El recuento de parametros de 27B procede del nombre del modelo base y no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- La licencia no esta disponible en la informacion proporcionada; la model card advierte de que cada repositorio de pesos lleva su propia licencia, por lo que el uso comercial requiere verificar la licencia del modelo base Qwen/Qwen3.8-27B.
- Los idiomas soportados no estan disponibles; no se puede asumir cobertura multilingue sin consultar el modelo base.
- La longitud de contexto no esta disponible, lo que limita la planificacion de casos de uso con contextos largos.
- El formato MLX safetensors restringe el despliegue a entornos Apple Silicon con Basalt o MLX; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- No se han publicado benchmarks de tareas, por lo que no se puede evaluar el impacto de la cuantizacion en razonamiento, codigo o matematicas.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada; dependen del modelo base.
- El modelo tiene 229 descargas y 1 like, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-PV-MACaQ-3bit-Affine-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio Basalt: https://github.com/goodmai/basalt
- Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
