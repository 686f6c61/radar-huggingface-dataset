# asf0/gemma-4-31B-it-GSQ-W4A16

## Resumen

`asf0/gemma-4-31B-it-GSQ-W4A16` es una cuantización mixta de precisión del modelo multimodal `google/gemma-4-31B-it` de Google DeepMind, publicada por el usuario asf0. Emplea el formato estándar `compressed-tensors` (`pack-quantized`, con tipos simétricos `uint4b8` y `uint8b128`) y está diseñada para ejecutarse en vLLM estándar sin operadores personalizados, ocupando 20,63 GiB de VRAM en una única GPU de 24 GB.

El objetivo de esta versión es reducir el peso en disco (21 GB frente a los 59 GB del BF16 de referencia) manteniendo la capacidad de visión y superando en calidad a la cuantización QAT oficial de Google (`gemma-4-31B-it-qat-w4a16-ct`): mejora el BOS-KLD en un 13,9 %, la coincidencia top-1 frente a BF16 en 6,62 puntos y el GSM8K emparejado (248/250 frente a 247/250). La cuantización combina GSQ por bloques con optimización de tasa restringida (RCO) y ajuste KL de escalas y RMSNorm contra las logprobs del profesor BF16.

Es relevante porque demuestra que una cuantización W4A16 de un modelo multimodal de ~31B puede caber en una GPU de consumo de 24 GB con calidad cercana a FP8 y con aceleración significativa bajo decodificación especulativa DFlash en hardware AMD Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), 60 capas, atención con capas globales `k_eq_v`, tower de visión separado; arquitectura base Gemma 4 |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; el nombre indica 31B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (configurado con `--max-model-len 131072`); el KV cache reportado soporta 694.490 tokens int8 con `5.30×` a 131k |
| Tipos de cuantizacion | W4A16-g32 y W8A16-g128 mixtos (`compressed-tensors`, `pack-quantized`, `uint4b8` + `uint8b128`); torre de visión, `embed_vision`, `embed_tokens` y `lm_head` en BF16 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 (hereda la licencia de Gemma 4) |
| Formato de pesos | safetensors (formato `compressed-tensors`, compatible con vLLM) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma 4 en configuración multimodal: 60 capas de transformer con proyecciones `qkv_proj` y `gate_up_proj` fusionadas, capas globales con `k_eq_v=True`, y un `vision_tower` dedicado para entrada de imagen. Los pesos cuantizados se obtienen en dos etapas sobre el modelo base BF16:

1. **GSQ + RCO por bloques:** todas las proyecciones lineales densas de texto en las 60 capas se calibran con 150 pasos de Gradient-Steered Quantization diferenciable con estimador straight-through (`W4A16-g32`, `lr=0.03`) sobre 64 secuencias de 1024 tokens en múltiples dominios (WikiText-103, código Python, GSM8K, Wikipedia en francés y español). La optimización de tasa restringida guiada por sensibilidad promueve el 15 % superior del presupuesto extra de bytes (86 proyecciones lineales fusionadas) a `W8A16-g128`, manteniendo `qkv_proj` y `gate_up_proj` fusionadas.
2. **KL-QAD de escalas y RMSNorm:** con las rejillas enteras congeladas, se ajustan todas las escalas por grupo y los pesos RMSNorm durante 160 pasos contra las top-64 logprobs cacheadas del profesor BF16 (256 secuencias de 1024 tokens), restaurando la instantánea de menor KL de validación.

La torre de visión, `embed_vision`, `embed_tokens` y `lm_head` permanecen en BF16 sin cuantizar, lo que preserva la capacidad multimodal completa.

## Capacidades

- Generación de texto y razonamiento conversacional en modo instruct (`-it`).
- Razonamiento con modo thinking y parser de razonamiento `gemma4` en vLLM.
- Capacidad multimodal de imagen a texto: entrada de imágenes mediante `vision_tower` intacto en BF16.
- Tool calling y function calling, con parser `gemma4` y `--enable-auto-tool-choice`.
- Razonamiento multi-paso y uso en agentes (verificado en el smoke test junto con tool calling y razonamiento).
- Prefill largo: soporta secuencias de más de 5k tokens en pruebas de smoke y contexto configurado de 131k.
- Compatibilidad con decodificación especulativa DFlash (`z-lab/gemma-4-31B-it-DFlash`) con hasta 7 tokens especulativos.
- Capacidades multilingües: no detalladas en la información disponible (la calibración incluye datos en francés y español).

