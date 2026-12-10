# IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF

## Resumen

Qwen4-35B-A3B VAL-APEX NanoPlus V3 es una cuantizacion GGUF del modelo multimodal Qwen4-35B-A3B desarrollada por IsValorum bajo su serie VAL-APEX. El modelo base, de Qwen, es un transformer con mezcla de expertos (MoE) que procesa texto e imagen (pipeline image-text-to-text) y que en su forma original en BF16 ocupa 103,46 GiB. Esta version NanoPlus V3 reduce el peso a 11,58 GiB en un solo shard (22,30 GiB si se reparte en dos), lo que la hace desplegable en hardware de consumo.

La cuantizacion emplea tecnicas propias del autor (imatrix, esquemas APEX y NanoPlus) e incluye artefactos auxiliares: un proyector de vision en Q8_0 (585,74 MiB) y un modulo de prediccion multi-token (MTP) en Q4_0 (1,12 GiB). El modelo se distribuye en dos shards GGUF para permitir que la tabla de embeddings por capa `per_layer_token_embd.weight` (20,48 mil millones de parametros, dimension 128 x 160.003.584) permanezca en disco o RAM sin consumir VRAM adicional, lo que resulta clave para ajustar el modelo en GPU modestas.

Es relevante ahora porque ofrece una via practica de ejecutar un modelo MoE multimodal de gran tamano en llama.cpp sobre equipos de consumo, con licencia Apache 2.0 y compatibilidad con endpoints. El repositorio acumula 14.269 descargas y 20 likes desde su creacion el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + imagen), base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (55,5 mil millones) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 mil millones activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF NanoPlus V3 (11,58 GiB un shard / 22,30 GiB dos shards); proyector vision Q8_0; MTP Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj y mtp separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de Qwen, segun indican las etiquetas del repositorio (`moe`) y el nombre A3B. La variante aqui publicada es una cuantizacion, no un reentrenamiento: IsValorum aplica su pipeline VAL-APEX con calibracion imatrix y esquemas NanoPlus V3 para comprimir los pesos originales en BF16 (103,46 GiB) hasta 11,58 GiB en un shard. El repositorio incluye ademas un proyector de vision de arquitectura `clip` (334 tensores, Q8_0/F32/F16) y un modulo de prediccion multi-token de arquitectura `qwen4exp` (32 tensores), que habilita decodificacion especulativa o generacion multi-token.

La innovacion tecnica destacable es la separacion de la tabla de embeddings por capa en un shard independiente: al poder mantenerse en disco o RAM y no en VRAM, el modelo reduce sustancialmente su huella en GPU. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno (tag `conversational`).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con proyector de vision incluido.
- Soporte de cuantizacion GGUF para ejecucion en llama.cpp (CUDA, Vulkan, CPU).
- Decodificacion multi-token mediante el modulo MTP incluido.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes: el autor lo integra en su aplicacion V-Agent, con servidores MCP para archivos, comandos, busqueda web, navegador y descargas, aunque no se detalla si el modelo en si soporta function calling nativo.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en un PC de consumo gracias a su tamano cuantizado de 11,58 GiB, sin depender de APIs externas.
- Analisis de imagenes y documentos: con el proyector de vision Q8_0 incluido, se puede usar para describir imagenes, extraer texto de capturas o responder preguntas sobre contenido visual en flujos de trabajo locales.
- Agente de escritorio con herramientas: integrado en V-Agent, el modelo puede orquestar los siete servidores MCP del autor (sistema de archivos, comandos, busqueda DuckDuckGo, navegador autonomo, descargas HTTP y Hugging Face) para tareas de automatizacion.
- Prototipado de aplicaciones MoE: util para desarrolladores que quieran evaluar el comportamiento de un MoE de 55,5 mil millones de parametros en hardware modesto antes de escalar a la version BF16.
- Despliegue en entornos con VRAM limitada: la separacion del shard de embeddings permite ejecutar el modelo en GPU de 12-16 GB manteniendo la tabla de embeddings en RAM.
- Investigacion en cuantizacion: sirve como referencia para comparar la calidad de los esquemas APEX NanoPlus V3 frente a otras cuantizaciones del mismo modelo base.
- Generacion multi-token acelerada: el modulo MTP incluido permite experimentar con decodificacion especulativa en llama.cpp para reducir latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,58 GiB para el shard principal en NanoPlus V3, mas 585,74 MiB del proyector de vision y 1,12 GiB del MTP si se cargan; la tabla de embeddings por capa (20,48 mil millones de parametros) puede residir en RAM o disco.
- GPU recomendadas: RTX 4090 (24 GB) para el shard completo en VRAM; RTX 4070 Ti / 4080 (12-16 GB) cargando embeddings en RAM; A100 o H100 para la version BF16 de referencia.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas, especialmente con el shard de embeddings fuera de VRAM.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (aplicacion del autor para Windows), y cualquier frontend compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B VAL-APEX NanoPlus V3 (este) | 55,5 mil M | no disponible | GGUF 11,58 GiB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 | 55,5 mil M | no disponible | GGUF 14,39 GiB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B VAL-APEX MicroPlus V3 | 55,5 mil M | no disponible | GGUF 9,94 GiB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B BF16 (upstream) | 55,5 mil M | no disponible | BF16 103,46 GiB | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Al ser una cuantizacion agresiva (11,58 GiB frente a 103,46 GiB en BF16), es esperable cierta perdida de calidad respecto al modelo original, aunque no se han publicado evaluaciones que la cuantifiquen.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos sobre la tasa en esta variante.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El modulo MTP y el proyector de vision son artefactos separados: su carga incorrecta puede degradar el rendimiento o impedir el procesamiento multimodal.
- La tabla de embeddings por capa debe gestionarse con cuidado si se mantiene en RAM, ya que su tamano (20,48 mil millones de parametros) puede superar la memoria disponible en equipos modestos.
- El modelo se distribuye en dos shards; es necesario descargar ambos para un funcionamiento completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version Abliterated NanoPlus: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Version MiniPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Version MicroPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Version BF16 VAL-Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- Aplicacion V-Agent: https://github.com/IsValorum/V-Agent
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
