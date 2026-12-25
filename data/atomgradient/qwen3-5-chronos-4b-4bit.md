# AtomGradient/Qwen3.5-Chronos-4B-4bit

## Resumen

Qwen3.5-Chronos-4B-4bit es un paquete de modelo `llm` sin bloqueo (lockless) publicado por AtomGradient, construido sobre una base Qwen3.5 de 4B y cuantizado a 4 bits. Segun la model card, el artefacto incluye un "puente continuo de manifold de roles de 256 dimensiones" firmado para Chronos v0.7.0, con enrutamiento `AUTO` en menos de 2 ms sobre `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD`, arbitraje Tier-2 `VSP1` sin texto y retransmision Path B.

El modelo esta orientado a despliegue on-device y aprendizaje continuo (tags `on-device` y `continual-learning`), y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 5.5 GB y contiene pesos en formato safetensors. La informacion publica disponible es muy escasa: la model card es un README de arranque rapido centrado en el runtime Chronos, sin ficha tecnica detallada del modelo base, datos de entrenamiento, benchmarks ni composicion del dataset.

Su relevancia radica en proponer un formato de empaquetado y un runtime especifico (Chronos 0.7.0) para ejecutar un modelo Qwen3.5 de 4 bits en multiples backends de hardware, incluyendo CPU y aceleradores de Apple, con un mecanismo de enrutamiento y arbitraje de roles que no depende de texto generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, segun el tag `qwen3_5`); detalles no disponibles |
| Parametros totales | 4B (segun el nombre del modelo); recuento no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (segun el nombre y el tag `4-bit`); esquema concreto no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como un paquete `llm` sin bloqueo para Chronos v0.7.0, con un puente de manifold de roles continuo de 256 dimensiones firmado, enrutamiento `AUTO` por debajo de 2 ms en cinco backends (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`), arbitraje Tier-2 `VSP1` sin texto y retransmision Path B. La base declarada es Qwen3.5, segun el tag `qwen3_5`, pero no se detalla si la arquitectura es densa o MoE, ni la configuracion de capas o atencion.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineamiento, ni sobre innovaciones tecnicas del modelo base. El unico elemento diferencial documentado es el sistema de empaquetado y enrutamiento de Chronos descrito arriba. La cuantizacion a 4 bits se indica en el nombre y en los tags, pero no se especifica el metodo (por ejemplo, GPTQ, AWQ o cuantizacion dinamica).

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen3.5, aunque no se documentan explicitamente en la model card.
- Codigo y matematicas: no disponible en la informacion publicada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan listados).
- Capacidades especiales: enrutamiento `AUTO` entre backends de hardware en menos de 2 ms, arbitraje Tier-2 `VSP1` sin texto y retransmision Path B, propios del runtime Chronos.
- Aprendizaje continuo: el tag `continual-learning` sugiere soporte para actualizacion continua, aunque no se detalla el mecanismo.

## Casos de uso

- Inferencia on-device en portatiles y estaciones de trabajo: el modelo esta empaquetado para ejecutarse con Chronos 0.7.0 sobre `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD`, lo que permite desplegarlo en equipos sin GPU dedicada o con aceleradores integrados.
- Enrutamiento automatico de cargas en entornos heterogeneos: el enrutamiento `AUTO` en menos de 2 ms permite seleccionar el backend adecuado en tiempo de ejecucion, util en flotas con hardware mixto.
- Prototipado de agentes con roles: el puente de manifold de roles de 256 dimensiones y el arbitraje `VSP1` sin texto estan pensados para coordinar roles o subagentes sin depender de texto generado, lo que puede usarse en pipelines de agentes multi-rol.
- Aprendizaje continuo experimental: el tag `continual-learning` apunta a escenarios de actualizacion incremental del modelo, adecuado para investigacion en adaptacion continua.
- Evaluacion de runtimes alternativos: util para comparar el rendimiento de Chronos frente a vLLM, llama.cpp u Ollama en un modelo Qwen3.5 de 4 bits.
- Despliegue con huella reducida: el formato 4-bit y el tamano de repositorio de 5.5 GB facilitan la distribucion en entornos con almacenamiento y memoria limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 5.5 GB, lo que da una cota superior del espacio en disco de los pesos; la VRAM real depende del esquema de cuantizacion 4-bit y del runtime, no detallados.
- GPU recomendadas: no disponible. La model card menciona soporte para `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD`, sin modelos concretos.
- Cabe en GPU de consumo: no confirmado; el tamano de 4B en 4 bits es compatible en principio con GPUs de consumo, pero no hay datos verificados en la informacion proporcionada.
- Opciones de despliegue: runtime Chronos (`chronos-learn==0.7.0`, `chronos-infer==0.7.0`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible, salvo el dato de enrutamiento `AUTO` en menos de 2 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-Chronos-4B-4bit | 4B (segun nombre) | no disponible | Apache 2.0 | Hugging Face (48 descargas) |
| Qwen3.5 4B (base) | 4B (segun nombre) | no disponible | no disponible | no disponible en la informacion |
| Alternativas 4B cuantizadas a 4 bits | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa rigurosa con modelos concretos; la informacion proporcionada no incluye benchmarks ni especificaciones del modelo base Qwen3.5.

## Limitaciones y advertencias

- Informacion tecnica muy escasa: la model card no documenta arquitectura detallada, contexto, idiomas, datos de entrenamiento ni esquema de cuantizacion.
- El recuento de parametros (4B) procede del nombre del modelo y no esta verificado; no debe inferirse VRAM ni tamano de pesos a partir de el.
- Dependencia del runtime Chronos 0.7.0: el despliegue documentado requiere `chronos-learn` y `chronos-infer`, lo que limita la portabilidad frente a runtimes estandar.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card remite a `NOTICE.md` y `LICENSE-weights.txt` para atribucion y licencias upstream, que no se han incluido en la informacion proporcionada.
- Popularidad muy baja (48 descargas, 0 likes) y fecha de creacion reciente (2026-12-15): no hay validacion comunitaria ni reportes de produccion.
- No se documenta soporte multilingue ni de tool calling, por lo que no debe asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-4B-4bit
- NOTICE.md: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-4B-4bit/blob/main/NOTICE.md
- LICENSE-weights.txt: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-4B-4bit/blob/main/LICENSE-weights.txt
