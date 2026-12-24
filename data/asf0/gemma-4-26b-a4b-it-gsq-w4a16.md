# asf0/gemma-4-26B-A4B-it-GSQ-W4A16

## Resumen
`gemma-4-26B-A4B-it-GSQ-W4A16` es una cuantizacion mixta de precision realizada por el usuario asf0 (autor no oficial, tercero) sobre el modelo base `google/gemma-4-26B-A4B-it` de Google DeepMind. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura Mixture-of-Experts (MoE), caracterizado por 30 capas, 128 expertos enrutados mas un MLP compartido y atencion hibrida de sliding/global con KV compartida. El modelo base es un modelo instruct (sufijo `-it`) orientado a conversacion, vision, tool calling y razonamiento.

La cuantizacion utiliza el formato `compressed-tensors` (`pack-quantized`) con precision mixta W4A16/W8A16, disenada para ser compatible con vLLM estandar (backend NVIDIA Marlin, ROCm y GPUs de memoria unificada) sin operadores personalizados. El resultado ocupa 16 GB en disco y 15,48 GiB de VRAM solo para texto, lo que permite desplegar el modelo en GPUs de 16-24 GB manteniendo los pesos de vision en BF16.

Es relevante porque ofrece una alternativa mas ligera que AWQ-4bit (16 GB frente a 17 GB) con menor divergencia KL respecto al modelo BF16 de referencia (-12,1 % en KLD medio, -24,3 % en p95) y un rendimiento comparable en GSM8K emparejado (97,6 %). El modelo esta pensado para entornos donde el presupuesto de memoria es ajustado pero se necesita mantener calidad multimodal y capacidades de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 30 capas, 128 expertos enrutados + MLP compartido, atencion hibrida sliding/global con KV compartida |
| Parametros totales | 26B (segun denominacion del modelo base; recuento de parametros no verificado por Hugging Face) |
| Parametros activos | 4B (segun denominacion "A4B" del modelo base; dato no desglosado en la model card) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de `vllm serve --max-model-len 262144`) |
| Tipos de cuantizacion | W4A16-g32 (mayoria de proyecciones densas y expertos MoE), W8A16-g128 (15 % del presupuesto extra en 19 proyecciones fusionadas), BF16 sin cuantizar en `vision_tower`, `embed_vision`, `embed_tokens`, `lm_head` y router MoE |
| Idiomas soportados | No disponible en la model card; el calibrado incluyo secuencias en ingles, frances y espanol (Wikipedia) junto con codigo Python y GSM8K |
| Licencia | Apache 2.0 |
| Formato de pesos | `compressed-tensors` (`pack-quantized`, uint4b8 / uint8b128), safetensors; repositorio de 16,6 GB |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE con 30 capas, 128 expertos enrutados por capa mas un MLP compartido, y atencion hibrida que combina capas sliding con capas globales que comparten KV. Ademas incorpora un `vision_tower` para input multimodal (image-text-to-text) y un router MoE que permanece en BF16 tras la cuantizacion.

La cuantizacion de asf0 se realiza en tres etapas: (1) GSQ por bloques con GPTQ de orden de activacion por experto para las proyecciones densas (`qkv_proj`, `o_proj`, `gate_up_proj`, `down_proj`) y para los 30 x 128 expertos enrutados, calibrando con 64 secuencias de 1024 tokens de dominios diversos (WikiText-103, codigo Python, GSM8K, Wikipedia en frances y espanol), con 150 pasos de GSQ diferenciable y Hessianas exactas por experto via Cholesky; (2) asignacion guiada por sensibilidad (RCO) que promociona el 15 % superior de presupuesto extra a W8A16-g128 en 19 proyecciones fusionadas, manteniendo fusibles `qkv_proj` y `gate_up_proj`; (3) fine-tuning end-to-end de escalas por grupo y pesos RMSNorm mediante KL-QAD durante 160 pasos contra logprobs top-64 del profesor BF16 en cache (256 secuencias de 1024 tokens). Los modulos de vision, embeddings, `lm_head` y router MoE permanecen en BF16.

