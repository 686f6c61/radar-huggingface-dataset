# mkurman/olmicro-2.7b-zorai-1m

## Resumen

Olmicro-2.7B-Zorai-1M es un modelo de lenguaje de 2.688.613.632 parámetros (2,69B) desarrollado por el usuario mkurman como fine-tuning del modelo base allenai/olmicro-2.7b-base de AI2. El modelo está diseñado específicamente para razonamiento, uso de herramientas (function calling) y contexto largo extremo, alcanzando una ventana de 1.048.576 tokens (1M) gracias a una arquitectura híbrida que combina 24 capas de Gated DeltaNet (atención lineal) con solo 6 capas de atención completa NoPE. Esta proporción reduce el KV cache aproximadamente 5 veces respecto a un transformer denso equivalente, lo que permite servir el contexto completo de 1M tokens en una única GPU consumer de 24 GB (RTX 3090 Ti) mediante vLLM con caché KV en FP8.

El modelo fue entrenado íntegramente dentro del framework White Circle Halo 1.3.0 sobre contenedores Modal con GPU NVIDIA B200, en el marco de la competición White Circle Halo (pista ft-hf de post-entrenamiento). El pipeline incluye extensión progresiva de contexto (64k → 256k → 512k → 1M), optimización de preferencias (DPO/SimPO con ancla NLL) y GRPO online multi-turno con verificadores deterministas anti-repetición.

