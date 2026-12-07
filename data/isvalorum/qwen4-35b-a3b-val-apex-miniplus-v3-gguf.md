# IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF

## Resumen
Qwen4-35B-A3B VAL-APEX MiniPlus V3 es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario independiente IsValorum bajo la serie VAL-APEX. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones de parametros activos por token, disenado por el equipo Qwen para tareas multimodales de imagen-texto a texto. Esta version concreta es una cuantizacion de alta compresion (variante MiniPlus) orientada a ejecucion local en llama.cpp, con un tamano de pesos de aproximadamente 14,17 GiB sin el modulo NGRAM y 24,90 GiB con el.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo, gracias a la combinacion de cuantizacion agresiva, un proyector de vision independiente (mmproj) y una tabla de embeddings por capa (per_layer_token_embd) que se puede intercambiar o mantener en disco/RAM sin consumir VRAM adicional. El autor distribuye el modelo en dos shards GGUF precisamente para facilitar este desacople.

La ficha se centra en la cuantizacion publicada por IsValorum, no en el modelo original de Qwen, y advierte que los datos de arquitectura, entrenamiento y benchmarks del modelo base no se detallan en la informacion proporcionada. Se indica explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, multimodal (image-text-to-text), con modulos auxiliares `qwen4exp` (MTP) y `clip` (vision projector) |
| Parametros totales | 55.518.065.792 (dato real de safetensors del modelo base) |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B); no se detalla en la informacion proporcionada |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado (variantes MiniPlus, NanoPlus, MicroPlus y Abliterated); incluye `Q8_0`, `Q4_0`, `Q6_K`, `F32`, `F16`, `BF16` en modulos auxiliares; cuantizacion principal no detallada |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos shards; incluye `mmproj` (vision) y `mtp` (multi-token prediction) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 55.518 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B. La cuantizacion publicada por IsValorum preserva la arquitectura original e incorpora tres componentes auxiliares en formato GGUF: un proyector de vision (`mmproj`, arquitectura `clip`, 334 tensores, 585,74 MiB en Q8_0/F32/F16), un modulo de prediccion multi-token (`mtp`, arquitectura `qwen4exp`, 32 tensores, 1,12 GiB en Q4_0/Q6_K/BF16/F32) y una tabla de embeddings por capa (`per_layer_token_embd.weight`, 128 x 160.003.584, es decir, 20.480 millones de parametros) que se distribuye como shard independiente para poder permanecer en disco o RAM sin ocupar VRAM.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion. La cuantizacion emplea la tecnica `imatrix` (importance matrix) segun las etiquetas del repositorio, y la serie VAL-APEX se describe como calculada de forma independiente en clusters de computacion en la nube financiados por el autor. La innovacion tecnica destacable de esta publicacion es la separacion en dos shards y el desacople de la tabla de embeddings por capa, que reduce el consumo de VRAM en inferencia local.

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Procesamiento multimodal imagen-texto a texto mediante el proyector de vision `mmproj` (arquitectura `clip`).
- Razonamiento de multiples pasos y uso como agente, segun la orientacion del ecosistema V-Agent del autor.
- Prediccion multi-token (MTP) mediante el modulo `qwen4exp`, que puede habilitar decodificacion especulativa o generacion acelerada.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking: no confirmado en la informacion proporcionada.
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp (CUDA, Vulkan, CPU).

