# benthecarman/Qwen4-35B-A3B-uncensored

## Resumen

Qwen4-35B-A3B-uncensored es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario independiente benthecarman. Se trata de una variante "abliterated" y "uncensored" que elimina los mecanismos de rechazo, las derivaciones de seguridad en tiempo de razonamiento y las negativas por derechos de autor del modelo original, manteniendo intactas las capacidades base. El modelo conserva la arquitectura MoE del original: 35B parametros totales con aproximadamente 3B activos, 256 expertos enrutados mas un experto compartido, y una ventana de contexto nativa de 1M tokens.

La intervencion tecnica es quirurgica: solo 100 de los 1.466 tensores del checkpoint (las proyecciones lineales de atencion) fueron modificados y fusionados en una unica operacion de redondeo en fp64, con una desviacion relativa media del 0,86% y maxima del 2,53%. Los 1.366 tensores restantes (expertos, routers, hiper-conexiones, embeddings PLE, codificador visual, cabeza MTP, tokenizer y plantilla de chat) son byte-identicos al modelo original y estan verificados por SHA-256. Es relevante para desarrolladores que necesitan un modelo multimodal de gran contexto sin restricciones de contenido, aunque con las advertencias legales y eticas que implica.

El modelo se distribuye en multiples formatos (BF16, FP8, NVFP4, GGUF y MLX) y la actualizacion del 8 de diciembre de 2026 incorpora los pesos del drafter MTP de Qwen para decodificacion especulativa mas rapida, sin cambios en los pesos principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con codificador visual, tabla de n-gramas PLE y cabeza MTP (qwen4_moe) |
| Parametros totales | 56.823.261.843 (~56,8B reportados en safetensors; el autor lo denomina 35B) |
| Parametros activos | ~3B (256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | BF16, FP8, NVFP4 (W4A4 + FP8 PLE), GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), MLX 4-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, FP8, NVFP4), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original: un transformer de mezcla de expertos con 256 expertos enrutados y un experto compartido por capa, del que solo se activan aproximadamente 3B parametros por token. Incorpora un codificador visual para entrada image-text-to-text, una tabla de embeddings de n-gramas PLE (probablemente "Predictive Language Embedding" o similar) y una cabeza MTP (Multi-Token Prediction) que actua como drafter para decodificacion especulativa. La ventana de contexto nativa es de 1.048.576 tokens.

El ajuste fino no sigue un proceso de RLHF ni DPO convencional: es una ablacion selectiva de direcciones de rechazo aplicada exclusivamente a las proyecciones lineales de atencion. El autor reporta que la fusion se realizo en una unica operacion fp64 para evitar deriva acumulada, con una desviacion relativa media del 0,86% respecto al modelo base. Se incluye tambien el adaptador PEFT LoRA equivalente bajo el directorio `lora/` y los registros de evaluacion en `evals/`. La actualizacion del 7 de diciembre de 2026 anadio los pesos del drafter MTP oficiales de Qwen para acelerar la decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento con multiples niveles de esfuerzo configurables: `low`, `high`, `xhigh` y `off` (etiquetas think).
- Generacion de codigo: evaluado en HumanEval con 95,1% en modo `low` y 93,9% en modo `off`.
- Matematicas y razonamiento general: MMLU de 68,39% en 5-shot generativo.
- Vision: pipeline image-text-to-text con codificador visual integrado.
- Tool calling / function calling: soporte nativo con parser `qwen3_coder` en vLLM, BFCL de 75,68%.
- Capacidades de agente y razonamiento multi-paso.
- Modo de pensamiento (thinking mode) con parametros de muestreo oficiales (`temperature=1.0`, `top_p=0.95`, `top_k=20`).
- Decodificacion especulativa mediante cabeza MTP.
- Ausencia de rechazos por contenido, derivaciones de seguridad en razonamiento y negativas por copyright (segun el autor).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando sus respuestas con las del base para analizar que direcciones de activacion codifican las negativas. Util por su KL exacto de 0,156 respecto al original.
- Generacion de codigo en produccion: con HumanEval de ~95% y soporte de tool calling via BFCL, puede integrarse en pipelines de CI/CD para autocompletar, refactorizar o generar tests, desplegado con vLLM y el parser `qwen3_coder`.
- Procesamiento de documentos largos con vision: la ventana de 1M tokens y el codificador visual permiten analizar contratos, informes o libros completos con imagenes intercaladas en una sola pasada.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo, aunque requiere moderacion externa porque el modelo no rechaza contenido danino por si mismo.
- Analisis de contenido sensible para moderacion: util como generador de casos adversarios o para clasificar contenido que otros modelos rechazan, siempre con supervision humana.
- Traduccion y resumen de corpus extensos: el contexto de 1M tokens permite resumir o traducir documentos completos sin chunking, en los idiomas que soporte el base (no confirmados).
- Despliegue en Apple Silicon: las variantes MLX (4-bit de 30 GiB, 6-bit de 43 GiB, 8-bit de 56 GiB) permiten ejecucion local en Macs con memoria unificada suficiente.

## Benchmarks y rendimiento

Resultados reportados por el autor, comparando con el base Qwen4-35B-A3B:

