# mph/Qwen4-35B-A3B-MXFP8

## Resumen

Qwen4-35B-A3B-MXFP8 es una cuantizacion de precision mixta del modelo vision-lenguaje Qwen/Qwen4-35B-A3B, publicada por el usuario mph y generada con NVIDIA TensorRT Model Optimizer (ModelOpt) v0.48.0. El objetivo es reducir el peso en disco y en memoria del modelo original manteniendo la mayor parte de la capacidad: el checkpoint ocupa unos 57 GiB frente a los aproximadamente 101,8 GB del repositorio completo, y los pesos residentes en una sola GPU se quedan en torno a 38 GiB.

El modelo subyacente es un transformer MoE multimodal de la familia Qwen4: 40 capas (30 Gated DeltaNet y 10 de atencion dispersa), 256 expertos enrutados con top-8 mas un experto compartido, conexiones hiper- 4-way, una capa PLE, una cabeza MTP de una capa y una longitud de contexto de 1.048.576 tokens. El nombre comercial (35B-A3B) alude a los parametros activos por token, aunque el recuento real de safetensors asciende a 56.823.261.809 parametros totales.

La relevancia de esta publicacion es practica: permite servir un modelo multimodal de contexto muy largo en una unica GPU de 96 GiB (verificado en RTX PRO 6000 Blackwell) con vLLM, decodificacion especulativa MTP y cache KV en NVFP4, algo que el checkpoint BF16 original no permite con la misma holgura. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4MoeForConditionalGeneration): 40 capas (30 Gated DeltaNet, 10 atencion dispersa), 256 expertos enrutados top-8 + experto compartido, hiper-conexiones 4-way, capa PLE, cabeza MTP de 1 capa |
| Parametros totales | 56.823.261.809 (segun safetensors) |
| Parametros activos | 35B-A3B segun la denominacion del modelo base (dato no verificado en la informacion disponible) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP8 (FP8 E4M3 con escala E8M0 compartida por bloque de 32 elementos) en atencion dispersa y expertos enrutados; tabla PLE N-gram en FP8 (float8_e4m3fn); resto en BF16; cache KV NVFP4 y cache del indexador QSA en FP8 en despliegue |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), configuracion de cuantizacion modelopt en hf_quant_config.json |

## Arquitectura y entrenamiento

La arquitectura combina capas Gated DeltaNet (atencion lineal con estado recurrente) con capas de atencion dispersa, lo que da un modelo hibrido orientado a contextos muy largos. El bloque MoE tiene 256 expertos enrutados con seleccion top-8 mas un experto compartido siempre activo, y el modelo incorpora hiper-conexiones de 4 vias, una capa PLE con tabla N-gram de embeddings y una cabeza MTP (multi-token prediction) de una capa que habilita decodificacion especulativa. El componente visual se mantiene en BF16 en esta cuantizacion.

Sobre el entrenamiento del modelo base no se proporciona informacion en la model card: no hay datos sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se detalla es el proceso de cuantizacion: receta dinamica y sin calibracion con ModelOpt v0.48.0, que aplica MXFP8 a las proyecciones q/k/v/o de la atencion dispersa, al indexador QSA (index_qk_proj) y a las proyecciones gate/up/down de los expertos enrutados. La tabla PLE N-gram se toma directamente del checkpoint FP8 oficial de Qwen (128 shards de 160.003.584 elementos, unos 19,1 GiB) y se inserta en lugar de la tabla BF16. Permanecen en BF16 el torre de vision, los embeddings de tokens, lm_head, las hiper-conexiones, Gated DeltaNet, el experto compartido, los routers MoE, las proyecciones conv1d/key/value del PLE y la cabeza MTP.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable mediante reasoning_effort (none lo desactiva, high lo activa).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision en BF16.
- Tool calling y function calling, con parser qwen4 integrado en vLLM y soporte de auto tool choice.
- Razonamiento multi-paso y uso como agente, con parser de razonamiento dedicado.
- Contexto extremadamente largo de 1.048.576 tokens, adecuado para documentos completos o historiales extensos.
- Decodificacion especulativa mediante la cabeza MTP con 3 tokens de borrador.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo solo texto disponible al servir con --language-model-only, que omite la torre de vision.

## Casos de uso

