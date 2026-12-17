# mph/ThinkingCap-Qwen4-35B-A3B-MXFP8

## Resumen

ThinkingCap-Qwen4-35B-A3B-MXFP8 es una cuantizacion de precision mixta del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, un finetune de Qwen/Qwen4-35B-A3B orientado a reducir el numero de tokens dedicados a razonamiento. La cuantizacion la ha producido el autor "mph" con NVIDIA TensorRT Model Optimizer (ModelOpt) v0.48.0, y combina pesos MXFP8 en los expertos enrutados con tablas PLE en FP8, dejando en BF16 el resto de componentes criticos.

El modelo conserva la arquitectura Qwen4MoeForConditionalGeneration: 40 capas (30 Gated DeltaNet y 10 de atencion dispersa), 256 expertos enrutados con top-8 mas un experto compartido, hyper-connections de 4 vias, una capa PLE y una cabeza MTP de una capa. La longitud de contexto es de 1.048.576 tokens y el pipeline declarado es image-text-to-text, por lo que mantiene la torre de vision del modelo base.

Su relevancia practica reside en el ahorro de memoria: el checkpoint ocupa unos 57 GiB en disco y unos 38 GiB residentes en GPU, con la tabla PLE FP8 (unos 19,1 GiB) fijada en RAM de host y recolectada por token. Esto permite servir el modelo con contexto completo en una unica GPU Blackwell de 96 GiB, algo inviable con los pesos en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE hibrida: 30 capas Gated DeltaNet + 10 capas de atencion dispersa, hyper-connections 4 vias, capa PLE, cabeza MTP) |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B activos (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP8 (E4M3 con escala E8M0 compartida por bloque de 32 elementos) en gate_proj, up_proj y down_proj de expertos enrutados; FP8 (float8_e4m3fn) en la tabla PLE N-gram; BF16 en el resto. KV cache NVFP4 y cache del indexador QSA en FP8 en despliegue vLLM |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, configuracion hf_quant_config.json con quant_method modelopt / MIXED_PRECISION) |

## Arquitectura y entrenamiento

El modelo base es un finetune de Qwen/Qwen4-35B-A3B entrenado para gastar menos tokens en razonamiento. La arquitectura combina 30 capas de Gated DeltaNet (atencion lineal con proyecciones conv1d, in_proj_a, in_proj_b, in_proj_qkv, in_proj_z y out_proj) con 10 capas de atencion dispersa (q_proj, k_proj, v_proj, o_proj e indexador QSA index_qk_proj). El bloque MoE tiene 256 expertos enrutados con top-8, un experto compartido y routers mlp.gate y shared_expert_gate. Ademas incluye hyper-connections de 4 vias, una capa PLE con tabla N-gram y una cabeza MTP de una capa para decodificacion especulativa.

En cuanto a la cuantizacion, MXFP8 almacena los pesos como valores FP8 E4M3 con una escala E8M0 compartida por cada bloque de 32 elementos, sin calibracion de activaciones; para cada bloque se elige el exponente round-to-nearest o un paso menor segun el error cuadratico de reconstruccion. La tabla PLE N-gram se sustituye por la tabla FP8 del checkpoint bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8 (128 shards de 160.003.584 x 128, unos 19,1 GiB, mas una weight_scale escalar). Permanecen en BF16 la torre de vision, los embeddings de tokens, lm_head, las hyper-connections, Gated DeltaNet, la atencion dispersa con su indexador, el experto compartido, conv1d/key_proj/value_proj del PLE, los routers y la cabeza MTP. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento reducido respecto al modelo base (etiquetas think gestionadas por el parser de razonamiento qwen4 en vLLM).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision mantenida en BF16.
- Soporte de tool calling y function calling, con parser qwen4 y modo auto-tool-choice en vLLM.
- Razonamiento multi-paso y uso en agentes, con decodificacion especulativa MTP de 3 tokens.
- Contexto muy largo de hasta 1.048.576 tokens, con cache de prefijos habilitable.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener historiales largos y documentacion de producto sin truncar; el modo de razonamiento reducido de ThinkingCap disminuye la latencia por turno.
- Analisis de documentos extensos con imagenes: al ser image-text-to-text con torre de vision, puede extraer informacion de PDF escaneados, capturas o diagramas y razonar sobre ellos en una misma ventana de contexto.
- Generacion de codigo en produccion: soporta tool calling con parser qwen4 y puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas.
- Agentes autonomos multi-paso: la cabeza MTP con 3 tokens especulativos y el soporte de function calling lo hacen adecuado para bucles de planificacion y ejecucion de herramientas.
- Resumen y analisis de repositorios o bases de codigo: el contexto de 1M tokens permite cargar ficheros completos y razonar sobre dependencias sin troceado agresivo.
- Servicio de inferencia economico en una sola GPU: con unos 38 GiB residentes en GPU y la tabla PLE en RAM de host, es viable desplegar el modelo completo en una RTX PRO 6000 Blackwell de 96 GiB con hasta 6 secuencias concurrentes de longitud completa.
- Evaluacion de calidad de cuantizacion: el checkpoint sirve como referencia para medir divergencia KL frente a BF16 en pipelines de investigacion sobre cuantizacion FP8/MXFP8.

