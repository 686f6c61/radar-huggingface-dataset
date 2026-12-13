# erayyapagci/gemma-4-31B-it-NVFP4-MLP-FP8-Attn

## Resumen

Gemma 4 31B-it en precisión mixta es una cuantización combinada del modelo multimodal Gemma 4 31B instruct de Google, publicada por el usuario erayyapagci. El checkpoint fusiona dos cuantizaciones previas de Red Hat AI: las capas MLP (gate_proj, up_proj, down_proj) se toman en NVFP4 de RedHatAI/gemma-4-31B-it-NVFP4, mientras que las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) se toman en FP8 block-wise de RedHatAI/gemma-4-31B-it-FP8-block. El resto de tensores (embeddings, normalizaciones y torre de visión) se heredan del checkpoint FP8-block.

La motivación es explícita: en GPUs Blackwell, un checkpoint totalmente NVFP4 es el más rápido pero la atención en 4 bits degrada la precisión, mientras que el checkpoint NVFP4 de NVIDIA mantiene la atención en bf16 y pierde buena parte de la ganancia de velocidad. Mantener la atención en FP8 se sitúa entre ambos extremos, conservando la mayor parte de la velocidad de NVFP4 con la precisión de FP8.

El modelo está pensado para servir con vLLM en hardware Blackwell (SM120), con decodificación especulativa mediante el modelo asistente google/gemma-4-31B-it-assistant. No se ha recuantizado nada: los tensores se copian de los dos checkpoints originales en un único checkpoint de compressed-tensors con dos grupos de configuración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), cuantización mixta NVFP4 + FP8 block-wise |
| Parámetros totales | 20.868.593.516 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 65.536 tokens (max model length usado en las pruebas); 32.768 en la prueba con torre de visión |
| Tipos de cuantización | NVFP4 en capas MLP; FP8 block-wise en atención; embeddings, normas y torre de visión en el formato del checkpoint FP8-block; KV cache FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (licencia Gemma 4) |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B-it, un transformer multimodal image-text-to-text de Google. Esta publicación no entrena ni ajusta el modelo: es una fusión de pesos de dos checkpoints cuantizados. Concretamente, se extraen 720 tensores MLP (60 capas × 3 proyecciones × 4 tensores) del checkpoint NVFP4 de Red Hat AI y todos los demás tensores del checkpoint FP8-block, generando un `quantization_config` con dos grupos: `NVFP4_MLP` y `FP8_BLOCK_ATTN`. El script `mix_ckpt.py` descarga ambos checkpoints en revisiones fijas (FP8-block `5f52190`, NVFP4 `254f134`) y escribe el checkpoint fusionado.

En la práctica, vLLM ejecuta las capas MLP con el kernel `FlashInferCutlassNvFp4LinearKernel` y la atención con `DeepGemmFp8BlockScaledMMKernel`. NVFP4 nativo requiere GPU Blackwell. Las pruebas se realizaron con vLLM 0.33.0, KV cache FP8, prefix caching y decodificación especulativa MTP con el modelo asistente (4 tokens), con muestreo T=1.0, top-p 0.95 y top-k 64.

## Capacidades

- Generación de texto conversacional y multiturno, con soporte de etiquetas think para razonamiento.
- Entrada de imagen y texto (pipeline image-text-to-text); la torre de visión puede omitirse con `--language-model-only` para uso solo texto.
- Tool calling y function calling, con `--enable-auto-tool-choice` y parser de herramientas `gemma4` en vLLM.
- Razonamiento multi-paso y flujos de agente, validado en un conjunto privado de 1.025 casos de agente multiturno (extracción de campos, enrutamiento, gestión de turnos, llamadas a herramientas).
- Recuperación en contexto largo: 36/36 needles acertados en todas las variantes comparadas.
- Decodificación especulativa mediante modelo asistente MTP (google/gemma-4-31B-it-assistant).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes de atención al cliente multiturno: el modelo gestiona conversaciones con contexto largo (hasta 65.536 tokens) y llamadas a herramientas, con una tasa de éxito del 96,7% en el conjunto privado de casos de agente del autor.
- Enrutamiento y extracción de campos en pipelines de negocio: los casos de prueba incluyen routing y field extraction, tareas típicas de automatización documental donde el modelo mantiene precisión cercana a bf16.
- Servicio de inferencia de alto throughput en Blackwell: con 1,80 req/s a concurrencia 1 y 11,35 req/s a concurrencia 64 en la carga probada (prompts de ~7,7K tokens), es adecuado para backends con prefijos de sistema compartidos y prefix caching.
- Asistentes con entrada de imagen: al conservar la torre de visión del checkpoint FP8-block, puede procesar imágenes junto a texto en aplicaciones de análisis documental o soporte visual, a costa de menos memoria para KV cache.
- Recuperación aumentada sobre documentos largos: los 36/36 needles en contexto largo lo hacen apto para RAG con ventanas extensas y KV cache FP8 de hasta 630.476 tokens en una RTX PRO 6000 de 96 GB.
- Despliegue económico en una sola GPU de 96 GB: con 23,1 GiB de pesos cargados deja amplio margen para KV cache y batching, útil para prototipos y entornos de investigación con hardware Blackwell.
- Evaluación comparativa de cuantizaciones: sirve como referencia intermedia entre FP8-block y NVFP4 total para medir el compromiso precisión/velocidad en pipelines de agentes.

## Benchmarks y rendimiento

Precisión (conjunto privado de 1.025 casos de agente multiturno, 3 repeticiones; KL y top-1 sobre 1.458 posiciones frente a bf16 con KV cache bf16):

| Checkpoint | Tasa de éxito [IC 95%] | Casos mejor/peor vs bf16 | KL vs bf16 | Acuerdo top-1 |
|---|---|---|---|---|
| bf16 (google/gemma-4-31B-it) | 96,7% [96,0; 97,3] | — | 0,0072 (solo KV FP8) | 97,9% |
| FP8-block (RedHatAI) | 96,8% [96,1; 97,4] | 3 / 2 | 0,0245 | 96,7% |
| NVFP4 con atención bf16 (NVIDIA) | 96,9% [96,3; 97,5] | 7 / 3 | 0,0676 | 93,8% |
| Este checkpoint | 96,7% [96,0; 97,3] | 7 / 6 | 0,0694 | 93,1% |
| NVFP4 en todas las capas lineales (RedHatAI) | 96,2% [95,4; 96,8] | 6 / 15 | 0,1303 | 92,0% |

Throughput (prompts de ~7,7K tokens, salidas de 40-80 tokens):

| Checkpoint | req/s a 1 / 8 / 16 / 32 / 64 concurrentes | vs FP8-block |
|---|---|---|
| FP8-block (RedHatAI) | 1,47 / 5,77 / 7,37 / 8,26 / 8,63 | 1,00x |
| NVFP4 con atención bf16 (NVIDIA) | 1,49 / 6,17 / 8,11 / 9,34 / 9,91 | 1,02-1,15x |
| Este checkpoint | 1,80 / 7,29 / 9,47 / 10,80 / 11,35 | 1,23-1,31x |
| NVFP4 en todas las capas lineales (RedHatAI) | 2,04 / 8,25 / 10,81 / 12,39 / 13,10 | 1,39-1,52x |

Memoria (gpu-memory-utilization 0,90, language-model-only, max-num-batched-tokens 4096, longitud máxima 65.536, borrador MTP cargado):

| Checkpoint | Pesos cargados | Tokens de KV cache |
|---|---|---|
| FP8-block (RedHatAI) | 31,7 GiB | 557.594 |
| NVFP4 con atención bf16 (NVIDIA) | 31,0 GiB | 563.944 |
| Este checkpoint | 23,1 GiB | 630.476 |
| NVFP4 en todas las capas lineales (RedHatAI) | 19,6 GiB | 670.013 |

Sin el borrador MTP, con los mismos flags: 646.631 tokens de KV cache. Sin `--language-model-only` (torre de visión cargada) y con batching por defecto: 241.664 tokens a longitud máxima 32.768. Recuperación en contexto largo: 36/36 needles en todos los checkpoints.

## Requisitos de hardware

