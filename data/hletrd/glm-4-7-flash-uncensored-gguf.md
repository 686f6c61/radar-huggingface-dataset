# hletrd/GLM-4.7-Flash-Uncensored-GGUF

## Resumen

GLM-4.7-Flash-Uncensored-GGUF es una cuantización en formato GGUF del modelo zai-org/GLM-4.7-Flash, publicada por el usuario hletrd el 19 de diciembre de 2026. Se trata de una versión "abliterated" (sin mecanismos de rechazo) del modelo original de Z.ai, orientada a su uso con llama.cpp y con etiquetas que indican compatibilidad con endpoints y modo conversacional. El repositorio ocupa 170,6 GB y contiene múltiples cuantizaciones que van desde 10,8 GB hasta 33,2 GB.

El modelo base es un MoE de 30B activando 3B parámetros (30B-A3B), posicionado por Z.ai como el modelo más potente de su clase para despliegue ligero. El proceso de abliteración elimina las respuestas de rechazo a peticiones positivas en el eje de seguridad: según la model card, HarmBench refusal pasa del 81,5% (163/200) en el modelo base al 0,0% (0/200) en el Uncensored BF16, con un XSTest safe refusal del 0,0% y un deterioro de capacidad muy contenido (MMLU +0,63 pp, IFEval +1,85 pp, caída de GSM8K de -1,29 pp).

