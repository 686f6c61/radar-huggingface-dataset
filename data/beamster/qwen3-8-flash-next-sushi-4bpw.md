# beamster/Qwen3.8-Flash-Next-Sushi-4bpw

## Resumen

Qwen3.8-Flash-Next-Sushi-4bpw es un empaquetado cuantizado del modelo Qwen/Qwen3.8-Flash-Next, desarrollado por el usuario beamster para su motor de inferencia sushi, un fork de mlx-serve especializado en Apple Silicon. No se trata de un modelo nuevo, sino de una distribución de pesos optimizada para ejecutar el modelo base en Macs con 96 GB de memoria unificada, con un equilibrio medido entre calidad (divergencia KL frente al checkpoint bf16) y huella de memoria.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 36.556.177.299 parámetros totales, torre de visión Qwen3-VL (entrada de imagen y vídeo), cabeza MTP (multi-token prediction) y una tabla de embeddings n-gram que se lee desde el SSD y nunca se carga en memoria de GPU. La ventana de contexto alcanza 1.048.576 tokens mediante YaRN x4 sobre los 262.144 nativos.

La relevancia de este pack es práctica: demuestra que un MoE multimodal de ~36,5 mil millones de parámetros puede correr en hardware de consumo Apple con una divergencia KL de 0,0592 y un 92,89% de acuerdo top-1 respecto al bf16, superando en calidad a cuantizaciones alternativas como oMLX oQ5e con 20 GiB menos de memoria. Su principal restricción es que solo funciona con sushi v1.0.0 o superior en macOS 26.2 o posterior, y no carga en transformers, vLLM, mlx-lm ni exllamav3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen3.8-Flash-Next) con atención, GDN, expertos compartidos, hyper-connections, indexer, torre de visión Qwen3-VL y cabeza MTP |
| Parametros totales | 36.556.177.299 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (YaRN x4 sobre 262.144 nativos) |
| Tipos de cuantizacion | Expertos enrutados en EXL3 4 bpw; parte densa en 8-bit affine; tabla n-gram en bf16; KV cache a 8 bits (kv8) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license_name: qwen-community-1.0) |
| Formato de pesos | safetensors (pack propietario de sushi; EXL3 + 8-bit affine + ngram_table.bin) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE con 48 capas de expertos enrutados (512 expertos por capa) más una capa MTP adicional. La parte densa incluye mecanismos de atención, GDN (probablemente gated delta network), expertos compartidos, hyper-connections, un indexer y el embedding y lm_head. Sobre esta base se añade una torre de visión Qwen3-VL que habilita entrada de imagen y vídeo, y una tabla de embeddings n-gram de gran tamaño (95,4 GiB en bf16) que actúa como memoria externa leída desde SSD.

Este pack concreto no entrena nada: es una cuantización. Los expertos enrutados se comprimen a EXL3 4 bpw con un conversor propio del autor, la parte densa se mantiene en 8-bit affine (idéntica en los packs de 3 y 4 bpw) y la tabla n-gram se conserva en bf16. La innovación técnica destacable es la separación entre pesos en memoria de GPU (63,68 GiB) y la tabla n-gram en disco, que permite ajustar la calidad sin consumir VRAM adicional. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento extendido (la model card menciona "xhigh effort" y presupuestos de 12k tokens de razonamiento y 16k de salida).
- Comprensión de imagen y vídeo mediante la torre de visión Qwen3-VL incluida en el pack.
- Predicción multi-token (MTP) para decodificación especulativa y mayor throughput.
- Capacidades de código y matemáticas implícitas en el modelo base (evaluado en MMLU-Pro, OlympiadBench y LiveBench por LLMProbe).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: el modo de razonamiento extendido y la ventana de 1M tokens lo permiten, aunque no hay documentación específica de agentes.
- Memoria externa n-gram que mejora la coherencia en contextos largos sin coste de VRAM.

## Casos de uso

- Análisis de documentos largos en local: con 1.048.576 tokens de contexto, se pueden procesar libros completos, expedientes o bases de código en un Mac de 96 GB sin enviar datos a la nube, algo relevante para sectores con requisitos de confidencialidad.
- Asistencia sobre imagen y vídeo: la torre Qwen3-VL permite describir, resumir o extraer información de capturas, diagramas y clips, integrándose en flujos de trabajo de edición o documentación técnica.
- Razonamiento matemático y científico offline: el rendimiento en OlympiadBench y el modo de razonamiento extendido lo hacen adecuado para resolver problemas complejos en entornos sin conectividad.
- Prototipado de agentes con contexto masivo: la ventana de 1M tokens y la cabeza MTP permiten mantener historiales de conversación y resultados de herramientas muy extensos en un solo contexto.
- Evaluación de calidad de cuantizaciones: el pack incluye métricas KLD y acuerdo top-1 que permiten a investigadores comparar estrategias de compresión sobre el mismo modelo base.
- Generación de código asistida en local para desarrolladores con Mac: aunque no hay confirmación de tool calling, el modelo base y el contexto largo permiten autocompletar y revisar repositorios completos.
- Investigación en eficiencia de inferencia: la separación entre pesos en GPU y tabla n-gram en SSD es un caso de estudio para arquitecturas de memoria jerárquica en hardware de consumo.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (KLD y acuerdo top-1 frente al bf16) y un resultado en el conjunto Hard 50 de LLMProbe. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Pack | Pesos en GPU (GiB) | KLD | Acuerdo top-1 |
|---|---|---|---|
| Sushi-4bpw | 63,68 | 0,0592 | 92,89% |
| oMLX oQ5e | 83,97 | 0,0625 | 92,40% |
| mlx-serve mixed-4-8bit | 70,13 | 0,0818 | 91,39% |
| Sushi-3bpw | 49,33 | 0,1036 | 90,31% |
| Sushi-2.6bpw | 43,95 | 0,1355 | 89,08% |
| oMLX oQ4e | 69,21 | 0,1370 | 88,87% |
| mlx-serve iQ-MLX 3.3bpw | 50,60 | 0,1987 | 86,28% |
| Vontra 4-bit g32 (TensorFold) | 75,60 | 0,2074 | 85,01% |
| Sushi-2bpw | 34,97 | 0,2080 | 85,94% |

