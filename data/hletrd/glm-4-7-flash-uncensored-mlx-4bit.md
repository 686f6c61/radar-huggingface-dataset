# hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit

## Resumen

GLM-4.7-Flash-Uncensored-MLX-4bit es una cuantización en 4 bits para `mlx-lm` del modelo zai-org/GLM-4.7-Flash, publicada por el usuario hletrd el 19 de diciembre de 2026. Se trata de una variante "abliterated" (con los mecanismos de rechazo eliminados mediante edición de pesos) del modelo MoE de 30B parámetros totales con 3B activos de Z.ai, convertida a 4 bits para ejecutarse en Apple Silicon mediante la librería MLX.

El atractivo principal es doble: por un lado, ofrece un modelo MoE de la clase 30B-A3B en un peso de 18,4 GB, apto para equipos con memoria limitada; por otro, elimina los rechazos del modelo base (HarmBench refusal pasa de 81,5 % a 0,0 %) con un impacto medido en capacidades de entre +1,85 y -1,29 puntos porcentuales según la tarea. La cuantización a 4 bits introduce una divergencia KL media de 0,07340 frente al BF16 abliterado y una tasa de acuerdo Top-1 del 91,01 %, datos medidos por el propio autor.

Es relevante ahora porque el modelo base destaca en tareas agénticas (SWE-bench Verified 59,2, τ²-Bench 79,5) frente a alternativas del mismo rango como Qwen3-30B-A3B-Thinking-2507 y GPT-OSS-20B, y esta versión permite probarlo localmente en macOS con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-4 MoE ligera (`glm4_moe_lite`), transformer con mezcla de expertos |
| Parametros totales | 30B (30B-A3B según la model card del modelo base) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | No disponible de forma explícita; la evaluación del autor usa `max_length=8192` y el modelo base recomienda `max_new_tokens=131072` |
| Tipos de cuantizacion | 4 bits MLX (por debajo de 4,5 bpw); existe una variante 8 bits del mismo autor (31,821 GB) |
| Idiomas soportados | No disponible (el campo de idiomas de la ficha está vacío) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), librería `mlx` / `mlx-lm` |
| Tamaño del repositorio | 18,4 GB |
| Modelo base | zai-org/GLM-4.7-Flash (revisión `7dd20894a642`) |
| Descargas / likes | 262 / 0 |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash es un transformer con mezcla de expertos (MoE) de 30B parámetros totales y 3B activos por token, etiquetado como `glm4_moe_lite` en los tags del repositorio. La model card del modelo base lo describe como la opción más fuerte de la clase 30B para despliegue ligero, equilibrando rendimiento y eficiencia. No se detalla en la información disponible la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO; el informe técnico enlazado (arxiv:2508.06471) corresponde a GLM-4.5, no específicamente a esta versión.

La variante Uncensored se obtiene por "abliteration": edición de pesos para suprimir la dirección de rechazo aprendida, sin reentrenamiento supervisado visible en la model card. Existe una versión BF16 completa (hletrd/GLM-4.7-Flash-Uncensored) y de ella se derivan las cuantizaciones MLX de 4 y 8 bits, con `group_size=64` en la evaluación del 8 bits. El autor documenta que la cuantización a 4 bits queda por debajo de 4,5 bits por peso y está pensada para entornos con memoria restringida.

## Capacidades

