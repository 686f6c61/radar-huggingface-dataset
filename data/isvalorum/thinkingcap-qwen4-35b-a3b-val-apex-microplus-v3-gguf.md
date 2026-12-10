# IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF es una cuantizacion GGUF del modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por el usuario IsValorum bajo la serie de cuantizaciones APEX. El modelo base es un transformer de tipo Mixture of Experts (MoE) con arquitectura hibrida que combina capas de atencion y capas con estado recurrente (SSM), disenado para ser eficiente en tokens durante el razonamiento. La cuantizacion MicroPlus ocupa 9,94 GiB, lo que la hace viable en GPUs de consumo con 12-16 GB de VRAM.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware limitado. Con 55.518.065.792 parametros totales segun los safetensors del modelo base, la cuantizacion agresiva (IQ2_XS, IQ2_XXS) reduce el peso a menos de 10 GiB manteniendo tensores criticos en mayor precision: proyecciones de atencion en Q8_0/Q5_K, tensores de la ruta recurrente SSM en BF16 y F32, y el tensor de salida en Q6_K.

Es relevante ahora porque permite ejecutar un modelo MoE de 35B (nombre comercial) con vision (pipeline image-text-to-text) en estaciones de trabajo con una sola GPU consumer, usando llama.cpp. La licencia Apache 2.0 facilita su uso comercial. El modelo base pertenece presuntamente a la familia Qwen4, aunque no se dispone de confirmacion oficial en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas de atencion y capas SSM/recurrentes (según mapa de tensores) |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS, IQ2_XXS (cuantizacion mixta por tensor: Q8_0, Q5_K, Q4_K, Q6_K, BF16, F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El mapa de tensores auditado del GGUF revela una arquitectura hibrida: 30 bloques con tensores `ssm_a`, `ssm_conv1d`, `ssm_dt`, `ssm_beta_alpha` y `attn_qkv_gate`, lo que indica capas con estado recurrente (tipo Mamba/SSM) combinadas con proyecciones de atencion (`attn_q`, `attn_k`, `attn_v`, `attn_output`) en un subconjunto de bloques (patron cada 4 capas desde la 3 hasta la 39). Tambien aparece un tensor `ple_conv1d`, `ple_key` y `ple_value` en el bloque 1, lo que sugiere un mecanismo de embedding posicional o de memoria recurrente adicional.

La cuantizacion APEX MicroPlus aplica precision selectiva: las proyecciones de atencion de las capas con atencion completa se mantienen en Q8_0 y Q5_K, los parametros de la ruta recurrente SSM en BF16 y F32 (preservando la estabilidad numerica del estado recurrente), el tensor de salida en Q6_K y los embeddings en Q4_K. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, segun los tags del modelo (`conversational`, `efficient-thinking`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), lo que implica capacidades de vision.
- Razonamiento eficiente en tokens (`token-efficient`, `efficient-thinking`), orientado a reducir el consumo de tokens en cadenas de pensamiento.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes: el autor lo integra en su aplicacion V-Agent con servidores MCP, lo que sugiere compatibilidad con flujos de agentes.
- Capacidades multilingues: no disponible.
- Modo thinking: los tags mencionan `thinkingcap` y `efficient-thinking`, pero no se detalla el mecanismo.

## Casos de uso

- Asistente local en estacion de trabajo con GPU consumer: con 9,94 GiB de pesos, el modelo cabe en GPUs de 12 GB (RTX 3060 12GB, RTX 4070) o 16 GB (RTX 4060 Ti 16GB, RTX 4080) dejando margen para el contexto KV. Adecuado para asistentes personales con privacidad total.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o formularios escaneados en local, sin enviar datos a la nube.
- Agentes autonomos de escritorio: integrable en V-Agent con servidores MCP para busqueda web, lectura de paginas, ejecucion de comandos y gestion de archivos, con aprobaciones por accion.
- Razonamiento eficiente en tokens: para pipelines donde el coste por token importa (por ejemplo, clasificacion o extraccion estructurada a gran escala), el tag `token-efficient` sugiere cadenas de pensamiento mas cortas.
- Prototipado de aplicaciones MoE en hardware limitado: util para investigadores que quieran evaluar el comportamiento de un MoE hibrido de 55B parametros sin acceso a clusters multi-GPU.
- Despliegue en entornos air-gapped: al ser GGUF y Apache 2.0, puede ejecutarse en llama.cpp sin telemetria ni conexion, adecuado para entornos con requisitos de confidencialidad.
- Fine-tuning o evaluacion comparativa de cuantizaciones: la serie APEX ofrece tiers MiniPlus (14,39 GiB), NanoPlus (11,57 GiB) y MicroPlus (9,94 GiB), lo que permite comparar el impacto de la cuantizacion en la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10-12 GB para los pesos en MicroPlus (9,94 GiB) mas el espacio para el contexto KV y buffers de computo. Con contexto largo, la VRAM total puede superar los 14-16 GB.
- GPU recomendadas: RTX 4060 Ti 16GB, RTX 4080, RTX 4090, A100, H100. En GPUs de 12 GB (RTX 3060 12GB, RTX 4070) cabe con contexto moderado.
- Cabe en GPU consumer: si, en modelos con 12 GB o mas de VRAM, con limitaciones de contexto.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU segun la model card), V-Agent (aplicacion de escritorio del autor con cuatro motores locales: llama.cpp, Strata/PolyStrata, Strata Rust/RustingStrata y Project Maya). No se mencionan vLLM, TGI ni Ollama en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B MicroPlus (este) | 55.518.065.792 | no disponible | Apache 2.0 | GGUF | Cuantizacion IQ2_XS/XXS mixta, 9,94 GiB, vision |
| ThinkingCap-Qwen4-35B-A3B NanoPlus | no disponible | no disponible | Apache 2.0 | GGUF | Tier superior, 11,57 GiB |
| ThinkingCap-Qwen4-35B-A3B MiniPlus | no disponible | no disponible | Apache 2.0 | GGUF | Tier superior, 14,39 GiB |

No se dispone de datos de rendimiento ni de modelos comparables externos en la informacion proporcionada. La comparativa se limita a los tiers de la misma familia APEX.

## Limitaciones y advertencias

- La cuantizacion IQ2_XS/IQ2_XXS es agresiva: aunque se preservan tensores criticos en mayor precision, es probable una perdida de calidad respecto al modelo base en tareas de razonamiento complejo y codigo. No hay benchmarks que cuantifiquen esta perdida.
- El modelo base tiene 55.518.065.792 parametros totales, muy superior a los 35B que sugiere el nombre; el nombre comercial puede inducir a error sobre el tamano real.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de un autor tercero (bottlecapai) y no se detalla si hay restricciones adicionales en su model card original.
- El modelo tiene solo 20 descargas y 0 likes en el momento de la ficha, lo que implica poca validacion comunitaria.
- El pipeline image-text-to-text sugiere vision, pero no se detalla el codificador visual ni la resolucion de imagen soportada.
- La integracion con V-Agent es una aplicacion del autor de la cuantizacion; no es un requisito, pero la model card esta orientada a ese ecosistema.
- No se dispone de informacion sobre el contexto maximo, lo que dificulta planificar despliegues con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Tier MiniPlus: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Tier NanoPlus: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Mapa de tensores: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF/blob/main/tensor-map.tsv
- V-Agent (aplicacion de escritorio): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum
