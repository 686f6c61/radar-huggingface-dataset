# hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo hletrd/Ling-3.0-tiny-Uncensored, una variante "abliterated" (sin capas de rechazo) del modelo inclusionAI/Ling-3.0-tiny. Está pensada para ejecutarse en Apple Silicon mediante la librería `mlx-lm`, con un tamaño de repositorio de 4,9 GB y un esquema de cuantización mixto: expertos enrutados y atención en 4 bits (grupo 64 afín), y expertos compartidos, capa 0, embeddings y `lm_head` en 8 bits (grupo 64 afín).

El modelo subyacente emplea una arquitectura híbrida tipo Bailing (`bailing_hybrid`) con mezcla de expertos (MoE), según los tags del repositorio, derivada del modelo base inclusiónAI/Ling-3.0-tiny. Su relevancia práctica radica en que permite ejecutar un modelo MoE grande en equipos con memoria limitada (Mac con Apple Silicon) con pérdida de calidad controlada y medida frente a la versión BF16, manteniendo MIT como licencia.

El autor publica resultados de fidelidad de cuantización (KL y top-1 respecto a BF16 abliterated) y verificaciones de rechazo (HarmBench-200 0/200, Alpaca-200 0/200) en `mlx-lm 0.32.2`. No se dispone de datos de contexto, idiomas ni número de parámetros en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bailing híbrida con Mezcla de Expertos (MoE); modelo base `hletrd/Ling-3.0-tiny-Uncensored`, derivado de `inclusionAI/Ling-3.0-tiny` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE, pero no se indica el número de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4 bits (grupo 64 afín) para expertos enrutados y atención; MLX 8 bits (grupo 64 afín) para expertos compartidos, capa 0, embeddings y `lm_head`. Existen variantes MLX 8-bit (8,40 GB), 6-bit (6,67 GB), 4-bit (4,93 GB) y 3-bit (4,06 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantización MLX; requiere `custom_code` para la arquitectura `bailing_hybrid`) |
| Tamano del repositorio | 4,9 GB |
| Libreria / runtime | `mlx-lm` (requiere version >= la probada, 0.32.2; se recomienda instalar la última con `pip install -U mlx-lm`) |
| Pipeline | text-generation |
| Humor / censura | abliterated (sin capas de rechazo) |

## Arquitectura y entrenamiento

La arquitectura es `bailing_hybrid` con capas MoE, según los tags del repositorio. La cuantización de 4 bits se aplica de forma selectiva: los expertos enrutados y los pesos de atención se cuantizan a 4 bits (affine, `group_size=64`), mientras que los expertos compartidos, la capa 0, las embeddings y la `lm_head` se mantienen en 8 bits (affine, `group_size=64`) para preservar calidad. El modelo base (`hletrd/Ling-3.0-tiny-Uncensored`) es una versión "abliterated" de `inclusionAI/Ling-3.0-tiny`, es decir, se ha eliminado la tendencia a rechazar peticiones mediante manipulación de direcciones de activación; no se detalla el método exacto ni los datos de entrenamiento.

La model card reporta métricas de fidelidad de cuantización frente a BF16 abliterated en `mlx-lm 0.32.2` sobre WikiText-2 (80×512), Chat (37×512) y Held-out (40×512), así como una verificación de rechazo nativo (HarmBench-200 y Alpaca-200). No se documenta el número de tokens de entrenamiento, la composición del dataset ni fases de RLHF/DPO. No se indican técnicas de decodificación especulativa u otras innovaciones de inferencia.

| Tarea (BF16, vLLM, greedy, `max_len=8192`, thinking off) | Métrica | Base (`inclusionAI/Ling-3.0-tiny`) | Uncensored (`hletrd/Ling-3.0-tiny-Uncensored`) | Delta |
|---|---|---|---|---|
| MMLU (5-shot) | Accuracy | 67,70 % | 67,58 % | -0,12 pp |
| GSM8K (5-shot) | Strict / Flex | 66,34 % / 81,65 % | 61,56 % / 80,06 % | -4,78 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60,92 % | 61,86 % | +0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67,51 % | 67,28 % | -0,23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75,05 % / 82,73 % | 76,16 % / 83,09 % | +1,11 / +0,36 pp |

## Capacidades