## Benchmarks y rendimiento

La model card publica una evaluacion de divergencia KL frente al modelo BF16 de referencia (bottlecapai/ThinkingCap-Qwen4-35B-A3B), con vocabulario completo, sin top-k, sobre 136 contextos retenidos de 2.048 tokens (278.392 posiciones puntuadas), con intervalos de confianza bootstrap sobre 48 clusters de origen y 10.000 muestras.

| Candidato | KLD media | IC bootstrap 95% | Mediana | Top-1 |
|---|---:|---|---:|---:|
| Este checkpoint | 0,026109 | [0,020753, 0,032601] | 0,006452 | 93,95% |
| MPH/ThinkingCap-Qwen4-35B-A3B-MXFP8-BF16 | 0,025297 | [0,020235, 0,031350] | 0,006253 | 93,99% |
| Bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8 | 0,026264 | [0,020827, 0,032864] | 0,006449 | 93,98% |

La diferencia de 0,000155 frente al checkpoint FP8 del autor original es pequena y los intervalos bootstrap se solapan casi por completo, por lo que se trata de una diferencia menor de fidelidad distribucional, no de un resultado separado. Por estrato, la KLD media en el estrato literario es 0,049382 para este checkpoint, 0,047422 para MXFP8-BF16 y el dato del checkpoint FP8 aparece truncado en la informacion disponible. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Checkpoint en disco: aproximadamente 57 GiB.
- Pesos residentes en GPU: aproximadamente 38 GiB en una sola GPU; la tabla PLE FP8 (unos 19,1 GiB) permanece fijada en RAM de host y se recolecta por token.
- GPU verificada: NVIDIA RTX PRO 6000 Blackwell (SM 12.0, 96 GiB) con la imagen vllm/vllm-openai:qwen4.
- En SM 12.0 los expertos enrutados usan MarlinExperts (W8A16); los kernels MXFP8 MoE de SM100 requieren compute capability 10.x y no se seleccionan en SM 12.0.
- Cache KV en NVFP4 y cache del indexador QSA en FP8; con gpu-memory-utilization 0.95 cabe el contexto completo de 1.048.576 tokens con espacio para unas 6 secuencias concurrentes de longitud completa.
- No se indica compatibilidad con GPUs de consumo (RTX 4090 u otras); por el tamano residente de 38 GiB mas cache KV, no cabe en GPUs de 24 GiB.
- Despliegue: vLLM con la imagen qwen4 (carga como modelopt_mixed, frontend Rust, parsers qwen4 de tool-call y reasoning, prefix caching, decodificacion especulativa MTP con 3 tokens). Opcion --language-model-only para servir solo texto sin torre de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| MPH/ThinkingCap-Qwen4-35B-A3B-MXFP8 | 35B totales, ~3B activos | 1.048.576 | MXFP8 en expertos + PLE FP8 + BF16 | Apache 2.0 | KLD media 0,026109 frente a BF16 |
| MPH/ThinkingCap-Qwen4-35B-A3B-MXFP8-BF16 | 35B totales, ~3B activos | 1.048.576 | MXFP8 en expertos + PLE BF16 | Apache 2.0 | KLD media 0,025297; ligeramente mejor fidelidad |
| Bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8 | 35B totales, ~3B activos | 1.048.576 | FP8 + PLE FP8 | Apache 2.0 | KLD media 0,026264 |
| Bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales, ~3B activos | 1.048.576 | BF16 (referencia) | Apache 2.0 | Modelo base del que derivan las cuantizaciones |

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia pequena pero medible frente a BF16 (KLD media 0,026109); el checkpoint MXFP8-BF16 obtiene una fidelidad marginalmente mejor, aunque los intervalos se solapan.
- La evaluacion de KLD usa posiciones teacher-forced y no cubre trazas multi-turno muestreadas ni la cache KV NVFP4 del servidor, por lo que el rendimiento real en produccion puede diferir.
- El checkpoint depende de kernels especificos: en SM 12.0 no se usan los kernels MXFP8 MoE de SM100 y se recurre a MarlinExperts W8A16; el comportamiento en otras arquitecturas de GPU no esta documentado.
- La tabla PLE FP8 ocupa unos 19,1 GiB en RAM de host, lo que exige memoria de sistema suficiente ademas de la VRAM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es un finetune de Qwen4-35B-A3B y no se detallan en la informacion disponible restricciones adicionales del modelo original.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- El recuento de parametros del nombre (35B-A3B) no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/mph/ThinkingCap-Qwen4-35B-A3B-MXFP8
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
