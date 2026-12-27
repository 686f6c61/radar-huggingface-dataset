# asf0/gemma-4-26B-A4B-it-GSQ-W4A16

## Resumen

`gemma-4-26B-A4B-it-GSQ-W4A16` es una cuantización mixta de precisión del modelo multimodal `google/gemma-4-26B-A4B-it` de Google DeepMind, publicada por el usuario asf0 el 25 de diciembre de 2026. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 30 capas, 128 expertos enrutados más un MLP compartido y atención híbrida deslizante/global, diseñado para tareas de imagen-texto a texto con soporte conversacional.

La aportación principal de esta ficha es que consigue reducir el peso en disco de 49 GB (BF16) a 19,1 GB —un 61 % menos— y la VRAM en vLLM de 49,26 GiB a 18,23 GiB, lo que permite ejecutar el modelo completo dentro de una GPU de 24 GB. Todo ello manteniendo una fidelidad cercana a la FP8 oficial: la divergencia KL BOS a 2048 tokens es de 0,4759 frente a 0,4546 de FP8, y en GSM8K emparejado (n=250) obtiene 242/250 (96,8 %), ligeramente por encima del BF16 de referencia (240/250, 96,0 %, p = 0,625).

Es relevante ahora porque demuestra que una cuantización W4A16/W8A16 estándar de `compressed-tensors` (`pack-quantized`), sin kernels personalizados, puede competir con FP8 en un MoE multimodal, abriendo el despliegue en GPUs de consumo y en GPUs AMD unificadas como Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (hybrid sliding/global attention; 30 capas, 128 expertos enrutados + shared MLP) |
| Parametros totales | 26B (según nombre del modelo; recuento de parámetros sin verificar por el autor) |
| Parametros activos | 4B (A4B, según nombre del modelo) |
| Longitud de contexto | 262 144 tokens (según ejemplo de `--max-model-len` en la model card) |
| Tipos de cuantizacion | Compressed-tensors pack-quantized: W4A16-g32 (uint4b8), W8A16-g64 y W8A16-g128 (uint8b128), BF16 en capas sensibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (derivada; licencia upstream en ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors (compressed-tensors) |
| Pipeline | image-text-to-text (multimodal imagen + texto) |
| Tamano del repo | 35,7 GB |
| Base model | google/gemma-4-26B-A4B-it |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 30 capas y 128 expertos enrutados por capa más un MLP compartido; la attention alterna entre mecanismos deslizantes y globales (híbridos). La cuantización GSQ-W4A16 realizada por asf0 aplica tres etapas sobre esa estructura:

1. **Backbone denso en alta precisión**: las 180 proyecciones densas alineadas a 128 (`qkv_proj` incluyendo capas globales con `k_eq_v=True`, `o_proj`, `gate_up_proj` compartidos) se promueven a W8A16-g128; las 30 capas `mlp.down_proj` compartidas no alineadas a 128 (`intermediate_size = 2112`) se mantienen en BF16 (+0,36 GiB).
2. **Etapa 1 — GPTQ dinámico con suavizado SwiGLU**: los 30 × 128 expertos MoE enrutados se calibran sobre 256 secuencias de 1024 tokens de múltiples dominios (WikiText-103, código Python, GSM8K, Wikipedia en inglés) con suavizado diagonal en `up`/`down` de SwiGLU, Hessianas con shrinkage empírico bayesiano y escalas dinámicas agrupadas estáticamente.
3. **Etapa 2 — RCO con normalización de varianza**: se ordenan las capas MoE por error relativo de salida normalizado y se promueven las 5 más sensibles (L24–L28, 640 expertos) a W8A16-g64.
4. **Etapa 3 — KL-QAD con cola exacta**: con las rejillas enteras congeladas, se ajustan durante 160 pasos todas las escalas densas, los pesos de RMSNorm y las escalas factorizadas (rango 4) de los 3.840 expertos enrutados frente a log-probabilidades top-64 del profesor BF16 caché, añadiendo una caja de probabilidad de cola residual.

Se mantienen intactos en BF16: `vision_tower`, `embed_vision`, `embed_tokens`, `lm_head`, los `mlp.down_proj` compartidos y el router MoE. No se menciona en la información proporcionada si hubo RLHF o DPO en el entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento multimodal imagen-texto (`pipeline_tag: image-text-to-text`): codificador visual en BF16 intacto.
- Razonamiento y matemáticas: se ha evaluado en GSM8K con modo de razonamiento desactivado.
- Tool calling y function calling con `--enable-auto-tool-choice` y parser `gemma4`.
- Soporte de agentes y razonamiento multi-paso: parser de razonamiento `gemma4` (`--reasoning-parser gemma4`); la model card menciona "etiquetas think" en la configuración del parser, pero no detalla más.
- Decodificación especulativa mediante MTP con el modelo asistente `google/gemma-4-26B-A4B-it-assistant`.
- Capacidad de contexto largo: hasta 262 144 tokens en vLLM.
- Idiomas: no disponibles.

## Casos de uso

- **Despliegue en GPU de consumo de 24 GB**: con 18,23 GiB de VRAM en vLLM, el modelo multimodal completo cabe en una RTX 4090 o similar con margen para el KV caché, algo imposible en BF16 (49,26 GiB) o FP8 (26,18 GiB).
- **Atención al cliente multimodal**: el modelo acepta imágenes y texto con contexto de 262 144 tokens, útil para conversaciones largas que adjuntan capturas o documentos.
- **Automatización con agentes y tool calling**: los parsers `gemma4` para tool y reasoning en vLLM permiten integrar el modelo en flujos de agentes multi-paso sin código propio.
- **Generación y revisión de código asistida por capturas**: al mantener el `vision_tower` en BF16, puede interpretar capturas de errores o interfaces y combinar la salida con código, con degradación mínima del razonamiento (GSM8K 96,8 %).
- **Procesamiento documental en el borde (edge)**: despliegue en GPUs AMD Strix Halo (Radeon 8060S) con 43,0 tok/s en decodificación y 2 142 tok/s en prefill usando el fork `ghcr.io/asf0/strix-vllm:latest`, adecuado para entornos con memoria unificada.
- **Evaluación e investigación de cuantización MoE**: como caso de estudio de W4A16 con KL-QAD y RCO sobre MoE multimodal, replicable con `compressed-tensors` estándar.
- **Búsqueda aumentada de bajo coste**: con `--speculative-config` MTP y `num_speculative_tokens=4`, se puede reducir la latencia de decodificación en tareas de recuperación donde el modelo consume fragmentos largos.

## Benchmarks y rendimiento

Datos de la model card (vLLM V1, WikiText-2 retenido con `depth=2048` y `<bos>`, más GSM8K emparejado con `n=250` y modo de razonamiento desactivado):

| Checkpoint | Disco | VRAM (vLLM) | BOS-KLD @ 2k (↓) | p95 KLD (↓) | Top-1 vs BF16 (↑) | GSM8K emparejado (n=250) |
|---|---:|---:|---:|---:|---:|---:|
| `gemma-4-26B-A4B-it` (BF16 ref) | 49 GB | 49,26 GiB | 0,00000 | 0,000 | 100,0 % | 240/250 (96,0 %) |
| `gemma-4-26B-A4B-it-FP8-dynamic` | 27 GB | 26,18 GiB | 0,45458 | 2,421 | 78,50 % | 243/250 (97,2 %) |
| `gemma-4-26B-A4B-it-AWQ-4bit` | 17 GB | 17,55 GiB | 0,92744 | 4,343 | 68,98 % | 243/250 (97,2 %) |
| `GSQ-W4A16` (v1 baseline) | 16 GB | 15,48 GiB | 0,82642 | 3,236 | 63,54 % | 244/250 (97,6 %) |
| `GSQ-W4A16` (MoE v4, este modelo) | 19,1 GB | 18,23 GiB | 0,47592 (stock) / 0,47735 (strix) | 2,221 (strix) | 77,69 % | 242/250 (96,8 %) |

Notas adicionales de la model card:
- GSM8K emparejado frente a BF16: 242/250 frente a 240/250, con 4 problemas discordantes (solo BF16 = 1, solo GSQ = 3), McNemar bilateral exacto p = 0,6250.
- Reducción de BOS-KLD del −48,7 % y de error de cola p95 del −48,9 % frente a AWQ-4bit, con +8,71 puntos de acuerdo top-1.
- No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM en inferencia**: 18,23 GiB en vLLM V1 (modelo cargado); 49,26 GiB en BF16 de referencia.
- **GPUs recomendadas**: NVIDIA con 24 GB o más (Marlin en vLLM), AMD ROCm y GPUs de memoria unificada (Strix Halo, Radeon 8060S).
- **Cabe en consumer GPU**: sí, en una GPU de 24 GB (por ejemplo RTX 4090) con 18,23 GiB de peso y margen para KV caché; el KV caché configurable con `int8_per_token_head` en el fork de Strix.
- **Opciones de despliegue**: vLLM upstream (pack-quantized, sin kernels personalizados); fork `ghcr.io/asf0/strix-vllm:latest` para Strix Halo. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- **Rendimiento medido (AMD Strix Halo, Radeon 8060S)**: 43,0 tok/s en decodificación (`depth=2048`, +61,7 % frente a vLLM stock 26,6) y 2 142 tok/s en prefill (2,18× frente a 982 de vLLM stock).
- **Flags de rendimiento en Strix**: `--attention-backend=TRITON_ATTN --mm-encoder-attn-backend=TRITON_ATTN --kv-cache-dtype=int8_per_token_head`, `STRIX_LM_HEAD_W8=w4rescore` y `STRIX_DRAFT_HEAD_W4=128`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BOS-KLD @ 2k | Top-1 vs BF16 | GSM8K (n=250) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| `GSQ-W4A16` (este modelo) | 26B totales / 4B activos (según nombre) | 262 144 (según model card) | 0,47592 | 77,69 % | 242/250 | Apache 2.0 | HF (71 descargas, 0 likes) |
| `gemma-4-26B-A4B-it` BF16 | 26B totales / 4B activos | No disponible | 0,00000 | 100,0 % | 240/250 | Apache 2.0 | HF (Google) |
| `gemma-4-26B-A4B-it-FP8-dynamic` | 26B totales / 4B activos | No disponible | 0,45458 | 78,50 % | 243/250 | Apache 2.0 | HF |
| `gemma-4-26B-A4B-it-AWQ-4bit` | 26B totales / 4B activos | No disponible | 0,92744 | 68,98 % | 243/250 | Apache 2.0 | HF |
| `GSQ-W4A16` v1 baseline | 26B totales / 4B activos | No disponible | 0,82642 | 63,54 % | 244/250 | Apache 2.0 | No disponible |

## Limitaciones y advertencias

- **Sesgos**: no se documentan sesgos específicos en la información disponible; el modelo hereda los del modelo base `google/gemma-4-26B-A4B-it`.
- **Alucinación**: como todo modelo generativo, existe riesgo de alucinación; no hay evaluaciones de factualidad en la model card.
- **Idiomas**: la tarjeta no declara lista de idiomas; la calibración incluyó Wikipedia en inglés, código Python, GSM8K y, según se indica, francés y español.
- **Licencia**: la model card declara Apache 2.0 con `license_link` a `https://ai.google.dev/gemma/docs/gemma_4_license`; conviene revisar esa licencia upstream de Gemma 4 para uso comercial, ya que la ficha de HF muestra `license:apache-2.0` mientras el enlace apunta a la licencia de Gemma.
- **Recuento de parámetros**: el número 26B/4B proviene del nombre del modelo; la plataforma indica que el recuento de parámetros no está verificado, por lo que no debe usarse para estimar VRAM.
- **Fidelidad**: el top-1 frente a BF16 se queda en 77,69 %, inferior al 100 % de BF16; hay una pérdida medible de precisión respecto al modelo original, aunque el KLD se acerca al de FP8.
- **Compatibilidad**: el despliegue está orientado a vLLM upstream y al fork de Strix Halo; el soporte en otros runtimes (llama.cpp, Ollama, TGI) no está documentado.
- **Estado del repositorio**: 71 descargas y 0 likes en el momento de la consulta, con tan solo dos días de antigüedad (creado el 25 de diciembre de 2026); el ecosistema de usuarios y validación externa es aún limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asf0/gemma-4-26B-A4B-it-GSQ-W4A16
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo asistente para decodificación especulativa: google/gemma-4-26B-A4B-it-assistant (referenciado en la model card)
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio del fork de Strix: https://github.com/asf0/libstrix
- Imagen del fork de vLLM: ghcr.io/asf0/strix-vllm:latest