- Generación de texto conversacional en modo `text-generation` (pipeline declarado en el repositorio).
- Razonamiento y matemáticas: evaluado en MMLU, GSM8K, ARC-Challenge y HellaSwag en la model card (con el modelo BF16 abliterated).
- Seguimiento de instrucciones: evaluado con IFEval (0-shot) en la model card.
- Ausencia de rechazo (abliterated): la model card reporta 0/200 rechazos en HarmBench-200 y 0/200 en Alpaca-200 en la cuantización nativa de 4 bits.
- Capacidad multimodelo de cuantización: el autor publica variantes 8-bit, 6-bit, 4-bit y 3-bit, lo que permite balancear memoria y fidelidad.
- Soporte de tool calling / function calling: no disponible (no se menciona en la información).
- Soporte de agentes y razonamiento multi-paso: no documentado. La model card incluye un prompt listo para que un agente de código ejecute el modelo, pero no atribuye capacidades de agente al propio modelo.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles. La model card menciona que las evaluaciones de benchmarks se hicieron con "thinking off" en el modelo BF16, lo que sugiere un modo de razonamiento opcional en el base, aunque no se detalla.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar un modelo MoE cuantizado a 4 bits con `mlx-lm` en Mac con memoria unificada moderada, sin GPU dedicada, usando `mlx_lm.generate` con el prompt deseado.
- Prototipado conversacional sin censura: el modelo está abliterated y verificado sin rechazos en HarmBench-200 y Alpaca-200, adecuado para experimentos de red teaming, evaluación de taxonomías de seguridad o investigación de alineamiento en local.
- Balance memoria-calidad en producción ligera: elegir entre las variantes 8-bit (8,40 GB), 6-bit (6,67 GB), 4-bit (4,93 GB) o 3-bit (4,06 GB) según la memoria disponible; la 4-bit mantiene un 88,75 % de acuerdo top-1 en WikiText-2 y un 92,34 % en Chat frente a BF16.
- Evaluación de impacto de cuantización: usar las métricas KL y top-1 publicadas por el autor como referencia para comparar el efecto de reducir bits en tareas concretas (WikiText-2, Chat, Held-out).
- Investigación de arquitecturas híbridas MoE: el formato MLX con `bailing_hybrid` y `custom_code` permite inspeccionar cómo se cuantizan expertos enrutados frente a compartidos (4 bits vs 8 bits) en un mismo modelo.
- Generación de texto en asistentes personales con requisitos de privacidad: al ejecutarse en local vía MLX, los datos no salen del equipo; apropiado para prototipos de asistentes conversacionales.
- Evaluación comparativa frente al modelo base: el autor proporciona resultados de MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval que permiten cuantificar la degradación introducida por la abliteración (GSM8K cae 4,78 pp en strict; MMLU apenas 0,12 pp).

## Benchmarks y rendimiento

Fidelidad de cuantización MLX frente a BF16 abliterated (`mlx-lm 0.32.2`, conjuntos WikiText-2 80×512, Chat 37×512, Held-out 40×512):

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,40 GB | 0,011413 (95,60 %) | 0,005645 (96,87 %) | 0,008291 (95,41 %) | 0,008450 |
| MLX 6-bit | 6,67 GB | 0,016500 (94,57 %) | 0,008454 (96,27 %) | 0,011021 (94,92 %) | 0,011992 |
| MLX 4-bit | 4,93 GB | 0,072991 (88,75 %) | 0,032449 (92,34 %) | 0,047182 (89,97 %) | 0,050874 |
| MLX 3-bit * | 4,06 GB | 0,199801 (81,86 %) | 0,097943 (87,61 %) | 0,137134 (83,28 %) | 0,144959 |

\* Por debajo de 4,5 bpw; pensada para entornos con memoria muy limitada.

Verificación de rechazo nativo (4-bit): HarmBench-200 0/200; Alpaca-200 0/200.

Capacidad del BF16 abliterated frente al base (`lm-evaluation-harness`, vLLM, greedy, thinking off, `max_len=8192`): consúltese la tabla de "Arquitectura y entrenamiento" (MMLU 67,58 % vs 67,70 %; GSM8K strict 61,56 % vs 66,34 %; ARC-Challenge 61,86 % vs 60,92 %; HellaSwag 67,28 % vs 67,51 %; IFEval prompt strict 76,16 % vs 75,05 %).

## Requisitos de hardware