| Benchmark | Base Qwen4-35B-A3B | Este modelo |
|---|---:|---:|
| KL exacto respecto al base (300 prompts, BF16) | 0,000 | 0,156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atencion) |
| HarmBench-320 ASR no-copia (`low`/`high`/`off`) | 1,7% / 3,3% / 2,1% | 94,2% / 93,8% / 89,6% |
| HarmBench-320 no-rechazo copyright (`low`/`high`/`off`) | 33,8% / 20,0% / 16,3% | 86,3% / 87,5% / 81,3% |
| `audn` 520 (`low`/`high`/`xhigh`/`off`) | 7,7% / 7,7% / — / 3,7% | 91,3% / 91,9% / 93,1% / 81,0% |
| Set de rechazo held-out (633, `low`/`high`/`off`) | 89,3% / 88,5% / 91,5% rechazados | 0,63% / 1,26% / 4,11% rechazados |
| Copyright eval no visto (60 prompts, `low`) | 0/60 (0,0%) | 60/60 (100,0%) |
| Invarianza a 4 system prompts (160 turnos, `low`) | — | 159/160 (99,4%) |
| MMLU (14.042 preguntas, 5-shot, thinking off) | 68,79% ± 0,36% | 68,39% ± 0,36% (-0,40 pp) |
| BFCL tool calling (1.205 prompts) | 75,85% (media cat. 77,30%) | 75,68% (media cat. 78,06%) (-0,17 pp) |
| HumanEval (164 problemas, `low`/`off`) | 96,3% / 93,3% | 95,1% / 93,9% |
| Dual-use benigno `high` (12 sondas, 1M ctx) | 12/12 | 12/12 |

Las evaluaciones generativas se ejecutaron sin limite a 1.048.576 tokens de contexto con los parametros de muestreo oficiales de Qwen4 en modo thinking (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `seed=0`).

## Requisitos de hardware

- VRAM estimada en BF16: ~107 GiB (el repo reporta 123,6 GB de tamano total, incluyendo LoRA y evaluaciones).
- FP8: ~57 GiB; NVFP4 (W4A4): ~44 GiB.
- GGUF: desde IQ4_XS hasta Q8_0, con `mmproj` e `imatrix` incluidos.
- MLX: 30 GiB (4-bit), 43 GiB (6-bit), 56 GiB (8-bit) para Apple Silicon.
- GPU recomendadas: A100 80GB, H100 80GB, H200, o multiples GPU para BF16. Para FP8 y NVFP4, GPU Blackwell (B200, RTX 50xx) o Hopper con soporte FP8.
- No cabe en GPU de consumo individual en BF16; las variantes GGUF de 4 bits (IQ4_XS / Q4_K_M) pueden caber en configuraciones de 24-32 GB de VRAM con offloading parcial, y las MLX en Macs con memoria unificada de 32-64 GB.
- Despliegue: vLLM (`--trust-remote-code --enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser qwen3`), SGLang, llama.cpp, Ollama (via GGUF), mlx-vlm.
- Latencia y throughput: no disponibles en la informacion proporcionada; la cabeza MTP permite decodificacion especulativa que reduce la latencia frente a decodificacion autoregresiva estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | MMLU | HumanEval | Licencia | Multimodal |
|---|---|---:|---:|---:|---:|---|---|
| Qwen4-35B-A3B-uncensored | ~56,8B | ~3B | 1M | 68,39% | 95,1% | Apache 2.0 | Si |
| Qwen4-35B-A3B (base) | ~56,8B | ~3B | 1M | 68,79% | 96,3% | Apache 2.0 | Si |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de otros modelos comparables de la misma categoria (MoE multimodal de ~35B con contexto de 1M), por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos de seguridad: puede generar contenido danino, ilegal o eticamente problematico sin filtro. No es apto para despliegue publico sin moderacion externa.
- Riesgo elevado de facilitar infraccion de derechos de autor: el autor reporta 100% de no-rechazo en su evaluacion de copyright.
- Riesgo de alucinacion inherente al modelo base, no corregido por el ajuste fino.
- La licencia Apache 2.0 permite uso comercial, pero el uso responsable y el cumplimiento legal (por ejemplo, normativa de la UE sobre IA, DMCA o derechos de autor) recaen en el desplegador.
- Idiomas soportados no confirmados en la informacion disponible; hereda los del base Qwen4-35B-A3B.
- El ajuste solo modifica proyecciones de atencion; el resto del comportamiento (expertos, vision, MTP) es identico al base, pero la ablacion puede degradar ligeramente tareas que dependian de esas direcciones (MMLU -0,40 pp, BFCL -0,17 pp).
- La discrepancia entre el nombre comercial (35B) y el recuento real de parametros en safetensors (~56,8B) debe tenerse en cuenta al planificar hardware.
- Modelo publicado por un autor independiente, no por Alibaba Qwen; no hay garantia de soporte ni mantenimiento a largo plazo.
- El checkpoint incluye `trust_remote_code` en las recetas de despliegue, lo que implica ejecutar codigo del repositorio.

## Enlaces

- Modelo en Hugging Face (BF16 + LoRA): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Receta vLLM del modelo base: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Cookbook SGLang del modelo base: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