## Casos de uso

- **Asistente multimodal en una sola GPU de 24 GB:** despliegue de un modelo de 31B con visión en una RTX 4090 o similar usando vLLM estándar, ocupando 20,63 GiB de VRAM, adecuado para prototipos y entornos de investigación con presupuesto de memoria limitado.
- **Atención al cliente con imágenes:** el modelo procesa conversaciones multi-turno con contexto de hasta 131k tokens y entradas de imagen (capturas, documentos escaneados) gracias al `vision_tower` en BF16 y al KV cache int8 de 694.490 tokens.
- **Generación de código asistida:** soporta tool calling con parser `gemma4`, integrable en pipelines de CI/CD o editores para sugerencias y ejecución de herramientas; la cuantización mantiene 248/250 en GSM8K emparejado frente a FP8.
- **Razonamiento matemático en producción:** el modo thinking y el rendimiento en GSM8K (99,2 % emparejado con FP8) lo hacen apto para resolución de problemas paso a paso con coste de memoria reducido.
- **Agentes autónomos con herramientas:** la combinación de tool calling, razonamiento multi-paso y contexto largo permite orquestar tareas con múltiples llamadas a funciones en un único servidor vLLM.
- **Inferencia acelerada en AMD Strix Halo:** con `libstrix` y DFlash se alcanzan 34,7 tok/s en decodificación (c=1) y 104,5 tok/s (c=4) con 7 tokens especulativos, útil para asistentes locales en hardware integrado AMD.
- **Evaluación y benchmarking de cuantizaciones:** sirve como referencia reproducible para comparar métodos de cuantización W4A16 frente a QAT oficial y FP8 en métricas de KL, top-1 y GSM8K.

## Benchmarks y rendimiento

Precisión y calidad (medido en AMD Strix Halo Radeon 8060S con vLLM V1):

| Checkpoint | Disco | VRAM (stock / libstrix) | BOS-KLD @ 2k (↓) | Top-1 vs BF16 (↑) | GSM8K emparejado (n=250) |
|---|---:|---:|---:|---:|---:|
| `gemma-4-31B-it` (BF16 ref) | 59 GB | 58,0 GiB | 0,000 | 100,0 % | — |
| `gemma-4-31B-it-FP8-dynamic` | 45 GB | 32,1 GiB | 0,1987 | 89,20 % | 248/250 (99,2 %) |
| Google Official `qat-w4a16-ct` | 22 GB | 23,8 GiB | 0,9379 | 62,25 % | 247/250 (98,8 %) |
| `gemma-4-31B-it-GSQ-W4A16` | 21 GB | 20,63 GiB / 25,62 GiB | 0,8080 (-13,9 %) | 68,87 % (+6,62 pts) | 248/250 (99,2 %) |

Velocidad de decodificación y prefill (depth=2048, solo texto):

| Checkpoint | Decode (tok/s) | Prefill (tok/s) |
|---|---:|---:|
| BF16 | 3,58 | 314 |
| FP8-dynamic | 7,05 | 492 |
| GSQ-W4A16 | 10,37 | 508 |

Decodificación especulativa DFlash (16 prompts de chat, KV int8, `w4rescore` en LM head):

| Objetivo | SPEC_TOKENS | c=1 Output | c=4 Output | Tokens/step |
|---|---:|---:|---:|---:|
| Google Official `qat-w4a16-ct` | 3 | 26,8 tok/s | 84,0 tok/s | 2,59 |
| GSQ-W4A16 | 3 | 28,3 tok/s (+5,6 %) | 87,6 tok/s (+4,3 %) | 3,00 (+15,8 %) |
| GSQ-W4A16 | 5 | 32,5 tok/s (+21,3 %) | 99,9 tok/s (+18,9 %) | 3,62 (+39,4 %) |
| GSQ-W4A16 | 7 | 34,7 tok/s (+29,5 %) | 104,5 tok/s (+24,4 %) | 3,94 (+51,8 %) |