- VRAM: pesos cargados de 23,1 GiB en la configuración probada; el repo ocupa 24,2 GB. En una RTX PRO 6000 Blackwell de 96 GB quedan 630.476 tokens de KV cache con los flags indicados.
- GPU recomendadas: RTX PRO 6000 Blackwell Workstation (96 GB, SM120), probada por el autor. NVFP4 nativo exige GPU Blackwell; no se ha validado en otras arquitecturas.
- GPU de consumo: no disponible; no hay pruebas publicadas en RTX 4090 u otras consumer, y NVFP4 nativo no está soportado en generaciones anteriores a Blackwell.
- Despliegue: vLLM 0.33.0 con `--kv-cache-dtype fp8`, `--max-model-len 65536`, `--language-model-only` (solo texto) y `--enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`. No se mencionan otras opciones (llama.cpp, Ollama, TGI).
- Throughput: 1,80 req/s a concurrencia 1 y 11,35 req/s a concurrencia 64 en la carga descrita; latencia no publicada de forma explícita.

## Comparativa con modelos similares

| Modelo | Pesos cargados | KV cache (tokens) | Tasa de éxito | req/s a 64 concurrentes | Licencia |
|---|---|---|---|---|---|
| Este checkpoint | 23,1 GiB | 630.476 | 96,7% | 11,35 | Apache 2.0 |
| RedHatAI/gemma-4-31B-it-FP8-block | 31,7 GiB | 557.594 | 96,8% | 8,63 | Apache 2.0 |
| RedHatAI/gemma-4-31B-it-NVFP4 (todas las capas) | 19,6 GiB | 670.013 | 96,2% | 13,10 | Apache 2.0 |
| NVIDIA NVFP4 con atención bf16 | 31,0 GiB | 563.944 | 96,9% | 9,91 | Apache 2.0 |

Frente a FP8-block gana en velocidad (1,23-1,31x) y memoria con precisión estadísticamente equivalente; frente a NVFP4 total pierde algo de throughput y memoria pero mejora la tasa de éxito (96,7% vs 96,2%) y el KL (0,0694 vs 0,1303).

## Limitaciones y advertencias

- Solo probado en RTX PRO 6000 Blackwell (SM120) con vLLM 0.33.0; no hay validación en otras GPUs, versiones de vLLM ni backends alternativos.
- NVFP4 nativo requiere hardware Blackwell; en GPUs anteriores el checkpoint no es utilizable según lo descrito.
- Dos casos cortos de enrutamiento en inglés fallan en las 3 repeticiones tanto en este checkpoint como en el NVFP4 total, y pasan en FP8-block y bf16: existe una regresión conocida frente al modelo base.
- El acuerdo top-1 frente a bf16 es del 93,1%, inferior al 96,7% de FP8-block, lo que implica divergencias de token en generación libre.
- Los benchmarks de precisión proceden de un conjunto privado del autor (1.025 casos de agente), no de evaluaciones públicas estándar; no hay datos de MMLU, HumanEval ni GSM8K.
- Sin `--language-model-only` la torre de visión reduce el KV cache disponible a 241.664 tokens a longitud 32.768.
- Idiomas soportados no disponibles en la información; los sesgos conocidos del modelo base no se detallan.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de factualidad para esta cuantización.
- Licencia Apache 2.0 con enlace a la licencia Gemma 4; conviene revisar los términos de uso comercial de dicha licencia antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- [Hugging Face: erayyapagci/gemma-4-31B-it-NVFP4-MLP-FP8-Attn](https://huggingface.co/erayyapagci/gemma-4-31B-it-NVFP4-MLP-FP8-Attn)
- [Modelo base: google/gemma-4-31B-it](https://huggingface.co/google/gemma-4-31B-it)
- [Modelo asistente MTP: google/gemma-4-31B-it-assistant](https://huggingface.co/google/gemma-4-31B-it-assistant)
- [Checkpoint NVFP4 de origen: RedHatAI/gemma-4-31B-it-NVFP4](https://huggingface.co/RedHatAI/gemma-4-31B-it-NVFP4)
- [Checkpoint FP8-block de origen: RedHatAI/gemma-4-31B-it-FP8-block](https://huggingface.co/RedHatAI/gemma-4-31B-it-FP8-block)
- [Licencia Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
