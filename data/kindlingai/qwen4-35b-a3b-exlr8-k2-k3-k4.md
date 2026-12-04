# kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4

## Resumen

Qwen4-35B-A3B-exlr8-k2-k3-k4 es una cuantizacion multi-anchura del modelo multimodal Qwen4-35B-A3B desarrollada por kindlingai. Se trata de un MoE hibrido con 35.000 millones de parametros totales y 3.000 millones activos por token, que combina 30 capas de atencion lineal Gated DeltaNet con 10 capas de atencion GQA completa, torre de vision y un drafter MTP nativo para decodificacion especulativa. El modelo base lo desarrolla el equipo Qwen (Alibaba).

La innovacion principal de esta distribucion es el formato exlr8 v4, que almacena los 256 expertos enrutados de las 40 capas MoE (10.240 slots) en tres anchuras trellis independientes (k2, k3 y k4) dentro de un mismo repositorio. El usuario selecciona la anchura en tiempo de carga mediante un manifiesto, lo que permite ajustar el consumo de VRAM al hardware disponible sin descargar variantes separadas. Los pesos no expertos, expertos compartidos, vocabulario, torre de vision y drafter MTP permanecen en BF16.

El interes practico reside en que permite ejecutar un modelo multimodal de 35B con contexto nativo de 1.048.576 tokens en GPUs de consumo de 24 GiB (variante k3) o incluso en sistemas con memoria unificada como DGX Spark. La tabla PLE de Layer-1 se mantiene en RAM de host o se transmite desde NVMe, liberando VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido multimodal (Qwen4MoeForConditionalGeneration, model_type "qwen4_moe"): 30 capas Gated DeltaNet linear attention + 10 capas GQA full attention, Hyper-Connections de 4 flujos |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (top-8 de 256 expertos enrutados por token) |
| Longitud de contexto | 1.048.576 tokens nativos (max_position_embeddings) |
| Tipos de cuantizacion | exlr8 v4 trellis en tres anchuras: k2 (2 bpw), k3 (3 bpw), k4 (4 bpw); codebook mul1 (0x83DCD12D), redondeo FP8 E4M3; KV cache FP8; cabezas int4_g32; pesos densos BF16 o MXFP8 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (trellis empaquetado para expertos; BF16 para densos, vision, MTP y PLE), manifiestos JSON |
| Tamano del repositorio | 85,67 GB (79,79 GiB, 351 archivos) |
| Vocabulario | 248.320 tokens (embeddings y lm_head no atados) |
| Vision tower | 27 capas BF16, patch_size 16, spatial_merge_size 2 |
| Drafter MTP | 1 capa de atencion completa, BF16 |
| Tabla PLE | 160.003.584 x 128 BF16, 40,96 GB en disco, residente en host |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE hibrido multimodal. El decoder consta de 40 capas: 30 usan Gated DeltaNet (atencion lineal) y 10 usan GQA completa (capas 3, 7, ..., 39) con 16 cabezas de atencion, 2 cabezas KV, head_dim 256 e indexadores dispersos QSA de bloque 4. Cada capa MoE contiene 256 expertos enrutados con top-8 activo, moe_intermediate_size de 512 y 4 mitades de 128 canales por proyeccion, mas un experto compartido con compuerta de intermediate_size 512. Las Hyper-Connections de 4 flujos con rango bajo (hc_count=4, hc_lowrank=256, hidden_size=2048) conectan las capas.

