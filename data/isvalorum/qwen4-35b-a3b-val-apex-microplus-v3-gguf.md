# IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF

## Resumen

Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF es una cuantizacion de muy baja precision del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario independiente IsValorum dentro de su serie de cuantizaciones VAL-APEX. El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidades multimodales (pipeline image-text-to-text) y un total de 55.518.065.792 parametros segun los metadatos de safetensors del repositorio. Esta variante concreta, MicroPlus V3, emplea cuantizaciones de la familia IQ2 (iq2_xs, iq2_xxs) generadas con imatrix, lo que reduce el peso a aproximadamente 9,87 GiB sin las tablas NGRAM y a unos 20,60 GiB en configuracion de dos shards.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano con capacidades de vision en hardware de consumo, a costa de una perdida de calidad significativa derivada de la cuantizacion a 2 bits. El autor distribuye el modelo en dos shards GGUF para poder mantener fuera de VRAM la tabla de embeddings por capa (per_layer_token_embd.weight) de 20,48B parametros, que puede residir en disco o RAM e intercambiarse de forma independiente.

El repositorio incluye ademas ficheros complementarios: un proyector de vision (mmproj) en Q8_0 y un modulo de prediccion multi-token (mtp) en Q4_0. La licencia declarada es Apache 2.0 y el formato es exclusivamente GGUF para llama.cpp y ecosistemas compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal (image-text-to-text); el fichero MTP usa arquitectura qwen4exp |
| Parametros totales | 55.518.065.792 (55,5B) segun safetensors del repo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS, IQ2_XXS (imatrix); ficheros auxiliares Q8_0 (mmproj), Q4_0/Q6_K/BF16/F32 (mtp) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Notas adicionales de la tabla: el repo ocupa 102,0 GB e incluye la tabla NGRAM `per_layer_token_embd.weight` de 20,48B parametros con forma `128 x 160.003.584`. El tamano del modelo sin NGRAM es de 9,87 GiB (un shard) o 20,60 GiB (dos shards). El proyector de vision `mmproj-Qwen4-35B-A3B-Q8_0.gguf` ocupa 585,74 MiB (334 tensores: Q8_0 x83, F32 x224, F16 x27) y el modulo MTP `mtp-Qwen4-35B-A3B-Q4_0.gguf` ocupa 1,12 GiB (32 tensores).

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE), segun indican las etiquetas del repositorio (`moe`) y la nomenclatura "A3B" (que en la convencion de Qwen sugiere aproximadamente 3B parametros activos, aunque este dato no se confirma en la informacion disponible). El pipeline declarado es image-text-to-text, lo que implica un codificador visual acoplado mediante un proyector CLIP, distribuido aqui como fichero `mmproj` independiente en Q8_0.

