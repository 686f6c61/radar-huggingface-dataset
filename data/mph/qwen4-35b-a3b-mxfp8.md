# mph/Qwen4-35B-A3B-MXFP8

## Resumen

Qwen4-35B-A3B-MXFP8 es una cuantizacion de precision mixta del modelo vision-lenguaje Qwen/Qwen4-35B-A3B, producida por el usuario mph mediante NVIDIA TensorRT Model Optimizer (ModelOpt) v0.48.0. El checkpoint aplica MXFP8 (FP8 E4M3 con escala de bloque E8M0 compartida cada 32 elementos) unicamente a las proyecciones `gate_proj`, `up_proj` y `down_proj` de los expertos enrutados, mientras que el resto de componentes (torre de vision, embeddings, atencion dispersa, Gated DeltaNet, routers MoE, cabeza MTP y tabla PLE N-gram) permanecen en BF16 o FP8 segun el caso.

El modelo base es un `Qwen4MoeForConditionalGeneration` con 40 capas (30 Gated DeltaNet y 10 de atencion dispersa), 256 expertos enrutados con top-8 mas un experto compartido, hyper-connections de 4 vias, una capa PLE y una cabeza MTP de 1 capa, con una longitud de contexto de 1.048.576 tokens. La cuantizacion reduce el checkpoint a unos 57 GiB en disco y unos 38 GiB de pesos residentes en GPU, con la tabla PLE FP8 (aproximadamente 19,1 GiB) fijada en RAM del host y recolectada por token.

Su relevancia radica en que permite servir un modelo MoE de vision-lenguaje con contexto de un millon de tokens en una unica GPU profesional de 96 GiB (verificado en RTX PRO 6000 Blackwell) con vLLM, manteniendo una fidelidad distribucional muy cercana al modelo BF16 original (KLD medio de 0,024730 frente a 0,024881 de la version FP8 oficial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE con Gated DeltaNet, atencion dispersa, hyper-connections, PLE y cabeza MTP) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP8 en expertos enrutados (gate_proj, up_proj, down_proj); FP8 (float8_e4m3fn) en tabla PLE N-gram; BF16 en el resto |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, `modelopt_mixed`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 40 capas: 30 capas Gated DeltaNet y 10 capas de atencion dispersa con un indexador QSA. Incluye 256 expertos enrutados con seleccion top-8, un experto compartido, hyper-connections de 4 vias, una capa PLE (con tabla N-gram) y una cabeza MTP de una capa para decodificacion especulativa. El pipeline declarado es `image-text-to-text`, por lo que incorpora torre de vision.

