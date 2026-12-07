# IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF

## Resumen

Qwen4-35B-A3B VAL-APEX NanoPlus V3 es una cuantizacion GGUF del modelo multimodal Qwen4-35B-A3B desarrollada por IsValorum bajo su serie VAL-APEX. El modelo base, de Qwen, es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado para tareas de imagen-a-texto y conversacion multimodal. Esta version concreta empaqueta los pesos en formato GGUF optimizado para llama.cpp, con el objetivo de reducir el espacio en disco y la VRAM necesaria para ejecutar el modelo en hardware de consumo.

La relevancia de esta ficha reside en que la cuantizacion NanoPlus V3 emplea tecnicas de imatrix y una tabla de embeddings por capa (per_layer_token_embd) de 20.480 millones de parametros que se distribuye en dos shards independientes, permitiendo mantenerla en disco o RAM sin consumir VRAM adicional. El repositorio incluye ademas un proyector de vision (mmproj) en Q8_0 y un modulo de prediccion multi-token (mtp) en Q4_0, ambos necesarios para las capacidades multimodales y de decodificacion especulativa.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta pensado para desarrolladores que quieran desplegar un modelo multimodal MoE de gran tamano en estaciones de trabajo con GPU consumer o en servidores con VRAM limitada. La fecha de creacion del repositorio (diciembre de 2026) y el volumen de descargas (12.809) indican una adopcion temprana significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con modulo de vision y prediccion multi-token |
| Parametros totales | 55.518.065.792 (incluyendo embeddings por capa); 35.000 millones en el modelo base |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con mezcla de Q4_0, Q6_K, Q8_0, F16, F32 y BF16 segun componente; shards principales en NanoPlus V3 (11,40 GiB y 22,13 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con shards separados y archivos mmproj y mtp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que permite un coste computacional por token comparable a un modelo denso de 3B mientras se mantiene la capacidad de representacion de un modelo mucho mayor. La arquitectura incorpora un proyector de vision de tipo CLIP (334 tensores, cuantizado en Q8_0 con componentes F32 y F16) para el procesamiento de imagenes, y un modulo de prediccion multi-token (mtp) de 32 tensores que habilita decodificacion especulativa y acelera la generacion.

La cuantizacion VAL-APEX NanoPlus V3 aplica tecnicas de imatrix (matriz de importancia) para preservar las activaciones mas relevantes durante la cuantizacion, y separa la tabla de embeddings por capa (per_layer_token_embd, de 128 x 160.003.584, equivalente a 20.480 millones de parametros) en un shard independiente que puede residir en disco o RAM sin ocupar VRAM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instructivo.
- Procesamiento de imagenes y texto (pipeline image-text-to-text) mediante el proyector de vision incluido.
- Razonamiento multi-paso y soporte de agentes, segun los tags del repositorio (conversational, endpoints_compatible).
- Decodificacion especulativa mediante el modulo mtp, que acelera la inferencia.
- Compatibilidad con llama.cpp y con el agente V-Agent del autor, que integra servidores MCP para busqueda web, lectura de paginas, herramientas de escritorio y descarga de archivos.
- Soporte de cuantizacion GGUF para despliegue en CPU, CUDA y Vulkan.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en escritorio: el modelo puede procesar capturas de pantalla o imagenes junto con texto para responder preguntas sobre el contenido visual, gracias al proyector de vision CLIP incluido en el repositorio.
- Agente local con herramientas: integrado en V-Agent, el modelo puede ejecutar flujos de trabajo con busqueda web (DuckDuckGo), lectura de paginas, descarga de archivos y comandos del sistema, con aprobaciones por accion y espacios de trabajo aislados.
- Analisis de documentos e imagenes en estaciones de trabajo: la separacion del shard de embeddings por capa permite mantener el modelo en RAM o disco y liberar VRAM para el resto de la inferencia, lo que facilita su uso en equipos con 16-24 GB de VRAM.
- Generacion de codigo asistida: el modelo base Qwen4 esta orientado a tareas de codigo y razonamiento; la version GGUF permite integrarlo en editores o pipelines locales sin depender de APIs remotas.
- Prototipado de agentes multi-paso: el modulo mtp y la compatibilidad con llama.cpp permiten iterar rapidamente en entornos de desarrollo con GPU consumer.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente sin telemetria (segun la model card de V-Agent), el modelo es adecuado para procesar datos sensibles sin enviarlos a servicios externos.
- Evaluacion comparativa de cuantizaciones: los distintos niveles (MiniPlus, NanoPlus, MicroPlus) permiten a investigadores medir el impacto de la cuantizacion en calidad y latencia sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el shard principal NanoPlus V3 ocupa 11,40 GiB (sin NGRAM) o 22,13 GiB (con 2 shards), por lo que se necesita al menos 12 GB de VRAM para la configuracion minima y 24 GB para la completa, mas el proyector de vision (585,74 MiB) y el modulo mtp (1,12 GiB).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para la configuracion completa; RTX 4080, 4070 Ti Super o 4060 Ti de 16 GB para la configuracion de 11,40 GiB. Para servidores, A100 o H100 permiten ejecutar el modelo en BF16 (103,46 GiB) o con mayor margen de contexto.
- Cabe en GPU consumer: si, en modelos con 12 GB o mas de VRAM para la configuracion NanoPlus minima; la tabla de embeddings por capa puede mantenerse en RAM o disco para no consumir VRAM adicional.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (Windows 10/11), y motores compatibles con GGUF como Ollama o LM Studio (importacion desde LM Studio o Unsloth Studio segun la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada; el modulo mtp esta disenado para acelerar la decodificacion mediante prediccion multi-token.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B VAL-APEX NanoPlus V3 | 55.518.065.792 (incl. embeddings) | ~3.000 M | No disponible | Apache 2.0 | GGUF | Cuantizacion con imatrix, shards separados, vision y mtp |
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 | 35.000 M (base) | ~3.000 M | No disponible | Apache 2.0 | GGUF | 14,17 GiB / 24,90 GiB; mayor calidad que NanoPlus |
| Qwen4-35B-A3B VAL-APEX MicroPlus V3 | 35.000 M (base) | ~3.000 M | No disponible | Apache 2.0 | GGUF | 9,87 GiB / 20,60 GiB; menor huella, mayor perdida de calidad |
| Qwen/Qwen4-35B-A3B (BF16) | 35.000 M | ~3.000 M | No disponible | Apache 2.0 | Safetensors | Referencia sin cuantizar, 103,46 GiB |

## Limitaciones y advertencias

- Al ser una cuantizacion, la calidad de salida puede degradarse respecto al modelo base BF16, especialmente en tareas de razonamiento complejo o generacion de codigo largo; el nivel NanoPlus es mas agresivo que MiniPlus.
- No se dispone de informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- La longitud de contexto no esta documentada; conviene verificarla en la model card del modelo base antes de usarlo en produccion con ventanas largas.
- Los idiomas soportados no estan declarados; el rendimiento fuera del ingles y el chino puede ser inferior.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener terminos adicionales que conviene revisar en su repositorio original.
- El repositorio incluye enlaces y promociones del autor (Ko-fi, V-Agent); no afectan al uso del modelo, pero deben tratarse como contenido promocional.
- La fecha de creacion (diciembre de 2026) y la nomenclatura Qwen4 sugieren un modelo reciente; verificar la compatibilidad con la version de llama.cpp instalada, ya que puede requerir compilaciones recientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version Abliterated NanoPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Version MiniPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Version MicroPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Referencia BF16 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- V-Agent (agente de escritorio): https://github.com/IsValorum/V-Agent
- Notas de version de V-Agent: https://github.com/IsValorum/V-Agent/releases
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
