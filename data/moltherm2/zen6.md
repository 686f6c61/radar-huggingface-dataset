# moltherm2/zen6

## Resumen

Zen 6 (27B) es un modelo multimodal y agentico de pesos abiertos publicado por Hanzo AI y Zen LM en colaboracion con Zoo Labs Foundation, con licencia Apache 2.0. Su rasgo diferencial es el almacenamiento nativo de pesos ternarios de 1,58 bits (valores {-d, 0, +d} en grupos de 128) combinado con una rotacion ortogonal de Hadamard que elimina los valores atipicos de activacion, de modo que una cuantizacion tan agresiva conserva precision cercana a densa sin necesidad de reentrenar a posteriori.

La arquitectura es un backbone hibrido con bloques de atencion lineal Gated-DeltaNet intercalados con atencion completa de consultas agrupadas (3:1), MLPs SwiGLU y un proyector visual mmproj, lo que le permite procesar entradas de imagen y texto. Incorpora soporte de tool calling multi-paso con MCP (servidor de contexto de modelos de Hanzo), recuperacion de errores y abstencion calibrada, orientado a agentes que operan sobre sistemas de ficheros, ejecucion de comandos, git y motores de juego.

Su relevancia practica radica en el tamano: aunque el modelo de referencia tiene 27.000 millones de parametros, los empaquetados ternarios ocupan entre 5,95 y 7,63 GB, lo que permite servirlo en GPUs de consumo o incluso CPU, con un borrador especulativo DFlash2 que duplica la velocidad de decodificacion. El repositorio tambien incluye un modelo nano de 2B en PTQ1_0 (~429 MB) pensado para pruebas de integracion en CI en CPU sin coste por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated-DeltaNet (atencion lineal) x3 intercalado con atencion completa GQA x1, MLPs SwiGLU y proyector de vision mmproj |
| Parametros totales | 27B en el modelo insignia; 1.924.404.480 en los pesos registrados en el Hub (variante nano 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria nativa 1.58-bit: PQ2_0 (2.125 bpw, 7,21 GB), PTQ1_0 (1.750 bpw, 5,95 GB), Q2_0 (2.250 bpw, 7,63 GB); borrador DFlash2 en Q8_0 (2,06 GB); proyector visual en Q8_0 (629 MB) y BF16 (931 MB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos GGML 142, 143 y 42); paquetes MLX de 2 bits para Apple Silicon citados en la model card |

## Arquitectura y entrenamiento

El backbone combina bloques de atencion lineal Gated-DeltaNet, que reducen el coste de contexto largo, con bloques de atencion completa de consultas agrupadas en proporcion 3:1. Los pesos lineales y los embeddings de tokens se almacenan en una base ortogonal de Sylvester-Walsh-Hadamard con vectores de signo por canal embebidos en metadatos KV de GGUF (`prism.hadamard.*`); esta rotacion dispersa los valores atipicos de activacion, permitiendo que los pesos ternarios en grupos de 128 mantengan precision comparable a la densa.

El post-entrenamiento se realizo directamente en el espacio ternario con QAT mediante Straight-Through Estimator, usando un optimizador hibrido Muon + AdamW. La model card no detalla el volumen de tokens ni la composicion del dataset, ni indica si hubo RLHF o DPO. Se documentan atribuciones a Qwen (Alibaba Cloud), Bonsai-2 (Prism ML) y DFlash/ProCreations, lo que sugiere ascendencia sobre modelos de la familia Qwen.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Comprension de imagen (pipeline `image-text-to-text`) mediante el proyector visual mmproj.
- Tool calling y function calling: ejecuta etiquetas tool_call y sintetiza respuestas tool_response, con recuperacion de errores y abstencion calibrada cuando la herramienta no aplica.
- Integracion con MCP de Hanzo y herramientas de fs, exec, code, git, test y director de motor de juego.
- Pensamiento agentico multi-paso para tareas de planificacion y ejecucion secuencial.
- Identidad de pesos nativa sin sobrecarga de prompt de sistema, respetando personas de desarrollador personalizadas (por ejemplo, NPCs de Godot o extractores JSON).
- Decodificacion especulativa: borrador block-diffusion DFlash2, busqueda por automata de sufijos SA_SPEC y GuardedDraft.
- Runtimes oficiales: hanzo-engine (CUDA, Metal, ROCm, Vulkan, CPU) y llama.cpp para Q2_0 en upstream b11556+.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Agente de codigo en local: el modelo puede leer ficheros, ejecutar comandos de shell, aplicar cambios con git y correr tests mediante las herramientas MCP; el formato ternario permite servirlo en una unica GPU de consumo y el borrador DFlash2 reduce la latencia de decodificacion.
- Atencion al cliente con contexto multimodal: atiende conversaciones multi-turno y puede procesar imagenes adjuntas (capturas de pedido, recibos) con el proyector mmproj, util en soporte postventa.
- Extraccion estructurada de datos: con su respeto por personas JSON, funciona como extractor de campos sobre documentos e imagenes en pipelines de ingestion.
- Pruebas de integracion LLM en CI/CD sin coste por token: cargando zen6-nano-2b-PTQ1_0.gguf (~429 MB) en runners CPU con llama-server, se ejecutan tests end-to-end de generacion y tool calling en cada PR.
- Control de NPCs y direccion de juego: el modelo acepta personas de desarrollador como directores de escena en Godot y ejecuta acciones de motor a traves de herramientas, con coste de inferencia reducido al servir 27B ternario en local.
- Despliegue en Apple Silicon: con los paquetes MLX de 2 bits se ejecuta en MacBook con mlx-lm, util para prototipado y agentes locales offline.
- Investigacion en cuantizacion extrema: como referencia reproducible de QAT en espacio ternario con rotacion de Hadamard y del efecto de PQ2_0 frente a PTQ1_0 y Q2_0 en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo insignia de 27B: ~6 GB con PTQ1_0, ~7,2 GB con PQ2_0 y ~7,6 GB con Q2_0, mas 629 MB (Q8_0) o 931 MB (BF16) del proyector visual y 2,06 GB del borrador DFlash2 si se usa decodificacion especulativa. En la practica, entre 8 y 12 GB de VRAM para el stack completo.
- GPUs recomendadas: H100, A100 o RTX 4090 para mayor rendimiento; cabe en GPUs de consumo de gama media-alta (RTX 3080/4070 en adelante) gracias a los ~7 GB de los empaquetados PQ2_0 y Q2_0. Con PTQ1_0 (~5,95 GB) es viable incluso en GPUs de 8 GB.
- Modelo nano 2B (PTQ1_0, ~429 MB): se ejecuta en CPU sin GPU, disenado explicitamente para runners de CI.
- Opciones de despliegue: hanzo-engine (soporta CUDA, Metal, ROCm, Vulkan y CPU, con decodificacion especulativa); llama.cpp en version b11556 o superior solo para el formato Q2_0; MLX con mlx-lm en Apple Silicon. El autor ofrece compatibilidad con la API OpenAI `/v1/chat/completions` via `hanzo engine serve`.
- Latencia y throughput: la model card afirma ~2x de velocidad de decodificacion con DFlash2 y califica PQ2_0 como la variante mas rapida via dp4a en CUDA y SIMD en CPU. No se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 6 (27B) 1.58-bit ternario | 27B | No disponible | Apache 2.0 | GGUF (PQ2_0, PTQ1_0, Q2_0), MLX 2-bit |
| Bonsai-2 (Prism ML) | No disponible | No disponible | No disponible | Citado como ascendencia en la model card |
| Familia Qwen (origen declarado) | No disponible | No disponible | No disponible | Disponible, pero los detalles de la variante concreta no constan |
| Zen 6 Nano (2B) | 2B | No disponible | Apache 2.0 | GGUF PTQ1_0 (~429 MB) |

El autor no aporta datos comparados de rendimiento; la model card solo documenta ascendencia sobre Qwen y Bonsai-2.

## Limitaciones y advertencias

- La cuantizacion ternaria de 1,58 bits introduce perdida de precision en tareas sensibles (matematicas exactas, generacion de codigo complejo), aunque el QAT con rotacion de Hadamard la mitiga parcialmente.
- No se han publicado resultados de benchmarks ni evaluaciones independientes; cualquier afirmacion de rendimiento proviene solo del autor.
- Los idiomas soportados no se especifican, por lo que el comportamiento multilingue no esta garantizado.
- La longitud de contexto no se documenta en la informacion disponible.
- Riesgo de alucinacion en tareas de tool calling: aunque el modelo declara abstencion calibrada, la ejecucion de acciones reales (git, shell) sobre sistemas de produccion debe ir acompanada de validacion y permisos restringidos.
- El uso de DFlash2 requiere descargar un fichero adicional de 2,06 GB y limita compatibilidad a hanzo-engine; en llama.cpp solo funciona el formato Q2_0, y no con los borradores especulativos.
- La licencia Apache 2.0 permite uso comercial, pero el fichero NOTICE conserva atribuciones obligatorias a Qwen, Bonsai-2 y DFlash/ProCreations que deben respetarse.
- El modelo esta recien publicado (0 descargas y 0 likes en el momento de la consulta), sin comunidad ni historial de incidencias.

## Enlaces

- Hugging Face: https://huggingface.co/moltherm2/zen6
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.org
- Zoo Labs Foundation: https://zoolabs.io
- Motor de inferencia: https://github.com/hanzoai/engine