La cuantizacion se realizo con ModelOpt v0.48.0 en modo `MIXED_PRECISION` (`quant_method: modelopt`). MXFP8 almacena los pesos como FP8 E4M3 con una escala E8M0 compartida por bloque de 32 elementos y sin calibracion de activaciones; para cada bloque se elige el exponente redondeado al mas cercano o un paso menor, segun cual reconstruya el bloque con menor error cuadratico. La tabla PLE N-gram se tomo directamente de Qwen/Qwen4-35B-A3B-FP8 (128 shards de 160.003.584 x 128, unos 19,1 GiB, mas una `weight_scale` escalar). Quedan en BF16 la torre de vision, los embeddings y `lm_head`, las hyper-connections, Gated DeltaNet, la atencion dispersa y su indexador QSA, el experto compartido, el `conv1d`/`key_proj`/`value_proj` del PLE, los routers MoE y la cabeza MTP.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) mediante la torre de vision incluida.
- Generacion de codigo y matematicas, con buen comportamiento observado en el estrato de codigo (KLD de 0,008472 y top-1 del 97,32% frente al BF16).
- Soporte multilingue, evaluado en el estrato multilingual (KLD de 0,026744, top-1 del 93,51%).
- Tool calling y function calling: el servidor vLLM incluye `--enable-auto-tool-choice` y parser `qwen4` para tool calls.
- Modo de razonamiento con parser dedicado (`--reasoning-parser qwen4`).
- Decodificacion especulativa mediante la cabeza MTP con 3 tokens especulativos (`index_share_for_mtp_iteration`).
- Contexto muy largo: hasta 1.048.576 tokens, con aproximadamente 6 secuencias concurrentes de longitud completa en una GPU de 96 GiB.
- Capacidad de servir solo texto con `--language-model-only` para omitir la torre de vision.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy extensos gracias a su ventana de 1.048.576 tokens, y el servidor vLLM con prefix caching (`--enable-prefix-caching`) reduce el coste de prompts repetidos en produccion.
- Analisis de documentos largos con imagenes: al ser image-text-to-text, permite procesar informes, facturas o articulos con figuras en una sola pasada sin trocear el contexto, algo inviable en modelos de 128k tokens.
- Generacion de codigo en produccion: soporta tool calling con parser `qwen4` y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de pruebas o agentes de refactorizacion, con un KLD de 0,008472 en el estrato de codigo respecto al BF16.
- Agentes multi-paso con razonamiento: el modo de razonamiento y la decodificacion especulativa MTP (3 tokens) permiten cadenas de pensamiento largas con menor latencia por token generado.
- Despliegue en una unica GPU profesional: con unos 38 GiB de pesos residentes y la tabla PLE en RAM del host, cabe en una RTX PRO 6000 Blackwell de 96 GiB, lo que facilita servir el modelo on-premise sin cluster multi-GPU.
- Procesamiento multilingue de gran volumen: el estrato multilingual muestra un top-1 del 93,51% frente al BF16, adecuado para clasificacion, resumen y traduccion en lotes con contexto largo.
- Investigacion sobre cuantizacion: el checkpoint sirve como referencia reproducible de MXFP8 con ModelOpt, con evaluacion KLD publicada frente a BF16 y a la version FP8 oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye una evaluacion de divergencia KL frente al modelo BF16 de referencia, con vocabulario completo, sobre 136 contextos de 2.048 tokens (278.392 posiciones puntuadas), con intervalos de confianza bootstrap sobre 48 clusters de origen (10.000 muestras):

| Candidato | KLD medio | IC bootstrap 95% | Mediana | Top-1 |
|---|---:|---|---:|---:|
| Este checkpoint (MXFP8) | 0,024730 | [0,019740, 0,030774] | 0,006190 | 94,04% |
| mph/Qwen4-35B-A3B-MXFP8-BF16 | 0,023881 | [0,019053, 0,029627] | 0,006020 | 94,11% |
| Qwen/Qwen4-35B-A3B-FP8 | 0,024881 | [0,019916, 0,030824] | 0,006181 | 94,05% |

Por estrato, KLD medio:

| Estrato | Este checkpoint | MXFP8-BF16 | FP8 oficial |
|---|---:|---:|---:|
| literary | 0,046529 | 0,044885 | 0,046562 |
| code | 0,008472 | 0,008228 | 0,008703 |
| encyclopedic | 0,024304 | 0,023355 | 0,024182 |
| multilingual | 0,026744 | 0,026114 | 0,027286 |
| scientific | 0,016797 | 0,016044 | 0,016867 |

Acuerdo top-1 con el BF16 padre:

| Estrato | Este checkpoint | MXFP8-BF16 | FP8 oficial |
|---|---:|---:|---:|
| literary | 90,58% | 90,52% | 90,56% |
| code | 97,32% | 97,43% | 97,36% |
| encyclopedic | 93,76% | 93,80% | 93,72% |
| multilingual | 93,51% | 93,5% (dato truncado en la fuente) | no disponible |

La diferencia de KLD medio frente a la version FP8 oficial es de 0,000151, con intervalos bootstrap solapados casi por completo, por lo que el autor la describe como una diferencia pequena de fidelidad distribucional, no como un resultado separado.

## Requisitos de hardware

