# mkurman/olmicro-2.7b-zorai-1m

## Resumen
Olmicro-2.7B-Zorai-1M es un modelo de lenguaje de 2.690 millones de parámetros desarrollado por el usuario mkurman, obtenido mediante post-entrenamiento del modelo base allenai/olmicro-2.7b-base. Se trata de un modelo híbrido que combina 24 capas de Gated DeltaNet con 6 capas de atención completa NoPE, diseñado específicamente para razonamiento, uso de herramientas (tool calling) y contexto largo de hasta 1.048.576 tokens, dieciséis veces la ventana original del modelo base.

El modelo ha sido entrenado en el marco de la competición White Circle Halo (pista ft-hf) utilizando el framework Halo 1.3.0 sobre contenedores Modal con GPUs NVIDIA B200. Su pipeline de post-entrenamiento incluye extensión progresiva de contexto, optimización de preferencias (DPO/SimPO), GRPO online multi-turno y RLVR verificable, lo que lo posiciona como una propuesta interesante para tareas de agentes y recuperación en contextos extremadamente largos.

Con licencia Apache 2.0 y solo 37 descargas en el momento de la ficha, es un modelo de nicho, orientado a investigación y experimentación más que a producción a gran escala. Su relevancia actual radica en demostrar que modelos pequeños (menos de 3B parámetros) pueden alcanzar ventanas de contexto de un millón de tokens mediante técnicas de ajuste de temperatura de atención y arquitecturas híbridas eficientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OlmicroForCausalLM híbrida: 24 capas Gated DeltaNet + 6 capas NoPE Full Attention (30 capas totales) |
| Parametros totales | 2.688.613.632 (2,69B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (16× el contexto base de 65.536) |
| Tipos de cuantizacion | No especificados en la model card; pesos en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (568 archivos), BF16 |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura híbrida de 30 capas con hidden_size=1536 y vocab_size=100352. Solo 6 de las 30 capas usan atención completa NoPE (sin codificación posicional explícita), mientras que las 24 restantes utilizan Gated DeltaNet, un mecanismo de atención lineal eficiente. La extensión de contexto de 65.536 a 1.048.576 tokens se logra mediante ajuste de temperatura de atención estilo Llama-4 (attn_temperature_tuning=True, floor_scale=65536.0, attn_scale=0.15), aplicado de forma progresiva en cuatro etapas: 64k → 256k → 512k → 1M.

El post-entrenamiento se ejecutó en cinco etapas dentro de White Circle Halo 1.3.0: (1) extensión progresiva de contexto con DistributedSFTTrainer, empaquetado varlen cu_seqlens y Flash Linear Attention; (2) optimización de preferencias con DPO/SimPO y ancla NLL sobre pares multi-turno de uso de herramientas; (3) GRPO online anti-repetición con rollouts G=8 y verificadores deterministas; (4) Mid-SFT2 curado con 39,75M tokens de Nemotron, APIGen-MT-5k y tulu-3-IF; y (5) calibración Long2Short + código seguida de RLVR online de 5 pilares (45 pasos de Dr. GRPO) con recompensas de concisión. Los datasets de entrenamiento incluyen mayoritariamente colecciones Nemotron de NVIDIA y tulu-3 de AllenAI.

## Capacidades
- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) entrenado mediante RLVR.
- Uso de herramientas y function calling: soporte de BFCL v3 con detección de irrelevancia y llamadas multi-turno.
- Razonamiento matemático y STEM (MATH-500, GPQA Diamond) con verificación programática.
- Recuperación en contexto largo: NIAH perfecto (15/15) hasta 999.700 tokens de prompt y RULER-4Task-1M.
- Generación de código Python y tareas de ingeniería de software (dataset Nemotron-SFT-SWE-v3.5 y OpenCode).
- Capacidades agénticas multi-turno con cambio de requisitos y síntesis post-herramienta.
- Seguimiento de instrucciones (IFEval) en modalidad prompt e instruction, strict y loose.
- Capacidad multilingüe limitada: solo inglés declarado.

## Casos de uso
- Análisis de documentación extensa: el modelo puede procesar hasta 1M tokens en una sola pasada, adecuado para auditar contratos, expedientes financieros o bases de código completas sin fragmentación.
- Agentes de atención al cliente multi-turno: su entrenamiento en BFCL v3 multi-turno y cambio de requisitos permite gestionar conversaciones con cambios de contexto y llamadas a APIs.
- Generación de código en pipelines: soporta tool calling y calibración en Python, integrable en flujos de CI/CD para sugerencias y revisión automatizada.
- Recuperación aumentada en corpus masivos: NIAH perfecto hasta ~1M tokens lo hace útil para sistemas RAG que necesiten razonar sobre grandes volúmenes de texto recuperado.
- Razonamiento científico y matemático asistido: con MATH-500 al 51,2% y GPQA Diamond al 26,3%, sirve para tutoría o verificación de problemas STEM de dificultad media.
- Evaluación de seguimiento de instrucciones: útil como componente en sistemas que requieran cumplir restricciones estrictas de formato (IFEval strict 56,67% en instrucciones).
- Investigación en contextos largos: referencia para estudiar arquitecturas híbridas Gated DeltaNet + NoPE en ventanas de un millón de tokens.

