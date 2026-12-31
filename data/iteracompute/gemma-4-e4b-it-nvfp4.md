# IteraCompute/gemma-4-E4B-it-NVFP4

## Resumen

IteraCompute/gemma-4-E4B-it-NVFP4 es una cuantizacion en NVFP4 (W4A16) del modelo multimodal google/gemma-4-E4B-it, publicada por IteraCompute. El modelo base es un modelo any-to-any de Gemma 4 (Gemma4ForConditionalGeneration) que combina torres de vision, audio y texto, con arquitectura de Per-Layer Embeddings (PLE). IteraCompute aplica cuantizacion de dos niveles NVFP4 (E2M1, grupo 16, escala de bloque FP8 E4M3 y escala global FP32) mediante el estandar compressed-tensors.

El objetivo es reducir el peso del checkpoint de 14,89 GiB en BF16 a 9,61 GiB (-35,5%), permitiendo ejecutar un modelo multimodal completo en una unica GPU de 12 GB (RTX 3060 12G, RTX 4070, RTX 5070). Las torres de vision y audio, las proyecciones PLE, los embeddings y todas las normas se mantienen en BF16 nativo para preservar la fidelidad del modelo.

Es relevante ahora porque permite desplegar un modelo multimodal any-to-any en hardware consumer de gama media mediante vLLM, con kernels Marlin/Blackwell FP4 y compatibilidad con Ampere, Ada, Hopper y Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (vision + audio + texto) con Per-Layer Embeddings (PLE), Gemma4ForConditionalGeneration |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el repo ocupa 10,4 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (indicado en el ejemplo de despliegue con vLLM: --max-model-len 32768) |
| Tipos de cuantizacion | NVFP4 (W4A16), two-level E2M1 con grupo 16, escala de bloque FP8 E4M3 y escala global FP32; 294 matrices lineales del backbone de lenguaje cuantizadas (2,07 GiB empaquetados); torres de vision/audio, PLE, embeddings y normas en BF16 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 (heredada del modelo base google/gemma-4-E4B-it) |
| Formato de pesos | safetensors (compressed-tensors, 3 shards), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B-it es un Gemma4ForConditionalGeneration que integra torre de vision (vision_tower, embed_vision), torre de audio (audio_tower, embed_audio) y un backbone de lenguaje con Per-Layer Embeddings (PLE), donde las proyecciones embed_tokens_per_layer, per_layer_model_projection, per_layer_input_gate y per_layer_projection inyectan informacion por capa en cada bloque residual. IteraCompute no modifica la arquitectura: solo cuantiza 294 matrices lineales del backbone de lenguaje (gate_proj/up_proj, q/k/v_proj) mientras mantiene intactas en BF16 7,54 GiB de pesos criticos (torres multimodales, PLE, embeddings, layer_scalar y todas las normas).

La cuantizacion usa reconstruccion de pesos con SQNR medio medido de 20,459 dB (minimo 20,15 dB, RMSE equivalente del 9,49%) sobre 2.718 tensores de salida frente a la revision 4ecc2ba6 del modelo upstream, verificada con SHA256SUMS y comprobacion de ausencia de NaN/Inf. No se dispone de informacion sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto y razonamiento en modelo any-to-any (pipeline: any-to-any).
- Procesamiento de vision: entrada de imagenes mediante vision_tower en BF16.
- Procesamiento de audio: entrada de audio mediante audio_tower en BF16.
- Conversacion multimodal image-text-to-text y audio-text.
- Capacidades multilingues (ingles, chino y multilingue).
- Compatible con inferencia en vLLM (endpoints_compatible) por el formato compressed-tensors nvfp4-pack-quantized W4A16.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking ni decodificacion especulativa.

## Casos de uso

