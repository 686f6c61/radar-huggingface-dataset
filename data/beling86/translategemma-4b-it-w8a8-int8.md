# Beling86/translategemma-4b-it-W8A8-INT8

## Resumen

TranslateGemma-4B-IT W8A8 INT8 es una cuantización de alta fidelidad del modelo `google/translategemma-4b-it`, un modelo multimodal de traducción construido sobre la arquitectura Gemma 3. Lo desarrolla el usuario independiente Beling86 y su objetivo es maximizar el rendimiento de prefill en GPUs NVIDIA Ampere (SM80) bajo vLLM, manteniendo la calidad de traducción del modelo original en BF16 y su capacidad multimodal completa (texto e imagen).

El modelo aplica una receta de cuantización híbrida W8A8 INT8 sobre el transformer de 27 capas (34 capas lineales contadas por el autor), preservando en BF16 la torre de visión SigLIP y el proyector multimodal. De los 238 lineales de texto, 212 (91,5% de los FLOPs GEMM de texto) se ejecutan en INT8 nativo, mientras que un subconjunto seleccionado de capas `qkv_proj` y `down_proj` se mantiene en BF16 para preservar la fidelidad.

La relevancia de esta ficha es doble: por un lado documenta un modelo de traducción multilingüe de 4.300 millones de parámetros con contexto multimodal; por otro, es un ejemplo técnico de cuantización consciente de la arquitectura Gemma 3, con correcciones específicas para la normalización RMS y evaluación de paridad frente a BF16 en 12 pares de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con torre de visión SigLIP y proyector multimodal |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion usa `max_model_len=8192`) |
| Tipos de cuantizacion | W8A8 INT8 con SmoothQuant y GPTQ secuencial; capas selectas en BF16 |
| Idiomas soportados | no disponible de forma explicita; la evaluacion cubre 12 pares de idiomas (en, pt-BR, es-MX, fr-FR, de-DE, it-IT, zh-Hans, ja-JP, ko-KR, ar-SA, ru-RU, hi-IN) |
| Licencia | gemma |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamano del checkpoint | 5,32 GiB (frente a 8,05 GiB en BF16) |
| Modelo base | google/translategemma-4b-it (revision `10042cb0e6e7fdce748996a71dc3dc432a4e0c89`) |
| Libreria | transformers (compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Gemma 3, con 4.300 millones de parámetros y una torre de visión SigLIP de 27 capas que se conserva bit a bit en BF16 tras la cuantización. El pipeline declarado es `image-text-to-text`, por lo que acepta entradas de texto e imagen. La model card no detalla la composición del dataset de preentrenamiento ni si hubo fases de RLHF o DPO en el modelo original; esa información corresponde a la ficha de `google/translategemma-4b-it` y no se incluye aquí.

La innovación técnica de esta versión es la receta de cuantización "G6 MaxPrefill Hybrid". Se construye un corpus de calibración multilingüe a partir de `google/wmt24pp` con partición global a nivel de documento 80/20 (384 documentos, 147.538 tokens para calibración; 96 documentos, 16.814 tokens para evaluación). Se aplica SmoothQuant óptimo por capa con búsqueda de `(stat ∈ {absmax, p99.9}, α ∈ [0,0.85])` sobre tres plegados exactos de Gemma 3 (input_layernorm → QKV, pre_feedforward_layernorm → Gate/Up, GeGLU up_proj → down_proj). Destaca una corrección crítica: como `Gemma3RMSNorm` almacena `(γ - 1.0)` en BF16, el plegado ingenuo sufre cancelación catastrófica cerca de `-1.0`; el autor aplica un suelo de 1 ULP (`|w_eff / s| ≥ 0.008`) y escalas lineales compensatorias exactas, verificadas a equivalencia BF16 pura con KL = 0,001309 (99,32% Top-1). Sobre esa base se ejecuta un GPTQ secuencial con Cholesky residente en GPU (`block_size=128`, `actorder="static"`, `damp_frac=0.01`) que propaga activaciones W8A8 reales intra e inter-capa.

## Capacidades

- Traducción multilingüe de alta fidelidad, evaluada en 12 pares de idiomas que cubren inglés, portugués de Brasil, español de México, francés, alemán, italiano, chino simplificado, japonés, coreano, árabe, ruso e hindi.
- Entrada multimodal texto + imagen: la torre SigLIP y el proyector se conservan en BF16, por lo que la capacidad de image-text-to-text se mantiene intacta.
- Generación de texto conversacional mediante `chat_template.jinja` oficial del modelo base.
- Paradas EOS limpias: 96/96 en la evaluación retenida, sin bucles de repetición.
- Compatibilidad con vLLM y con el endpoint OpenAI mediante `vllm.entrypoints.openai.api_server`.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Soporte de audio: no disponible.

## Casos de uso

- Traducción automática en producción multilingüe: el modelo traduce entre 12 pares de idiomas con chrF de 51,97 frente a referencias humanas WMT24++, lo que lo hace adecuado para pipelines de localización con revisión humana posterior.
- Traducción de documentos con imágenes: al conservar la torre SigLIP en BF16, puede procesar capturas, infografías o documentos escaneados y traducir el texto asociado sin degradar la comprensión visual.
- Servicio de traducción de baja latencia en GPUs Ampere: con 27.158 tok/s de prefill a batch 32×1024 en una CMP 170HX, es viable atender picos de tráfico en GPUs de gama profesional sin recurrir a BF16.
- Atención al cliente multilingüe: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 8.192 tokens (configuración de evaluación) y responder en el idioma del usuario con calidad cercana a BF16.
- Traducción integrada en CMS o herramientas de documentación: al ocupar 5,32 GiB, cabe en GPUs de 16-24 GB y permite desplegar una instancia dedicada por equipo o por región.
- Evaluación comparativa de cuantizaciones: sirve como referencia técnica para estudiar el impacto de SmoothQuant y GPTQ en arquitecturas Gemma 3, con métricas de KL y chrF publicadas.
- Generación de subtítulos y traducción de contenido audiovisual: la combinación texto-imagen y la paridad de parada EOS lo hacen apto para pipelines que segmentan y traducen material con soporte visual.

## Benchmarks y rendimiento

Evaluación realizada en NVIDIA CMP 170HX (64 GB HBM2e, SM80) con vLLM 0.32.0, `dtype=bfloat16`, `max_model_len=8192`, `max_num_batched_tokens=8192`, `max_num_seqs=64`, `limit_mm_per_prompt={"image": 1}`, `enable_chunked_prefill=True` y `enable_prefix_caching=False`.

Throughput de prefill (tokens de prompt por segundo):

| Variante | Tamano | FLOPs W8A8 | b1×512 | b4×512 (2k) | b8×512 (4k) | b16×1024 (16k) | b32×1024 (32k) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | 8,05 GiB | 0,0% | 14.822 (1,00×) | 18.511 (1,00×) | 19.739 (1,00×) | 19.853 (1,00×) | 20.000 (1,00×) |
| G8 (todos los `down` en BF16) | 5,89 GiB | 72,2% | 15.222 (1,03×) | 20.144 (1,09×) | 22.793 (1,15×) | 24.708 (1,24×) | 24.997 (1,25×) |
| G6 (publicado) | 5,32 GiB | 91,5% | 15.071 (1,02×) | 22.465 (1,21×) | 25.222 (1,28×) | 26.871 (1,35×) | 27.158 (1,36×) |
| G1 (100% W8A8) | 5,06 GiB | 100,0% | 15.725 (1,06×) | 23.079 (1,25×) | 26.082 (1,32×) | 27.768 (1,40×) | 28.172 (1,41×) |

Fidelidad y paridad de traducción (greedy, `temperature=0.0`, 96 documentos multilingües retenidos):

| Variante | KL vocab completo | KL max-seq | Top-1% | chrF vs BF16 | 1-NED vs BF16 | chrF vs WMT24++ | Paradas / bucles |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | 0,000000 | 0,00000 | 100,00% | 100,00 | 100,00% | 52,34 | 96/96 · 0 |
| W8A8 RTN ingenuo (sin SQ) | 0,069054 | 0,27584 | 94,52% | — | — | — | — |
| G8 | 0,008380 | 0,02624 | 98,12% | 92,46 | 92,85% | 51,71 | 96/96 · 0 |
| G6 (publicado) | 0,016661 | 0,06928 | 97,40% | 91,91 | 92,78% | 51,97 | 96/96 · 0 |
| G1 (100% W8A8) | 0,024443 | 0,15404 | 96,73% | 88,46 | 89,18% | 52,50 | 96/96 · 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: 5,32 GiB de pesos en INT8; con overhead de KV cache y activaciones para `max_model_len=8192` y `max_num_seqs=64` conviene reservar al menos 12-16 GiB en total.
- GPU recomendadas: NVIDIA Ampere o superior (A100, A10, L4, L40S, H100). El autor valida específicamente SM80 (CMP 170HX) con `CutlassInt8ScaledMMLinearKernel`.
- Cabe en GPU de consumo: sí en tarjetas con 16 GB o más (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090). En 12 GB puede caber con contexto reducido y batch pequeño.
- Opciones de despliegue: vLLM 0.32.0 es la vía validada por el autor; también es compatible con transformers y text-generation-inference según los tags del repositorio. llama.cpp y Ollama no están confirmados para este checkpoint INT8 con compressed-tensors.
- Variables de entorno recomendadas por el autor para vLLM: `VLLM_MEMORY_PROFILER_ESTIMATE_CUDAGRAPHS=0` y `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`.
- Latencia y throughput: prefill de 27.158 tok/s a batch 32×1024 y 15.071 tok/s a batch 1×512 en CMP 170HX. Tiempo de evaluación extremo a extremo de 5,93 s frente a 6,74 s en BF16. No se publican métricas de decodificación (tokens/s de generación).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Beling86/translategemma-4b-it-W8A8-INT8 | 4,30 B | no disponible (eval. a 8.192) | gemma | safetensors INT8 | Cuantización W8A8 con SmoothQuant + GPTQ; 91,5% FLOPs en INT8 |
| google/translategemma-4b-it (BF16) | 4,30 B | no disponible | gemma | safetensors BF16 | Modelo base; 8,05 GiB; referencia de calidad (chrF 52,34 vs WMT24++) |
| Variante G1 (100% W8A8) | 4,30 B | no disponible (eval. a 8.192) | gemma | safetensors INT8 | Mayor throughput (28.172 tok/s) pero peor fidelidad (chrF 88,46 vs BF16) |

No se dispone de datos de benchmarks de otros modelos de traducción comparables en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al heredar el modelo base Gemma 3, es previsible que arrastre los sesgos del corpus de entrenamiento original, no evaluados aquí.
- Riesgo de alucinación: no cuantificado en la model card. La evaluación se centra en paridad de traducción y no en detección de contenido inventado.
- Cobertura de idiomas: la evaluación cubre 12 pares, pero no se declara una lista oficial de idiomas soportados; el rendimiento fuera de esos pares es desconocido.
- Restricciones de licencia: licencia `gemma`, sujeta a los términos de uso de Google para modelos Gemma. Es responsabilidad del usuario verificar las condiciones de uso comercial antes de desplegar en producción.
- Dependencia de hardware: el rendimiento validado se limita a SM80 (Ampere) con vLLM 0.32.0 y `CutlassInt8ScaledMMLinearKernel`. En otras arquitecturas (Hopper, Ada) el kernel y el throughput pueden diferir.
- Compatibilidad de herramientas: no se confirma soporte en llama.cpp, Ollama ni en runtimes distintos de vLLM/transformers.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, creado en diciembre de 2026; no hay validación comunitaria independiente.
- La model card está truncada en el bloque de ejemplo de despliegue, por lo que los parámetros exactos de arranque de vLLM no se recogen completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beling86/translategemma-4b-it-W8A8-INT8
- Modelo base: https://huggingface.co/google/translategemma-4b-it
- Dataset de calibración: https://huggingface.co/datasets/google/wmt24pp
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Documentación de compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Paper de SmoothQuant: https://arxiv.org/abs/2211.10438
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
