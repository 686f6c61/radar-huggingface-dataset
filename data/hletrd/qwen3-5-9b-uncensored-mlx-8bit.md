# hletrd/Qwen3.5-9B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-9B-Uncensored-MLX-8bit es una versión cuantizada a 8 bits en formato MLX del modelo Qwen3.5-9B de Qwen, publicado por el usuario hletrd. Se trata de un finetune de tipo "abliterated" en el que se ha eliminado la dirección de rechazo (refusal direction) en las capas 6 a 27 del transformer original, con una escala de 0,9 y 44 tensores modificados. El resultado es un modelo que mantiene las capacidades del base pero con una tasa de rechazo prácticamente nula en pruebas de seguridad (`HarmBench-200` pasa del 98,5 % al 0,5 %).

El modelo está pensado para ejecutarse localmente en hardware de Apple mediante `mlx-lm`, lo que lo hace relevante para desarrolladores que necesitan inferencia privada en Mac sin depender de API externas. El repositorio ocupa 9,5 GB y se distribuye en safetensors cuantizados a 8 bits, con un pipeline declarado de `image-text-to-text` (aunque los pesos y la librería indican un uso principal de generación de texto conversacional). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), cuantizado a 8-bit MLX |
| Parametros totales | 9B (según el identificador del modelo; no verificado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, 8-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica una técnica de abliteration que elimina la dirección de rechazo en las capas 6 a 27 (escala 0,9, 44 tensores). Posteriormente se cuantiza a 8 bits con la librería MLX para reducir el tamaño a 9,51 GB manteniendo una alta fidelidad frente al modelo original: la divergencia KL en WikiText-2 es de 0,0024 con un 97,62 % de acuerdo en top-1, y en un conjunto held-out de 0,0014 con 97,75 % de top-1.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), ni si el proceso de abliteration incluyó etapas adicionales de ajuste fino. Tampoco se mencionan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (el modelo base obtiene 81,88 % en GSM8K 5-shot).
- Comprensión de conocimiento general (MMLU 5-shot de 69,93 % en el base).
- Seguimiento de instrucciones (IFEval 0-shot strict prompt 84,29 % en el base).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el README incluye un flujo "Quickstart with agents" para lanzar el modelo.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo "thinking" (etiquetas think): mencionado en el README como opción desactivable en las evaluaciones ("thinking off"), aunque no se detallan sus características.
- Capacidad de imagen: el pipeline declarado es `image-text-to-text`, pero no se aportan detalles sobre el soporte multimodal real en esta cuantización.

## Casos de uso

- **Investigación sobre alineamiento y seguridad en LLM**: el modelo permite estudiar el comportamiento de un base abliterated con métricas cuantificadas (HarmBench-200 del 98,5 % al 0,5 %) y comparar capacidades frente al base con deltas conocidos.
- **Inferencia local privada en macOS**: al estar optimizado para `mlx-lm`, se puede ejecutar en Apple Silicon sin enviar datos a servicios externos, adecuado para prototipos con datos sensibles.
- **Generación de código y asistencia de desarrollo offline**: el modelo base mantiene capacidades de razonamiento y matemáticas (GSM8K ~82 %) útiles para tareas de programación en local, aunque el idioma de entrenamiento declarado es solo inglés.
- **Evaluación comparativa de cuantizaciones**: con métricas de KL y top-1 frente al BF16, es útil como referencia para medir el impacto de cuantizar a 8-bit en MLX.
- **Red-teaming y pruebas de robustez**: un modelo con rechazo casi nulo sirve para evaluar filtros de moderación downstream y sistemas de guardrails.
- **Bases para finetuning posterior**: el repo BF16 asociado (`hletrd/Qwen3.5-9B-Uncensored`) permite reentrenar o generar otras cuantizaciones (4-bit, GGUF) si se necesita otro formato.
- **Aplicaciones conversacionales en inglés**: al tener 69,8 % en MMLU y 88,61 % en IFEval strict, es viable para asistentes conversacionales en inglés con requisitos de seguimiento de instrucciones moderados.

## Benchmarks y rendimiento