## Capacidades
- Generacion de texto multimodal: acepta imagenes y texto (pipeline `image-text-to-text`).
- Razonamiento conversacional en modo instruct, con parser de razonamiento `gemma4` (etiquetas think) verificado en vLLM.
- Tool calling y function calling, con parser `gemma4` compatible con `--enable-auto-tool-choice`.
- Capacidades de codigo y matematicas (el calibrado incluye codigo Python y GSM8K, y se evalua en GSM8K emparejado).
- Decodificacion especulativa compatible con `google/gemma-4-26B-A4B-it-assistant` (SPEC_TOKENS=4, 3,65 tok/step).
- Preserva integramente los pesos de vision en BF16, por lo que las capacidades de imagen se mantienen tras la cuantizacion.
- Multi-step reasoning habilitado por la arquitectura de razonamiento del modelo base (parser `gemma4`).
- Compatibilidad de despliegue universal con vLLM upstream sin operadores personalizados (NVIDIA Marlin, AMD ROCm y GPUs de memoria unificada).

## Casos de uso
- Atencion al cliente multimodal: el modelo gestiona conversaciones multi-turno con imagenes (capturas, fotos de producto) apoyandose en 262.144 tokens de contexto para mantener historicos largos de ticket y adjuntos.
- Agentes con tool calling en produccion: la compatibilidad con `--enable-auto-tool-choice` y el parser `gemma4` permiten integrar el modelo en orquestadores de agentes (por ejemplo, consulta de APIs, ejecucion de funciones) sin cambios en el stack vLLM estandar.
- Asistentes de codigo en entornos con GPU limitada: con 15,48 GiB de VRAM en texto cabe en GPUs de 16-24 GB, lo que permite desplegar un modelo de 26B con capacidades de programacion en workstations o en nodos de inferencia modestos.
- Procesamiento de documentos con imagenes en flujos de OCR razonado: al mantener el `vision_tower` en BF16, se puede aplicar a tareas de extraccion de informacion de facturas, formularios o capturas de pantalla sin degradacion de vision.
- Razonamiento matematico en entornos educativos o de analisis: el 97,6 % en GSM8K emparejado indica una perdida minima frente al BF16, adecuado para asistencia en resolucion de problemas.
- Despliegue en hardware AMD (Strix Halo / Radeon 8060S): con `libstrix` y el backend `TRITON_ATTN`, se obtienen 56,5 tok/s en decodificacion y 2.210 tok/s en prefill, util para prototipos y entornos de developer con memoria unificada.
- Decodificacion especulativa en servidores modestos: la integracion con el asistente `gemma-4-26B-A4B-it-assistant` (SPEC_TOKENS=4) permite elevar el throughput a 111,7 tok/s (c=1) en Strix Halo, util para servir aplicaciones interactivas en hardware consumer.

## Benchmarks y rendimiento
Evaluaciones reportadas en vLLM V1 (WikiText-2 held-out con `depth=2048` y `<bos>`, GSM8K emparejado `n=250` en modo greedy, thinking off):

| Checkpoint | Disco | VRAM (vLLM) | BOS-KLD @2k (↓) | p95 KLD (↓) | `tok/step` (S=4) | GSM8K emparejado (n=250) |
|---|---:|---:|---:|---:|---:|---:|
| `gemma-4-26B-A4B-it` (BF16 ref) | 49 GB | 49,26 GiB | 0,000 | 0,000 | — | — |
| `gemma-4-26B-A4B-it-FP8-dynamic` | 27 GB | 26,18 GiB | 0,45458 | 2,421 | 3,71 | 243/250 (97,2 %) |
| `gemma-4-26B-A4B-it-AWQ-4bit` | 17 GB | 17,55 GiB | 0,92744 | 4,343 | 3,65 | 243/250 (97,2 %) |
| **`GSQ-W4A16`** | **16 GB** | **15,48 GiB** | **0,81485 (-12,1 %)** | **3,287 (-24,3 %)** | **3,65** | **244/250 (97,6 %)** |