## Casos de uso
- Asistente multimodal local en escritorio: el modelo puede procesar imagenes y texto en un equipo con GPU de consumo gracias a los 14,17 GiB de pesos MiniPlus y al proyector de vision independiente, integrándose en herramientas como V-Agent o llama.cpp.
- Automatizacion de agentes con herramientas: la serie VAL-APEX esta pensada para flujos de agente con servidores MCP (ficheros, comandos, busqueda web, navegador), de modo que el modelo puede orquestar acciones multi-paso en local.
- Analisis de documentos e imagenes: con el modulo `mmproj` se pueden enviar capturas, graficos o paginas escaneadas junto a preguntas en texto para extraccion de informacion.
- Generacion acelerada de texto: el modulo MTP (`qwen4exp`) permite experimentar con decodificacion multi-token para reducir latencia en tareas de generacion larga.
- Despliegue en hardware con VRAM limitada: la separacion en dos shards y la tabla de embeddings en disco/RAM permiten ejecutar el modelo en GPUs de 16-24 GB manteniendo el resto de pesos en cuantizacion MiniPlus.
- Prototipado e investigacion de cuantizaciones: las variantes NanoPlus, MicroPlus y Abliterated permiten comparar calidad y consumo en el mismo modelo base para estudiar el impacto de la cuantizacion.
- Uso comercial: al estar bajo licencia Apache 2.0, puede integrarse en productos propietarios sin obligacion de liberar el codigo, siempre que se respeten las condiciones de la licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 14,17 GiB para los pesos MiniPlus sin el modulo NGRAM; 24,90 GiB con el modulo NGRAM de 2 shards. El proyector de vision anade 585,74 MiB y el modulo MTP 1,12 GiB.
- La tabla `per_layer_token_embd.weight` (20.480 millones de parametros) puede mantenerse en disco o RAM, por lo que no consume VRAM adicional si se configura asi.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs de 16-24 GB (RTX 4090, RTX 4080, A5000) en la variante MiniPlus sin NGRAM, y requiere 24 GB o mas para la variante con NGRAM.
- Cabe en GPU de consumo: si, en la variante MiniPlus de 14,17 GiB; las variantes NanoPlus (11,40 GiB) y MicroPlus (9,87 GiB) caben en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (motor local), y por compatibilidad de formato GGUF, potencialmente Ollama y otros runners basados en llama.cpp; no se confirma soporte de vLLM o TGI para GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 (esta ficha) | 55.518 M | ~3.000 M | No disponible | Apache 2.0 | GGUF (2 shards) | Hugging Face |
| Qwen4-35B-A3B VAL-APEX NanoPlus V3 | 55.518 M (base) | ~3.000 M | No disponible | Apache 2.0 | GGUF | Hugging Face (mismo autor) |
| Qwen4-35B-A3B VAL-APEX MicroPlus V3 | 55.518 M (base) | ~3.000 M | No disponible | Apache 2.0 | GGUF | Hugging Face (mismo autor) |
| Qwen/Qwen4-35B-A3B (BF16) | 55.518 M | ~3.000 M | No disponible | Apache 2.0 | Safetensors (103,46 GiB) | Hugging Face (upstream) |

No se dispone de datos de rendimiento comparado (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion agresiva (MiniPlus, NanoPlus, MicroPlus) degrada la calidad respecto al modelo BF16 original; no se han publicado evaluaciones que cuantifiquen esta perdida.
- No se dispone de informacion sobre sesgos conocidos, tasas de alucinacion ni comportamiento multilingue del modelo base.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar conversaciones o documentos de longitud concreta.
- La separacion en dos shards y la tabla de embeddings en disco/RAM requieren configuracion manual en llama.cpp; un uso incorrecto puede provocar errores de carga o consumo excesivo de VRAM.
- El modulo MTP (`qwen4exp`) y el proyector de vision (`mmproj`) deben cargarse por separado; no todos los runners los soportan.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base upstream y citar adecuadamente al autor de la cuantizacion.
- El autor declara que la cuantizacion se calculo con recursos propios; no hay garantia de soporte ni mantenimiento continuo.
- No se confirma soporte de tool calling, modo thinking ni idiomas especificos; conviene validar estas capacidades antes de usarlas en produccion.

## Enlaces
- Hugging Face (esta cuantizacion): https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Abliterated MiniPlus: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante NanoPlus Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Variante MicroPlus Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Referencia BF16 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (ultima release): https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
