# mph/Qwen4-35B-A3B-MXFP8

## Resumen

Qwen4-35B-A3B-MXFP8 es una cuantizacion de precision mixta del modelo vision-lenguaje Qwen4-35B-A3B, desarrollada por el usuario mph mediante NVIDIA TensorRT Model Optimizer (ModelOpt) v0.48.0. El modelo original pertenece a la familia Qwen4 de Alibaba y combina una arquitectura MoE dispersa con un tower de vision, lo que permite procesar entradas de imagen y texto y generar respuestas multimodales. Esta version reduce el peso en disco hasta aproximadamente 57 GiB aplicando FP8 (E4M3) con escalas compartidas E8M0 por bloques de 32 elementos (MXFP8) a las capas lineales del modelo de lenguaje.

La relevancia de esta ficha reside en que demuestra un pipeline de cuantizacion mixta que preserva en BF16 los componentes sensibles (tower de vision, embeddings, routers MoE, cabezas MTP y conexiones) mientras comprime las lineales de atencion dispersa, Gated DeltaNet y expertos. El checkpoint esta verificado en una NVIDIA RTX PRO 6000 Blackwell con el contenedor `vllm/vllm-openai:qwen4`, e incluye decodificacion especulativa MTP con 3 tokens y cache KV en NVFP4.

Con 1.048.576 tokens de contexto y un total de 56.823.261.809 parametros reales en safetensors, el modelo esta pensado para despliegues de un solo GPU de gama alta (96 GiB) donde el peso residente ronda los 38 GiB y la tabla PLE FP8 (19,1 GiB) permanece anclada en RAM de host. La licencia Apache 2.0 facilita su uso comercial, aunque la ausencia de benchmarks publicados en la informacion disponible limita la evaluacion comparativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE dispersa + vision tower + Gated DeltaNet + atencion dispersa + PLE + MTP) |
| Parametros totales | 56.823.261.809 (dato real de safetensors) |
| Parametros activos | top-8 expertos enrutados de 256 + 1 experto compartido (no se especifica el numero exacto de parametros activos) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP8 (FP8 E4M3 con escala E8M0 por bloque de 32) en lineales; tabla PLE en FP8 (float8_e4m3fn); resto en BF16; cache KV NVFP4; cache del indexador QSA en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers; compatible con vLLM via modelopt_mixed) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas: 30 capas Gated DeltaNet y 10 capas de atencion dispersa. Incluye 256 expertos enrutados con top-8 mas un experto compartido, conexiones hiper-4-way, una capa PLE (Probabilistic Lookup Embedding) con tabla N-gram y una cabeza MTP (Multi-Token Prediction) de una capa. Esta variante MXFP8 no reentrena el modelo: es una cuantizacion post-entrenamiento (PTQ) dinamica y sin calibracion generada con ModelOpt v0.48.0, que sustituye la tabla PLE BF16 por la tabla FP8 del checkpoint oficial Qwen4-35B-A3B-FP8.