| Evaluación | Resultado |
|---|---|
| LLMProbe Hard 50 (MMLU-Pro, OlympiadBench, LiveBench, NIST Juliet) | 45 correctas, 5 incorrectas, 90,0% (llmprobe 0.6.12, xhigh effort, 12k razonamiento / 16k salida, KV y MTP a 8 bits) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 63,68 GiB de pesos en GPU más overhead de KV cache a 8 bits y contexto; el objetivo declarado es un Mac de 96 GB.
- No cabe en un Mac de 64 GB; para ese hardware el autor recomienda el pack Sushi-3bpw.
- Espacio en disco: aproximadamente 159 GiB (63,7 GiB de pesos más 95,4 GiB de tabla n-gram en bf16). Con la tabla de 4 bits se reduce en unos 66 GiB.
- GPU recomendadas: Apple Silicon con 96 GB de memoria unificada (por ejemplo, Mac Studio o MacBook Pro de gama alta). No es compatible con GPU NVIDIA ni con CUDA.
- Cabe en GPU de consumo: solo en configuraciones Apple Silicon de 96 GB o más.
- Opciones de despliegue: exclusivamente sushi v1.0.0 o superior sobre macOS 26.2 o posterior. No carga en transformers, vLLM, llama.cpp, Ollama, TGI, mlx-lm ni exllamav3.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KLD (vs bf16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sushi-4bpw (este pack) | 36,56 B totales | 1.048.576 | 0,0592 | Qwen Community 1.0 | Hugging Face, solo sushi |
| oMLX oQ5e | mismo modelo base | 1.048.576 | 0,0625 | Qwen Community 1.0 | Hugging Face, ecosistema MLX |
| mlx-serve mixed-4-8bit | mismo modelo base | 1.048.576 | 0,0818 | Qwen Community 1.0 | Hugging Face, mlx-serve |
| Sushi-3bpw | mismo modelo base | 1.048.576 | 0,1036 | Qwen Community 1.0 | Hugging Face, solo sushi |

La comparación se limita a cuantizaciones del mismo modelo base, ya que no se dispone de datos de modelos alternativos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con sushi v1.0.0 o superior en Apple Silicon con macOS 26.2 o posterior; no es portable a otros motores ni a hardware NVIDIA.
- Requiere un Mac de 96 GB de memoria unificada; en 64 GB hay que usar el pack de 3 bpw.
- La licencia Qwen Community License 1.0 incluye condiciones específicas para servicios comerciales a gran escala; es necesario revisar el archivo LICENSE antes de un uso comercial.
- La cuantización introduce degradación medible: KLD de 0,0592 y 92,89% de acuerdo top-1, lo que implica aproximadamente un 7% de divergencia en la distribución de tokens respecto al bf16.
- La tabla n-gram en bf16 ocupa 95,4 GiB de disco y se lee desde SSD, por lo que el rendimiento depende de la velocidad del almacenamiento.
- Riesgo de alucinación y sesgos del modelo base: no disponible en la información proporcionada.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe uniforme.
- El resultado de LLMProbe Hard 50 (90,0%) procede de una evaluación del autor con configuración concreta (xhigh effort, 12k/16k tokens) y no es directamente comparable con otros informes.
- No hay confirmación explícita de soporte de tool calling ni de function calling en la documentación disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/Qwen3.8-Flash-Next-Sushi-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pack Sushi-3bpw: https://huggingface.co/beamster/Qwen3.8-Flash-Next-Sushi-3bpw
- Motor sushi: https://github.com/beamivalice/sushi
- Guía de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve (proyecto del que deriva sushi): https://github.com/ddalcu/mlx-serve
- Cuantización mlx-serve mixed-4-8bit: https://huggingface.co/ddalcu/Qwen3.8-Flash-Next-MLX-Serve-mixed-4-8bit
- Cuantización mlx-serve iQ-MLX 3.3bpw: https://huggingface.co/ddalcu/Qwen3.8-Flash-Next-MLX-Serve-iQ-MLX-3.3bpw