## Benchmarks y rendimiento
Resultados verificados en tres ejecuciones pareadas en H100 con vLLM 0.33.0 (BF16, FP8 KV, límite de 1.048.576 tokens):

| Benchmark | grpo1 | rlvr1/best | Δ puntos |
|---|---:|---:|---:|
| RULER-4Task-1M | 77,08% | 98,61% | +21,53 |
| 1M NIAH | 100,00% | 100,00% | +0,00 |
| BFCL v3 CSV Non-Live AST | 49,99% | 61,36% | +11,37 |
| BFCL v3 CSV Live | 41,55% | 58,80% | +17,25 |
| BFCL v3 CSV Irrelevance Detection | 35,18% | 54,80% | +19,62 |
| BFCL v3 CSV Multi-Turn | 2,84% | 4,34% | +1,50 |
| BFCL v3 wrapper macro | 32,65% | 42,41% | +9,76 |
| BFCL v3 CSV Overall | 13,52% | 18,79% | +5,27 |
| IFEval prompt strict | 41,59% | 46,21% | +4,63 |
| IFEval instruction strict | 52,76% | 56,67% | +3,91 |
| IFEval prompt loose | 43,13% | 48,74% | +5,61 |
| IFEval instruction loose | 54,12% | 59,19% | +5,07 |
| GPQA Diamond | 22,05% | 26,26% | +4,21 |
| MATH-500 | 44,80% | 51,20% | +6,40 |
| MMLU-Pro | 32,50% | 32,93% | +0,43 |

En RULER, grpo1 obtuvo 37/48 en las tres repeticiones y rlvr1/best 47/48, 47/48 y 48/48. NIAH fue 15/15 en todas las ejecuciones hasta 999.700 tokens. La comprobación sobre el modelo base fue 27/27 dentro de su contexto original.

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 5,4 GB solo para pesos, más caché KV; con FP8 KV caching el consumo se reduce, pero la model card no establece el pico de VRAM a contexto completo.
- GPU recomendadas: NVIDIA B200 (entrenamiento), H100 (evaluación verificada); A100 viable para inferencia.
- Cabe en GPUs de consumo: sí en BF16 para contextos moderados (RTX 4090 con 24 GB), aunque a 1M tokens el coste de caché KV puede exceder la VRAM consumer.
- Opciones de despliegue: vLLM 0.33.0 con parche específico para FP8 KV; transformers con custom_code; no se documentan soportes oficiales para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Olmicro-2.7B-Zorai-1M | 2,69B | 1.048.576 | Apache 2.0 | Hugging Face (37 descargas) |
| allenai/olmicro-2.7b-base | 2,69B | 65.536 | Apache 2.0 | Hugging Face |
| Modelos de ~3B con contexto largo (p. ej. Qwen2.5-3B) | ~3B | 32.768 típico | Apache 2.0 | Hugging Face |

La comparativa directa con alternativas de contexto de 1M en el rango de 3B no está disponible en la información proporcionada. Frente a su modelo base, la ganancia principal es la extensión de contexto 16× y el post-entrenamiento en tool calling y razonamiento.

## Limitaciones y advertencias
- Solo soporta inglés; no se declaran capacidades multilingües.
- BFCL v3 Multi-Turn es muy bajo (4,34% en rlvr1/best), lo que limita su uso en agentes conversacionales complejos.
- MMLU-Pro por debajo del 33% indica conocimiento general limitado; riesgo elevado de alucinación en dominios no cubiertos por el entrenamiento.
- El pico de VRAM a contexto completo no está verificado; el despliegue a 1M tokens puede requerir hardware específico.
- El soporte de vLLM depende de un parche concreto (versión 0.33.0) y de la implementación custom_code; la portabilidad a otros stacks no está garantizada.
- Los benchmarks provienen de ejecuciones del propio autor con seeds fijas (2026–2028) y casos repetidos; no constituyen una evaluación independiente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con documentación limitada.

## Enlaces
- Hugging Face: https://huggingface.co/mkurman/olmicro-2.7b-zorai-1m
- Modelo base: https://huggingface.co/allenai/olmicro-2.7b-base
- Competición White Circle Halo: https://whitecircle.com/halo/competition
- Resultados agregados (GitHub): https://github.com/mkurman/halo/blob/work/ft-hf/olmo/results/matched_repeats/aggregate.json
- Comprobación del modelo base: https://github.com/mkurman/halo/blob/work/ft-hf/olmo/results/matched_retrieval_h100.json
- Progresión histórica: https://github.com/mkurman/halo/blob/work/ft-hf/olmo/results/base_vs_final_progression.json