- Analisis de documentos largos: con 1.048.576 tokens de contexto se pueden ingerir informes completos, expedientes o libros tecnicos en una sola peticion sin trocear, y el modo de razonamiento permite extraer conclusiones estructuradas.
- Atencion al cliente multimodal: el modelo acepta imagenes y texto, de modo que puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o fotos de producto, manteniendo el historial largo dentro de la ventana de contexto.
- Agentes con tool calling en produccion: el parser qwen4 y --enable-auto-tool-choice permiten conectarlo a APIs externas para tareas de orquestacion, consulta de bases de datos o automatizacion de flujos, con decodificacion especulativa para reducir latencia.
- Generacion y revision de codigo asistida por imagen: puede recibir diagramas de arquitectura o capturas de errores junto con el codigo y razonar sobre ellos, integrable en pipelines de CI/CD mediante el endpoint compatible con OpenAI de vLLM.
- Procesamiento de documentacion tecnica con imagenes: extraccion de informacion de manuales, planos o graficos combinando la torre de vision con el contexto largo para correlacionar figuras y texto.
- Despliegue en una sola GPU: al ocupar unos 38 GiB de pesos residentes y caber el contexto completo en una RTX PRO 6000 Blackwell de 96 GiB con cache NVFP4, es viable para equipos con una unica GPU profesional en lugar de un cluster.
- Investigacion sobre cuantizacion: sirve como referencia reproducible de recetas MXFP8 con ModelOpt sobre arquitecturas MoE hibridas, comparando comportamiento frente al BF16 y al FP8 oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Checkpoint en disco: aproximadamente 57 GiB.
- Pesos residentes en GPU: aproximadamente 38 GiB; la tabla PLE FP8 (unos 19,1 GiB) permanece fijada en RAM del host y se recolecta por token.
- GPU verificada: NVIDIA RTX PRO 6000 Blackwell (SM 12.0, 96 GiB). Con --gpu-memory-utilization 0.95 cabe el contexto completo de 1.048.576 tokens y hay espacio para unas 6 secuencias concurrentes de longitud maxima.
- Kernels: FlashInferCutlassMxfp8LinearKernel para q/k/v/o y el indexador QSA; MarlinExperts (W8A16) para los expertos enrutados, porque los kernels MXFP8 MoE de SM100 requieren compute capability 10.x y no se seleccionan en SM 12.0.
- Cache: KV en NVFP4 y cache del indexador QSA en FP8; el checkpoint no almacena escalas KV y se apoya en las escalas QAT de Qwen4.
- Despliegue: imagen vllm/vllm-openai:qwen4 con frontend Rust (VLLM_USE_RUST_FRONTEND=1), --trust-remote-code, --enable-prefix-caching, --max-num-seqs 256, --kv-cache-dtype nvfp4, --attention-config.indexer_kv_dtype fp8 y --speculative-config con method mtp y 3 tokens especulativos.
- Cabe en GPU de consumo: no disponible; no se documenta soporte en GPUs consumer ni en llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP8 (este) | 56,8B totales | 1.048.576 | MXFP8 + BF16 mixto, PLE FP8 | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen4-35B-A3B | no disponible en la informacion | 1.048.576 | BF16 | Apache 2.0 (segun modelo base) | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible en la informacion | 1.048.576 | FP8 | Apache 2.0 (segun modelo base) | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion MXFP8 es dinamica y sin calibracion; puede introducir degradacion frente al BF16 en tareas sensibles, aunque no se documentan mediciones.
- La tabla PLE queda en RAM del host y se recolecta por token, lo que anade latencia y dependencia de la memoria del sistema; no es un modelo puramente residente en GPU.
- Los kernels MXFP8 MoE de SM100 no se seleccionan en SM 12.0, por lo que en esa GPU los expertos usan MarlinExperts W8A16 en lugar del camino MXFP8 nativo.
- El checkpoint no almacena escalas KV y depende de las escalas QAT del modelo Qwen4 original; cambios en el runtime pueden afectar a la calidad de la cache NVFP4.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de extraccion sobre contextos muy largos.
- Idiomas soportados: no disponible; no se puede garantizar el comportamiento multilingue sin evaluacion.
- Requiere la imagen vLLM especifica qwen4 y --trust-remote-code, lo que limita la portabilidad a otros servidores de inferencia.
- El modelo base y esta cuantizacion se publican bajo Apache 2.0, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mph/Qwen4-35B-A3B-MXFP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base en FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- NVIDIA TensorRT Model Optimizer (ModelOpt): https://github.com/NVIDIA/TensorRT-Model-Optimizer
