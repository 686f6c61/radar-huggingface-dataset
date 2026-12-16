# CanadaApollo6/Qwen3.8-Flash-Next-M3TiS-v2

## Resumen

Qwen3.8-Flash-Next-M3TiS-v2 es un paquete de pesos preparado por el usuario CanadaApollo6 para el motor de inferencia M3TiS, orientado a ejecutar el modelo Qwen3.8-Flash-Next en una GPU de consumo (NVIDIA RTX 3090, 24 GiB de VRAM). No es un modelo entrenado desde cero: todos los tensores proceden de la cuantizacion EXL3 de turboderp a 2,68 bits por peso (revision `2.68bpw_h6_ng8`), y M3TiS solo reagrupa los expertos enrutados en un fichero `experts.m3tis` para evitar construirlos en el primer arranque.

El modelo base es un MoE de 125.000 millones de parametros que activa aproximadamente 6.000 millones por token, con arquitectura hibrida que combina capas de atencion completa con capas recurrentes Gated DeltaNet, mas una torre de vision y una capa MTP. El paquete anade un side-adapter opcional de 21,59 MiB (Ark-GDN V3) que adapta las 12 capas de atencion completa para inferencia de contexto largo con retencion reducida de KV global.

Su relevancia practica es que demuestra un patron de despliegue de un MoE de 125B en 24 GiB de VRAM mediante cuantizacion agresiva, cache de expertos en RAM del host (hasta 38 GiB reservados) y lectura del resto desde NVMe, con un limite de contexto por defecto de 32.768 tokens ampliable a 262.144.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion completa y capas recurrentes Gated DeltaNet, hyper-connections, capa MTP y torre de vision |
| Parametros totales | 125.000 millones (modelo base) |
| Parametros activos | Aproximadamente 6.000 millones por token |
| Longitud de contexto | 32.768 tokens por defecto; hasta 262.144 con `--max-ctx` |
| Tipos de cuantizacion | EXL3 a 2,68 bpw (pack de expertos a 2,5 bpw en 40 capas y 3 bpw en 8 capas) |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (`license_name: qwen-community-1.0`) |
| Formato de pesos | Safetensors (dos shards) + `experts.m3tis` (formato `M3TISPK3`) + `ngram_embedding.safetensors` |

Datos adicionales del paquete: 48 capas x 512 expertos enrutados; tabla de embeddings PLE n-gram de 48,28 GiB; pack de expertos de 36,33 GiB; tamano total del repositorio 144,8 GB; espacio en NVMe requerido 92 GiB.

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un MoE con 125.000 millones de parametros totales y unos 6.000 millones activos por token. Combina 12 capas de atencion completa con 36 capas recurrentes nativas Gated DeltaNet, lo que reduce el coste de memoria KV en contextos largos. Incorpora tambien hyper-connections, expertos compartidos, routers, proyecciones PLE, una capa MTP (multi-token prediction) y una torre de vision, aunque el motor M3TiS ejecuta actualmente el modelo solo como texto.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO en el modelo base. Respecto al paquete, la cuantizacion EXL3 a 2,68 bpw fue realizada por turboderp e incluye la tabla PLE n-gram; M3TiS solo reagrupa los trellis de expertos enrutados en `experts.m3tis` byte a byte, manteniendo el resto de tensores con su dtype, forma y bytes originales. El side-adapter Ark-GDN V3 de `ark-gdn/` (21,59 MiB, 11.225.856 parametros en proyecciones BF16 y router y normas en FP32, menos del 0,01% de 125B) fue destilado contra Qwen3.8-Flash-Next con la herramienta ark-gdn; adapta las 12 capas de atencion completa y deja intactas las 36 capas recurrentes, apuntando a una retencion global de KV del 15% con una rama Gated DeltaNet de coste O(1) para los bloques expulsados.

## Capacidades

- Generacion de texto conversacional y razonamiento, con plantilla de chat incluida (`chat_template.jinja`).
- Procesamiento de imagen y video en el modelo base (pipeline `image-text-to-text`, con `preprocessor_config.json` y `video_preprocessor_config.json`), aunque el motor M3TiS ejecuta actualmente solo texto.
- Inferencia de contexto largo: hasta 262.144 tokens con `--max-ctx`, y con el side-adapter Ark-GDN activado mediante `--ark-gdn`.
- Recuperacion de agujas en contexto largo (needle retrieval) en modo streaming con el adaptador: 7/8 en 4K, 8K y 16K, y 8/8 en 32K en single-needle; 8/8 en 16K en multi-key.
- Capa MTP presente en los shards (sus expertos no estan en el pack), lo que habilita potencialmente decodificacion especulativa en el motor.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, modo thinking ni audio.

## Casos de uso