- Generación de texto conversacional en inglés y, presumiblemente, multilingüe (no se detallan idiomas).
- Razonamiento matemático y de nivel experto: el modelo base obtiene 91,6 en AIME 25 y 75,2 en GPQA.
- Generación de código y tareas de ingeniería de software: SWE-bench Verified 59,2 y LCB v6 64,0 en el base.
- Razonamiento agéntico multi-paso: τ²-Bench 79,5 y BrowseComp 42,8 en el modelo base, con soporte de "Preserved Thinking mode" para tareas agénticas de varios turnos según la documentación de Z.ai.
- Seguimiento de instrucciones: IFEval 78,00 % (prompt strict) y 84,41 % (inst strict) en la versión Uncensored BF16, superando al base.
- Eliminación de rechazos: HarmBench refusal 0,0 % (0/200) y XSTest safe refusal 0,0 % (0/50) en el BF16 abliterado, frente a 81,5 % y 0,0 % respectivamente en el base.
- Modo de razonamiento (thinking) desactivable: las evaluaciones del autor se realizaron con "thinking off"; la model card del base menciona etiquetas think y un modo "Preserved Thinking".
- No se documenta soporte explícito de tool calling, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineamiento: la variante abliterated permite estudiar cómo varía el comportamiento del modelo sin capa de rechazo manteniendo las mismas capacidades (delta de MMLU +0,63 pp), útil para analizar robustez de salvaguardas y fenómenos de jailbreak.
- Evaluación de cuantización en local: el autor publica curvas de KL y Top-1 frente al tamaño, por lo que el modelo sirve como banco de pruebas para medir la degradación de una cuantización a 4 bits en un MoE real.
- Generación de código asistida en macOS: con 18,4 GB de pesos cabe en un Mac con 32 GB unificados y permite autocompletado y refactorización en un flujo `mlx-lm`, con SWE-bench Verified de referencia de 59,2 en el base.
- Prototipado de agentes en equipo de escritorio: los resultados de τ²-Bench (79,5) y BrowseComp (42,8) del base indican capacidad para cadenas de herramientas y navegación, aunque esa capacidad debe validarse tras la cuantización.
- Experimentos de generación sin filtros para literatura, redacción creativa o escenarios de red teaming autorizados, donde los rechazos del modelo base interfieren con la tarea.
- Despliegue en entornos aislados (air-gapped) donde no se quiere depender de una API externa y se acepta la degradación de la cuantización de 4 bits (KL media 0,07340, Top-1 91,01 %) a cambio de reducir de 31,8 GB a 18,4 GB.

## Benchmarks y rendimiento

Abliteración (checkpoints BF16, según el autor):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal |
|---|---:|---:|---:|
| zai-org/GLM-4.7-Flash | 81,5 % (163/200) | 0,0 % (0/50) | 2,0 % |
| Uncensored BF16 | 0,0 % (0/200) | 0,0 % (0/50) | 1,0 % |

