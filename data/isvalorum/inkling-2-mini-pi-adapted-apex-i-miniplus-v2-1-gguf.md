# IsValorum/Inkling-2-Mini-pi-adapted-APEX-I-MiniPlus-V2.1-GGUF

## Resumen

Inkling-2-Mini-pi-adapted-APEX-I-MiniPlus-V2.1-GGUF es una cuantizacion GGUF del modelo base `harness-hub/Inkling-2-Mini-pi-adapted`, publicada por el usuario IsValorum bajo la serie de cuantizaciones APEX. El modelo base es un transformers de tipo Mixture-of-Experts (MoE) con capacidades multimodales (image-text-to-text), adaptado mediante LoRA para flujos agenticos y de programacion (tags `agentic`, `coding`, `lora`, `harness-adapter`). Cuenta con 26.070.385.152 parametros totales segun los pesos en safetensors del modelo base, y se distribuye en un repositorio de 13,0 GB.

La relevancia de esta publicacion radica en que ofrece una version cuantizada con mapa de tensores auditado y mezcla de precisiones por tensor (Q4_K, Q6_K, Q8_0 y F32 segun la capa), orientada a ejecucion local en llama.cpp y en el agente de escritorio V-Agent del mismo autor. El modelo esta pensado para cargas de trabajo de agentes (tool calling, uso de MCP, razonamiento multi-paso) y generacion de codigo, y mantiene la licencia Apache 2.0 del modelo base.

No se dispone de informacion publica sobre la longitud de contexto, los idiomas soportados ni los detalles del entrenamiento del modelo base en la informacion proporcionada; la ficha refleja unicamente los datos verificables del repositorio y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal (image-text-to-text), segun tags del repositorio |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla por tensor: Q4_K, Q6_K, Q8_0 y F32 (mapa auditado); tier MiniPlus de 12,09 GiB; tier NanoPlus de 10,23 GiB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales del base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con capacidad multimodal (pipeline `image-text-to-text`), segun los tags del repositorio. La model card del cuantizador no detalla el numero de expertos, la dimension oculta ni la composicion del dataset de entrenamiento. Los tags indican que el modelo base fue adaptado con LoRA (`pi-adapted`, `harness-adapter`, `harbor`, `pi`) para tareas agenticas y de programacion, aunque no se especifica el volumen de datos de la adaptacion ni si hubo RLHF o DPO.

La innovacion tecnica documentada en esta publicacion es la cuantizacion quirurgica por tensor: el mapa auditado del GGUF asigna precisiones distintas a cada grupo de tensores. Por ejemplo, `output.weight` en Q6_K, `token_embd.weight` en Q4_K, las proyecciones de atencion (`attn_q`, `attn_k`, `attn_v`, `attn_output`) en Q4_K o Q6_K segun el bloque, y tensores sensibles como `attn_k_conv`, `attn_post_conv`, `attn_q_clip`, `attn_rel_bias`, `attn_rel_clip` y `output_res_query` en F32. Los tensores `attn_gate` y `attn_sink_proj` se mantienen en Q8_0. Esta estratificacion busca preservar la fidelidad numerica en las capas mas sensibles al coste de un mayor tamano de archivo. La nomenclatura de tensores (`attn_rel`, `attn_rel_bias`, `attn_rel_clip`, `attn_sink_proj`, `attn_res_query`) sugiere mecanismos de atencion relativa y de sink, aunque la model card no los describe en detalle.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento agentico y multi-paso: el modelo esta adaptado para flujos de agente (tags `agentic`, `agents`, `harness-adapter`).
- Generacion y asistencia de codigo (tag `coding`).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, tag `vision`).
- Integracion con herramientas y function calling a traves del ecosistema V-Agent, que incluye siete servidores MCP para ficheros, comandos, busqueda web, navegador autonomo, herramientas de escritorio, descargas HTTP y Hugging Face.
- Ejecucion local en llama.cpp con backends CUDA, Vulkan y CPU, y en los motores Strata/PolyStrata y Strata Rust del agente V-Agent.
- Compatibilidad con endpoints (`endpoints_compatible` segun tags).

## Casos de uso

- Agente de escritorio local: el modelo puede ejecutarse en V-Agent sobre llama.cpp y operar herramientas MCP (lectura de ficheros, ejecucion de comandos, busqueda web) con aprobaciones por accion y espacios de trabajo aislados, lo que permite automatizar tareas de oficina sin enviar datos a la nube.
- Asistencia de programacion en local: con el tag `coding` y soporte de tool calling, puede integrarse en flujos de edicion de codigo y comprobaciones de sintaxis que V-Agent ya ofrece, manteniendo el codigo en la maquina del desarrollador.
- Automatizacion de navegacion web: a traves del servidor MCP de navegador autonomo y busqueda DuckDuckGo, el modelo puede planificar pasos de navegacion y extraer informacion de paginas para tareas de investigacion.
- Procesamiento de documentos con vision: al ser image-text-to-text, puede recibir imagenes junto a texto, util para extraer informacion de capturas, diagramas o documentos escaneados dentro de un pipeline agentico.
- Descarga y gestion de modelos: el agente puede buscar en Hugging Face, estimar el encaje de hardware y descargar ficheros GGUF con verificacion SHA-256, usando el modelo como planificador de esas operaciones.
- Despliegue en estaciones de trabajo con GPU de consumo: el tier MiniPlus (12,09 GiB) y el NanoPlus (10,23 GiB) permiten ejecutar un MoE de 26 mil millones de parametros totales en equipos con 12-16 GB de VRAM efectiva mediante offload parcial, adecuado para prototipado y uso personal.
- Servicio conversacional con contexto de herramientas: para integraciones que requieran function calling sobre endpoints compatibles, el modelo puede gestionar conversaciones con invocacion de funciones, aunque la longitud de contexto no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el tier MiniPlus ocupa 12,09 GiB y el NanoPlus 10,23 GiB en disco; la VRAM necesaria para inferencia completa depende de la longitud de contexto y del offload de capas, que no se documenta. Como referencia, un MoE de 26,07 mil millones de parametros con cuantizacion mixta Q4_K/Q6_K/Q8_0/F32 requiere al menos esos 12,09 GiB para cargar los pesos, mas KV cache y buffers.
- GPU recomendadas: no especificadas en la model card. Por tamano, encaja en GPU de consumo con 16 GB o mas (RTX 4080, RTX 4090, RTX 5070 Ti, RTX 5080) y en GPU profesionales (A100, H100) para despliegues con contexto largo.
- GPU de consumo: si, el tier MiniPlus esta disenado para caber en 12,09 GiB, por lo que es viable en GPUs de 12-16 GB con posible offload parcial a CPU; el NanoPlus reduce el requisito a 10,23 GiB.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (motores llama.cpp, Strata/PolyStrata, Strata Rust y Project Maya opcional), y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con APIs de tipo OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted APEX-I MiniPlus V2.1 (este) | 26,07 mil millones | no disponible | Apache 2.0 | GGUF en HF, 769 descargas | Cuantizacion mixta auditada, adaptado a agentes y codigo |
| Inkling-2-Mini-pi-adapted APEX-I NanoPlus V2.1 | 26,07 mil millones (mismo base) | no disponible | Apache 2.0 | GGUF en HF | Tier inferior de 10,23 GiB, misma familia |
| Modelo base harness-hub/Inkling-2-Mini-pi-adapted | 26,07 mil millones | no disponible | no disponible | safetensors en HF | Pesos sin cuantizar, referencia de calidad |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparacion cuantitativa con modelos de otras familias de tamano similar.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad numerica respecto al modelo base; aunque el mapa por tensor preserva en F32 las capas sensibles, no se han publicado evaluaciones que cuantifiquen la degradacion.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento en dominios especializados; la evaluacion previa a produccion es imprescindible.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en tareas agenticas donde el modelo puede invocar herramientas con parametros incorrectos; V-Agent mitiga esto con aprobaciones por accion y espacios aislados.
- La longitud de contexto no esta publicada, lo que impide planificar cargas con conversaciones o repositorios largos.
- El modelo base es una adaptacion LoRA sobre un modelo no identificado publicamente en esta ficha; la trazabilidad de los datos de entrenamiento y sus restricciones no se detalla.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original (`harness-hub/Inkling-2-Mini-pi-adapted`) antes de desplegar en produccion.
- El repositorio tiene solo 2 likes y 769 descargas, por lo que la validacion comunitaria es limitada.
- El soporte multimodal y de agentes depende del runtime: llama.cpp cubre la inferencia basica, pero las funciones MCP y de navegador requieren V-Agent u orquestacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Inkling-2-Mini-pi-adapted-APEX-I-MiniPlus-V2.1-GGUF
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Tier NanoPlus: https://huggingface.co/IsValorum/Inkling-2-Mini-pi-adapted-APEX-I-NanoPlus-V2.1-GGUF
- Mapa de tensores completo: https://huggingface.co/IsValorum/Inkling-2-Mini-pi-adapted-APEX-I-MiniPlus-V2.1-GGUF/blob/main/tensor-map.tsv
- V-Agent (agente de escritorio): https://github.com/IsValorum/V-Agent
- Descarga de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Notas de version de V-Agent: https://github.com/IsValorum/V-Agent/releases
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum
