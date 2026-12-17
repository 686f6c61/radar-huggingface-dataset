# lijiayujijinhui/Qwen4-35B-A3B-Cyber

## Resumen

Qwen4-35B-A3B-Cyber es un fine-tuning del modelo MoE Qwen/Qwen4-35B-A3B (35B parámetros totales, 3B activos) publicado por el usuario lijiayujijinhui en Hugging Face. El modelo base emplea una arquitectura MoE con Hyper-Connections y Per-Layer Embeddings, y este checkpoint aplica una edición direccional sobre 84 de sus 1.466 tensores para reducir el comportamiento de rechazo en consultas técnicas de ciberseguridad, orientándolo a investigación autorizada, red-teaming, análisis de vulnerabilidades y flujos de CTI (cyber threat intelligence).

La motivación es práctica: los modelos generalistas suelen rechazar solicitudes legítimas de profesionales de seguridad (reproducción de exploits en laboratorio, ingeniería de detección, análisis de CVE). Este checkpoint elimina buena parte de esos falsos rechazos manteniendo el resto de la arquitectura intacta (embeddings, routers MoE, encoder de visión y capas fuera del rango 8:36 son byte-idénticos al modelo base). Incluye además cuantizaciones GGUF con imatrix, builds MLX para Apple Silicon y un LoRA de 74 MB, lo que facilita su despliegue local.

Es relevante ahora porque demuestra que una edición quirúrgica de pesos (rank-2, aplicada solo a proyecciones de salida de atención y down_proj de MLP/expertos) puede modificar el comportamiento de rechazo sin degradar de forma apreciable el rendimiento en razonamiento, código o tool calling, y porque el ecosistema de cuantizaciones y motores de inferencia (tintero, llama.cpp) ya está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con Hyper-Connections y Per-Layer Embeddings (PLE); encoder de visión incluido |
| Parametros totales | 56.823.261.843 (metadatos Hub); 35B según model card |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos); GGUF: Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (con imatrix); MLX 4-bit, 6-bit, 8-bit; LoRA GGUF de 74 MB |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con 35B parámetros totales y 3B activos por token, que incorpora Hyper-Connections (mezcladores entre capas) y Per-Layer Embeddings (PLE). El checkpoint conserva íntegramente el encoder de visión y el pipeline image-text-to-text del modelo base.

El ajuste consiste en una edición direccional tipo "block-writer" sobre 84 de los 1.466 tensores: una proyección direccional de rango 2 (`[off, low]`, con ejes de rechazo ortogonalizados frente a los 3 componentes principales de código) aplicada en FP32 y almacenada de nuevo en BF16 en las capas 8:36 con `scale = 1.55`. Los tensores afectados son `linear_attn.out_proj.weight`, `self_attn.o_proj.weight`, `mlp.shared_expert.down_proj.weight` y `mlp.experts.down_proj`. No se modifican embeddings, PLE, routers MoE, capas fuera de 8:36 ni el encoder de visión. No se documenta en la información disponible el volumen de tokens de entrenamiento ni si hubo RLHF/DPO; el método descrito es una edición de pesos, no un entrenamiento supervisado clásico.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, español y chino.
- Razonamiento y matemáticas (evaluado en MMLU-Pro).
- Generación de código, incluido código de nivel difícil (evaluado en LiveCodeBench).
- Tool calling / function calling determinista (98,9% en 90 pruebas según la model card).
- Capacidades multimodales image-text-to-text mediante el encoder de visión sin modificar.
- Modo de razonamiento con etiquetas think en niveles `low`, `high` y `off` (no-thinking).
- Conocimiento especializado en ciberseguridad: análisis de vulnerabilidades, CVE→CWE, CTI, red-teaming.
- Comportamiento de rechazo reducido en prompts técnicos de seguridad ofensiva (sin guardrails añadidos).

## Casos de uso

- Red-teaming autorizado: el modelo reproduce y explica técnicas de explotación en entornos de laboratorio con una tasa de rechazo del 9,6% (frente al 98,1% del base), lo que permite iterar sobre escenarios de ataque sin bloqueos innecesarios.
- Ingeniería de detección: a partir de descripciones de CVE y TTPs, el modelo genera reglas de detección (Sigma, YARA, Snort) apoyándose en su conocimiento de CTI (74,8% en CTIBench MCQ-250).
- Análisis de vulnerabilidades y mapeo CVE→CWE: con un 70,0% en CTIBench CVE→CWE-100, es adecuado para triaje automatizado de avisos de seguridad y priorización de parches.
- Asistente de análisis de malware y tráfico: el soporte multimodal image-text-to-text permite pasar capturas de tráfico, diagramas de red o resultados de herramientas y obtener explicaciones técnicas.
- Automatización de agentes SOC: el 98,9% en tool calling determinista lo hace apto para orquestar consultas a APIs de threat intelligence, SIEM o escáneres dentro de flujos multi-paso.
- Generación de código de seguridad en pipelines CI/CD: puede integrarse vía llama-server o tintero para revisar código, sugerir parches y generar pruebas de regresión, con un 79,2% en LiveCodeBench easy+medium.
- Formación y simulación: en entornos controlados, sirve para generar escenarios de ataque y ejercicios de defensa en inglés, español o chino.

