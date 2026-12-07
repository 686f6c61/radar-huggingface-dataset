# IsValorum/Qwen4-35B-A3B-APEX-I-NanoPlus-V3-GGUF

## Resumen

Qwen4-35B-A3B-APEX-I-NanoPlus-V3-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B, realizada de forma independiente por IsValorum dentro de su serie VAL-APEX. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen, con 55.518.065.792 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). La cuantizacion esta pensada para ejecucion local con llama.cpp y ofrece una variante NanoPlus V3 de 11,40 GiB en un solo shard o 22,13 GiB en dos shards, lo que la hace viable en GPUs de consumo con suficiente VRAM.

El trabajo de IsValorum se centra en comprimir agresivamente el modelo manteniendo calidad utilizable, empleando tecnicas de imatrix y una tabla de embeddings por capa (per_layer_token_embd.weight, 20.480 millones de parametros) que se distribuye en un shard separado para poder mantenerse en disco o RAM sin consumir VRAM adicional. El repositorio incluye ademas un proyector de vision (mmproj) en Q8_0 y un modulo de prediccion multi-token (mtp) en Q4_0, lo que confirma que el modelo base es multimodal image-text-to-text.

La relevancia actual de esta ficha radica en que permite desplegar un MoE de 55.500 millones de parametros con capacidades multimodales en hardware asequible, con licencia Apache 2.0 y compatibilidad con el ecosistema llama.cpp y con la aplicacion V-Agent del propio autor. El modelo acumula 12.809 descargas y 20 likes en Hugging Face desde su publicacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text |
| Parametros totales | 55.518.065.792 |
| Parametros activos | Aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variante NanoPlus V3; shards de 11,40 GiB y 22,13 GiB); mmproj en Q8_0/F32/F16; mtp en Q4_0/Q6_K/BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con shards separados y tabla NGRAM swappable |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 55.518 millones de parametros totales y alrededor de 3.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. La cuantizacion APEX-I NanoPlus V3 de IsValorum emplea tecnicas de imatrix para preservar la calidad de los pesos durante la compresion, y separa la tabla `per_layer_token_embd.weight` (128 x 160.003.584, equivalente a 20.480 millones de parametros) en un shard independiente que puede residir en disco o RAM sin ocupar VRAM. El repositorio incluye tambien un proyector de vision `mmproj` de arquitectura clip con 334 tensores y un modulo de prediccion multi-token `mtp` de arquitectura qwen4exp con 32 tensores, lo que sugiere que el modelo base incorpora decodificacion especulativa mediante prediccion multi-token.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card del autor de la cuantizacion no detalla estos aspectos, y la informacion proporcionada no incluye la model card original de Qwen. La innovacion tecnica destacable de esta release es la distribucion en dos shards con tabla NGRAM intercambiable, que permite ajustar el uso de memoria y VRAM segun el hardware disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline image-text-to-text que indica soporte de entrada de imagenes ademas de texto.
- Procesamiento multimodal: el proyector de vision `mmproj-Qwen4-35B-A3B-Q8_0.gguf` (585,74 MiB) habilita la interpretacion de imagenes junto con texto.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Prediccion multi-token (mtp) que puede acelerar la decodificacion mediante tecnicas especulativas.
- Compatibilidad con llama.cpp y con la aplicacion V-Agent, que integra siete servidores MCP para flujos de agente (ficheros, comandos, busqueda web, navegador autonomo, herramientas de escritorio, descargas HTTP y Hugging Face).
- Soporte de tool calling y function calling a traves del ecosistema de agentes de V-Agent (no se confirma de forma explicita en la model card del modelo base).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local con vision: el modelo puede mantener conversaciones multi-turno e interpretar imagenes adjuntas gracias al proyector `mmproj`, lo que permite construir asistentes de escritorio que describan capturas, diagramas o documentos escaneados sin enviar datos a la nube.
- Agente de escritorio automatizado: integrado en V-Agent, el modelo puede orquestar los siete servidores MCP para leer ficheros, ejecutar comandos, buscar en DuckDuckGo, navegar de forma autonoma y descargar recursos, con aprobaciones por accion y espacios de trabajo aislados.
- Generacion de codigo en pipelines locales: al ejecutarse con llama.cpp en CUDA, Vulkan o CPU, el modelo puede integrarse en flujos de revision de codigo o generacion de tests en maquinas sin GPU de datacenter, manteniendo el codigo dentro de la infraestructura del usuario.
- Procesamiento de documentos con OCR asistido: la combinacion de entrada de imagen y contexto de texto permite extraer y resumir informacion de facturas, formularios o capturas, con la tabla NGRAM en RAM para no consumir VRAM adicional.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante NanoPlus V3 de 11,40 GiB cabe en GPUs con 12-16 GB de VRAM, lo que habilita prototipado de agentes y chatbots en equipos de desarrollo sin acceso a clústeres.
- Investigacion sobre cuantizacion y MoE: el repositorio separa shards y ofrece una tabla de embeddings por capa swappable, lo que facilita experimentos academicos sobre el impacto de la cuantizacion en modelos de mezcla de expertos y sobre el uso de prediccion multi-token.
- Busqueda y lectura web asistida: mediante el servidor MCP de busqueda y lectura de paginas, el modelo puede resumir resultados y responder preguntas sobre contenido web actual, util para tareas de monitorizacion o investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante NanoPlus V3 ocupa 11,40 GiB en un solo shard o 22,13 GiB en dos shards; el shard de la tabla NGRAM (20.480 millones de parametros) puede mantenerse en disco o RAM sin consumir VRAM adicional.
- Proyector de vision: 585,74 MiB adicionales para el `mmproj` en Q8_0.
- Modulo de prediccion multi-token: 1,12 GiB adicionales para el `mtp` en Q4_0.
- GPU recomendadas: no disponibles de forma explicita; por tamano, una GPU con 12-16 GB de VRAM puede alojar la variante de un shard, y una con 24 GB o mas permite la variante de dos shards junto con el proyector y el modulo mtp.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM para la variante de un shard; la variante de dos shards requiere 24 GB o el uso de RAM/offload.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (con motores llama.cpp, Strata/PolyStrata, Strata Rust/RustingStrata y Project Maya opcional), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-APEX-I-NanoPlus-V3-GGUF | 55.518.065.792 | ~3.000 millones | no disponible | Apache 2.0 | GGUF | Hugging Face, 12.809 descargas |
| Qwen4-35B-A3B (BF16 upstream) | 55.518.065.792 | ~3.000 millones | no disponible | Apache 2.0 | safetensors/BF16 | Hugging Face |
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 | 55.518.065.792 | ~3.000 millones | no disponible | Apache 2.0 | GGUF | Hugging Face, 14,17 GiB / 24,90 GiB |
| Qwen4-35B-A3B VAL-APEX MicroPlus V3 | 55.518.065.792 | ~3.000 millones | no disponible | Apache 2.0 | GGUF | Hugging Face, 9,87 GiB / 20,60 GiB |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos de otros desarrolladores. La diferencia principal entre las variantes VAL-APEX es el nivel de compresion: MicroPlus V3 es la mas agresiva (9,87 GiB), NanoPlus V3 es intermedia (11,40 GiB) y MiniPlus V3 es la mas conservadora (14,17 GiB).

## Limitaciones y advertencias

- Al tratarse de una cuantizacion agresiva, es esperable cierta perdida de calidad respecto al modelo BF16 original; el autor no publica metricas de degradacion en la informacion disponible.
- La model card no detalla sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta variante.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre los idiomas cubiertos, lo que limita la planificacion de despliegues multilingues.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento del modelo en produccion.
- La distribucion en dos shards con tabla NGRAM swappable anade complejidad operativa: es necesario gestionar la ubicacion de la tabla en disco o RAM y verificar la compatibilidad del runtime.
- El modulo `mtp` y el proyector `mmproj` son ficheros separados; su omision desactiva la prediccion multi-token o la capacidad de vision respectivamente.
- El repositorio depende de la aplicacion V-Agent para algunas funciones de agente; su uso fuera de ese ecosistema requiere configurar manualmente los servidores MCP.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-APEX-I-NanoPlus-V3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MiniPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MiniPlus V3 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus V3 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MicroPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Variante MicroPlus V3 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Version BF16 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- Aplicacion V-Agent (releases): https://github.com/IsValorum/V-Agent/releases/latest
- Documentacion de arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum
