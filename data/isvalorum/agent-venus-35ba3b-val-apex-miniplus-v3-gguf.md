# IsValorum/Agent-Venus-35BA3B-VAL-APEX-MiniPlus-V3-GGUF

## Resumen

Agent-Venus-35BA3B-VAL-APEX-MiniPlus-V3-GGUF es una cuantizacion en formato GGUF del modelo multimodal inclusionAI/Agent-Venus-35BA3B, publicada por el usuario IsValorum dentro de su serie APEX de cuantizaciones quirurgicas por tensor. El modelo base es un MoE (mixture of experts) de 35B de parametros totales con 3B activos, disenado para tareas de agente y vision-lenguaje, segun la nomenclatura del identificador y las etiquetas del repositorio. Esta variante concreta (MiniPlus) ocupa 14,39 GiB y esta orientada a ejecucion local con llama.cpp.

La relevancia de esta publicacion radica en que ofrece una alternativa de despliegue local para un modelo de 35B totales que, cuantizado a este nivel, cabe en GPUs de consumo de gama alta o en configuraciones de VRAM moderada. La cuantizacion emplea una asignacion heterogenea de precisiones (Q8_0 en proyecciones de atencion seleccionadas, Q6_K en embeddings y cabeza de salida, Q4_K en los tensores de gate QKV, y BF16/F32 intactos en los parametros recurrentes SSM), lo que permite preservar las rutas sensibles del modelo mientras se reduce el peso total.

