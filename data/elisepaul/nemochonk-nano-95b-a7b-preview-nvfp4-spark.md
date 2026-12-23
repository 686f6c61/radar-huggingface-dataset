# elisepaul/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Spark

## Resumen

`elisepaul/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Spark` es una derivación cuantizada y optimizada para ancho de banda de memoria del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario elisepaul. El modelo base es un Mixture-of-Experts (MoE) de 95,2B parámetros totales con 6,7B activos, 512 expertos enrutados (top-10 por token) más un experto compartido, ventana de contexto nativa de 1M de tokens y capacidad de visión mediante un codificador Pixtral.

El objetivo de esta versión es ejecutar el modelo completo en un único nodo NVIDIA DGX Spark (GB10, Blackwell `sm_121`) con 128 GiB de memoria unificada LPDDR5x y cero swap del sistema operativo. Para ello se mantienen intactos los expertos enrutados en MXFP4 (44,62 GiB copiados bit a bit), el codificador de visión Pixtral en BF16 (3,08 GiB), el drafter MTP/Eagle y las puertas del router en F32, mientras que el tronco denso activo y el `lm_head` de 262k de vocabulario se recuantizan a NVFP4 (E2M1 con escalas E4M3 de grupo 16 y escala global FP32).

La relevancia es práctica: reduce los bytes activos leídos por token de aproximadamente 5,66 GiB a 2,84 GiB, lo que duplica el rendimiento de decodificación en un solo DGX Spark (de unos 27,5 tok/s nativos a 52-60,8 tok/s medidos) sin sacrificar visión ni la precisión de los expertos enrutados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Pixtral vision encoder + tronco denso + 512 expertos enrutados + MTP/Eagle drafter) |
| Parámetros totales | 95,2B |
| Parámetros activos | 6,7B |
| Longitud de contexto | 1M de tokens nativa (medido con `max_model_len=262144`) |
| Tipos de cuantización | MXFP4 (expertos enrutados, sin tocar), NVFP4 E2M1 con escalas E4M3 grupo 16 (tronco denso y `lm_head`), BF16 (visión, embeddings, drafter), F32 (puertas del router) |
| Idiomas soportados | Inglés, multilingüe y código |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) |
| Formato de pesos | Safetensors (checkpoint de 53,26 GiB / 57,19 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 512 expertos enrutados, selección top-10 por token y un experto compartido, con 28 capas de router (`mlp.gate`) y 320 capas lineales densas en el tronco. Incluye un codificador de visión Pixtral de 30 capas y un proyector (`patch_merger`), ambos en BF16. Incorpora además un drafter MTP/Eagle en la capa 40 para decodificación especulativa (MTP-2), que alcanza una tasa de aceptación del 51,8% (65,0% / 38,5% desglosado).

Esta derivación no reentrena el modelo: es un repack de precisión mixta. Los expertos enrutados MXFP4 se copian bit a bit (44,62 GiB), el router se mantiene en F32 para preservar la precisión de enrutamiento, y solo el tronco denso activo (`attn/gdp`, `shared_experts`, FFN denso, `routed_expert_{down,up}_proj`) y el `lm_head` de 262k de vocabulario pasan a NVFP4 servido con los kernels W4A16 de Humming. Las capas pequeñas o no alineadas a 64 (`conv1d`, `w_beta`, `w_decay`, `indexer.wk_weights_proj`, normas y sesgos) permanecen en su precisión original. La verificación de precisión del kernel Humming W4A16 NVFP4 frente a la referencia de dequantización da `cosine_similarity = 0.999996`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento configurable (`reasoning_effort`).
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con codificador de visión Pixtral intacto.
- Generación de código (evaluado con cargas de trabajo de código Python).
- Procesamiento multilingüe y de código, según los idiomas declarados.
- Decodificación especulativa mediante MTP/Eagle (MTP-2) con tasa de aceptación del 51,8%.
- Contexto largo de hasta 1M de tokens nativos.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Asistencia de código en local: el modelo genera código Python a 60,8 tok/s (63,5 tok/s en decodificación pura) en un solo DGX Spark, lo que permite usarlo como copiloto de programación sin salida a la nube.
- Procesamiento de documentos largos: con ventana nativa de 1M de tokens y 262k configurados en las pruebas, puede resumir o analizar repositorios, contratos o expedientes completos en una sola pasada.
- Análisis de documentos con imagen: al conservar el codificador Pixtral en BF16, puede extraer información de capturas, diagramas o PDF escaneados combinados con texto.
- Despliegue en infraestructura edge o soberana: el repack está pensado para un DGX Spark con 128 GiB de memoria unificada y cero swap, útil en entornos con requisitos de confidencialidad de datos.
- Evaluación e investigación de cuantización: sirve como referencia reproducible de receta de precisión mixta NVFP4/MXFP4 con kernels Humming y vLLM.
- Servicio de chat interactivo de baja latencia: el aumento de throughput de 27,5 a 52-60,8 tok/s hace viable la atención multi-turno en un único nodo.
- Prototipado de razonamiento multimodal: combinando el modo de razonamiento con visión para tareas de análisis técnico de imágenes.

## Benchmarks y rendimiento

Mediciones del autor en un único DGX Spark (GB10), con `/v1/chat/completions` en streaming, `max_model_len=262144`, `reasoning_effort="low"`, `temperature=1.0`, `top_p=1.0`, `min_p=0.005`, visión activada (`TORCH_SDPA`), `--async-scheduling`, `--no-enable-flashinfer-autotune`, `--moe-backend humming` y MTP-2:

| Checkpoint | Carga de trabajo | Total (incl. TTFT) | Decodificación pura | Aceptación MTP-2 |
|---|---|---:|---:|---:|
| MXFP4 nativo (`mistralai/NemoChonk-Nano-95B-A7B-Preview`) | Interactiva mixta | ≈27,5 tok/s | — | 51,8% |
| `NemoChonk-Nano-95B-A7B-Preview-NVFP4-Spark` | Código Python (512 tok) | 60,8 tok/s | 63,5 tok/s | 51,8% (65,0% / 38,5%) |
| `NemoChonk-Nano-95B-A7B-Preview-NVFP4-Spark` | Prosa técnica (445 tok) | 52,0 tok/s | 53,9 tok/s | 51,8% (65,0% / 38,5%) |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Plataforma objetivo: 1x NVIDIA DGX Spark (Blackwell GB10, Compute Capability `sm_121`), 128 GiB de memoria unificada LPDDR5x (≈121 GiB utilizables) y 0 B de swap.
- Ancho de banda: techo teórico LPDDR5x de ≈273 GB/s.
- Memoria de pesos: 54,57 GiB (frente a 59,0 GiB de la versión nativa).
- Memoria del sistema con contexto de 256K: 107 GiB / 121 GiB usados, con 14 GiB de margen.
- No se dispone de datos sobre VRAM en GPUs discretas (A100, H100, RTX 4090) ni sobre si cabe en GPUs de consumo; el checkpoint de 53,26 GiB excede la VRAM de cualquier GPU consumer actual.
- Despliegue: vLLM (fork `mistral/Mistral5-NemoChonk-Preview` con wheel precompilado `aarch64`), PyTorch `2.14.0+cu130`, FlashInfer `0.7.6.post1`, `humming-kernels 0.1.20`, `mistral_common 2.0.0rc1` y `runai-model-streamer>=0.15.7`.
- Receta incluida en `spark-recipe/`: `Dockerfile.nemochonk`, `mistral5-nano-nvfp4-vl.yaml` y los parches `apply_patch.py` y `dense_nvfp4.py`, sobre el repositorio `spark-vllm-docker`.
- Latencia y throughput: 52,0-60,8 tok/s totales según carga, con TTFT incluido en esas cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en GB10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `NemoChonk-Nano-95B-A7B-Preview-NVFP4-Spark` | 95,2B totales / 6,7B activos | 1M nativo (262k probado) | 52,0-60,8 tok/s | `mistral-5-ecosystem-open-weight-license` | Hugging Face (57,2 GB) |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95,2B totales / 6,7B activos | 1M nativo | ≈27,5 tok/s | `mistral-5-ecosystem-open-weight-license` | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un derivado del modelo base, hereda los sesgos de este.
- Riesgo de alucinación: no evaluado en la información disponible.
- La cuantización NVFP4 del tronco denso y del `lm_head` introduce una pérdida de precisión (coseno de 0,999996 frente a la referencia dequantizada); no se han publicado evaluaciones de calidad downstream tras el repack.
- El modelo está optimizado específicamente para GB10 y LPDDR5x; el rendimiento en otras GPUs no está medido.
- La licencia `mistral-5-ecosystem-open-weight-license` es una licencia propia de Mistral con condiciones particulares; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- El contexto probado en las mediciones es de 262.144 tokens, por debajo del máximo nativo de 1M; el uso a 1M completo no está verificado en esta configuración.
- Solo hay 1 like y 0 descargas en el momento de la consulta, y el repositorio tiene fecha de creación de diciembre de 2026; conviene verificar la integridad y procedencia de los pesos antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elisepaul/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Spark
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Receta de despliegue en DGX Spark: https://github.com/eugr/spark-vllm-docker