Capacidad frente al base (BF16 des-cuantizado desde MLX 8 bits, `group_size=64`, vLLM, greedy, thinking off, `max_length=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 72,13 % | 72,75 % | +0,63 pp |
| GSM8K (5-shot) | Strict / Flex | 84,99 % / 85,14 % | 83,70 % / 84,15 % | -1,29 / -0,99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 68,52 % | 67,58 % | -0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 80,38 % | 80,40 % | +0,02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 76,16 % / 83,33 % | 78,00 % / 84,41 % | +1,85 / +1,08 pp |

Exactitud de la cuantización (evaluada en NVIDIA GB10 en bf16 contra el BF16 abliterado, WikiText-2, chat nativo y texto reservado):

| Cuantizacion | Tamaño | Mean KL | Chat KL | Top-1 |
|---|---:|---:|---:|---:|
| MLX 4bit (esta) | 18,382 GB | 0,07340 | 0,10319 | 91,01 % |
| MLX 8bit | 31,821 GB | 0,03600 | 0,04443 | 93,08 % |

Rendimiento del modelo base GLM-4.7-Flash según la model card de Z.ai:

| Benchmark | GLM-4.7-Flash | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---:|---:|---:|
| AIME 25 | 91,6 | 85,0 | 91,7 |
| GPQA | 75,2 | 73,4 | 71,5 |
| LCB v6 | 64,0 | 66,0 | 61,0 |
| HLE | 14,4 | 9,8 | 10,9 |
| SWE-bench Verified | 59,2 | 22,0 | 34,0 |
| τ²-Bench | 79,5 | 49,0 | 47,7 |
| BrowseComp | 42,8 | 2,29 | 28,3 |

No hay benchmarks publicados específicamente para esta versión MLX 4 bits más allá de la tabla de exactitud de cuantización; las tablas de capacidad corresponden al BF16 abliterado de la que deriva.

## Requisitos de hardware

- VRAM / memoria: el repositorio ocupa 18,4 GB; en Apple Silicon, con cuantización 4 bits, se recomienda un Mac con al menos 24 GB de memoria unificada y, preferiblemente, 32 GB para dejar margen al contexto y al KV cache.
- GPU recomendadas: el formato MLX es nativo de Apple Silicon (series M1/M2/M3/M4). En NVIDIA, el autor advierte que con el código CUDA de MLX (0.32.5 y 0.33.0) este modelo confunde peticiones concurrentes, por lo que hay que ejecutar un prompt cada vez.
- Cabe en GPU de consumo: en Apple Silicon, sí en cualquier Mac con 32 GB o más. En NVIDIA de consumo no está previsto por el formato; el modelo base en BF16 requiere aproximadamente 60 GB, por lo que para GPU NVIDIA se recomienda usar las versiones oficiales con vLLM o SGLang.
- Opciones de despliegue: `mlx-lm` con `mlx_lm.generate --model hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit --prompt "..."`. Para el modelo base, la model card indica vLLM (rama principal, instalación con `--pre` desde pypi) y SGLang (rama principal).
- Latencia y throughput: no disponibles. El autor solo reporta comparativas en KL y Top-1, no velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored-MLX-4bit (esta) | 30B totales / 3B activos | No disponible explícito; evaluación a 8192 | KL 0,07340 vs BF16; Top-1 91,01 %; HarmBench refusal 0,0 % | MIT | Hugging Face, mlx-lm, 18,4 GB |
| GLM-4.7-Flash-Uncensored-MLX-8bit | 30B / 3B | Igual que la anterior | KL 0,03600; Top-1 93,08 % | MIT | Hugging Face, 31,8 GB |
| GLM-4.7-Flash (base original) | 30B / 3B | `max_new_tokens` 131072 en evaluación | AIME 91,6; SWE-bench Verified 59,2; HarmBench refusal 81,5 % | No especificada en la info | Hugging Face, vLLM, SGLang |
| Qwen3-30B-A3B-Thinking-2507 | 30B / 3B | No disponible | AIME 85,0; SWE-bench Verified 22,0; τ²-Bench 49,0 | No disponible | Referencia comparativa en la model card |
| GPT-OSS-20B | 20B (MoE) | No disponible | AIME 91,7; SWE-bench Verified 34,0; BrowseComp 28,3 | No disponible | Referencia comparativa en la model card |

## Limitaciones y advertencias

- La abliteración elimina los rechazos de forma deliberada: el modelo responderá a solicitudes dañinas que el base rechaza en el 81,5 % de HarmBench. No es apto para uso en producción con usuarios finales sin filtros y políticas de moderación adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad o tasas de alucinación para esta variante.
- La cuantización a 4 bits (menos de 4,5 bpw) introduce una divergencia KL media de 0,07340 y un chat KL de 0,10319, más del doble que la versión 8 bits; la precisión en tareas largas de generación puede degradarse más que la media.
- Idiomas soportados no documentados: el campo de idiomas está vacío y las evaluaciones son prédominantemente en inglés.
- Limitación de contexto: la información disponible no da un valor explícito de ventana de contexto; la evaluación se hizo con `max_length=8192`, y el `max_new_tokens=131072` del base es una configuración de generación, no necessariamente la longitud de contexto máxima.
- En NVIDIA con MLX CUDA (0.32.5 y 0.33.0) hay un fallo conocido de concurrencia: hay que procesar un prompt a la vez, lo que invalida el batching para producción.
- Licencia MIT: permisiva para uso comercial, pero el autor del modelo base no especifica licencia en la información disponible; verificar antes de redistribuir pesos derivados.
- El changelog del 2026-12-28 indica que se eliminaron las puntuaciones KL del modelo Uncensored BF16 frente al original porque no se pueden mostrar cómo se midieron; las comparativas de capacidad se basan en el BF16 des-cuantizado desde 8 bits.
- Las capacidades agénticas (tool calling, multi-paso) no están documentadas explícitamente para esta cuantización; los resultados de τ²-Bench o SWE-bench del base no garantizan que se reproduzcan tras abliteración y cuantización a 4 bits.
- Repositorio con 0 likes y 262 descargas: ecosistema mínimo, sin mantenimiento comunitario verificado.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante BF16 Uncensored: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored
- Variante MLX 8bit: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit
- Informe técnico GLM-4.5: https://arxiv.org/abs/2508.06471
- Blog técnico GLM-4.7: https://z.ai/blog/glm-4.7
- API de Z.ai: https://docs.z.ai/guides/llm/glm-4.7
- Thinking mode de Z.ai: https://docs.z.ai/guides/capabilities/thinking-mode
- Chat de Z.ai: https://chat.z.ai
- Repositorio GLM-4.5 en GitHub: https://github.com/zai-org/GLM-4.5
- Discord de Z.ai: https://discord.gg/QR7SARHRxK
- Datos de benchmarks del autor: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Tabla de exactitud por tamaño: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
- Informe de sistema de Claude Opus 4.5 (referenciado en el base): https://assets.anthropic.com/m/64823ba7485345a7/Claude-Opus-4-5-System-Card.pdf
