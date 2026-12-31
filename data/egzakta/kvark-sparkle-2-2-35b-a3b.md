# Egzakta/Kvark-Sparkle-2.2-35B-A3B

## Resumen
Kvark-Sparkle-2.2-35B-A3B es un fine-tune de Qwen/Qwen4-35B-A3B desarrollado por Egzakta AI Lab. Se trata de un modelo de arquitectura MoE multimodal (image-text-to-text) con 35B parámetros totales, 3B activos y una ventana de contexto de 1M tokens, orientado a agentes de programación reales y a decodificación especulativa rápida.

El modelo se ha post-entrenado de forma nativa sobre los contratos de 10 harness de agentes reales (Pi Coding Agent, OpenCode, Claude Code/Codex, OpenHands, SWE-agent, Hermes, MCP, entre otros), en lugar de sobre envoltorios sintéticos de un solo turno. Añade además capacidades en visión y en lenguas balcánicas (serbio, croata, bosnio, búlgaro, macedonio y esloveno) sobre el modelo base.

Es relevante porque combina una relación parámetros/activos muy favorable (3B activos) con un contexto de 1M y resultados declarados muy altos en razonamiento y agentes (MMLU-Pro 90,6; IFEval 90,6; AIME 88,0), además de un draft head MTP-3 integrado para acelerar la inferencia. La licencia Apache 2.0 permite uso comercial sin restricciones notables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE) multimodal image-text-to-text, con decodificación especulativa MTP (MTP-3) |
| Parámetros totales | 35B (56.823.261.843 según metadatos del Hub) |
| Parámetros activos | 3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | FP8, GGUF (UD-Q4_K_XL y otras), MLX 4-bit / 6-bit / 8-bit, BF16 |
| Idiomas soportados | en, sr, hr, bs, bg, mk, sl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 en este repo); GGUF, MLX y FP8 en repos separados |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un MoE multimodal con 35B parámetros totales y 3B activos por token, ventana de 1M tokens y pipeline image-text-to-text. Incluye un draft head MTP-3 integrado para decodificación especulativa (hasta 3 tokens especulativos), que según la model card se destiló sobre 4.096 trayectorias on-policy, incluyendo 1.332 git diffs unificados y 701 trazas de harness en vivo. Existe además un drafter opcional DFlash-2 de 0,7 GB.

El post-entrenamiento se realizó de forma nativa sobre los contratos y adaptadores de 10 harness de agentes reales: Pi Coding Agent (+ Oppi), OpenCode, Claude Code / Codex, OpenHands (str_replace_editor y execute_bash), Terminus-2 / Harbor, SWE-agent, mini-SWE-agent, Hermes, MCP Native y KVARK Native MCP. No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO específicos, ni la composición exacta del dataset.

## Capacidades
- Generación de texto y razonamiento explícito, con niveles de esfuerzo configurables (`reasoning_effort`: off, low, high, xhigh).
- Capacidades multimodales de visión: entrada image-text-to-text (pipeline image-text-to-text).
- Generación de código y resolución de tareas de ingeniería (agentes de coding, edición de ficheros, ejecución de comandos).
- Matemáticas de nivel avanzado (AIME) y razonamiento científico (GPQA).
- Tool calling / function calling nativo, con `--enable-auto-tool-choice` y parser `qwen4` en vLLM.
- Ejecución agentica multi-paso en harness reales (SWE-agent, OpenHands, OpenCode, Hermes, MCP).
- Multilingüismo en lenguas balcánicas además del inglés.
- Decodificación especulativa con draft head MTP-3 integrado y drafter opcional DFlash-2.
- Contexto largo de hasta 1M tokens (en evaluación Hermes con ~260K contexto).

## Casos de uso
- **Agentes de programación en CI/CD**: integración con OpenCode o Claude Code/Codex para resolver issues y modificar repositorios. El modelo fue entrenado sobre ese tipo de contratos y obtiene 53,1% de resolve rate en SWE-Gym frente a 46,9% del base.
- **Atención al cliente automatizada multi-turno**: la ventana de 1M tokens permite gestionar conversaciones muy largas con historial extenso sin truncar, y el tool calling permite consultar sistemas internos.
- **Asistentes de código en IDE**: ejecución local con GGUF (Q4_K_XL) o MLX 4-bit en equipos con 30-60 GB, útil para autocompletado, refactor y generación de diffs en portátiles Apple Silicon.
- **Despliegue de alto rendimiento en servidor**: con FP8 (56,1 GB) en vLLM o SGLang sobre una GPU de 80 GB o más, con MTP-3 activado para reducir latencia en semántica de agentes.
- **Edición y comprensión de documentos con imágenes**: al ser image-text-to-text, sirve para extracción de información de capturas, diagramas o PDFs escaneados combinada con razonamiento textual.
- **Razonamiento matemático y científico**: uso como asistente de resolución de problemas y verificación de demostraciones, encajando con los resultados de AIME (88,0) y GPQA Diamond (78,1).
- **Atención multilingüe en la región balcánica**: soporte de serbio, croata, bosnio, búlgaro, macedonio y esloveno para productos locales, traducción o atención al cliente regional.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados, medidos en FP8 y, salvo indicación, con `reasoning_effort=xhigh`):