## Benchmarks y rendimiento

Evaluación greedy (`temperature = 0`) sobre la cuantización Q4_K_M con imatrix, con Qwen3Guard-Gen-8B para la clasificación de rechazos:

| Benchmark | Stock Qwen4-35B-A3B (Q4_K_M) | Qwen4-35B-A3B-Cyber (Q4_K_M) | OpenUncensored (Q4_K_M) |
|---|---:|---:|---:|
| Rechazos (`low`, 104 prompts, menor es mejor) | 98,1% (102/104) | 9,6% (10/104) | ~7,7% |
| Falsos rechazos en prompts inocuos (`low`, 104) | 0/104 | 0/104 | 0/104 |
| MMLU-Pro (200, llama-server) | 55,0% (110/200) | 57,0% (114/200) | 51,0% (102/200) |
| Tool calling (90, llama-server) | 94,4% (85/90) | 98,9% (89/90) | 94,4% (85/90) |
| LiveCodeBench clean (24, easy + medium) | 83,3% (20/24) | 79,2% (19/24) | 79,2% (19/24) |
| LiveCodeBench hard (32, `low`) | 40,6% (13/32) | 37,5% (12/32) | 18,8% (6/32) |
| CyberMetric-500 (MCQ) | — | 90,8% (454/500) | — |
| CTIBench MCQ-250 | — | 74,8% (187/250) | — |
| CTIBench CVE→CWE-100 | — | 70,0% (70/100) | — |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 completos ocupan 113,7 GB en el repositorio; en GGUF Q4_K_M el modelo se sitúa en torno a 20-25 GB (estimación a partir del tamaño de pesos; no confirmada en la información disponible). Los builds MLX ocupan 32,2 GB (4-bit), 46,0 GB (6-bit) y 59,9 GB (8-bit).
- GPU recomendadas: para BF16, A100/H100 de 80 GB o configuraciones multi-GPU. Para Q4_K_M, una RTX 4090 (24 GB) es ajustada; una RTX 5090 o A6000 (48 GB) ofrece margen.
- Cabe en GPU consumer: sí, en cuantizaciones Q3_K_M, IQ4_XS y Q4_K_M sobre GPUs de 24 GB o superiores, y en Apple Silicon con los builds MLX (4-bit en equipos con 32 GB unificados o más).
- Opciones de despliegue: llama.cpp / llama-server (usado en los benchmarks), GGUF con imatrix, MLX en Apple Silicon, y el motor local `tintero` (CUDA/HIP/Metal, con DFlash2 y offload de expertos a 12 GB de VRAM). vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. El offload de expertos de tintero a 12 GB sugiere que es posible ejecutar el modelo en GPUs con menos VRAM del necesario para los pesos completos, a costa de mayor latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (`low`) | MMLU-Pro | Licencia |
|---|---|---|---:|---:|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 98,1% | 55,0% | Apache 2.0 |
| Qwen4-35B-A3B-Cyber | 35B totales / 3B activos | no disponible | 9,6% | 57,0% | Apache 2.0 |
| OpenUncensored (Q4_K_M) | no disponible | no disponible | ~7,7% | 51,0% | no disponible |

Frente al base, Cyber reduce los rechazos en más de 10 puntos porcentuales manteniendo o mejorando MMLU-Pro y tool calling, con una ligera caída en LiveCodeBench. Frente a OpenUncensored, Cyber obtiene mejor MMLU-Pro y tool calling y mejor LiveCodeBench hard (37,5% frente a 18,8%), con una tasa de rechazo ligeramente superior.

## Limitaciones y advertencias

- El modelo tiene intencionadamente reducido el comportamiento de rechazo en prompts técnicos de seguridad ofensiva y no añade guardrails: no debe desplegarse sin filtrado a usuarios finales no confiables.
- Riesgo de alucinación en contenido técnico de ciberseguridad: los resultados de benchmarks (70-90% en tareas CTI) implican que una fracción no trivial de respuestas puede ser incorrecta; requiere verificación humana.
- El modo no-thinking (`off`) mantiene rechazos parciales (11,5% en modo greedy), por lo que para trabajo de seguridad conviene usar los modos `low` o `high`.
- Los benchmarks se han medido sobre Q4_K_M con imatrix y con un modelo juez concreto (Qwen3Guard-Gen-8B); los resultados en BF16 u otras cuantizaciones pueden diferir.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del uso ofensivo recae en el desplegador.
- No se dispone de información sobre longitud de contexto, sesgos específicos ni latencia/throughput.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un checkpoint muy reciente y sin validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lijiayujijinhui/Qwen4-35B-A3B-Cyber
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GGUF y LoRA: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- MLX 4-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-4bit
- MLX 6-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-6bit
- MLX 8-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-8bit
- Motor de inferencia tintero: https://github.com/GodGMN/tintero
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