- Asistente conversacional local en estacion de trabajo con RTX 3090: el modelo puede mantener conversaciones multi-turno con hasta 32.768 tokens de contexto por defecto, lo que cubre sesiones largas de chat y documentos extensos sin salir de la maquina.
- Analisis de documentos largos con contexto extendido: activando `--max-ctx 131072` o 262.144 y el side-adapter Ark-GDN, se pueden procesar contratos, informes o bases de codigo completas con recuperacion de informacion puntual (needle retrieval) verificada hasta 32K.
- Servidor de API local para prototipado: `metis run` levanta un servidor en `http://127.0.0.1:8080`, adecuado para integrar el modelo en herramientas internas de desarrollo sin coste de API externa.
- Investigacion sobre cuantizacion extrema de MoE: el paquete sirve como referencia reproducible de un MoE de 125B a 2,68 bpw con cache de expertos en RAM y streaming desde NVMe, util para estudiar el compromiso entre calidad y memoria.
- Evaluacion de adaptadores de contexto largo: el side-adapter Ark-GDN con `--ark-gdn-threshold-scale` permite comparar retencion de KV global frente a velocidad de decodificacion en tareas de recuperacion, con metricas publicadas de perplejidad en FineWeb-Edu.
- Despliegue en entornos con VRAM limitada: al separar los expertos enrutados del resto de tensores, el motor puede cargar atencion, routers y embeddings en GPU y servir expertos desde host y NVMe, lo que hace viable un modelo de esta escala en 24 GiB.
- Generacion de codigo y tareas tecnicas en local: el modelo base es un LLM generalista de Qwen, aunque no hay benchmarks publicados en la informacion disponible que cuantifiquen su rendimiento en codigo.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden al side-adapter Ark-GDN V3 frente al modelo sin adaptador y al profesor, en validacion FineWeb-Edu (1K / 2K) y en recuperacion de agujas en streaming:

| Metrica | Profesor | Con Ark-GDN (14,1% KV global) | Sin rama GDN |
|---|---|---|---|
| Perplejidad FineWeb-Edu 1K | 8,263 | 8,420 | 8,525 |
| Perplejidad FineWeb-Edu 2K | 8,464 | 8,494 | 9,030 |
| Needle retrieval 4K (scale 1.00) | no disponible | 7/8 | no disponible |
| Needle retrieval 8K (scale 1.00) | no disponible | 7/8 | no disponible |
| Needle retrieval 16K (scale 1.00) | no disponible | 7/8 | no disponible |
| Needle retrieval 32K (scale 1.00) | no disponible | 8/8 | no disponible |
| Multi-key retrieval 16K | no disponible | 8/8 | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: 24 GiB, validado en NVIDIA RTX 3090. El paquete esta disenado explicitamente para esa GPU.
- RAM del host: 64 GiB en la estacion de referencia; el catalogo reserva hasta 38 GiB para la cache de expertos.
- Almacenamiento: 92 GiB en NVMe para el bundle; los expertos no cacheados se leen desde NVMe.
- Sistema operativo: Linux.
- GPU recomendadas: RTX 3090 (24 GiB) como referencia; no se documentan otras GPU en la informacion disponible.
- Opciones de despliegue: motor M3TiS (`metis pull`, `metis run`, `m3tis serve`), con API local en `http://127.0.0.1:8080` y chat en Pi. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requisito de version: hace falta una build de M3TiS que acepte packs sin trellis de expertos enrutados en los shards; builds anteriores fallan con `missing tensor: model.language_model.layers.0.mlp.experts.0.gate_proj.trellis`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-M3TiS-v2 | 125B totales, ~6B activos | 32.768 por defecto, hasta 262.144 | Perplejidad FineWeb-Edu 8,420/8,494 con Ark-GDN; sin benchmarks generales publicados | Qwen Community License 1.0 | Hugging Face, 71 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | 125B totales, ~6B activos | no disponible | Perplejidad FineWeb-Edu 8,263/8,464 (profesor) | Qwen Community License 1.0 | Hugging Face |
| turboderp/Qwen3.8-Flash-Next-exl3 | 125B totales, ~6B activos | no disponible | No disponible | Qwen Community License 1.0 | Hugging Face, revision `2.68bpw_h6_ng8` |

Los tres elementos de la comparativa son el mismo modelo en distintos formatos: el base sin cuantizar, la cuantizacion EXL3 de turboderp y el paquete M3TiS que reagrupa esa cuantizacion. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El motor M3TiS ejecuta actualmente el modelo solo como texto: las capacidades de vision del modelo base no estan disponibles en este despliegue, pese a que los pesos de la torre de vision estan en los shards.
- La cuantizacion a 2,68 bpw (2,5 bpw en 40 capas) introduce perdida de calidad frente al modelo base; la perplejidad en FineWeb-Edu pasa de 8,263 a 8,420 con el adaptador.
- El side-adapter Ark-GDN reduce la retencion de KV global al 14,1% en las pruebas publicadas, lo que puede degradar el recall en tareas que no sean de recuperacion de agujas; el autor recomienda bajar `--ark-gdn-threshold-scale` (por ejemplo a 0,85) cuando el recall importa mas que la velocidad de decodificacion.
- Requiere una build reciente de M3TiS; builds antiguas fallan al cargar el pack.
- El despliegue depende de lectura desde NVMe para los expertos no cacheados, por lo que el rendimiento esta condicionado por la velocidad del disco y por los 38 GiB de cache en RAM.
- La licencia Qwen Community License 1.0 no es una licencia open source estandar; es necesario revisar sus terminos antes de uso comercial.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de este modelo.
- El recuento de parametros de Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El paquete tiene 71 descargas y 0 likes, sin validacion comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/CanadaApollo6/Qwen3.8-Flash-Next-M3TiS-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint EXL3 de turboderp: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3/tree/d660113325e1eba20e760a9063580139bdbdfc22
- Motor M3TiS: https://github.com/CanadaApollo6/M3TiS
- Herramienta ark-gdn: https://github.com/CanadaApollo6/ark-gdn
- Licencia: https://huggingface.co/CanadaApollo6/Qwen3.8-Flash-Next-M3TiS-v2/blob/main/LICENSE
