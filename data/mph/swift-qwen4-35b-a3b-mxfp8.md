# mph/Swift-Qwen4-35B-A3B-MXFP8

## Resumen

Swift-Qwen4-35B-A3B-MXFP8 es una cuantizacion de precision mixta del modelo ukisai/Swift-Qwen4-35B-A3B, un fine-tune de Qwen/Qwen4-35B-A3B orientado a reducir el numero de tokens dedicados al razonamiento. Lo publica el usuario mph y se ha generado con NVIDIA TensorRT Model Optimizer (ModelOpt) v0.48.0. El modelo conserva el pipeline image-text-to-text del original, por lo que mantiene capacidad de vision ademas de generacion de texto.

La arquitectura subyacente es un transformer MoE con 40 capas (30 Gated DeltaNet y 10 de atencion dispersa), 256 expertos enrutados con top-8 mas un experto compartido, hyper-connections de 4 vias, una capa PLE y una cabeza MTP de una capa. La longitud de contexto es de 1.048.576 tokens, lo que lo situa en la gama de modelos de contexto largo.

Su relevancia radica en que demuestra una receta de cuantizacion MXFP8 (FP8 E4M3 con escala compartida E8M0 por bloque de 32 elementos) aplicada solo a las proyecciones de los expertos enrutados, manteniendo el resto en BF16 y la tabla PLE en FP8. El checkpoint ocupa unos 57 GiB en disco, con unos 38 GiB de pesos residentes en GPU y la tabla PLE (unos 19,1 GiB) fijada en RAM de host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE hibrido: 30 capas Gated DeltaNet + 10 de atencion dispersa, 4-way hyper-connections, capa PLE, cabeza MTP) |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP8 (FP8 E4M3 con escala E8M0 por bloque de 32) en expertos enrutados; FP8 (float8_e4m3fn) en tabla PLE; BF16 en el resto; KV cache NVFP4 y cache del indexador QSA en FP8 en despliegue vLLM |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), configuracion hf_quant_config.json con quant_method modelopt |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: 40 capas, de las cuales 30 son Gated DeltaNet (atencion lineal) y 10 son de atencion dispersa con indexador QSA. El bloque MoE tiene 256 expertos enrutados con top-8 y un experto compartido. Ademas incorpora hyper-connections de 4 vias, una capa PLE (N-gram) y una cabeza MTP de una capa para decodificacion especulativa. El fine-tune de ukisai busca reducir el gasto de tokens en razonamiento respecto al modelo base.

La cuantizacion se aplica de forma selectiva: MXFP8 cubre unicamente gate_proj, up_proj y down_proj de los expertos enrutados, sin calibracion de activaciones. Para cada bloque de 32 elementos se elige el exponente round-to-nearest o un paso menor, el que reconstruya el bloque con menor error cuadratico. La tabla PLE N-gram se sustituye por la tabla FP8 del checkpoint ukisai/Swift-Qwen4-35B-A3B-FP8 (128 shards de 160.003.584 x 128, unos 19,1 GiB, con un weight_scale escalar). Permanecen en BF16: la torre de vision, los embeddings de tokens y lm_head, las hyper-connections, Gated DeltaNet, la atencion dispersa y su indexador, el experto compartido, los routers MoE, el conv1d/key_proj/value_proj de PLE y la cabeza MTP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el fine-tune original.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento reducido (fine-tune orientado a gastar menos tokens pensando).
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de vision en BF16).
- Generacion de codigo y matematicas (segun el perfil del modelo base Qwen4).
- Soporte de tool calling y function calling, con parser qwen4 en vLLM y flag --enable-auto-tool-choice.
- Razonamiento multi-paso y uso en agentes, con parser de razonamiento qwen4.
- Decodificacion especulativa mediante la cabeza MTP (3 tokens especulativos en la configuracion verificada).
- Contexto largo de hasta 1.048.576 tokens.
- Capacidades multilingues: no disponible el detalle de idiomas soportados.

## Casos de uso

- Atencion al cliente automatizada: con 1.048.576 tokens de contexto puede mantener conversaciones multi-turno muy largas y recuperar informacion de historiales extensos sin truncar, usando el parser de tool calling para consultar sistemas internos.
- Generacion de codigo en produccion: el soporte de tool calling y el parser qwen4 permiten integrarlo en pipelines de CI/CD para revision de codigo, generacion de parches y llamadas a herramientas de compilacion o test.
- Analisis de documentos largos con imagenes: al combinar vision y contexto de un millon de tokens, es adecuado para procesar informes, facturas o documentacion tecnica con figuras y tablas en una sola pasada.
- Agentes autonomos multi-paso: la cabeza MTP con decodificacion especulativa y el modo de razonamiento reducido abaratan el coste por paso en bucles de agente con muchas iteraciones.
- Asistente de investigacion con RAG a gran escala: la ventana de contexto permite inyectar grandes conjuntos de fragmentos recuperados sin necesidad de reordenar o comprimir agresivamente.
- Despliegue en servidor con vLLM: la receta verificada con KV cache NVFP4 y cache del indexador en FP8 permite servir hasta unas 6 secuencias concurrentes de longitud completa en una GPU de 96 GiB.
- Moderacion o clasificacion de contenido multimodal: el pipeline image-text-to-text permite evaluar texto e imagenes conjuntamente en un unico modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye una evaluacion de divergencia KL respecto al modelo BF16 de referencia (ukisai/Swift-Qwen4-35B-A3B), con vocabulario completo, sobre 136 contextos de 2.048 tokens (278.392 posiciones puntuadas) y bootstrap de 10.000 muestras sobre 48 clusters:

| Candidato | KLD media | IC 95% bootstrap | Mediana | Top-1 |
|---|---:|---|---:|---:|
| Este checkpoint | 0,023369 | [0,018706, 0,029035] | 0,006047 | 94,18% |
| mph/Swift-Qwen4-35B-A3B-MXFP8-BF16 | 0,022603 | [0,018139, 0,027969] | 0,005853 | 94,24% |
| ukisai/Swift-Qwen4-35B-A3B-FP8 | 0,023372 | [0,018702, 0,029014] | 0,005992 | 94,21% |

Desglose por estrato (KLD media):

| Estrato | Este checkpoint | MXFP8-BF16 | FP8 |
|---|---:|---:|---:|
| Literario | 0,043479 | 0,041977 | 0,043523 |
| Codigo | 0,008069 | 0,007670 | 0,008160 |
| Enciclopedico | 0,023098 | 0,022451 | 0,023059 |
| Multilingue | 0,025195 | 0,024688 | 0,025600 |

La diferencia de 0,000003 frente al checkpoint FP8 es minima y los intervalos de confianza se solapan casi por completo, por lo que no constituye un resultado separado.

## Requisitos de hardware

- Checkpoint en disco: unos 57 GiB.
- Pesos residentes en GPU: unos 38 GiB; la tabla PLE FP8 (unos 19,1 GiB) permanece fijada en RAM de host y se recolecta por token.
- GPU verificada: NVIDIA RTX PRO 6000 Blackwell (SM 12.0, 96 GiB). Con --gpu-memory-utilization 0.95 cabe el contexto completo de 1.048.576 tokens y unas 6 secuencias concurrentes de longitud completa.
- En SM 12.0 los expertos enrutados usan MarlinExperts (W8A16); los kernels MXFP8 MoE de SM100 requieren compute capability 10.x y no se seleccionan en SM 12.0.
- KV cache en NVFP4 y cache del indexador QSA en FP8 para reducir huella de memoria.
- Despliegue verificado con vllm/vllm-openai:qwen4 con frontend Rust, --trust-remote-code, --enable-prefix-caching, --kv-cache-dtype nvfp4, --attention-config.indexer_kv_dtype fp8 y decodificacion especulativa MTP con 3 tokens.
- Opcion --language-model-only para servir solo texto sin la torre de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- No se indica compatibilidad con llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| mph/Swift-Qwen4-35B-A3B-MXFP8 | 35B totales / 3B activos (sin verificar) | 1.048.576 | MXFP8 en expertos + FP8 en PLE + BF16 en resto | Apache 2.0 | KLD media 0,023369 frente a BF16 |
| ukisai/Swift-Qwen4-35B-A3B-FP8 | 35B totales / 3B activos (sin verificar) | 1.048.576 | FP8 | Apache 2.0 | KLD media 0,023372; referencia directa |
| mph/Swift-Qwen4-35B-A3B-MXFP8-BF16 | 35B totales / 3B activos (sin verificar) | 1.048.576 | MXFP8 en expertos + PLE en BF16 | Apache 2.0 | KLD media 0,022603, la mas baja de los tres |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos (sin verificar) | 1.048.576 | BF16 | Apache 2.0 | Modelo de referencia |

## Limitaciones y advertencias

- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- La evaluacion de fidelidad se limita a KLD con posiciones teacher-forced; no cubre trazas multi-turno muestreadas ni el efecto de la KV cache NVFP4 del servidor.
- La cuantizacion MXFP8 solo cubre las proyecciones de los expertos enrutados; el resto en BF16 mantiene una huella de memoria elevada (unos 38 GiB en GPU mas 19,1 GiB en RAM de host).
- La tabla PLE FP8 se recolecta por token desde RAM de host, lo que puede introducir latencia adicional frente a una version totalmente en GPU.
- En SM 12.0 no se usan los kernels MXFP8 MoE nativos de SM100; se recurre a MarlinExperts W8A16.
- Requiere vLLM con imagen qwen4 y --trust-remote-code; no hay soporte documentado para llama.cpp, Ollama ni TGI.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura de idiomas.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de los modelos base (Qwen4 y el fine-tune de ukisai).
- El checkpoint tiene 57 descargas y 1 like en el momento de la consulta; es un artefacto reciente con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mph/Swift-Qwen4-35B-A3B-MXFP8
- Modelo base (fine-tune): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base (FP8): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-FP8
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