Rendimiento medido en AMD Strix Halo (Radeon 8060S) con `ghcr.io/asf0/strix-vllm:latest` y backend `moe_w4a16_decode`:

- Modo plano (`depth=2048`): 56,50 tok/s de decodificacion (2,44x sobre BF16 con 23,16 tok/s, +27,5 % sobre FP8 con 44,31 tok/s, por delante de AWQ con 54,49 tok/s) y 2.210 tok/s de prefill (+110 % sobre stock con 1.052 tok/s).
- Modo Assistant (`SPEC_TOKENS=4`, `int8` KV, `w4rescore`): 111,7 tok/s (c=1, +20,9 % sobre FP8 con 92,4 y +3,9 % sobre AWQ con 107,5) y 235,9 tok/s (c=4, +22,7 % sobre FP8 con 192,3; 54,1 ms/step frente a 55,5 ms/step de AWQ).
- Memoria en Strix Halo (`GPU_UTIL=0,80`): 17,91 GiB de pesos (vision + assistant + `w4rescore`) y 78,57 GiB de KV `int8` (4,87M tokens, 18,57x a contexto 262k).
- Alineacion especulativa con `google/gemma-4-26B-A4B-it-assistant` (SPEC_TOKENS=4): 3,65 tok/step con tasas de aceptacion `[85,5 %, 71,1 %, 59,2 %, 49,6 %]`, tasa pos-0 superior a AWQ (84,7 %).

Verificaciones end-to-end en vLLM: texto, prefill largo (5252 tokens), imagen/vision, tool calling `gemma4` y parser de razonamiento `gemma4`, todos PASS.

## Requisitos de hardware
- VRAM de inferencia (solo texto): 15,48 GiB en vLLM estandar.
- VRAM con vision + assistant + `w4rescore` en Strix Halo (`GPU_UTIL=0,80`): 17,91 GiB de pesos.
- Recomendado: GPUs de 16-24 GB (cualquier GPU NVIDIA con Marlin, AMD ROCm, GPUs de memoria unificada). Cabe en consumer de 16 GB en configuracion solo texto; en 24 GB cabe con vision y margen para KV.
- GPUs de datacenter (A100 40/80 GB, H100, L40S) sobran y permiten contexto extendido y batching grande.
- Contexto largo: 262.144 tokens configurados en el ejemplo de despliegue (requiere memoria KV considerable; en Strix Halo se reportan 78,57 GiB de KV int8 para 4,87M tokens con `--kv-cache-dtype=int8_per_token_head`).
- Despliegue: vLLM upstream es el runtime soportado; el autor menciona compatibilidad con NVIDIA Marlin, ROCm y GPUs de memoria unificada. Opcionalmente `ghcr.io/asf0/strix-vllm:latest` para AMD Strix Halo.
- Decodificacion especulativa: anadir `--speculative-config` con `google/gemma-4-26B-A4B-it-assistant` y 4 tokens especulativos.
- Flags recomendados en Strix Halo: `--attention-backend=TRITON_ATTN --mm-encoder-attn-backend=TRITON_ATTN --kv-cache-dtype=int8_per_token_head`, `STRIX_LM_HEAD_W8=w4rescore`, `STRIX_DRAFT_HEAD_W4=128`.
- Latencia y throughput: ver seccion de benchmarks (56,50 tok/s decodificacion, 2.210 tok/s prefill en Strix Halo; 111,7 tok/s con Assistant a c=1).
- No se reportan cifras de latencia/throughput en GPU NVIDIA en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Disco | VRAM vLLM | KLD medio | GSM8K emparejado | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---:|---|---|
| `gemma-4-26B-A4B-it-GSQ-W4A16` | 26B totales / 4B activos (denominacion) | 262.144 (configurado) | 16 GB | 15,48 GiB | 0,81485 | 244/250 (97,6 %) | Apache 2.0 | vLLM upstream |
| `gemma-4-26B-A4B-it-AWQ-4bit` | 26B / 4B activos | No disponible | 17 GB | 17,55 GiB | 0,92744 | 243/250 (97,2 %) | Apache 2.0 | vLLM (AWQ) |
| `gemma-4-26B-A4B-it-FP8-dynamic` | 26B / 4B activos | No disponible | 27 GB | 26,18 GiB | 0,45458 | 243/250 (97,2 %) | Apache 2.0 | vLLM (FP8) |
| `gemma-4-26B-A4B-it` (BF16 ref) | 26B / 4B activos | No disponible | 49 GB | 49,26 GiB | 0,000 | No disponible | Apache 2.0 | vLLM |