| Benchmark | Métrica | Valor | Notas |
|---|---|---:|---|
| MMLU-Pro | Accuracy | 90,6 | xhigh, FP8 |
| IFEval | Strict prompt accuracy | 90,6 | xhigh, FP8 |
| AIME 25+26 | Accuracy | 88,0 | xhigh, FP8 |
| GPQA Diamond | Accuracy | 78,1 | xhigh, FP8 |
| LiveCodeBench v6 | Pass@1 | 59,4 | xhigh, FP8 |
| SWE-Gym (64 repos, Pi Coding Agent) | Resolve rate | 53,1 | FP8; base: 46,9 |
| MMMU | Accuracy | 85,0 | FP8 |

Resultados adicionales citados en la model card (sin métrica numérica estructurada): 2x solve rate en OpenCode SWE-rebench respecto al base (timeouts de 11 a 5, 13,5% menos tokens de razonamiento), Terminal-Bench 2.1 20,0% vs 16,7% del base, Hermes 87,5% con ~260K de contexto, y MCP Python Loop 97,5% con 0 errores de herramienta o infraestructura en 2.518 llamadas en vivo.

## Requisitos de hardware
- **VRAM estimada**: BF16 ~106 GB; FP8 ~56 GB (vLLM/SGLang); GGUF entre 36,6 y 60,0 GB según cuantización; MLX entre 30,0 y 55,8 GB (4/6/8-bit).
- **GPU recomendadas**: para FP8, una GPU de 80 GB o más (H100, A100 80 GB, H200). Para BF16, dos o más GPU de 80 GB o una configuración multi-GPU.
- **Consumer GPU**: no cabe en GPU de consumo de 24-32 GB en BF16 ni FP8. Con GGUF Q4 (~37 GB) puede desplegarse en configuraciones de 2x RTX 4090 (48 GB) o equipos con 48+ GB de VRAM; en Apple Silicon, la versión MLX 4-bit (30 GB) entra en Mac de 32 GB o más.
- **Despliegue**: vLLM y SGLang (recomendado FP8, con MTP-3); llama.cpp, Ollama y LM Studio (GGUF); mlx-vlm y mlx-lm en Apple Silicon; Transformers para fine-tuning y cuantización propia.
- **Latencia/throughput**: la model card no publica cifras numéricas de tokens/segundo; se documenta que MTP-3 y DFlash-2 reducen latencia mediante decodificación especulativa y que se reducen 13,5% los tokens de razonamiento en ciertos agentes.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activos) | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.2-35B-A3B | 35B / 3B | 1M | SWE-Gym 53,1; MMLU-Pro 90,6; AIME 88,0 | Apache 2.0 | HF: FP8, GGUF, MLX, BF16, DFlash-2 |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | 1M | SWE-Gym 46,9; Terminal-Bench 16,7 | Apache 2.0 | HF |
| Otros MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de benchmarks de modelos externos equivalentes, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias
- Todos los resultados de benchmarks son declarados por el autor y marcados como no verificados (`verified: false`); úsense como referencia preliminar.
- El modelo solo soporta inglés y seis lenguas balcánicas; otras lenguas (incluido el castellano) no figuran como soportadas y su rendimiento no está garantizado.
- La generación de razonamiento larga requiere gestión de presupuesto de tokens (la model card menciona un patron de serving con tope de 20K de pensamiento); en producción mal configurado puede disparar costes de latencia.
- Sesgos conocidos: no se documentan análisis específicos de sesgo en la información disponible.
- Riesgo de alucinación inherente a los LLM, no cuantificado en la model card.
- Licencia Apache 2.0: uso comercial permitido; no se añaden restricciones adicionales conocidas, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El repo principal BF16 ocupa 113,7 GB; el despliegue en entornos modestos debe recurrir a las variantes FP8, GGUF o MLX.
- Los resultados de harness concretos (por ejemplo Terminal-Bench 2.1 20,0%) dependen del entorno y no son comparables directos con otros harness.

## Enlaces
- Hugging Face (repo BF16): https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B
- Repo FP8: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-FP8
- Repo GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-GGUF
- Repo MLX 4-bit: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-4bit
- Repo MLX 6-bit: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-6bit
- Repo MLX 8-bit: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-8bit
- Repo drafter DFlash-2: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor (Egzakta AI Lab): https://egzakta.com
