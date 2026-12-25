# asf0/Qwen3.8-Flash-Next-GSQ-W4A16

## Resumen

Qwen3.8-Flash-Next-GSQ-W4A16 es una cuantización de precisión mixta del modelo multimodal Qwen3.8-Flash-Next, publicada por el usuario asf0 en Hugging Face. Se trata de una derivación comunitaria, no oficial de Qwen, que traduce el checkpoint BF16 original de aproximadamente 335 GB a un formato compatible con `compressed-tensors` y con vLLM de serie, reduciendo el tamaño en disco a 123,21 GiB repartidos en 30 shards.

El proceso combina tres estrategias: cuantización W4A16 con grupo de 32 para los 24.576 expertos enrutados del MoE (con suavizado SwiGLU y GPTQ con búsqueda de recorte de 16 puntos), W8A16 con grupo de 128 para el 100% de las proyecciones densas de texto, y FP8 (`float8_e4m3fn`) para la tabla PLE de n-gramas de 51B parámetros. Sobre esa base, una fase KL-QAD ajusta escalas, pesos de RMSNorm y escalas factorizadas de expertos contra logprobs del profesor BF16.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de arquitectura híbrida Gated DeltaNet + Qwen Sparse Attention, con contexto de 262.144 tokens y capacidad de speculative decoding mediante DFlash 2, en sistemas de 96–128 GB de VRAM si se descarga a disco la tabla PLE, sin kernels personalizados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 48 capas; capas Gated DeltaNet + Qwen Sparse Attention, 4-stream hyper-connections, encoder de visión, capa MTP y tabla PLE de n-gramas |
| Parametros totales | No disponible de forma desagregada; el repo ocupa 215,8 GB y la model card detalla 120,8B en expertos enrutados y 51B en la tabla PLE |
| Parametros activos | 10 expertos enrutados activos por token entre 512 + 1 experto compartido |
| Longitud de contexto | 262.144 tokens (según la configuración de vLLM indicada por el autor) |
| Tipos de cuantizacion | W4A16-g32 (`uint4b8`, simétrico `[-8, 7]`) en expertos enrutados; W8A16-g128 (`uint8b128`) en proyecciones densas de texto; FP8 (`float8_e4m3fn`) en tabla PLE; BF16 en embeddings, LM head, visión, MTP, HC, indexer y normas |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (`other`, `license_name: qwen-community-1.0`) |
| Formato de pesos | Safetensors con `compressed-tensors` (`pack-quantized`), más FP8 para PLE |

## Arquitectura y entrenamiento

El modelo base presenta 48 capas con dos mecanismos de atención alternados: Gated DeltaNet (`linear_attn`) y Qwen Sparse Attention (`self_attn`). El bloque MoE contiene 512 expertos enrutados con 10 activos por token, más un experto compartido, y se complementa con 4-stream hyper-connections, un encoder de visión, una capa MTP y una tabla PLE de n-gramas de 51B parámetros.

La cuantización se ejecutó en tres etapas. La Stage 1 aplica GPTQ dinámico con suavizado SwiGLU en las ramas `up`/`down` y Hessianas con shrinkage de Bayes empírico, calibrándose con 256 secuencias de 1.024 tokens extraídas de WikiText-103, código Python, GSM8K y Wikipedia en francés y español. La Stage 3, KL-QAD, ajusta extremo a extremo las escalas densas, los pesos de RMSNorm y las escalas factorizadas de los expertos (`d_row` y `d_col`) contra las top-64 logprobs del profesor BF16 con una divergencia KL de 65 bins. Finalmente, la tabla PLE se empaqueta a FP8 con escalado global exacto del amax. No se menciona en la información disponible el uso de RLHF ni DPO en el modelo base.

## Capacidades