El repositorio esta bajo licencia Apache 2.0, cuenta con 418 descargas y una actualizacion reciente (25 de diciembre de 2026). No se dispone de model card del modelo base ni de resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con componentes SSM/recurrentes (segun tensores GGUF auditados: `ssm_a`, `ssm_beta_alpha`, `ple_conv1d`, `ple_key`, `ple_value`) y proyecciones de atencion; etiqueta `qwen4exp` en el repo |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | 3B (segun el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion heterogenea por tensor: Q8_0, Q6_K, Q5_K, Q4_K, BF16, F32 (variante MiniPlus, 14,39 GiB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente, inferida a partir de los tensores auditados del GGUF, combina bloques de atencion con proyecciones `attn_q`, `attn_k`, `attn_v`, `attn_output` y `attn_qkv_gate`, junto con modulos recurrentes de estado (`ssm_a`, `ssm_beta_alpha`) y parametros de embedding posicional/experto (`ple_conv1d`, `ple_key`, `ple_value`). La distribucion de capas (`blk.0` a `blk.39`) indica al menos 40 bloques en un patron hibrido donde algunos bloques presentan tensores completos de atencion y otros solo `attn_qkv_gate`, lo que es consistente con un diseno MoE intercalado con capas recurrentes. No hay informacion disponible sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La cuantizacion APEX MiniPlus de IsValorum aplica precisiones diferenciadas segun la funcion del tensor: las proyecciones `attn_k`, `attn_v` y `attn_output` de bloques concretos se mantienen en Q8_0; `attn_q` en Q5_K; los tensores `attn_qkv_gate` en Q4_K; `token_embd.weight` y `output.weight` en Q6_K; y los parametros recurrentes SSM se conservan en BF16 o F32. Este esquema busca minimizar la degradacion en las rutas de atencion y estado recurrente, que suelen ser las mas sensibles a la cuantizacion agresiva en arquitecturas hibridas.

## Capacidades

- Generacion de texto en modalidad image-text-to-text (entrada de imagen y texto, salida de texto).
- Razonamiento y respuesta a instrucciones, segun la categoria de modelo agente (`agent-venus`, tags `agent`).
- Capacidades de agente: el nombre y las etiquetas indican orientacion a flujos de agente y uso con herramientas, aunque no se documenta explicitamente soporte de function calling en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas figura como no disponible).
- Capacidades de vision: si, la pipeline es `image-text-to-text`.
- Modo de pensamiento o razonamiento extendido: no disponible en la informacion.
- Compatibilidad con llama.cpp y con el cliente V-Agent de Windows del mismo autor.

## Casos de uso

- Asistente visual local en escritorio: el modelo, al ser image-text-to-text y ejecutable en llama.cpp, permite procesar capturas de pantalla o imagenes junto con instrucciones de texto en una aplicacion de escritorio sin enviar datos a la nube, usando el cliente V-Agent o cualquier frontend compatible con GGUF.
- Agente de automatizacion con herramientas (MCP): el ecosistema V-Agent integra servidores MCP para archivos, comandos, busqueda web y navegador; este GGUF puede actuar como cerebro local del agente en flujos de varios pasos con aprobaciones por accion.
- Analisis de documentos e imagenes en entornos con privacidad: al ejecutarse en local con 14,39 GiB de footprint, es adecuado para procesar informacion sensible (documentos escaneados, capturas) sin salida de datos a terceros.
- Prototipado de pipelines multimodales en investigacion: permite validar arquitecturas MoE hibridas con componentes SSM en condiciones de cuantizacion realistas, comparando el efecto de las precisiones por tensor frente al modelo base.
- Despliegue en estaciones de trabajo con una sola GPU de gama alta: la variante MiniPlus se ajusta a GPUs consumer de 24 GB (con margen para contexto y cache KV) o a GPUs profesionales de 32-48 GB para contextos mas largos.
- Evaluacion comparativa de cuantizaciones: las cuatro variantes de la familia (MiniPlus 14,39 GiB, NanoPlus 11,58 GiB, MicroPlus 9,94 GiB, PicoPlus 8,75 GiB) permiten al investigador elegir el punto de la curva calidad-tamano segun su hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, y la model card se limita a documentar el esquema de cuantizacion por tensor.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,39 GiB solo de pesos en la variante MiniPlus; con cache KV y overhead de llama.cpp, se recomienda un minimo de 16-18 GB de VRAM para contextos cortos y 24 GB o mas para contextos amplios (el contexto maximo no esta disponible).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para ejecucion completa en VRAM con contexto moderado; A6000, L40S o A100 40 GB para contextos largos y mayor margen.
- Cabe en GPU consumer: si, en tarjetas de 24 GB (RTX 4090, RTX 3090) con margen limitado; no cabe completa en tarjetas de 16 GB sin offload parcial a CPU o sin usar las variantes NanoPlus/MicroPlus/PicoPlus.
- Opciones de despliegue: llama.cpp (backend CUDA, Vulkan o CPU), cliente V-Agent para Windows 10/11 (con motores llama.cpp, Strata/PolyStrata, Strata Rust y Project Maya), e importacion desde LM Studio o Unsloth Studio segun la model card. No se menciona soporte de vLLM ni TGI para este GGUF.
- Latencia y throughput: no disponibles. Con 3B parametros activos en una arquitectura MoE, se espera un throughput sustancialmente mayor que un modelo denso de 35B, pero no hay cifras publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B VAL-APEX MiniPlus (este) | 35B / 3B | no disponible | GGUF (14,39 GiB) | Apache 2.0 | Hugging Face, 418 descargas |
| Agent-Venus-35BA3B VAL-APEX NanoPlus | 35B / 3B | no disponible | GGUF (11,58 GiB) | Apache 2.0 | Hugging Face (mismo autor) |
| Agent-Venus-35BA3B VAL-APEX MicroPlus | 35B / 3B | no disponible | GGUF (9,94 GiB) | Apache 2.0 | Hugging Face (mismo autor) |
| Agent-Venus-35BA3B VAL-APEX PicoPlus | 35B / 3B | no disponible | GGUF (8,75 GiB) | Apache 2.0 | Hugging Face (mismo autor) |
| inclusionAI/Agent-Venus-35BA3B (modelo base) | 35B / 3B | no disponible | safetensors (no confirmado) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre variantes ni frente a modelos de otros autores de la misma categoria, por lo que la comparativa se limita a footprint, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay evaluaciones publicadas que permitan cuantificar la perdida de calidad de esta cuantizacion frente al modelo base en tareas de texto, vision o agente.
- Modelo base poco documentado: la informacion disponible no detalla el dataset de entrenamiento, el contexto maximo ni los idiomas soportados, lo que dificulta evaluar riesgos de sesgo o alucinacion especificos.
- Alucinacion: como cualquier LLM multimodal, existe riesgo de alucinacion en descripciones de imagenes y en razonamiento de varios pasos; no hay datos de evaluacion que lo acoten.
- Cuantizacion agresiva en tensores `attn_qkv_gate` (Q4_K): aunque las rutas criticas se preservan en Q8_0/BF16/F32, los tensores de gate en Q4_K pueden degradar ligeramente el enrutamiento de expertos en tareas sensibles.
- Requisitos de VRAM: 14,39 GiB de pesos mas cache KV implican que en GPU consumer de 24 GB el margen para contexto largo es reducido; en tarjetas de 16 GB o menos sera necesario offload a CPU o usar variantes mas pequenas.
- Entorno de ejecucion: la model card promociona el cliente V-Agent del mismo autor; conviene validar la compatibilidad con otras herramientas GGUF (llama.cpp upstream, Ollama, LM Studio) antes de depender de ella en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no obstante, el modelo base es de inclusionAI y conviene verificar que la licencia del base coincide (el repo declara apache-2.0 para la cuantizacion).
- La fecha de creacion del repositorio (25 de diciembre de 2026) es muy reciente; puede haber cambios en los archivos o en la documentacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Agent-Venus-35BA3B-VAL-APEX-MiniPlus-V3-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Variante NanoPlus: https://huggingface.co/IsValorum/Agent-Venus-35BA3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/Agent-Venus-35BA3B-VAL-APEX-MicroPlus-V3-GGUF
- Variante PicoPlus: https://huggingface.co/IsValorum/Agent-Venus-35BA3B-VAL-APEX-PicoPlus-V3-GGUF
- Cliente V-Agent (GitHub): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Documentacion de arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