Multimodal smoke test (`SPEC_TOKENS=7`, `GPU_UTIL=0.80`): pesos de 30,67 GiB (incluyendo visión, DFlash y `w4rescore`), KV de 64,95 GiB (694.490 tokens int8), y superación de pruebas de texto, prefill largo de 5k+, imagen, tool calling y razonamiento.

## Requisitos de hardware

- **VRAM de inferencia:** 20,63 GiB en vLLM estándar (cabe en una GPU de 24 GB); 25,62 GiB con `libstrix` (requiere más de 24 GB o ajuste de `GPU_UTIL`).
- **GPU recomendadas:** NVIDIA de 24 GB o más (RTX 4090, A6000, L40S, A100, H100) con vLLM estándar; AMD ROCm; AMD Strix Halo (Radeon 8060S) con `libstrix` y DFlash.
- **GPU de consumo:** sí cabe en RTX 4090 (24 GB) con vLLM estándar; en tarjetas de 16 GB no cabe en W4A16 sin recortar contexto o KV.
- **Despliegue:** vLLM estándar (`compressed-tensors`), imagen `ghcr.io/asf0/strix-vllm:latest` para Strix Halo, `--attention-backend=TRITON_ATTN`, `--kv-cache-dtype=int8_per_token_head`, `STRIX_LM_HEAD_W8=w4rescore`.
- **Latencia y throughput:** 10,37 tok/s decode y 508 tok/s prefill en Strix Halo sin especulación; hasta 34,7 tok/s (c=1) y 104,5 tok/s (c=4) con DFlash y 7 tokens especulativos. No hay datos de latencia en NVIDIA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (BOS-KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemma-4-31B-it` (BF16) | ~31B | No disponible | 0,000 (referencia) | Apache 2.0 | Hugging Face (Google) |
| `gemma-4-31B-it-FP8-dynamic` | ~31B | No disponible | 0,1987 | Apache 2.0 | Derivado de la comunidad |
| Google Official `qat-w4a16-ct` | ~31B | No disponible | 0,9379 | Apache 2.0 | Hugging Face (Google) |
| `gemma-4-31B-it-GSQ-W4A16` | ~31B | 131.072 | 0,8080 | Apache 2.0 | Hugging Face (asf0) |

Frente a QAT oficial, GSQ-W4A16 ocupa 1 GB menos en disco, mejora el BOS-KLD un 13,9 %, la coincidencia top-1 6,62 puntos y el GSM8K emparejado (248/250 frente a 247/250). Frente a FP8-dynamic, GSQ-W4A16 usa 12 GiB menos de VRAM (20,63 frente a 32,1 GiB), empata en GSM8K (0 discrepancias en 250 preguntas, McNemar p=1,000) y es un 47 % más rápido en decodificación.

## Limitaciones y advertencias

- **Sesgos:** no se documentan sesgos específicos en la información proporcionada; al derivar de Gemma 4, hereda los sesgos del modelo base.
- **Alucinación:** no hay evaluación de alucinación publicada; el BOS-KLD de 0,8080 frente a BF16 indica una divergencia de distribución no trivial que puede aumentar errores en tareas sensibles.
- **Idiomas:** no se detalla la cobertura multilingüe; la calibración solo incluye francés y español además de inglés y código, por lo que el rendimiento en otros idiomas es incierto.
- **Licencia:** Apache 2.0 con enlace a la licencia de Gemma 4; conviene revisar los términos de uso de Gemma 4 antes de uso comercial.
- **Hardware:** las métricas de rendimiento se han medido únicamente en AMD Strix Halo; el comportamiento en NVIDIA no está verificado en la ficha.
- **Reproducibilidad:** el autor no publica el script de cuantización ni los datos de calibración completos; las cifras de benchmarks son del propio autor.
- **Formato:** requiere vLLM con soporte `compressed-tensors`; no se menciona compatibilidad con llama.cpp, Ollama o GGUF.
- **Contexto:** el contexto de 131k exige KV cache int8; con KV en BF16 la memoria se dispara y no cabe en 24 GB.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/gemma-4-31B-it-GSQ-W4A16
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio libstrix: https://github.com/asf0/libstrix
- Imagen vLLM Strix: ghcr.io/asf0/strix-vllm:latest
- Borrador DFlash: z-lab/gemma-4-31B-it-DFlash (referenciado en la model card)