Es relevante ahora porque demuestra que un modelo de menos de 3B parámetros puede alcanzar recuperación perfecta en 1M tokens (100% en NIAH y 97,92% en RULER-4Task-1M) y un rendimiento razonable en function calling (62% AST no-live en BFCL v3), todo bajo licencia Apache 2.0 y desplegable en hardware de consumo. No obstante, sus capacidades de conocimiento general (MMLU-Pro 32,10%) y código (HumanEval 47,56%) son modestas y propias de su tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OlmicroForCausalLM híbrida: 30 capas (24× Gated DeltaNet de atención lineal + 6× atención completa NoPE), hidden_size=1536, vocab_size=100352 |
| Parametros totales | 2.688.613.632 (2,69B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (16× el contexto base de 65.536) |
| Tipos de cuantizacion | BF16 en pesos; caché KV en FP8 soportada en vLLM (no se documentan otros formatos como GGUF o AWQ) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (568 archivos, BF16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de 30 capas en el que 24 capas emplean Gated DeltaNet (atención lineal con regla de actualización delta con compuerta, implementada vía `chunk_gated_delta_rule` de Flash Linear Attention) y solo 6 capas usan atención completa sin codificación posicional (NoPE). Esta combinación reduce drásticamente el coste de memoria del KV cache y habilita el contexto de 1M tokens. La extensión de contexto se logró con ajuste de temperatura de atención suave estilo Llama-4 (`attn_temperature_tuning=True`, `floor_scale=65536.0`, `attn_scale=0.15`), verificado como bit-idéntico (`max_diff=0.000000`) para posiciones menores o iguales a 64k, preservando el comportamiento del modelo base en contextos cortos.

El post-entrenamiento se ejecutó en tres etapas dentro de White Circle Halo 1.3.0: (1) SFT progresivo con empaquetado varlen sin fugas (`cu_seqlens`) sobre datasets de NVIDIA Nemotron (long-context, finanzas, SWE, agéntico, instruction-following, ciencia, OpenCode), Salesforce APIGen-MT-5k y AllenAI Tulu-3 personas; (2) optimización de preferencias con DPO/SimPO varlen en BF16 más ancla NLL sobre pares multi-turno de uso de herramientas y cambios de requisitos; (3) GRPO online multi-turno con G=8 rollouts de prefill único y `OlmicroDynamicCache.reorder_cache`, puntuados por verificadores deterministas de anti-repetición (Jaccard de 4-gramas), cambio de entidad, reescritura de formato y síntesis post-herramienta. No se documenta el número exacto de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento (etiquetas think) y modo sin razonamiento.
- Function calling y tool use: soporte de llamadas a funciones en Python, JavaScript y Java, con detección de irrelevancia y llamadas paralelas.
- Razonamiento agéntico multi-paso y multi-turno con estado, incluyendo seguimiento implícito y síntesis tras la ejecución de herramientas.
- Recuperación en contexto ultra-largo: NIAH y RULER hasta 960k–1M tokens.
- Razonamiento matemático (MATH-500) y científico de nivel graduado (GPQA Diamond).
- Generación y reparación de código (HumanEval Pass@1).
- Seguimiento de instrucciones verificable (IFEval).
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Análisis de documentación financiera extensa: el modelo puede ingerir informes anuales, prospectos o transcripciones de cientos de miles de tokens en una sola pasada y responder preguntas con fundamento documental, gracias a su ventana de 1M tokens y su entrenamiento sobre Nemotron-SFT-Finance-Document-Grounded-Reasoning.
- Auditoría de repositorios de código completos: con contexto de 1M tokens puede procesar un repositorio entero para tareas de revisión, detección de patrones o generación de parches, apoyándose en su entrenamiento SWE y OpenCode.
- Agentes de automatización con herramientas: integrable como motor de un agente que encadena llamadas a APIs (Python/JS/Java) con detección de irrelevancia y llamadas paralelas, adecuado para orquestación de tareas multi-paso en producción.
- Recuperación aumentada sobre corpus masivos: al soportar 1M tokens con recuperación perfecta en NIAH, permite estrategias de "long-context RAG" sin troceado, reduciendo pérdida de contexto en dominios como legal o científico.
- Asistente de investigación científica: responde preguntas de nivel graduado en STEM (GPQA Diamond 27,27%) y resuelve problemas matemáticos (MATH-500 50,40%), útil como apoyo en revisión de literatura o resolución de ejercicios.
- Despliegue en hardware de consumo: servible en una RTX 3090 Ti de 24 GB con vLLM y caché KV FP8 para el contexto completo de 1M, lo que lo hace viable para prototipos, investigación académica y entornos con presupuesto limitado.
- Seguimiento de instrucciones en pipelines de generación estructurada: su rendimiento en IFEval (55,40% estricto) y su formato de razonamiento permiten usarlo en tareas de transformación de texto con requisitos verificables.

## Benchmarks y rendimiento

Resultados verificados por el autor sobre 1× NVIDIA H100 con vLLM 0.33.0, pesos BF16, caché KV FP8 y `max_model_len=1048576`.

| Benchmark | Pre-RLVR (grpo1) | Final (rlvr1/best) | Delta |
|---|---:|---:|---:|
| 1M NIAH (65k → 999.700 tok) | 15/15 (100,0%) | 15/15 (100,0%) | 0,0% |
| RULER-4Task-1M (64k → 960k) | 81,25% | 97,92% | +16,67% |
| BFCL v3 Non-Live AST | 48,94% | 62,00% | +13,06% |
| BFCL v3 Live AST | 39,97% | 58,62% | +18,65% |
| BFCL v3 Irrelevance Detection | 36,30% | 54,27% | +17,97% |
| BFCL v3 Multi-Turn Stateful | 2,75% | 4,50% | +1,75% |
| BFCL v3 3-Pillar Macro Mean | 30,55% | 42,94% | +12,39% |
| GPQA Diamond | 19,70% (think) / 22,73% (no-think) | 27,27% | +7,57% / +4,54% |
| IFEval (541 prompts) | 42,70% / 53,84% | 44,92% / 55,40% estricto | +2,22% / +1,56% |
| MATH-500 | 49,40% | 50,40% | +1,00% |
| HumanEval (Pass@1) | 49,39% | 47,56% | -1,83% |
| MMLU-Pro (1.000) | 32,60% | 32,10% | -0,50% |
| Zorai Agentic Gate 1 (media / pico) | 0,7163 / 0,7688 | 0,7608 / 0,8000 | +4,45% |
| Zorai Agentic Gate 2 (media / pico) | 0,4607 / 0,4710 | 0,5640 / 0,5910 | +10,33% |

No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 de 2,69B ocupan aproximadamente 5,4 GB; con caché KV FP8 para 1M tokens el autor reporta servir el contexto completo en 24 GB (RTX 3090 Ti). Para contextos más cortos el requisito baja considerablemente.
- GPU recomendadas: NVIDIA B200 para entrenamiento; H100 para evaluación a 1M tokens (33 GB de VRAM reportados en NIAH a 999.700 tokens); RTX 3090 Ti (24 GB) validada para servicio completo con vLLM y FP8 KV.
- Cabe en GPU consumer: sí, en RTX 3090 Ti de 24 GB con la configuración validada; previsiblemente también en RTX 4090 (24 GB) con la misma configuración.
- Opciones de despliegue: vLLM 0.33.0 con parser personalizado `olmicro_think` (soporte explícito); la model card no documenta llama.cpp, Ollama ni TGI, y el formato GGUF no está disponible.
- Latencia y throughput: latencia P95 de 3,17 s reportada en la evaluación BFCL v3; no se documentan cifras de throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Olmicro-2.7B-Zorai-1M | 2,69B | 1.048.576 | Apache 2.0 | Híbrido Gated DeltaNet + NoPE; 1M en 24 GB; BFCL macro 42,94% |
| allenai/olmicro-2.7b-base | 2,7B (aprox.) | 65.536 | Apache 2.0 | Base sin alineación de chat ni herramientas; colapsa en NIAH más allá de 64k |
| Qwen2.5-3B-Instruct | 3B (aprox.) | 32.768 | Apache 2.0 | Transformer denso; sin contexto de 1M; referencia habitual en el segmento 3B |

Los datos de Qwen2.5-3B-Instruct no provienen de la información proporcionada y deben verificarse en su model card oficial; se incluye solo como referencia de categoría.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- Conocimiento general limitado por su tamaño: MMLU-Pro de 32,10% y GPQA Diamond de 27,27%, muy por debajo de modelos de mayor escala.
- Riesgo de alucinación inherente a modelos pequeños; el autor reporta cero respuestas vacías pero no evalúa factualidad.
- Rendimiento débil en multi-turno con estado (BFCL Multi-Turn Stateful 4,50%), lo que limita su uso en agentes con estado complejo.
- HumanEval retrocedió ligeramente en la etapa final (-1,83% respecto a la pre-RLVR), lo que sugiere cierta regresión en código tras el ajuste por preferencias.
- El contexto de 1M exige configuración específica (vLLM 0.33.0, parser `olmicro_think`, FP8 KV, `max_model_len=1048576`); no hay soporte documentado en otros motores.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no documenta evaluaciones de sesgo ni de seguridad.
- El modelo depende de código personalizado (`custom_code` en los tags), lo que puede complicar la integración en stacks estándar de transformers.
- Solo 2 descargas y 0 likes en el momento de la ficha: ecosistema y validación comunitaria prácticamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkurman/olmicro-2.7b-zorai-1m
- Modelo base: https://huggingface.co/allenai/olmicro-2.7b-base
- Competición White Circle Halo: https://whitecircle.com/halo/competition
- Imagen de entrenamiento: public.ecr.aws/whitecircle/halo:blackwell-1.3.0
- Dataset NVIDIA Nemotron-SFT-Long-Context-Transduction-v1: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Long-Context-Transduction-v1
- Dataset NVIDIA Nemotron-SFT-Finance-Document-Grounded-Reasoning-v1: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Finance-Document-Grounded-Reasoning-v1
- Dataset NVIDIA Nemotron-SFT-SWE-v3.5: https://huggingface.co/datasets/nvidia/Nemotron-SFT-SWE-v3.5
- Dataset NVIDIA Nemotron-SFT-Agentic-v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v4
- Dataset NVIDIA Nemotron-SFT-Instruction-Following-Chat-v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Instruction-Following-Chat-v4
- Dataset NVIDIA Nemotron-SFT-Science-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Science-v2
- Dataset NVIDIA Nemotron-SFT-OpenCode-v1: https://huggingface.co/datasets/nvidia/Nemotron-SFT-OpenCode-v1
- Dataset NVIDIA Nemotron-Post-Training-Dataset-v1: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v1
- Dataset Salesforce APIGen-MT-5k: https://huggingface.co/datasets/Salesforce/APIGen-MT-5k
- Dataset AllenAI Tulu-3 personas instruction following: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-instruction-following
- Dataset AllenAI Tulu-3 personas math: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-math
- Dataset AllenAI Tulu-3 personas code: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-code
- Dataset AllenAI RLVR-IFeval: https://huggingface.co/datasets/allenai/RLVR-IFeval
- Dataset AllenAI Dolci-Think-RL-7B: https://huggingface.co/datasets/allenai/Dolci-Think-RL-7B