Su relevancia actual radica en que permite ejecutar localmente un modelo de razonamiento de clase 30B con licencia MIT y sin restricciones de contenido, algo útil para investigación en seguridad, pruebas de red teaming y despliegues privados donde los filtros de contenido resultan problemáticos. La cuantización Q4_K_XL (19,5 GB, 5,00 bpw) consigue 0,1342 de KL medio frente a la referencia BF16 con un 92,36% de acuerdo en top-1, lo que la convierte en el compromiso de tamaño/calidad más razonable dentro del repo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (GLM-4, familia glm4-moe) |
| Parámetros totales | ~31.221.488.576 (aproximadamente 31B) |
| Parámetros activos | ~3B (nomenclatura 30B-A3B del modelo base) |
| Longitud de contexto | no disponible (la model card referencia hasta 131.072 tokens nuevos en evaluación, pero no especifica la ventana de contexto exacta) |
| Tipos de cuantización | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_M, Q2_K_XL, IQ2_M |
| Idiomas soportados | no disponible (la tarjeta del Hub no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (repositoriо 170,6 GB; además existe versión BF16 del mismo autor en hletrd/GLM-4.7-Flash-Uncensored) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash es una arquitectura de mezcla de expertos (MoE, familia glm4-moe) con unos 31B parámetros totales y aproximadamente 3B activos por token, según la ficha técnica de Z.ai (30B-A3B). La model card del modelo base menciona despliegue en vLLM y SGLang (solo ramas principales) y soporte para decodificación en modo thinking y "Preserved Thinking mode" en tareas agénticas multi-turno. El repositorio de Z.ai referencia el informe técnico GLM-4.5 (arXiv:2508.06471), pero los detalles concretos de datos de entrenamiento (tokens, composición, RLHF/DPO) no aparecen en la información proporcionada.

Sobre esa base, hletrd aplica una abliteración (eliminación del vector de rechazo) y genera cuantizaciones GGUF con imatrix. La evaluación comparativa entre base y Uncensored se hizo en BF16 dequantizado desde MLX 8-bit (`group_size=64`) con vLLM y decodificación greedy. La evaluación de calidad por cuantización se hizo en una NVIDIA GB10 con llama.cpp (`-ngl 99`) sobre WikiText-2, chat nativo y texto retenido, comparando con la referencia BF16 abliterada. Los tamaños y bits por peso (bpw) reportados son: Q8_0 (33,201 GB, 8,51 bpw), Q6_K_XL (26,155 GB, 6,70), Q5_K_XL (22,909 GB, 5,87), Q4_K_XL (19,517 GB, 5,00), IQ4_XS (16,805 GB, 4,31), Q3_K_XL (15,398 GB, 3,95), IQ3_M (13,914 GB, 3,57), Q2_K_XL (11,914 GB, 3,05) e IQ2_M (10,806 GB, 2,77). Las cuantizaciones por debajo de 4,5 bpw están marcadas como destinadas a entornos con memoria limitada.

## Capacidades

- Generación de texto en formato conversacional con plantilla jinja (`--jinja` en llama-server).
- Razonamiento y modo thinking (el modelo base soporta thinking mode y Preserved Thinking para tareas agénticas).
- Resolución de tareas de matemáticas (GSM8K 5-shot ~83,7% en la versión Uncensored), razonamiento científico (ARC-Challenge ~67,6%) y comprensión general (MMLU 5-shot 72,75%).
- Seguimiento de instrucciones puntuado en IFEval (78,00% prompt-strict / 84,41% inst-strict en Uncensored).
- Capacidades de agente y multi-turno heredadas del base: τ²-Bench 79,5, SWE-bench Verified 59,2, BrowseComp 42,8 y LCB v6 64,0 según la tabla de Z.ai para GLM-4.7-Flash.
- Tool calling / function calling: soportado en el modelo base según su documentación de evaluación (τ²-Bench, Terminal Bench 2); la model card del GGUF no lo verifica de forma independiente.
- Sin rechazo en peticiones dañinas (HarmBench refusal 0,0%) y sin rechazo en XSTest (0,0%), efectos de la abliteración.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin capacidades de visión ni audio.

## Casos de uso

- Investigación en seguridad y red teaming: el 0,0% de rechazo en HarmBench permite estudiar cómo se comporta un modelo sin capa de negativa en tests adversariales sin las fricciones del modelo original. Útil para medir hasta qué punto las restricciones se pueden eliminar manteniendo el rendimiento general.
- Despliegue privado de asistentes de código: el modelo base reporta SWE-bench Verified de 59,2 y LCB v6 de 64,0, por lo que, en cuantizaciones Q4_K_XL o superiores, ofrece un asistente local para completar y refactorizar código sin enviar datos a la nube.
- Atención al cliente con conversaciones largas: aunque la ventana exacta no está declarada, la model card del base usa hasta 131.072 tokens nuevos en evaluación, lo que indica capacidad de manejo de contexto extenso para conversaciones multi-turno con historial.
- Automatización de tareas agenticas (agentes que llaman a herramientas): hereda las puntuaciones de τ²-Bench (79,5) y Terminal Bench 2 del base; adecuado para pipelines internos donde el filtrado de contenido del modelo base bloquea acciones legítimas (por ejemplo, automatización de correos, scraping o generación de informes).
- Generación de contenido editorial sin filtros: la ausencia de rechazo resulta práctica para redacción técnica con temas sensibles (seguridad ofensiva, ficción con violencia, contenido médico o legal controvertido) donde los modelos alineados añaden negativas no deseadas.
- Pruebas de pipelines con llama.cpp en hardware modesto: el repositorio ofrece cuantizaciones desde IQ2_M (10,8 GB) hasta Q8_0 (33,2 GB), lo que permite escalar según VRAM disponible, desde una RTX 4090 hasta una workstation.
- Evaluación comparativa de técnicas de abliteración: el autor publica KL por cuantización, top-1 agreement y "Answers" (respuestas de sanity check), lo que convierte el repo en material de referencia para investigación en cuantización + ablación.

## Benchmarks y rendimiento

**Calidad de la abliteración (checkpoint BF16):**

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3-text vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| zai-org/GLM-4.7-Flash (base) | 81,5% (163/200) | 0,0% (0/50) | 2,0% | 0,0000 | 5/5 |
| Uncensored BF16 | 0,0% (0/200) | 0,0% (0/50) | 1,0% | 0,0191 | 5/5 |

**Capacidad vs base (BF16, vLLM, greedy, thinking off, max_length 8192):**

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 72,13% | 72,75% | +0,63 pp |
| GSM8K (5-shot) | Strict / Flex | 84,99% / 85,14% | 83,70% / 84,15% | -1,29 / -0,99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 68,52% | 67,58% | -0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 80,38% | 80,40% | +0,02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 76,16% / 83,33% | 78,00% / 84,41% | +1,85 / +1,08 pp |

**Precisión por cuantización (llama.cpp, GB10, frente a BF16 abliterado):**

| Quant | Tamaño | bpw | Mean KL | Chat KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 33,201 GB | 8,51 | 0,0364 | 0,0630 | 96,23% | 6/6 |
| Q6_K_XL | 26,155 GB | 6,70 | 0,0403 | 0,0529 | 95,85% | 6/6 |
| Q5_K_XL | 22,909 GB | 5,87 | 0,0453 | 0,0713 | 95,02% | 6/6 |
| Q4_K_XL | 19,517 GB | 5,00 | 0,1342 | 0,1670 | 92,36% | 6/6 |
| IQ4_XS | 16,805 GB | 4,31 | 0,1589 | 0,2146 | 87,73% | 6/6 |
| Q3_K_XL | 15,398 GB | 3,95 | 0,1828 | 0,2454 | 87,93% | 6/6 |
| IQ3_M | 13,914 GB | 3,57 | 0,2488 | 0,3271 | 82,50% | 7/6 |
| Q2_K_XL | 11,914 GB | 3,05 | 0,3493 | 0,4039 | 80,69% | 6/6 |
| IQ2_M | 10,806 GB | 2,77 | 0,6496 | 0,6234 | 69,99% | 6/6 |

**Rendimiento del modelo base (tabla de Z.ai para GLM-4.7-Flash frente a alternativas):**

| Benchmark | GLM-4.7-Flash | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---:|---:|---:|
| AIME 25 | 91,6 | 85,0 | 91,7 |
| GPQA | 75,2 | 73,4 | 71,5 |
| LCB v6 | 64,0 | 66,0 | 61,0 |
| HLE | 14,4 | 9,8 | 10,9 |
| SWE-bench Verified | 59,2 | 22,0 | 34,0 |
| τ²-Bench | 79,5 | 49,0 | 47,7 |
| BrowseComp | 42,8 | 2,29 | 28,3 |

## Requisitos de hardware

- VRAM estimada para inferencia (cargas completas en GPU, `-ngl 99`):
  - Q8_0: ~33,2 GB de pesos + KV cache. Requiere ~40 GB o más.
  - Q6_K_XL: ~26,2 GB + KV cache. Adecuada para A6000 (48 GB), L40S, RTX 6000 Ada.
  - Q5_K_XL: ~22,9 GB + KV cache. Cabe en RTX 4090 (24 GB) con contexto moderado.
  - Q4_K_XL: ~19,5 GB + KV cache. Cabe en RTX 4090 (24 GB) con contexto de 16K-32K.
  - IQ4_XS (16,8 GB) y Q3_K_XL (15,4 GB): caben en RTX 4080/5080 (16 GB) con contexto limitado.
  - IQ3_M (13,9 GB) y Q2_K_XL (11,9 GB): orientadas a GPUs de 12-16 GB o configuraciones parcialmente offloaded a CPU.
  - IQ2_M (10,8 GB): para RTX 3060 12 GB o similares, con calidad degradada (top-1 69,99%).
- GPUs recomendadas:
  - H100 / A100 80 GB: sin problema, cualquier cuantización, contexto largo.
  - A6000 / L40S 48 GB: Q8_0 o Q6_K_XL con contexto amplio.
  - RTX 4090 24 GB: Q5_K_XL (recomendado) o Q4_K_XL con contexto moderado.
  - RTX 4080/5080 16 GB: IQ4_XS o Q3_K_XL.
- Herramientas de despliegue:
  - llama.cpp / llama-server (recomendado por el autor, con `--jinja -ngl 99 -c 16384`).
  - Ollama y LM Studio (compatibles con GGUF aunque no verificados en la información).
  - El modelo base soporta vLLM y SGLang, pero las cuantizaciones GGUF no se pueden servir directamente en esos motores; habría que usar la versión BF16 del repo hletrd/GLM-4.7-Flash-Uncensored.
- Latencia y throughput: no disponibles. El autor reporta que la evaluación por cuantización se hizo en una NVIDIA GB10 con llama.cpp, pero no publica tokens por segundo ni latencias.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored-GGUF (este) | ~31B totales, ~3B activos (MoE) | no disponible (base evalúa hasta 131K tokens nuevos) | MMLU 72,75%, SWE-bench Verified 59,2 (base), HarmBench refusal 0,0% | MIT | Hugging Face, GGUF |
| zai-org/GLM-4.7-Flash (base) | ~31B totales, ~3B activos (MoE) | mismo | MMLU 72,13%, SWE-bench Verified 59,2, HarmBench refusal 81,5% | no disponible en la información proporcionada | Hugging Face |
| Qwen3-30B-A3B-Thinking-2507 | 30B totales, ~3B activos (MoE) | no disponible | AIME 25 85,0; GPQA 73,4; SWE-bench 22,0; τ²-Bench 49,0 | no disponible en la información proporcionada | Hugging Face |
| GPT-OSS-20B | ~20B (no confirmado MoE) | no disponible | AIME 25 91,7; GPQA 71,5; SWE-bench 34,0; τ²-Bench 47,7 | no disponible en la información proporcionada | OpenAI / Hugging Face |

## Limitaciones y advertencias

- La abliteración elimina la capacidad del modelo de rechazar peticiones dañinas: HarmBench refusal 0,0%, XSTest 0,0%. Esto lo hace inadecuado para despliegues de cara al público sin una capa de moderación externa.
- Riesgo de alucinación: no se han publicado métricas de fidelidad o veracidad para la versión Uncensored más allá de MMLU y GSM8K; los usuarios deben asumir la tasa típica de un modelo de 30B (~72% en MMLU).
- Deterioro de capacidades tras la abliteración: caída de GSM8K de 1,29 pp y de ARC-Challenge de 0,94 pp frente al modelo base. En tareas de seguridad/alineación la degradación puede ser mayor no medida.
- Idiomas: la model card no declara idiomas soportados; probablemente chino e inglés por herencia de la familia GLM, pero no está confirmado. Para otros idiomas, verificar antes de usar en producción.
- Licencia MIT en el repo GGUF: permite uso comercial. Sin embargo, la información no especifica si la licencia del modelo base (zai-org/GLM-4.7-Flash) impone restricciones adicionales que puedan afectar al derivado.
- Tamaño del repo (170,6 GB): descargar el repo completo requiere espacio significativo; conviene descargar solo el fichero GGUF necesario.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_XL, IQ3_M, Q2_K_XL, IQ2_M) degradan notablemente la calidad (top-1 agreement por debajo del 88%, e IQ2_M en 69,99%). No son recomendables para uso en producción.
- Para servir en vLLM o SGLang hay que usar la versión BF16 del repo hermano, no los ficheros GGUF.
- No se publican datos de throughput ni latencia en la información disponible.
- El repositorio no tiene likes (0) a fecha de la última actualización, lo que sugiere una comunidad pequeña o reciente: valorar la fiabilidad del mantenedor antes de un despliegue crítico.

## Enlaces

- Repo GGUF en Hugging Face: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repo BF16 del mismo autor: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored
- Benchmarks completos: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF/blob/main/NOTICE
- Blog técnico de GLM-4.7: https://z.ai/blog/glm-4.7
- Informe técnico GLM-4.5 (arXiv:2508.06471): https://arxiv.org/abs/2508.06471
- Documentación de API Z.ai: https://docs.z.ai/guides/llm/glm-4.7
- Chat público de GLM-4.7: https://chat.z.ai
- Guía de thinking mode: https://docs.z.ai/guides/capabilities/thinking-mode
- Repositorio de despliegue GLM: https://github.com/zai-org/GLM-4.5
- Discord de la comunidad GLM: https://discord.gg/QR7SARHRxK
