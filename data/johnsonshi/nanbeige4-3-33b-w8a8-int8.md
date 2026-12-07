# johnsonshi/Nanbeige4.3-33B-W8A8-INT8

## Resumen

Nanbeige4.3-33B-W8A8-INT8 es una cuantización INT8 W8A8 del modelo Nanbeige4.3-33B, publicada por el usuario johnsonshi sobre el checkpoint base de Nanbeige. El objetivo no es otro que permitir servir un modelo de 33.118.977.024 parámetros en GPUs NVIDIA Ampere (A100, A10G, RTX 3090) y Ada (L40S, RTX 4090) aprovechando los tensor cores INT8, que en la A100 ofrecen 624 TOPS de pico frente a los 312 TFLOPS en BF16. Se genera con llm-compressor y el formato compressed-tensors, y está pensada para vLLM y SGLang.

La motivación técnica es concreta: los checkpoints cuantizados oficiales del modelo base (INT4 W4A16, INT8 W8A16 y FP8) se ejecutan en la práctica como weight-only en A100, porque esa GPU no tiene tensor cores FP8 nativos y las variantes WxA16 descomprimen los pesos a BF16 dentro de cada kernel GEMM. El resultado es que un prefill de 8k tokens con INT4 W4A16 tarda 3,47 s frente a 2,74 s en BF16 sin cuantizar. Esta versión W8A8 cuantiza pesos y activaciones, mantiene `lm_head` en BF16 y reduce el peso a unos 31 GiB, liberando aproximadamente 28 GiB de HBM para caché KV.

El modelo base es un LLM conversacional de 33B parámetros con soporte de inglés y chino, pensado para generación de texto, razonamiento con modo thinking y tool calling. Esta ficha se centra en el checkpoint cuantizado, que hereda las capacidades del original pero añade requisitos específicos de despliegue en vLLM y SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, tag `llama` en Hugging Face) |
| Parametros totales | 33.118.977.024 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | 32.768 tokens (configuración recomendada `--max-model-len 32768`; validado en passkey retrieval hasta 28k) |
| Tipos de cuantizacion | INT8 W8A8: pesos per-channel simétricos, activaciones dinámicas per-token simétricas; `lm_head` en BF16; KV cache en BF16 o FP8 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización data-free del modelo Nanbeige4.3-33B, un transformer decoder-only de 33B parámetros. No se dispone de información detallada sobre la composición del dataset de preentrenamiento, el número de tokens vistos ni las fases de alineación (RLHF/DPO) del modelo original, por lo que esos datos deben consultarse en la model card de Nanbeige.

