# mph/Qwen4-35B-A3B-MXFP8-BF16

## Resumen

Qwen4-35B-A3B-MXFP8-BF16 es una cuantizacion de precision mixta del modelo vision-lenguaje Qwen/Qwen4-35B-A3B, publicada por el usuario mph. Se ha generado con NVIDIA TensorRT Model Optimizer (ModelOpt) v0.48.0 y combina pesos MXFP8 (FP8 E4M3 con escala compartida E8M0 por bloque de 32 elementos) en las proyecciones de los expertos enrutados con pesos BF16 en el resto del modelo, incluida la tabla N-gram PLE. El checkpoint ocupa unos 77 GiB en disco y esta pensado para servir con vLLM sobre GPUs Blackwell.

El modelo base es un transformer MoE multimodal de tipo `Qwen4MoeForConditionalGeneration` con 40 capas (30 Gated DeltaNet y 10 de atencion dispersa), 256 expertos enrutados con top-8 mas un experto compartido, hyper-connections de 4 vias, una capa PLE y una cabeza MTP de una capa. La longitud de contexto alcanza 1.048.576 tokens. La relevancia de esta ficha radica en que reduce el coste de servir un modelo de gran contexto con vision manteniendo una fidelidad distribucional muy cercana al padre BF16 (KLD medio de 0,0239 y top-1 del 94,11 %).

La publicacion es de diciembre de 2026, no acumula descargas ni likes y se distribuye bajo licencia Apache 2.0. El checkpoint mantiene las capacidades de tool calling y razonamiento del modelo original mediante los parsers `qwen4` de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Qwen4MoeForConditionalGeneration`): 40 capas (30 Gated DeltaNet, 10 sparse attention), 256 expertos enrutados top-8 + experto compartido, hyper-connections 4 vias, capa PLE, cabeza MTP |
| Parametros totales | 56.823.261.808 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (top-8 de 256 expertos; el nombre sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP8 (FP8 E4M3, escala E8M0 por bloque de 32) en `gate_proj`, `up_proj`, `down_proj` de expertos enrutados; BF16 en vision tower, embeddings, lm_head, hyper-connections, Gated DeltaNet, atencion dispersa, experto compartido, routers, PLE y cabeza MTP; KV cache NVFP4 y cache del indexador QSA en FP8 en servicio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, ModelOpt `MIXED_PRECISION` con `quant_method: modelopt`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion lineal Gated DeltaNet (30 de las 40) con capas de atencion dispersa (10), lo que permite sostener un contexto de 1.048.576 tokens con coste cuadratico reducido. La capa MoE contiene 256 expertos enrutados con activacion top-8 mas un experto compartido, y se complementa con hyper-connections de 4 vias, una capa PLE con tabla N-gram y una cabeza MTP de una capa para decodificacion especulativa. El modelo es vision-lenguaje: incluye una torre visual que procesa imagenes junto al texto.

Esta variante no reentrena el modelo: cuantiza los pesos del padre. Los expertos enrutados pasan a MXFP8 con una receta que, por cada bloque de 32 elementos, conserva el exponente de redondeo a vecino mas cercano o uno menor, el que reconstruye el bloque con menor error cuadratico, sin calibracion de activaciones. La tabla N-gram PLE se mantiene en BF16 (128 shards de 160.003.584 × 128, unos 38,15 GiB) y se recolecta por token desde RAM del host. El resto de modulos sensibles (torre visual, atencion, routers, experto compartido, PLE, cabeza MTP) permanece en BF16. La decodificacion especulativa usa la cabeza MTP con 3 tokens de borrador.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Comprension de imagen y texto (pipeline `image-text-to-text`), con torre visual en BF16.
- Tool calling y function calling, con parser `qwen4` en vLLM y `--enable-auto-tool-choice`.
- Razonamiento multi-paso con parser de razonamiento `qwen4` (etiquetas think gestionadas por el servidor).
- Decodificacion especulativa mediante cabeza MTP con 3 tokens de borrador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Servicio solo texto opcional con `--language-model-only` (sin torre visual).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).

## Casos de uso

- Analisis de documentos largos con imagenes: el contexto de 1.048.576 tokens permite procesar manuales, informes o expedientes completos junto a sus figuras en una sola pasada, sin trocear el contenido.
- Atencion al cliente con historial extenso: conversaciones multi-turno de larga duracion caben en la ventana de contexto, y el tool calling permite consultar sistemas internos (pedidos, incidencias) desde el propio modelo.
- Agentes autonomos con vision: el modelo puede inspeccionar capturas de pantalla o diagramas y encadenar llamadas a herramientas en flujos multi-paso, usando el parser de razonamiento de vLLM.
- Generacion y revision de codigo asistida por capturas: soporta tool calling para integrarse en pipelines de CI/CD y puede leer imagenes de errores o diagramas de arquitectura para contextualizar la correccion.
- Procesamiento por lotes de documentacion tecnica: con 6 secuencias concurrentes de longitud completa en una RTX PRO 6000 Blackwell, es viable indexar y resumir corpus cientificos con tablas e imagenes.
- Investigacion y prototipado multimodal: al ser Apache 2.0 y compatible con transformers y vLLM, sirve para experimentar con razonamiento sobre imagen y texto sin restricciones de licencia comercial.
- Extraccion de datos estructurados de informes escaneados: la combinacion de vision y contexto largo permite devolver JSON validado mediante function calling a partir de documentos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente aporta una evaluacion de fidelidad distribucional frente al padre BF16: divergencia KL sobre 136 contextos de 2.048 tokens (278.392 posiciones), con intervalos bootstrap sobre 48 clusters.

| Candidato | KLD media | IC 95 % bootstrap | Mediana | Top-1 |
|---|---:|---|---:|---:|
| Este checkpoint | 0,023881 | [0,019053; 0,029627] | 0,006020 | 94,11 % |
| `mph/Qwen4-35B-A3B-MXFP8` | 0,024730 | [0,019740; 0,030774] | 0,006190 | 94,04 % |
| `Qwen/Qwen4-35B-A3B-FP8` | 0,024881 | [0,019916; 0,030824] | 0,006181 | 94,05 % |

| Estrato | Este checkpoint | MXFP8 | FP8 oficial |
|---|---:|---:|---:|
| Literario | 0,044885 | 0,046529 | 0,046562 |
| Codigo | 0,008228 | 0,008472 | 0,008703 |
| Enciclopedico | 0,023355 | 0,024304 | 0,024182 |
| Multilingue | 0,026114 | 0,026744 | 0,027286 |
| Cientifico | 0,016044 | 0,016797 | 0,016867 |

La diferencia frente al MXFP8 con tabla PLE en FP8 es de 0,000849 de KLD y frente al FP8 oficial de 0,001000; los intervalos se solapan, por lo que la mejora de fidelidad es pequena. No se proporcionan datos de throughput ni latencia medidos.

## Requisitos de hardware

- Checkpoint en disco: unos 77 GiB (repositorio de 82,5 GB).
- Pesos residentes en una GPU: unos 38 GiB; la tabla PLE BF16 (38,15 GiB) permanece en RAM del host y se recolecta por token.
- Verificado en NVIDIA RTX PRO 6000 Blackwell (SM 12.0, 96 GiB) con `vllm/vllm-openai:qwen4`.
- Los kernels MXFP8 MoE de SM100 requieren compute capability 10.x y no se seleccionan en SM 12.0; en esa GPU los expertos enrutados usan `MarlinExperts` (W8A16).
- Con `--gpu-memory-utilization 0.95` cabe el contexto completo de 1.048.576 tokens con espacio para unas 6 secuencias concurrentes de longitud completa; hay que reservar margen para la cache KV NVFP4.
- Despliegue recomendado: vLLM (imagen `vllm/vllm-openai:qwen4`), con `--trust-remote-code`, `--enable-prefix-caching`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8` y configuracion especulativa MTP con 3 tokens.
- No se documenta compatibilidad con llama.cpp, Ollama ni TGI; el formato ModelOpt `MIXED_PRECISION` esta orientado a vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | KLD media vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint | 56.823.261.808 | 1.048.576 | MXFP8 + BF16 mixta | 0,023881 | Apache 2.0 | Hugging Face (mph) |
| `mph/Qwen4-35B-A3B-MXFP8` | no disponible | 1.048.576 | MXFP8 + PLE FP8 | 0,024730 | no disponible | Hugging Face (mph) |
| `Qwen/Qwen4-35B-A3B-FP8` | no disponible | 1.048.576 | FP8 | 0,024881 | no disponible | Hugging Face (Qwen) |
| `Qwen/Qwen4-35B-A3B` (BF16) | no disponible | 1.048.576 | BF16 | referencia | Apache 2.0 | Hugging Face (Qwen) |