- **Despliegue multimodal en GPU consumer de 12 GB**: el checkpoint de 9,61 GiB cabe en una RTX 3060 12G, RTX 4070 o RTX 5070 con vLLM y --gpu-memory-utilization 0.90, lo que permite ejecutar un modelo con vision y audio sin GPUs de datacenter.
- **Asistencia multimodal en local**: aplicaciones de escritorio que combinan captura de imagen y audio con conversacion textual, aprovechando que torres de vision y audio se mantienen en BF16 para no degradar su precision.
- **Analisis de documentos con imagenes**: extraccion y resumen de informacion de imagenes o capturas, usando el pipeline image-text-to-text y una ventana de contexto de 32.768 tokens para documentos largos.
- **Procesamiento de audio a texto con razonamiento**: transcripcion o comprension de audio seguida de analisis textual en el mismo modelo, util para notas de voz o reuniones.
- **Servicio de inferencia con API OpenAI-compatible**: despliegue con vLLM server para servir el modelo como endpoint any-to-any en entornos internos.
- **Investigacion sobre cuantizacion FP4**: el modelo sirve como referencia reproducer de cuantizacion NVFP4 con SQNR medido y SHA256SUMS verificables para evaluar tecnicas de cuantizacion en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo model-index de la model card declara una entrada con results vacio. El unico dato cuantitativo de calidad es el SQNR de reconstruccion de pesos: 20,459 dB de media (minimo 20,15 dB, RMSE equivalente 9,49%) medido sobre 2.718 tensores de salida.

## Requisitos de hardware

- **VRAM estimada**: el checkpoint empaquetado ocupa 9,61 GiB (10,32 GB en 3 shards); con KV cache y activaciones, previsto para una GPU de 12 GB con --gpu-memory-utilization 0.90 y contexto de 32.768 tokens.
- **GPU recomendadas**: minimo declarado 1x 12 GB (RTX 3060 12G, RTX 4070, RTX 5070); compatible con kernels Marlin FP4 y NVIDIA Blackwell, ademas de Ampere, Ada y Hopper.
- **RTX 4090 / A100 / H100**: compatibles por familia arquitectonica (Ada, Ampere, Hopper), aunque el fabricante no publica cifras especificas para esas tarjetas.
- **Despliegue**: vLLM >= 0.8.5 con transformers >= 4.51.0 y compressed-tensors. No se documentan instrucciones para llama.cpp, Ollama ni TGI; GGUF no esta disponible.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/gemma-4-E4B-it-NVFP4 | 9,61 GiB de pesos | 32.768 tokens | NVFP4 W4A16 compressed-tensors | Apache-2.0 | Este modelo |
| google/gemma-4-E4B-it (BF16) | 14,89 GiB | 32.768 tokens (segun el ejemplo de despliegue) | BF16 | Apache-2.0 | Requiere 1x 24 GB segun el fabricante |
| IteraCompute/gemma-4-E4B-it-MXFP4 | No disponible | No disponible | MXFP4 (OCP) | Apache-2.0 (heredada) | Variante del mismo modelo empaquetada en MXFP4 |

No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks publicados que cuantifiquen la perdida de calidad funcional de la cuantizacion NVFP4 frente al BF16; solo se reporta SQNR de reconstruccion de pesos (20,459 dB).
- Los kernels NVFP4 W4A16 requieren comprobaciones de compatibilidad con el stack vLLM/compressed-tensors; versiones anteriores a vLLM 0.8.5 no estan indicadas como compatibles.
- La licencia Apache-2.0 se hereda de google/gemma-4-E4B-it; el usuario debe verificar los terminos del modelo base upstream.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica una validacion de la comunidad muy limitada.
- No se documentan limitaciones especificas de sesgo, alucinacion o idioma del modelo base en la informacion disponible.
- Los parametros totales no estan verificados; no deben inferirse a partir del recuento sin confirmar ni del tamano de los pesos.

## Enlaces

- Hugging Face (modelo NVFP4): https://huggingface.co/IteraCompute/gemma-4-E4B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Perfil de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Variante MXFP4: https://huggingface.co/IteraCompute/gemma-4-E4B-it-MXFP4
- Coleccion de cuantizaciones NVFP4/MXFP4/FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/54_colab_gemma_4_e4b_it_nvfp4_mxfp4.ipynb
- Sitio web de IteraCompute: https://iteracompute.com/
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- Repositorio compressed-tensors (vLLM): https://github.com/vllm-project/compressed-tensors