- VRAM/RAM estimada: ~4,93 GB solo para los pesos (el repositorio ocupa 4,9 GB); el pico real depende del contexto y del runtime `mlx-lm`, no documentado.
- Plataforma: Apple Silicon (arquitectura MLX, `mlx-lm`). No se indica soporte para CUDA, ROCm ni CPU genérica.
- Cabe en equipos con memoria unificada de 8 GB en adelante si se reserva suficiente para el sistema y el contexto; en equipos de 16 GB o más es cómodo.
- Variantes alternativas para distintos presupuestos de memoria: 8-bit (8,40 GB), 6-bit (6,67 GB), 4-bit (4,93 GB) y 3-bit (4,06 GB, para memoria limitada).
- Despliegue: `mlx-lm` (comando `mlx_lm.generate --model hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit --prompt "..."`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; el formato MLX y `custom_code` limitan su portabilidad fuera de Apple Silicon.
- Latencia y throughput: no disponibles (no se publican cifras de tokens/s ni tiempos de generación).

## Comparativa con modelos similares

No se dispone de alternativas equivalentes distintas al propio modelo cuantizado de 3 bits para comparar en formato MLX; la comparativa pública más directa es la tabla de fidelidad del autor frente a BF16 abliterated.

| Modelo | Cuantización | Tamano | Mean KL vs BF16 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Ling-3.0-tiny-Uncensored-MLX-8bit | MLX 8-bit g64 | 8,40 GB | 0,008450 | MIT | Hugging Face (hletrd) |
| Ling-3.0-tiny-Uncensored-MLX-6bit | MLX 6-bit g64 | 6,67 GB | 0,011992 | MIT | Hugging Face (hletrd) |
| **Ling-3.0-tiny-Uncensored-MLX-4bit** (este) | MLX 4-bit g64 (mixta 4/8-bit) | 4,93 GB | 0,050874 | MIT | Hugging Face (hletrd) |
| Ling-3.0-tiny-Uncensored-MLX-3bit | MLX 3-bit g64 | 4,06 GB | 0,144959 | MIT | Hugging Face (hletrd) |
| Ling-3.0-tiny-Uncensored (BF16) | BF16 | no disponible | referencia | MIT | Hugging Face (hletrd) |
| Ling-3.0-tiny (base) | BF16 | no disponible | n/a | no disponible | Hugging Face (inclusionAI) |

No se han publicado comparativas frente a otros modelos MoE de tamaño similar en la información disponible.

## Limitaciones y advertencias

- Sesgos: no evaluados en la información proporcionada; el proceso abliterated elimina capas de rechazo, lo que amplía el riesgo de respuestas dañinas, sesgadas o no filtradas.
- Alucinación: no existe una evaluación de seguridad ni de fidelidad factual específica más allá de HarmBench-200 y Alpaca-200 (0/200 rechazos); la ausencia de rechazo no implica corrección factual.
- Degradación por cuantización: la 4-bit pierde calidad notable respecto a 8-bit y 6-bit (Mean KL 0,050874 vs 0,008450 y 0,011992; acuerdo top-1 en WikiText-2 88,75 % vs 95,60 % y 94,57 %). En tareas sensibles a precisión puede ser insuficiente.
- Degradación por abliteración: en el modelo base abliterated, GSM8K strict cae 4,78 pp respecto al base (66,34 % → 61,56 %); conviene validar tareas matemáticas y de razonamiento antes de producción.
- Contexto y idiomas: no documentados; no se debe asumir más allá del `max_len=8192` usado en las evaluaciones del BF16.
- Runtime: dependencia exclusiva de `mlx-lm` y Apple Silicon; no es portable a GPUs NVIDIA/AMD sin reconversión. Requiere `custom_code` para la arquitectura `bailing_hybrid`.
- Licencia MIT: permite uso comercial con atribución, aunque el autor incluye un fichero `NOTICE` cuyas condiciones no se detallan en la información proporcionada; conviene revisarlo antes de redistribuir.
- Reputación del repositorio: 559 descargas y 1 "like" en la fecha de la ficha; es una cuantización de terceros, no la oficial de `inclusionAI`.
- Uso responsable: al tratarse de un modelo sin rechazo, no debe exponerse directamente al público sin moderación adicional.

## Enlaces

- Repo Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Modelo base no cuantizado: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Variante MLX 8-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- Informe de benchmarks del autor: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Gráfica de KL media: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit/blob/main/NOTICE
- Librería `mlx-lm`: https://github.com/ml-explore/mlx-lm