No se dispone de datos de benchmarks de tareas ni de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint no incluye escalas KV; el servicio con cache NVFP4 depende de las escalas QAT de Qwen4, lo que limita su portabilidad a otros stacks de inferencia.
- Los kernels MXFP8 MoE no se ejecutan en SM 12.0; en Blackwell RTX PRO 6000 se degrada a `MarlinExperts` W8A16, con posible impacto en rendimiento no cuantificado.
- La tabla PLE BF16 (38,15 GiB) debe residir en RAM del host; sin memoria suficiente el modelo no puede servirse.
- La evaluacion de fidelidad usa posiciones teacher-forced y no cubre trazas multi-turno muestreadas ni la cache KV NVFP4 del servidor, por lo que el KLD reportado no refleja el comportamiento completo en produccion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser una cuantizacion, hereda los del modelo base.
- Idiomas soportados no especificados; la evaluacion incluye un estrato multilingue pero sin listado de lenguas.
- El checkpoint tiene 0 descargas y 0 likes; no hay validacion de la comunidad ni informes independientes.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias (ModelOpt, vLLM) antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/mph/Qwen4-35B-A3B-MXFP8-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante MXFP8 del mismo autor: https://huggingface.co/mph/Qwen4-35B-A3B-MXFP8
- NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- vLLM: https://github.com/vllm-project/vllm
