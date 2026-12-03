# IsValorum/Inkling-2-Mini-pi-adapted-APEX-I-NanoPlus-V2.1-GGUF

## Resumen

Inkling-2-Mini-pi-adapted-APEX-I-NanoPlus-V2.1-GGUF es una cuantizacion GGUF del modelo base `harness-hub/Inkling-2-Mini-pi-adapted`, publicada por el usuario IsValorum dentro de su serie de cuantizaciones APEX. El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidades de vision (pipeline `image-text-to-text`) y orientado a tareas agenticas y de generacion de codigo, segun los tags de la model card. El repositorio contiene unicamente los pesos cuantizados en formato GGUF para su uso con llama.cpp, no los pesos originales en safetensors.

El modelo cuenta con 26.070.385.152 parametros totales segun los metadatos de safetensors del modelo base, lo que lo situa en la categoria de modelos de aproximadamente 26B. La cuantizacion NanoPlus ocupa 10,23 GiB en disco, lo que reduce significativamente el peso respecto a los pesos en precision completa y permite su despliegue en hardware mas modesto. El repositorio completo pesa 11,0 GB.

La relevancia de esta ficha radica en que se trata de una cuantizacion de una comunidad independiente (no oficial del autor del modelo base), con una metodologia de cuantizacion quirurgica por tensor documentada en la model card, y con un ecosistema asociado (V-Agent) para su despliegue en Windows. La licencia declarada es Apache 2.0. No se dispone de informacion sobre idiomas soportados ni sobre resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) segun tags; transformer con atencion (tensores `attn_q`, `attn_k`, `attn_v`, `attn_output`, `attn_gate`, `attn_rel`) |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla por tensor: Q4_K, Q6_K, Q8_0 y F32 (mapa quirurgico por tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano en disco (NanoPlus) | 10,23 GiB |
| Tamano del repo | 11,0 GB |
| Modelo base | harness-hub/Inkling-2-Mini-pi-adapted |
| Cuantizado por | IsValorum |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es un Mixture of Experts (MoE) con soporte de vision, segun los tags `moe` y `vision` y el pipeline `image-text-to-text`. El mapa de tensores auditado del GGUF revela detalles estructurales: 24 bloques (`blk.0` a `blk.23`), tensores de atencion con proyecciones `attn_q`, `attn_k`, `attn_v`, `attn_output`, `attn_gate`, `attn_rel` (con `attn_rel_bias` y `attn_rel_clip`), asi como tensores de convolucion en la atencion (`attn_k_conv`, `attn_post_conv`) y un `attn_sink_proj`. Tambien aparecen tensores `output_res_query` y `attn_res_query`, lo que sugiere algun mecanismo de atencion con consultas residuales o de tipo sink. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La model card describe una cuantizacion "quirurgica" por tensor, con precisiones asignadas segun la funcion de cada tensor: los tensores de atencion principales (`attn_q`, `attn_k`, `attn_v`) se cuantizan a Q4_K, las puertas de atencion (`attn_gate`) y algunas proyecciones a Q8_0, y los tensores de convolucion y sesgos (`attn_k_conv`, `attn_post_conv`, `attn_q_clip`, `attn_rel_bias`, `attn_rel_clip`, `output_res_query`) se mantienen en F32. La matriz de salida (`output.weight`) se cuantiza a Q6_K y los embeddings (`token_embd.weight`) a Q4_K. El autor indica que la cuantizacion se calculo de forma independiente en clusters de computacion en la nube financiados de su bolsillo, y menciona el uso de una matriz de importancia (`imatrix`). El modelo base incorpora un adaptador LoRA (`pi-adapted`, `lora`, `harness-adapter`) segun los tags, orientado a tareas agenticas.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento agentico y multi-step reasoning (tags `agentic`, `agents`).
- Generacion de codigo (tag `coding`).
- Procesamiento de vision e imagen-texto-a-texto (pipeline `image-text-to-text`, tag `vision`).
- Soporte de integracion con llama.cpp y con el agente V-Agent (siete servidores MCP para ficheros, comandos, busqueda web, navegador, herramientas de escritorio, descargas HTTP y Hugging Face).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque el tag `agents` y la integracion con MCP sugieren soporte de herramientas.

## Casos de uso

- Agente de escritorio local en Windows: mediante V-Agent, el modelo puede ejecutar flujos con siete servidores MCP integrados (gestion de ficheros y documentos, ejecucion de comandos, busqueda web DuckDuckGo, navegador autonomo, herramientas de escritorio, descargas HTTP y acceso a Hugging Face), con aprobaciones por accion y espacios de trabajo aislados. La cuantizacion NanoPlus de 10,23 GiB encaja en equipos con GPU de consumo.
- Asistencia de codigo en local: el tag `coding` y la naturaleza agentica del modelo base lo orientan a tareas de generacion y revision de codigo dentro de un pipeline local con llama.cpp, sin dependencia de APIs externas.
- Procesamiento de imagenes y documentos: al ser un modelo `image-text-to-text`, puede emplearse para describir imagenes, extraer informacion de capturas o combinar entrada visual con instrucciones textuales, integrado en flujos de V-Agent para lectura de documentos.
- Automatizacion de tareas de investigacion web: con el servidor MCP de busqueda DuckDuckGo y lectura de paginas, el modelo puede orquestar busquedas, leer resultados y sintetizar respuestas en un flujo multi-paso.
- Despliegue en hardware de consumo: con 10,23 GiB en formato GGUF, el modelo puede ejecutarse en GPUs de consumo de gama alta (por ejemplo, con 12-16 GB de VRAM o mas) usando llama.cpp con backend CUDA o Vulkan, o en CPU.
- Prototipado de agentes con herramientas locales: la combinacion de modelo MoE con vision y un agente open source (V-Agent, Apache 2.0) permite construir prototipos de agentes que operan sobre el sistema de ficheros y la red local sin telemetria obligatoria.
- Evaluacion de cuantizaciones: el mapa de tensores auditado y la comparativa MiniPlus/NanoPlus permiten estudiar el impacto de distintas precisiones por tensor en tareas agenticas y de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero NanoPlus ocupa 10,23 GiB; se necesita al menos esa cantidad de VRAM para carga completa en GPU, mas overhead de contexto KV. La variante MiniPlus ocupa 12,09 GiB.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, una GPU con 12-16 GB de VRAM o mas (gama consumer alta) o GPUs de datacenter (A100, H100) permitirian la carga completa; en GPUs con menos VRAM puede recurrirse a offload parcial a CPU.
- Cabe en GPU de consumo: si, segun el tamano del fichero (10,23 GiB), en GPUs con al menos 12 GB de VRAM; no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (backends CUDA, Vulkan y CPU), V-Agent (con motores llama.cpp, Strata/PolyStrata, Strata Rust/RustingStrata y opcionalmente Project Maya). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted APEX-I NanoPlus V2.1 (este) | 26,07B totales (MoE) | no disponible | GGUF, 10,23 GiB | Apache 2.0 | Hugging Face (IsValorum) |
| Inkling-2-Mini-pi-adapted APEX-I MiniPlus V2.1 | 26,07B totales (MoE) | no disponible | GGUF, 12,09 GiB | Apache 2.0 | Hugging Face (IsValorum) |
| Modelos comparables de ~26B MoE con vision | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion no oficial: el autor es un tercero (IsValorum), no el autor del modelo base; la calidad puede diferir de los pesos originales.
- No se dispone de informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base ni de la cuantizacion.
- La longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con ventanas largas.
- Los idiomas soportados no estan documentados; no se puede garantizar un rendimiento adecuado en castellano.
- El tag `pi-adapted` y el adaptador LoRA del modelo base pueden introducir comportamientos especificos no documentados en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de cualquier componente derivado antes de su explotacion en produccion.
- El repositorio incluye unicamente pesos GGUF; no se ofrecen safetensors en esta publicacion.
- El uso de V-Agent y de herramientas MCP implica acceso a red y al sistema de ficheros; deben configurarse los modos de acceso y aprobaciones por accion antes de un uso en produccion.
- No hay datos de benchmarks que permitan validar el rendimiento en tareas agenticas o de codigo.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IsValorum/Inkling-2-Mini-pi-adapted-APEX-I-NanoPlus-V2.1-GGUF
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Variante MiniPlus: https://huggingface.co/IsValorum/Inkling-2-Mini-pi-adapted-APEX-I-MiniPlus-V2.1-GGUF
- Mapa de tensores completo: https://huggingface.co/IsValorum/Inkling-2-Mini-pi-adapted-APEX-I-NanoPlus-V2.1-GGUF/blob/main/tensor-map.tsv
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (ultima release): https://github.com/IsValorum/V-Agent/releases/latest
- V-Agent (arquitectura): https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- V-Agent (licencia): https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
