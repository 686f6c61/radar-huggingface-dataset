# IteraCompute/Qwen3-Coder-Next-NVFP4

## Resumen

IteraCompute/Qwen3-Coder-Next-NVFP4 es una cuantizacion en NVFP4 (W4A16) del modelo Qwen/Qwen3-Coder-Next, un modelo MoE hibrido de 80B parametros totales y 3B activos orientado a generacion de codigo y agentes SWE (Software Engineering). La cuantizacion la desarrolla IteraCompute, un tercero independiente del autor original (Qwen), y reduce el checkpoint de 148,41 GiB en BF16 a 44,93 GiB (-69,7%), permitiendo su despliegue en una sola GPU de 80 GB (H100) o 96 GB (RTX PRO 6000).

El modelo base combina 48 capas hibridas (Gated DeltaNet + Gated Full-Attention) con 512 expertos enrutados (3B activos), 196 expertos compartidos y una ventana de contexto de 256K tokens, disenado para razonamiento sobre repositorios completos y tareas de agente. La build NVFP4 cuantiza las 73.728 proyecciones lineales 2D con formato E2M1 (group_size=16) y escalas FP8-E4M3, manteniendo en BF16 nativo los modulos sensibles (capas de atencion, DeltaNet, routers MoE, expertos compartidos, embeddings y normas). Es relevante porque habilita el despliegue single-GPU de un modelo de codigo de 80B que en BF16 requiere 2-4 GPUs de 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 48 capas (Gated DeltaNet + Gated Full-Attention), 512 expertos enrutados + 196 compartidos |
| Parametros totales | 80B (modelo base, 80B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | NVFP4 (W4A16), E2M1 con group_size=16, escalas FP8-E4M3, weight_global_scale FP32; modulos sensibles en BF16 |
| Idiomas soportados | en, zh, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, 10 shards, 221.847 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Coder-Next emplea una arquitectura hibrida que alterna capas Gated DeltaNet (atencion lineal con estado recurrente) y capas de atencion completa con puerta, combinadas con un bloque MoE de 512 expertos enrutados y 196 expertos compartidos. Esta combinacion reduce el coste computacional por token (3B activos sobre 80B totales) manteniendo una ventana de contexto de 256K tokens, adecuada para razonamiento sobre repositorios completos.

La build NVFP4 cuantiza las 73.728 matrices lineales 2D de expertos a 4 bits (E2M1) con escalas por bloque de 16 elementos en FP8-E4M3 y una escala global FP32, obteniendo un SQNR medio de 20,449 dB (minimo 20,40 dB, RMSE aproximado del 9,50%). Se preservan en BF16 nativo todas las capas de atencion y DeltaNet, los 48 routers MoE, los 196 expertos compartidos, los embeddings de 152K tokens, el lm_head y las normas/Conv1D gates. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de codigo y razonamiento sobre repositorios completos (contexto de 256K tokens).
- Agentes SWE (swe-agent): resolucion de tareas de ingenieria de software multi-paso.
- Razonamiento multi-paso y uso de herramientas (el modelo base esta orientado a coding y agentes; no se detalla tool calling explicito en la informacion disponible).
- Capacidades multilingues (en, zh y multilingue).
- Cuantizacion NVFP4 con proteccion BF16 en modulos sensibles, pensada para preservar la precision en tareas de codigo y routing de expertos.
- Compatible con vLLM (library_name: vllm).

## Casos de uso

- Agentes de resolucion de incidencias (SWE-agent): el modelo puede analizar un repositorio completo y proponer parches gracias a su contexto de 256K tokens y su entrenamiento orientado a tareas de ingenieria de software.
- Generacion de codigo en produccion: su tamano activo de 3B y la cuantizacion NVFP4 permiten servirlo en una sola H100 de 80 GB, integrandolo en pipelines de revision o generacion de codigo.
- Asistentes de IDE con contexto de repositorio: la ventana de 256K permite cargar multiples ficheros y mantener coherencia en tareas de refactorizacion.
- Atencion al cliente tecnica multilingue: soporta en y zh, lo que lo hace adecuado para soporte tecnico en ingles y chino con respuestas tecnicas.
- Analisis y documentacion de codigo: puede generar documentacion y explicaciones sobre bases de codigo extensas.
- Despliegue en infraestructura Blackwell: la cuantizacion NVFP4 esta optimizada para GPUs Blackwell (RTX 5090, RTX PRO 6000, B200), lo que reduce el coste de inferencia por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es el SQNR de la cuantizacion: 20,449 dB de media (minimo 20,40 dB, RMSE aproximado del 9,50%) frente al checkpoint BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 44,93 GiB (48,24 GB) en safetensors; se recomienda una GPU de 80 GB (H100) o 96 GB (RTX PRO 6000) para tener margen de KV cache con contexto largo.
- GPU recomendadas: 1x H100 80 GB, 1x RTX PRO 6000 96 GB; GPUs Blackwell (RTX 5090, B200) para aprovechar el formato NVFP4.
- En BF16 el modelo base requiere 148,41 GiB (2-4 GPUs de 80 GB); la build NVFP4 reduce ese requisito a una sola GPU.
- Opciones de despliegue: vLLM (libreria declarada), con soporte de compressed-tensors; no se mencionan otras opciones como llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano checkpoint | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/Qwen3-Coder-Next-NVFP4 | 80B totales / 3B activos | 256K | 44,93 GiB | Apache-2.0 | NVFP4 W4A16, SQNR 20,449 dB, GPU Blackwell/Hopper |
| IteraCompute/Qwen3-Coder-Next-MXFP4 | 80B totales / 3B activos | 256K | 42,67 GiB | Apache-2.0 | MXFP4, SQNR 19,050 dB, mayor compatibilidad (Blackwell, Marlin, ROCm) |
| Qwen/Qwen3-Coder-Next (BF16) | 80B totales / 3B activos | 256K | 148,41 GiB | Apache-2.0 | Referencia sin cuantizar, requiere 2-4 GPUs de 80 GB |

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision (RMSE aproximado del 9,50% en las proyecciones lineales cuantizadas); los modulos sensibles se preservan en BF16, pero el impacto exacto en benchmarks no esta documentado.
- El formato NVFP4 esta optimizado para GPUs NVIDIA Blackwell; en Hopper/Ampere puede requerir kernels especificos y no se garantiza el mismo rendimiento.
- El modelo esta orientado a codigo y agentes SWE; su rendimiento en tareas generales de lenguaje no esta documentado en la informacion disponible.
- Riesgo de alucinacion en generacion de codigo y razonamiento, como en cualquier LLM; no se reportan evaluaciones de seguridad o sesgos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la cuantizacion deben verificarse contra los terminos de Qwen y de IteraCompute.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La model card esta parcialmente truncada en la informacion proporcionada; pueden existir detalles adicionales no recogidos aqui.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3-Coder-Next-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Qwen3-Coder-Next-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