- Checkpoint en disco: aproximadamente 57 GiB.
- Pesos residentes en GPU: aproximadamente 38 GiB en una unica GPU.
- Tabla PLE FP8: aproximadamente 19,1 GiB fijados en RAM del host y recolectados por token.
- GPU verificada: NVIDIA RTX PRO 6000 Blackwell (SM 12.0, 96 GiB), con la imagen `vllm/vllm-openai:qwen4`.
- Los kernels MXFP8 MoE de SM100 requieren compute capability 10.x; en SM 12.0 no se seleccionan y los expertos enrutados usan `MarlinExperts` (W8A16).
- Cache KV en NVFP4 y cache del indexador QSA en FP8; el checkpoint no almacena escalas KV y relies en las escalas QAT de Qwen4.
- Con `--gpu-memory-utilization 0.95` cabe el contexto completo de 1.048.576 tokens con espacio para unas 6 secuencias concurrentes de longitud completa.
- Opciones de despliegue: vLLM (imagen `qwen4`, frontend Rust con `VLLM_USE_RUST_FRONTEND=1`), con `--trust-remote-code`, `--enable-prefix-caching`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--disable-flashinfer-autotune` y decodificacion especulativa MTP con 3 tokens.
- No se indica compatibilidad con llama.cpp, Ollama o TGI; el formato `modelopt_mixed` esta pensado para vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad vs BF16 (KLD medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mph/Qwen4-35B-A3B-MXFP8 | 35B-A3B (segun nombre; recuento no verificado) | 1.048.576 | 0,024730 | Apache 2.0 | Hugging Face, 212 descargas |
| mph/Qwen4-35B-A3B-MXFP8-BF16 | 35B-A3B (segun nombre) | 1.048.576 | 0,023881 | Apache 2.0 (heredada del base) | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B-A3B (segun nombre) | 1.048.576 | 0,024881 | Apache 2.0 | Hugging Face (oficial) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B (segun nombre) | 1.048.576 | referencia | Apache 2.0 | Hugging Face (oficial) |

Las tres variantes cuantizadas comparten arquitectura, contexto y licencia; las diferencias estan en la receta de cuantizacion y en la fidelidad medida. El checkpoint MXFP8-BF16 obtiene el mejor KLD medio (0,023881), seguido del MXFP8 de esta ficha (0,024730) y del FP8 oficial (0,024881), si bien los intervalos de confianza se solapan casi por completo.

## Limitaciones y advertencias

- La evaluacion KLD se realizo con posiciones teacher-forced y las lineales desquantizadas a BF16; una traza multi-turno muestreada y la cache KV NVFP4 del servidor quedan fuera de esa cifra.
- Los kernels MXFP8 MoE de SM100 no se seleccionan en SM 12.0 (RTX PRO 6000 Blackwell), por lo que en esa GPU los expertos enrutados corren como W8A16 con MarlinExperts, no como MXFP8 nativo.
- La tabla PLE FP8 (19,1 GiB) debe permanecer en RAM del host; un servidor sin suficiente memoria de sistema o con intercambio degradara la latencia de recoleccion por token.
- El checkpoint no almacena escalas KV y depende de las escalas QAT de Qwen4; usarlo fuera del stack vLLM `qwen4` puede requerir ajustes no documentados.
- No hay datos publicados de benchmarks clasicos (MMLU, HumanEval, GSM8K) para esta cuantizacion; la unica evidencia de calidad es la divergencia KL frente al BF16.
- Los idiomas soportados no estan declarados en la model card; el estrato multilingual de la evaluacion sugiere cobertura multilingue, pero sin lista oficial.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible; al tratarse de una cuantizacion de un modelo base, hereda los del modelo original.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de la tabla PLE tomada de la version FP8 oficial.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM; las cifras de hardware proceden de la model card (57 GiB en disco, 38 GiB residentes).
- El checkpoint fue creado en diciembre de 2026 y tiene 212 descargas y 0 likes; el ecosistema de herramientas compatible puede ser limitado.

## Enlaces

- Hugging Face: https://huggingface.co/mph/Qwen4-35B-A3B-MXFP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante MXFP8-BF16: https://huggingface.co/mph/Qwen4-35B-A3B-MXFP8-BF16
- NVIDIA TensorRT Model Optimizer (ModelOpt): https://github.com/NVIDIA/TensorRT-Model-Optimizer