La cuantizacion exlr8 v4 sustituye exclusivamente los pesos de los expertos enrutados por estados trellis decodificados con el codebook mul1 y redondeados a FP8 E4M3 antes de aplicar la transformada de Hadamard y los vectores laterales. El resto del modelo (capas densas, experto compartido, embeddings, lm_head, torre de vision y drafter MTP) se conserva en BF16. La tabla PLE de Layer-1, con 160 millones de entradas de 128 dimensiones, se empaqueta como binario alineado a 4 KiB y se transmite desde RAM de host o NVMe, de modo que no ocupa VRAM en GPUs discretas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada. La decodificacion especulativa se apoya en el drafter MTP nativo de una capa, activable con la opcion mtp 2 del runtime Tessera.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline image-text-to-text permite entrada conjunta de imagen y texto.
- Procesamiento de vision: torre de 27 capas BF16 con patch_size 16 y spatial_merge_size 2 para tareas de comprension de imagen.
- Razonamiento multi-paso: el runtime expone default-reasoning-effort con valor high, lo que sugiere modos de razonamiento extendido.
- Decodificacion especulativa nativa: drafter MTP de 1 capa integrado en el repositorio (dense/exlr8-mtp.safetensors).
- Contexto largo: hasta 1.048.576 tokens nativos, con configuraciones practicas de 32K a 64K segun VRAM.
- Soporte multilingue limitado a ingles y chino.
- Capacidad de servir multiples slots concurrentes (hasta 4 slots en las configuraciones documentadas).
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos con imagen: la ventana nativa de 1M tokens permite procesar informes, contratos o expedientes completos junto con sus figuras y tablas en una sola pasada, usando la variante k3 en una RTX 4090 con KV cache FP8.
- Asistencia multimodal en local para desarrolladores: un modelo de 35B con vision ejecutable en una GPU de 24 GiB permite prototipar aplicaciones de captioning, VQA o extraccion de datos de imagenes sin depender de APIs externas.
- Procesamiento por lotes en DGX Spark: la variante k4 con 4 slots y 32K de contexto aprovecha la memoria unificada del GB10 para servir varias peticiones concurrentes con mayor fidelidad de pesos (4 bpw).
- Investigacion sobre cuantizacion trellis: el repositorio incluye tres anchuras del mismo modelo, lo que permite comparar calidad y latencia entre 2, 3 y 4 bpw con el mismo codigo de carga, util para estudios de compresion de MoE.
- Despliegue en entornos con RAM de host abundante: la tabla PLE de 40,96 GB transmitida desde NVMe o RAM permite ejecutar el modelo en GPUs discretas de 20-24 GiB con al menos 64 GB de RAM de sistema.
- Generacion de codigo y texto tecnico bilingue (en/zh): adecuado para equipos que trabajan con documentacion y bases de codigo en ingles y chino, con contexto suficiente para repositorios completos.
- Evaluacion de decodificacion especulativa: el drafter MTP nativo permite medir aceleraciones de inferencia en produccion con la opcion mtp 2 del runtime Tessera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM medida en runtime: 17,56 GiB (k2, RTX 3090, 32K, 1 slot, MTP2); 18,38-19,13 GiB (k3, RTX 3090, 32K, 1 slot, KV FP8); 26,43 GiB (k4, DGX Spark, 32K, 4 slots, memoria unificada).
- Pesos en GPU (excluyendo PLE en host): 16,49 GB (k2), 20,52 GB (k3), 24,55 GB (k4).
- Espacio en disco por variante (incluyendo PLE): aproximadamente 57,5 GB (k2), 61,5 GB (k3), 65,5 GB (k4).
- GPUs objetivo: RTX 3090 y RTX 4090 (24 GiB) para k3; RTX 5090, RTX PRO 6000 y sistemas de memoria unificada DGX Spark GB10 para k4; GPUs de 20-24 GiB con margen para KV en k2.
- RAM de host recomendada: al menos 64 GB para mantener la tabla PLE residente, o NVMe rapido para transmision bajo demanda.
- Runtime: exclusivamente Tessera (kindlingai/tessera, commit >= 373ffd5a5412 para soporte MTP nativo de Qwen4). No se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Aceleracion Blackwell: la opcion weight-dtype mxfp8 usa tensor cores MXFP8 nativos; debe omitirse en Ampere, Ada y Hopper.
- Throughput y latencia: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-exlr8 (este) | 35B totales, 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, runtime Tessera | Cuantizacion trellis k2/k3/k4, multimodal, MTP nativo |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1.048.576 | Apache 2.0 | Hugging Face | Pesos BF16 originales, mayor huella de VRAM |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Alucinacion: no se documentan evaluaciones de fidelidad ni tasas de alucinacion para esta cuantizacion; las anchuras k2 y k3 degradan la precision de los expertos respecto a BF16.
- Dependencia total del runtime Tessera: no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- Requisito estricto de formato: los cargadores deben decodificar con el codebook mul1 y redondear a FP8 E4M3 antes de la transformada de Hadamard; implementaciones incorrectas producen salidas invalidas.
- La tabla PLE de 40,96 GB exige RAM de host abundante o NVMe rapido; en sistemas con poca RAM el rendimiento se degrada por la transmision.
- La opcion reuse-prefix queda inactiva cuando se habilita MTP, lo que afecta a la eficiencia en cargas con prompts repetidos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden estar sujetos a obligaciones adicionales no detalladas en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni informes independientes de calidad.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agenticos sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio exlr8 y especificacion de formato: https://github.com/kindlingai/exlr8
- Especificacion FORMAT.md: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Runtime Tessera: https://github.com/kindlingai/tessera