La innovación técnica relevante aquí está en la cuantización, no en el modelo base. Se aplica INT8 W8A8 con llm-compressor: pesos per-channel simétricos con observador minmax sin memoria, activaciones dinámicas per-token simétricas y `lm_head` sin cuantizar en BF16. La receta es data-free, es decir, no requiere calibración con un dataset. El resultado son multiplicaciones de matrices que se ejecutan directamente en los tensor cores INT8 de la A100, duplicando el pico de cómputo respecto a BF16 y reduciendo el peso del modelo a la mitad. El checkpoint está validado con vLLM 0.34.0 y SGLang 0.5.23, e incluye soporte para decodificación especulativa por sufijos (Suffix Decoding) con planificación por tamaño de batch, que eleva el rendimiento en un solo usuario de 23,4 a 55,1 tok/s.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo thinking, con parser de razonamiento compatible con el formato `qwen3` en vLLM y SGLang.
- Tool calling / function calling, con parser `qwen3_coder` habilitado mediante `--enable-auto-tool-choice`.
- Razonamiento multi-paso y flujos agénticos de varias sesiones y turnos.
- Recuperación en contexto largo validada hasta 28k tokens (passkey retrieval 9/9 correctos).
- Razonamiento matemático de tipo GSM8K con precisión del 97,5-98,5 %.
- Inferencia de alta concurrencia con caché KV en BF16 o FP8 y, en SGLang, caché jerárquica en DRAM del host.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con prompts de varios miles de tokens gracias a la ventana de 32k y a la caché KV FP8 que libera HBM. La medición de 3,83 req/s en carga ShareGPT batcheada lo hace viable para colas concurrentes en una sola A100.
- Asistentes agénticos de varias sesiones: el benchmark de 48 sesiones × 6 turnos muestra un p90 de TTFT de 1,05 s en vLLM y 0,94 s en SGLang con caché jerárquica de 64 GiB, frente a 114,4 s en BF16 con defaults. Encaja en agentes que encadenan llamadas a herramientas con contexto persistente.
- Generación de código en pipelines internos: el soporte de tool calling con parser `qwen3_coder` permite integrarlo en flujos de CI/CD donde el modelo invoca herramientas de compilación, tests o linters mediante function calling.
- Razonamiento matemático y tutoría: con un 97,5 % en GSM8K (200 problemas, thinking activado) mantiene la precisión del modelo BF16, útil para asistentes educativos o verificación de cálculos.
- Procesamiento de documentos largos en inglés y chino: la ventana de 32k y la recuperación passkey al 100 % hasta 28k permiten resumir contratos, informes o hilos de soporte extensos sin truncar.
- Servicio de alto throughput en una sola GPU: con 2,2-2,6× más capacidad que BF16 en vLLM, es adecuado para endpoints de chat con SLO de TTFT ≤ 2 s y TPOT ≤ 100 ms en una A100 80GB, sin necesidad de multi-GPU.
- Prototipado e investigación en GPUs consumer: al caber en RTX 4090 y RTX 3090 con cuantización INT8 (≈31 GiB de pesos, requiere offload parcial o GPUs de 24-48 GiB según configuración), sirve para pruebas de razonamiento y tool calling antes de desplegar en producción.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre 1× NVIDIA A100 80GB PCIe (Azure Standard_NC24ads_A100_v4), con vLLM 0.34.0 y SGLang 0.5.23.

| Evaluación | BF16 sin cuantizar | W8A8-INT8 (KV BF16) | W8A8-INT8 (KV FP8) |
|---|---|---|---|
| GSM8K (200 problemas, thinking on, SE ±1,1 %) | 97,5 % (vLLM) / 98,0 % (SGLang) | 97,5 % (vLLM) / 98,5 % (SGLang) | 97,5-98,0 % (vLLM) / 97,0 % (SGLang) |
| Passkey retrieval (8k, 16k, 28k) | 9/9 (100 %) | 9/9 (100 %) | 9/9 (100 %) |
| Acuerdo top-1 con BF16 (3.827 tokens greedy) | 99,1 % (ruido de re-ejecución) | 94,1-94,5 % (+0,032-0,037 nats/tok NLL) | 93,8-94,3 % (+0,037-0,039 nats/tok NLL) |