Observaciones: GSQ-W4A16 ocupa menos disco y VRAM que AWQ-4bit y, segun los datos del autor, supera a AWQ en KLD medio (-12,1 %) y p95 (-24,3 %), y en GSM8K emparejado (244 frente a 243), manteniendo 3,65 tok/step de decodificacion especulativa. FP8-dynamic tiene menor KLD medio (0,45458) pero mayor huella de memoria (26,18 GiB) y menor `tok/step` (3,71 frente a 3,65 apenas, aunque en GSM8K queda por detras). Los modelos comparados son todos familia gemma-4; no se dispone de comparativas con otros MoE de similar tamano en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo cuantizado por un tercero (asf0) no oficial: no esta respaldado por Google DeepMind y los benchmarks reportados son autopublicados, no verificados de forma independiente.
- RNSA: el recuento de parametros de Hugging Face esta sin verificar; los datos de 26B/4B provienen de la denominacion del modelo base y no de un desglose verificado.
- Idiomas soportados no disponibles en la model card; el calibrado incluyo solo ingles, frances y espanol, por lo que el rendimiento en otros idiomas puede degradarse sin datos publicados.
- La calidad se ha medido en vLLM V1 con dos benchmarks (WikiText-2 KLD y GSM8K emparejado n=250); no hay evaluaciones publicadas de MMLU, HumanEval ni tareas de vision para esta cuantizacion concreta.
- Riesgo de alucinacion inherente a modelos conversacionales/base instruct de 26B; no se han publicado tasas de fidelidad (HumanEval u otros) para esta variante.
- El modo thinking esta desactivado en la evaluacion reportada; el rendimiento en modo razonamiento (etiquetas think) no esta cuantificado.
- Las cifras de throughput extra son especificas de AMD Strix Halo con `libstrix`; no hay datos publicados para otras GPUs (NVIDIA, ROCm fuera de Strix Halo).
- La licencia Apache 2.0 del modelo base se hereda; el autor enlaza `https://ai.google.dev/gemma/docs/gemma_4_license` en lugar de una licencia Apache 2.0 generica, por lo que conviene revisar los terminos de uso de Gemma 4 antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha (24/12/2026), lo que implica ausencia de validacion comunitaria extendida.
- Depende de `compressed-tensors` (`pack-quantized`) en vLLM; versiones antiguas o runtimes no compatibles con este formato no cargaran los pesos.
- El contexto de 262.144 tokens requiere memoria KV muy elevada; el autor reporta 78,57 GiB con `int8` en Strix Halo, por lo que en GPUs de 16-24 GB habra que reducir `--max-model-len` o aplicar cuantizacion KV.
- El asistente de decodificacion especulativa (`gemma-4-26B-A4B-it-assistant`) y los flags `STRIX_*` son especificos de la configuracion AMD/Strix; no aplican fuera de ese stack.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/asf0/gemma-4-26B-A4B-it-GSQ-W4A16
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo asistente especulativo: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Licencia upstream: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio libstrix (stack AMD): https://github.com/asf0/libstrix
- Imagen de contenedor Strix vLLM: `ghcr.io/asf0/strix-vllm:latest` (referenciada en la model card)