La receta MXFP8 se aplica a las proyecciones q/k/v/o de la atencion dispersa, al indexador QSA `index_qk_proj`, a las proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de Gated DeltaNet, a las proyecciones `gate_proj`, `up_proj` y `down_proj` de expertos compartidos y enrutados, y a `key_proj`/`value_proj` del PLE. Permanecen en BF16 el tower de vision, los embeddings de tokens, `lm_head`, las conexiones hiper, las `conv1d` e `in_proj_a`/`in_proj_b` de Gated DeltaNet, la `conv1d` del PLE, los routers MoE (`mlp.gate`, `shared_expert_gate`) y la cabeza MTP. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal: entrada image-text-to-text con tower de vision integrado.
- Razonamiento configurable mediante `reasoning_effort`: `none` desactiva el modo thinking y `high` lo activa.
- Soporte de tool calling / function calling, con parser `qwen4` en vLLM y `--enable-auto-tool-choice`.
- Soporte de agentes y razonamiento multi-paso mediante el parser de razonamiento `qwen4` y decodificacion especulativa MTP.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Decodificacion especulativa MTP con 3 tokens draft y `index_share_for_mtp_iteration`.
- Servicio de solo texto opcional mediante `--language-model-only` (omite el tower de vision).
- Compatibilidad con el frontend Rust de vLLM (`VLLM_USE_RUST_FRONTEND=1`) y con `tokenizer-compat/`.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con capturas de pantalla o imagenes adjuntas gracias a sus 1.048.576 tokens de contexto y al tower de vision, manteniendo el historial completo sin truncamiento.
- Analisis de documentos extensos con imagenes: informes anuales, contratos escaneados o manuales tecnicos de cientos de paginas caben en una sola ventana de contexto, con extraccion de texto y tablas a partir de las imagenes.
- Generacion de codigo en produccion: el soporte de tool calling y el parser `qwen4` permiten integrarlo en pipelines de CI/CD para revision de codigo, generacion de parches y llamadas a herramientas externas.
- Agentes autonomos multi-paso: el modo `reasoning_effort=high` junto con la decodificacion especulativa MTP permite cadenas de razonamiento largas con latencia reducida, adecuado para orquestacion de tareas con APIs.
- Asistencia en investigacion cientifica: lectura de figuras, graficos y tablas de papers junto con texto largo en una unica pasada, con contexto suficiente para bibliografia extensa.
- Despliegue en un solo GPU de gama alta: con unos 38 GiB de pesos residentes y la tabla PLE en RAM de host, encaja en una RTX PRO 6000 Blackwell (96 GiB) para servir hasta 256 secuencias concurrentes con `--max-num-seqs 256`.
- Procesamiento batch de imagenes y texto: con `--enable-prefix-caching` y cache KV NVFP4, se pueden reutilizar prefijos comunes en tareas de clasificacion o extraccion sobre lotes grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso en disco del checkpoint: aproximadamente 57 GiB.
- Peso residente en GPU: aproximadamente 38 GiB (la tabla PLE FP8 de unos 19,1 GiB permanece anclada en RAM de host y se recolecta por token).
- GPU verificada: NVIDIA RTX PRO 6000 Blackwell (SM 12.0, 96 GiB) con `vllm/vllm-openai:qwen4`.
- Los kernels MXFP8 MoE para SM100 requieren compute capability 10.x y no se seleccionan en SM 12.0; en esa GPU los expertos enrutados usan `MarlinExperts` (W8A16) y las lineales densas usan `FlashInferCutlassMxfp8LinearKernel`.
- Cabe en GPU consumer de gama alta con 96 GiB; no se especifica compatibilidad con GPUs de 24 o 48 GiB.
- Con `--gpu-memory-utilization 0.95` cabe el contexto completo de 1.048.576 tokens con espacio para unas 6 secuencias concurrentes de longitud completa.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`) con frontend Rust; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible (no se proporcionan cifras).

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP8 (este) | 56,8 B | 1.048.576 | MXFP8 + PLE FP8 + KV NVFP4 | Apache 2.0 | Hugging Face (mph) |
| Qwen4-35B-A3B (base) | no disponible | 1.048.576 | BF16 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-FP8 | no disponible | 1.048.576 | FP8 | Apache 2.0 | Hugging Face (Qwen) |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks en la informacion disponible; el rendimiento real frente al modelo base BF16 no esta cuantificado.
- La cuantizacion MXFP8 es dinamica y sin calibracion, lo que puede introducir degradacion en tareas sensibles a la precision numerica.
- Los kernels MXFP8 MoE para SM100 no se seleccionan en SM 12.0; en esa GPU se usa `MarlinExperts` W8A16, lo que puede afectar al rendimiento esperado.
- La tabla PLE FP8 (19,1 GiB) debe residir en RAM de host y recolectarse por token, lo que introduce dependencia de la memoria del sistema y posible latencia adicional.
- El checkpoint no almacena escalas KV; la receta depende de las escalas QAT de Qwen4, lo que puede limitar la portabilidad a otros runtimes.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue mas alla de la del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos, no mitigado de forma especifica en esta variante.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias (vLLM, ModelOpt) deben cumplir sus propias condiciones.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del repositorio del modelo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mph/Qwen4-35B-A3B-MXFP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- NVIDIA TensorRT Model Optimizer (ModelOpt): https://github.com/NVIDIA/TensorRT-Model-Optimizer