| Carga de servicio (SLO TTFT ≤ 2 s, TPOT ≤ 100 ms) | vLLM BF16 | W8A8-INT8 (vLLM + KV FP8) | W8A8-INT8 (SGLang) |
|---|---|---|---|
| Prefill de 8k tokens (TTFT a c=1) | 2,74 s (INT4 W4A16: 3,47 s) | 1,68 s | 1,58 s |
| Chat ShareGPT batcheado (capacidad en 2 min) | 1,72 req/s | 3,83 req/s | 4,40 req/s |
| Chat ShareGPT batcheado (sostenido 9 min) | 1,45-1,50 req/s | 3,21 req/s | 3,24 req/s |
| Carga sintética (1.024 entrada / 512 salida) | 1,13 req/s | 2,31 req/s | 2,25 req/s |
| Agéntico multi-turno (48 sesiones × 6 turnos, p90 TTFT) | 114,4 s | 1,05 s | 0,94 s |
| Usuario único + batcheado | 23,4 tok/s (c=1) | 55,1 tok/s (c=1) / 3,84 req/s chat | 43,0 tok/s (c=1) |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos INT8 ocupan aproximadamente 31 GiB, lo que deja unos 28 GiB de HBM libres para caché KV en una A100 de 80 GB. Con KV en FP8 el margen para contexto y concurrencia aumenta.
- GPU recomendadas: NVIDIA A100 80GB (plataforma de referencia y objetivo principal), A10G, L40S, RTX 4090 y RTX 3090. Todas ellas con tensor cores INT8.
- Cabe en GPU consumer: sí en RTX 4090 (24 GB) y RTX 3090 (24 GB) solo con offload parcial o reduciendo contexto y concurrencia; en la práctica se recomienda una GPU de 48 GB o superior para servicio real. En A10G (24 GB) ocurre lo mismo.
- Opciones de despliegue: vLLM 0.34.0 (recomendado, con `--kv-cache-dtype fp8`, `--safetensors-load-strategy prefetch` y decodificación especulativa por sufijos) y SGLang 0.5.23 (con `--enable-mixed-chunk` y caché jerárquica `--enable-hierarchical-cache --hicache-size 64`). No se menciona soporte de llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: TTFT de 1,58-1,68 s en prefill de 8k; 3,21-3,83 req/s sostenidos en chat batcheado; 55,1 tok/s en usuario único con decodificación especulativa; p90 de TTFT de 0,94-1,05 s en flujos agénticos multi-turno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-W8A8-INT8 (este) | 33,1B | 32.768 | INT8 W8A8 | Apache 2.0 | Hugging Face |
| Nanbeige4.3-33B (base) | 33,1B | 32.768 | BF16 | Apache 2.0 | Hugging Face |
| Nanbeige4.3-33B INT4 W4A16 (oficial) | 33,1B | 32.768 | INT4 weight-only | Apache 2.0 | Hugging Face |
| Nanbeige4.3-33B INT8 W8A16 (oficial) | 33,1B | 32.768 | INT8 weight-only | Apache 2.0 | Hugging Face |
| Nanbeige4.3-33B FP8 (oficial) | 33,1B | 32.768 | FP8 weight-only en A100 | Apache 2.0 | Hugging Face |

La diferencia práctica frente a las variantes oficiales es que todas ellas ejecutan GEMM en BF16 en A100, mientras que esta W8A8 usa los tensor cores INT8. El resultado medido es un prefill de 8k un 39 % más rápido que BF16 (1,68 s frente a 2,74 s) y un 52 % más rápido que INT4 W4A16 (3,47 s), además de duplicar la capacidad de chat batcheado. Comparativas con modelos de otros fabricantes: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre inglés y chino; no hay soporte declarado de otros idiomas, incluido el castellano.
- El acuerdo top-1 con BF16 es del 94,1-94,5 %, con un incremento de perplejidad de 0,032-0,039 nats/token. Aunque GSM8K y passkey retrieval no muestran pérdida medible, en tareas generativas abiertas puede haber divergencias frente al modelo sin cuantizar.
- La cuantización es data-free, sin calibración sobre un corpus representativo; el comportamiento en dominios muy alejados del entrenamiento original no está validado.
- Riesgo de alucinación inherente a un LLM de 33B: no se han publicado evaluaciones de factualidad ni de sesgos en la información disponible.
- La ventana de contexto validada experimentalmente llega a 28k tokens; el máximo configurado es 32.768, pero no hay pruebas publicadas más allá de 28k.
- El checkpoint está pensado para vLLM y SGLang en GPUs Ampere y Ada con tensor cores INT8; no se garantiza funcionamiento en otras plataformas ni en backends como llama.cpp u Ollama.
- El soporte de tool calling y de modo thinking depende de parsers específicos (`qwen3` y `qwen3_coder`), por lo que requiere configuración explícita en el servidor.
- Licencia Apache 2.0, que permite uso comercial; conviene verificar igualmente las condiciones del modelo base Nanbeige4.3-33B y de los datasets de entrenamiento originales antes de un despliegue en producción.
- Repositorio con muy poca tracción (63 descargas, 0 likes en el momento de la consulta): es un checkpoint de la comunidad, no una publicación oficial de Nanbeige, y no cuenta con mantenimiento garantizado.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/johnsonshi/Nanbeige4.3-33B-W8A8-INT8
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio del benchmark de inferencia en A100: https://github.com/johnsonshi/a100-inference-hillclimb
- llm-compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm
- SGLang: https://github.com/sgl-project/sglang