Esta publicacion no entrena el modelo: es una cuantizacion del checkpoint original realizada por IsValorum con clusters de computo en la nube financiados por el autor. Emplea cuantizacion con matriz de importancia (imatrix) para los formatos IQ2_XS e IQ2_XXS, una tecnica que pondera los pesos segun su relevancia para preservar calidad a precisiones muy bajas. El repositorio incluye tambien un modulo de prediccion multi-token (MTP) que puede habilitar decodificacion especulativa en llama.cpp, y separa la tabla NGRAM de embeddings por capa en shards independientes para gestionar el uso de memoria. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat (etiqueta `conversational`).
- Procesamiento de imagen y texto combinados (image-text-to-text) mediante el proyector de vision incluido.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4, sujetos a la degradacion por cuantizacion a 2 bits.
- Soporte de decodificacion especulativa mediante el modulo MTP incluido (prediccion multi-token).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes y modos de razonamiento extendido: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue local en equipos con VRAM limitada: con 9,87 GiB en un solo shard, el modelo puede cargarse en GPUs de consumo de 12-16 GB, permitiendo experimentar con un MoE multimodal de gran tamano sin infraestructura de datacenter.
- Procesamiento de documentos escaneados con descripcion de imagen: el proyector de vision Q8_0 permite pasar capturas o fotos junto a texto para tareas de extraccion y resumen, aunque la precision baja de los pesos limita la fiabilidad en detalles finos.
- Prototipado de agentes de escritorio: el autor distribuye V-Agent para Windows, que integra llama.cpp y servidores MCP; este GGUF puede cargarse directamente para flujos con busqueda web, lectura de ficheros y comandos.
- Experimentacion con decodificacion especulativa: el fichero MTP Q4_0 permite probar tecnicas de aceleracion de inferencia en llama.cpp con un modelo real de gran tamano.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la perdida de calidad entre IQ2_XS, IQ2_XXS y la referencia BF16 (103,46 GiB) del mismo modelo.
- Entornos con RAM/disco amplios y GPU modesta: la separacion de la tabla NGRAM en shards permite mantener los embeddings en disco o RAM y reservar la VRAM para las capas del transformer.
- Fines educativos: estudio practico de arquitecturas MoE multimodales y del impacto de la cuantizacion extrema en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10-11 GiB para el shard unico sin NGRAM (9,87 GiB de pesos mas overhead de contexto y KV cache); en configuracion de dos shards, unos 21-22 GiB si ambos residen en VRAM, o menos si la tabla NGRAM se mantiene en RAM o disco.
- Proyector de vision: anade 585,74 MiB; modulo MTP: 1,12 GiB adicionales si se usa decodificacion especulativa.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 4090 para el shard unico; A100/H100 no son necesarias para esta variante cuantizada, aunque acelerarian la carga y el throughput.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas para el shard unico; la configuracion de dos shards requiere 24 GB o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (aplicacion del autor con cuatro motores locales), y cualquier frontend compatible con GGUF (Ollama, LM Studio, entre otros, siempre que soporten arquitectura qwen4exp y el formato IQ2).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B VAL-APEX MicroPlus V3 (este) | 55,5B totales | no disponible | IQ2_XS / IQ2_XXS | Apache 2.0 | GGUF, 9,87 GiB / 20,60 GiB |
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 | mismo base | no disponible | mayor precision (14,17 GiB / 24,90 GiB) | Apache 2.0 | GGUF, mismo autor |
| Qwen4-35B-A3B VAL-APEX NanoPlus V3 | mismo base | no disponible | intermedia (11,40 GiB / 22,13 GiB) | Apache 2.0 | GGUF, mismo autor |
| Qwen/Qwen4-35B-A3B (BF16) | 55,5B totales | no disponible | BF16 (103,46 GiB) | Apache 2.0 | safetensors/GGUF upstream |

La comparativa directa con modelos de otros fabricantes no esta disponible en la informacion proporcionada. Dentro de la propia familia VAL-APEX, MicroPlus V3 es la variante mas agresiva en compresion y, por tanto, la de mayor perdida de calidad esperada frente a MiniPlus V3 y la referencia BF16.

## Limitaciones y advertencias

- La cuantizacion IQ2 (2 bits) degrada de forma notable la coherencia, el razonamiento y la fidelidad factual; no es recomendable para produccion con requisitos de calidad estrictos.
- Riesgo elevado de alucinacion y de errores en matematicas y codigo por la perdida de precision de los pesos.
- La tabla NGRAM de 20,48B parametros debe gestionarse con cuidado: si se carga en VRAM, el consumo se dispara; si se mantiene en disco, la latencia puede aumentar.
- El soporte de la arquitectura qwen4exp y de los formatos IQ2 depende de la version de llama.cpp; versiones antiguas pueden no cargar el modelo.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base en la documentacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad de la cuantizacion; conviene validar el comportamiento en el dominio concreto antes de desplegar.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validacion comunitaria significativa.
- El modelo se distribuye sin datos de benchmarks; cualquier afirmacion de rendimiento debe verificarse empiricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MiniPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante NanoPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante MicroPlus V3 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Referencia BF16 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- V-Agent (aplicacion de escritorio del autor): https://github.com/IsValorum/V-Agent
- Descargas de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Documentacion de arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