- Generación de texto e instrucciones conversacionales (`conversational`).
- Procesamiento de imagen y texto como entrada (`image-text-to-text`).
- Razonamiento con parser específico para el modo de pensamiento (`--reasoning-parser qwen3`), con etiquetas think.
- Llamada a funciones y herramientas (`--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`).
- Decodificación especulativa con DFlash 2 (`num_speculative_tokens` configurable).
- Contexto largo de hasta 262.144 tokens con caché KV en FP8.
- Descarga de la tabla PLE de n-gramas a disco o CPU mediante `--engram-config`.
- Idiomas concretos soportados: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia multimodal en producción con vLLM: el modelo se sirve con `vllm serve` y `compressed-tensors` sin kernels personalizados, lo que simplifica el despliegue en infraestructura con AMD ROCm, GPU NVIDIA o sistemas de memoria unificada como AMD Strix Halo.
- Agentes de múltiples pasos con tool calling: la combinación de `--enable-auto-tool-choice`, el parser `qwen3_coder` y la ventana de 262.144 tokens permite mantener el histórico de llamadas a herramientas en una única conversación sin truncar.
- Análisis de documentos extensos con imagen: el encoder de visión más el contexto largo permiten razonar sobre páginas renderizadas, capturas o diagramas junto a textos extensos.
- Razonamiento con decodificación especulativa: la integración con DFlash 2 reduce la latencia de generación cuando se dispone de GPU suficiente, algo útil en tareas de código y matemáticas.
- Despliegue en máquinas de 96–128 GB de VRAM: con `--engram-config '{"disk_offload": true}'`, los pesos en GPU bajan a unos 75,5 GiB, lo que permite ejecutar el modelo en nodos de una sola GPU con memoria unificada o en configuraciones con tensor parallelism limitado.
- Evaluación de efectos de la cuantización: al publicarse los detalles de cada etapa (GPTQ, KL-QAD, FP8 PLE), sirve como caso de estudio para investigadores que comparan técnicas de cuantización MoE.
- Calibración reproducible: la model card documenta datasets y parámetros de la calibración, lo que facilita reproducir o ajustar el pipeline en otros modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del checkpoint: 123,21 GiB en disco en 30 shards; con la tabla PLE descargada a disco, los pesos en GPU rondan los 75,5 GiB.
- VRAM con la tabla PLE residente en GPU: aproximadamente 123,21 GiB de pesos más la caché KV en FP8, para contextos por encima de 140 GB de VRAM total acumulada (multi-GPU o aceleradores grandes).
- VRAM con `disk_offload`: perfil dirigido a sistemas de 96–128 GB, incluidos plataformas de memoria unificada como AMD Strix Halo.
- GPU compatibles: NVIDIA con kernels Marlin a través de vLLM, AMD con ROCm y GPUs de memoria unificada; la información disponible no detalla modelos concretos como A100, H100 o RTX 4090.
- Opciones de despliegue: vLLM (recomendado por el autor), compilaciones compatibles con `compressed-tensors`; no se indica soporte de llama.cpp, Ollama ni TGI.
- Caché KV: el autor recomienda `--kv-cache-dtype fp8` en los comandos de servicio.
- Throughput y latencia: no disponibles; la decodificación especulativa con DFlash 2 (`num_speculative_tokens: 4`) se ofrece como mecanismo para mejorar la generación.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asf0/Qwen3.8-Flash-Next-GSQ-W4A16 | W4A16-g32 (expertos), W8A16-g128 (denso), FP8 (PLE) | 123,21 GiB en disco; ~75,5 GiB en GPU con disk offload | 262.144 tokens | Qwen Community License 1.0 | Hugging Face, vLLM |
| Qwen/Qwen3.8-Flash-Next (base) | BF16 | ~335 GB | No disponible en la información | Qwen Community License 1.0 | Hugging Face |
| incoai/Qwen3.8-Flash-Next-DFlash2 | Modelo draft para decodificación especulativa | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento que permitan comparar numéricamente estas variantes; el modelo base y esta cuantización comparten arquitectura y licencia, y DFlash 2 se presenta como complemento compatible, no como alternativa.

## Limitaciones y advertencias

- La cuantización es una derivación comunitaria (autor `asf0`), no oficial de Qwen; no se han publicado benchmarks que verifiquen la pérdida de calidad frente al BF16.
- La licencia Qwen Community License 1.0 impone condiciones específicas de uso; conviene revisar el archivo `LICENSE` antes de un despliegue comercial.
- Los idiomas soportados no están documentados en la información proporcionada.
- El proceso de calibración usa un conjunto limitado (256 secuencias de 1.024 tokens); puede haber degradación en dominios no cubiertos.
- La tabla PLE en FP8 supone una parte sustancial de la memoria; con `disk_offload` el rendimiento puede verse afectado por la lectura desde disco.
- La decodificación especulativa requiere el modelo draft DFlash 2 y una configuración adicional (`--hf-overrides '{"aux_hidden_state": "hc_mean"}'`).
- El repositorio tiene pocas descargas y ningún "like" en el momento de la ficha, lo que reduce la evidencia comunitaria sobre su estabilidad.
- El número de parámetros del repo no está verificado; no deben inferirse tamaños a partir del recuento de parámetros.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Qwen3.8-Flash-Next-GSQ-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo draft DFlash 2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
