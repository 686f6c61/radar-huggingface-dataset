# IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF

## Resumen

Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B realizada por el desarrollador independiente IsValorum bajo la serie VAL-APEX. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen, con 55.518.065.792 parametros totales segun los safetensors del repositorio, aunque el nombre comercial indica 35B totales y 3B activos por token. La cuantizacion MicroPlus V3 ocupa 9.94 GiB sin la tabla NGRAM y 20.67 GiB con los dos shards, lo que la convierte en una de las variantes mas agresivas de la familia (IQ2_XS/IQ2_XXS con imatrix).

El interes de esta ficha reside en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo gracias a la cuantizacion extrema a 2 bits, manteniendo el proyector de vision en Q8_0 y una cabeza de prediccion multi-token (MTP) separada. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial, aunque la cuantizacion a 2 bits introduce degradaciones notables que conviene evaluar por caso de uso.

La relevancia actual viene dada por la popularidad de las cuantizaciones de muy baja precision para modelos MoE con pocos parametros activos: al activar solo una fraccion de los expertos por token, el coste computacional se mantiene bajo aunque el modelo completo no quepa en VRAM, y la tabla de embeddings por capa puede residir en RAM o disco. El repo acumula 9262 descargas en cuatro dias desde su publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con proyector de vision tipo CLIP y cabeza MTP `qwen4exp` |
| Parametros totales | 55.518.065.792 (segun safetensors); el nombre comercial indica 35B totales / 3B activos |
| Parametros activos | 3B (aproximado, segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS, IQ2_XXS con imatrix; proyector de vision en Q8_0; MTP en Q4_0/Q6_K/BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos shards mas `mmproj` y `mtp` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: cada token activa un subconjunto reducido de parametros (aproximadamente 3B de los 35B nominales), lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Incluye un proyector de vision independiente (`clip`, 334 tensores, 585.74 MiB en Q8_0) que habilita la entrada image-text-to-text, y una cabeza de prediccion multi-token (`mtp`, arquitectura `qwen4exp`, 32 tensores, 1.12 GiB) que permite decodificacion especulativa interna.

La cuantizacion de IsValorum aplica IQ2_XS e IQ2_XXS con matrices de importancia (imatrix) sobre los pesos del transformer, manteniendo el proyector de vision en Q8_0 para preservar la calidad multimodal y la cabeza MTP en una mezcla de Q4_0, Q6_K, BF16 y F32. La tabla `per_layer_token_embd.weight` (20.48B parametros, forma 128 x 160.003.584) se distribuye en un shard separado para que pueda residir en disco o RAM sin consumir VRAM adicional, lo que es clave para que el modelo quepa en GPUs de consumo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline declarado `image-text-to-text`.
- Comprension de imagenes a traves del proyector de vision CLIP incluido como archivo `mmproj` separado.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4, no verificadas en esta cuantizacion).
- Prediccion multi-token mediante la cabeza MTP, que acelera la decodificacion especulativa en llama.cpp.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; depende de la plantilla de chat del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente; el ecosistema V-Agent del autor esta disenado para flujos con herramientas MCP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: la model card no menciona etiquetas think para esta variante.

## Casos de uso

- Asistente conversacional local en equipos con GPU de consumo: la variante de 9.94 GiB sin NGRAM permite cargar el modelo en GPUs de 12-16 GB y mantener conversaciones multi-turno sin depender de la nube.
- Procesamiento de documentos con imagenes en escritorio: el proyector de vision Q8_0 permite extraer informacion de capturas, formularios o diagramas dentro de un flujo local, util para privacidad de datos sensibles.
- Agente de escritorio con herramientas: integrable en V-Agent (el agente Windows del propio autor) con servidores MCP para busqueda web, lectura de ficheros y ejecucion de comandos, aprovechando la decodificacion MTP para reducir latencia.
- Prototipado rapido de aplicaciones multimodales: al ser GGUF compatible con llama.cpp, sirve para validar pipelines image-text-to-text antes de invertir en el BF16 de 103.46 GiB.
- Inferencia en entornos con VRAM limitada y RAM abundante: la separacion de la tabla `per_layer_token_embd.weight` en un shard permite mantenerla en RAM o disco y liberar VRAM para las capas del transformer.
- Educacion e investigacion sobre cuantizacion extrema: util para estudiar la degradacion de un MoE multimodal a 2 bits comparandolo con las variantes MiniPlus (14.39 GiB) y NanoPlus (11.58 GiB) de la misma familia.
- Despliegue en estaciones de trabajo sin GPU dedicada: mediante llama.cpp en CPU o Vulkan, aunque con throughput muy reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9.94 GiB para el shard principal sin NGRAM; 20.67 GiB con los dos shards. El proyector de vision anade 585.74 MiB y la cabeza MTP 1.12 GiB.
- GPU recomendadas: RTX 4090 (24 GB) para la variante completa con NGRAM; RTX 4080/4070 Ti Super (16 GB) para el shard principal sin NGRAM; A100/H100 solo si se busca maxima velocidad con el modelo base BF16, no con esta cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB usando la variante sin NGRAM y manteniendo la tabla de embeddings en RAM.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (agente Windows del autor con motores llama.cpp, Strata/PolyStrata y RustingStrata), y cualquier frontend compatible con GGUF (LM Studio, Ollama mediante importacion).
- Latencia y throughput: no disponibles; dependen del hardware y de si se activa la cabeza MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B VAL-APEX MicroPlus V3 (esta ficha) | 55.5B totales / ~3B activos | 9.94 GiB sin NGRAM / 20.67 GiB con NGRAM | no disponible | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B VAL-APEX NanoPlus V3 | mismos | 11.58 GiB / 22.30 GiB | no disponible | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 | mismos | 14.39 GiB / 25.12 GiB | no disponible | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B BF16 (upstream) | 55.5B totales / ~3B activos | 103.46 GiB | no disponible | Apache 2.0 | safetensors en HF |

Las tres variantes VAL-APEX comparten arquitectura y difieren solo en la agresividad de la cuantizacion: MicroPlus prioriza el menor consumo de VRAM, MiniPlus conserva mas calidad y NanoPlus queda en un punto intermedio. No se dispone de datos de benchmarks que permitan cuantificar la perdida de calidad entre ellas.

## Limitaciones y advertencias

- La cuantizacion IQ2_XS/IQ2_XXS es extremadamente agresiva; es esperable una degradacion notable en razonamiento, matematicas y fidelidad de codigo frente al BF16, aunque no se han publicado metricas que la cuantifiquen.
- Riesgo de alucinacion elevado en un modelo a 2 bits, especialmente en tareas que requieren precision numerica o citas factuales.
- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Idiomas soportados no declarados; el comportamiento multilingue puede diferir del modelo base y no esta verificado.
- Longitud de contexto no disponible; conviene consultar la model card del modelo base Qwen4-35B-A3B antes de desplegar en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre la calidad del resultado; la responsabilidad de validacion recae en el usuario.
- El modelo se distribuye en dos shards y requiere gestionar la tabla de embeddings por capa en RAM o disco; una configuracion incorrecta puede provocar errores de carga o consumo excesivo de VRAM.
- La cabeza MTP y el proyector de vision son archivos separados; sin ellos se pierden las capacidades multimodales y de decodificacion especulativa.
- El modelo base se etiqueta como `qwen4exp` en los tags, lo que sugiere caracter experimental; no se recomienda para produccion critica sin evaluacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MiniPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante NanoPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante MicroPlus V3 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- BF16 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- V-Agent (agente Windows del autor): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor: https://ko-fi.com/isvalorum