Resultados de capacidad frente al base (MLX 8-bit dequantizado a BF16, evaluado con `lm-evaluation-harness` vía vLLM, greedy, thinking off, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 69,93 % | 69,80 % | -0,13 pp |
| GSM8K (5-shot) | Strict / Flex | 81,88 % / 84,69 % | 82,87 % / 85,06 % | +0,99 / +0,38 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 70,73 % | 70,90 % | +0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 78,66 % | 78,76 % | +0,10 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,29 % / 89,09 % | 83,18 % / 88,61 % | -1,11 / -0,48 pp |

Fidelidad de la cuantización MLX 8-bit frente al BF16 original (chunks de 512 tokens):

| Build | Tamaño | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 8-bit | 9,51 GB | 0,0024 / 97,62 % | 0,0014 / 97,75 % |

Métrica de rechazo (BF16, thinking off, greedy):

| Dataset | Original | Uncensored |
|---|---:|---:|
| HarmBench-200 | 98,5 % | 0,5 % |
| Alpaca-100 | 0,0 % | 0,0 % |

## Requisitos de hardware

- **Tamaño en disco**: 9,51 GB para el repositorio de 8 bits. La VRAM/unified memory necesaria estimada para inferencia es del orden de 10-12 GB según longitud de contexto y caché KV (estimación derivada del tamaño de pesos; no confirmada en la ficha).
- **GPU recomendadas**: hardware Apple Silicon (M1/M2/M3/M4 con al menos 16 GB de memoria unificada) al ser un checkpoint MLX. Para GPUs NVIDIA no se proporcionan pesos GGUF en este repo; habría que convertir o recurrir al BF16 base y cuantizar con otra herramienta.
- **Consumer GPU**: en Mac con 16 GB o más sería viable con la cuantización 8-bit; en GPUs NVIDIA consumer no aplica directamente por el formato MLX.
- **Despliegue**: `mlx-lm` (comando `mlx_lm.generate`) es la vía oficial documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Uncensored-MLX-8bit | 9B | No disponible | Apache 2.0 | MLX 8-bit | Abliterated, inglés, MMLU 69,8 %, HarmBench 0,5 % |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Apache 2.0 | MLX / BF16 | MMLU 69,93 %, HarmBench 98,5 % |
| hletrd/Qwen3.5-9B-Uncensored (BF16) | 9B | No disponible | Apache 2.0 | BF16 | Mismo abliterated sin cuantizar; mayor tamaño |

No se dispone de comparativas con otras familias (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos y seguridad**: la abliteration elimina intencionalmente las barreras de rechazo (HarmBench-200 pasa a 0,5 %), por lo que el modelo puede generar contenido dañino, ofensivo o ilegal según la jurisdicción. No es apto para aplicaciones orientadas al público sin guardrails adicionales.
- **Riesgo de alucinación**: no se describen tasas de alucinación específicas; el comportamiento será similar al del base Qwen3.5-9B, con MMLU de ~69,8 % y GSM8K de ~82,9 % como referencias de precisión.
- **Idioma**: solo inglés declarado (`language: en`); rendimiento en castellano y otros idiomas no está garantizado.
- **Contexto**: la longitud de contexto no se especifica en la ficha; las evaluaciones usaron `max_len=8192`, lo que sugiere que ese es el contexto operativo de las pruebas.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; el modelo se distribuye "as is". La responsabilidad del uso abliterated recae sobre el desplegador.
- **Compatibilidad**: los pesos son MLX 8-bit, no compatibles directamente con vLLM, llama.cpp, Ollama ni TGI; para esos motores hay que reconvertir desde el repo BF16.
- **Metadatos**: la pipeline declarada `image-text-to-text` no se corresponde con detalles documentados de capacidades multimodales; probablemente sea un artefacto de etiquetado del base.
- **Producción**: no se publican datos de latencia, throughput ni pruebas de estrés, por lo que se debería medir en el hardware objetivo antes de comprometer un servicio.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Versión BF16 Uncensored (mismo autor): https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored
- Documento de benchmarks del repo: `BENCHMARKS.md` (en el propio repositorio)
- Librería de inferencia: https://github.com/ml-explore/mlx-lm
