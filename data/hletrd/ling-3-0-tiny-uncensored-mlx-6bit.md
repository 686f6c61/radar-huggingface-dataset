# hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-6bit es una cuantización en 6 bits del modelo Ling-3.0-tiny-Uncensored de hletrd, preparada específicamente para ejecutarse con `mlx-lm` en hardware Apple Silicon. Se trata de una variante "abliterated" (sin censura) del modelo Ling-3.0-tiny de inclusionAI, una arquitectura híbrida tipo MoE (`bailing_hybrid`) orientada a generación de texto y conversación.

El artefacto ocupa 6,67 GB en disco y emplea cuantización afín de 6 bits con `group_size=64` para los expertos enrutados y la atención, mientras que los expertos compartidos, la capa 0, los embeddings y el `lm_head` se mantienen en 8 bits. La cuantización busca un equilibrio entre tamaño y fidelidad: la divergencia KL media frente al BF16 abliterado es de 0,011992, con una tasa de acuerdo top-1 superior al 94 % en los conjuntos evaluados.

Es relevante ahora porque permite ejecutar un modelo tipo MoE de tamaño "tiny" en equipos Mac con memoria unificada, usando la librería oficial de Apple para inferencia local, y porque la versión abliterated mantiene el rendimiento del base con pérdidas mínimas en MMLU (−0,12 pp) o HellaSwag (−0,23 pp), a costa de una caída más apreciable en GSM8K (−4,78 pp en strict).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (`bailing_hybrid`) |
| Parametros totales | No disponible (el recuento en HF no está verificado y no se infiere del tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 6 bits con `group_size=64` (expertos enrutados y atención); 8 bits con `group_size=64` (expertos compartidos, capa 0, embeddings y `lm_head`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Ling-3.0-tiny de inclusionAI, con una arquitectura marcada como `bailing_hybrid` y `moe` en las etiquetas del repositorio. La cuantización 6-bit afecta únicamente a los expertos enrutados y a las capas de atención, mientras que los componentes críticos para la estabilidad numérica (expertos compartidos, capa 0, embeddings y `lm_head`) se conservan en 8 bits con el mismo tamaño de grupo. Esta asimetría es habitual en cuantizaciones de MoE, donde los componentes compartidos acumulan más impacto en la distribución de salida.

No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) del modelo base ni del proceso de abliteration. Sí se documenta que la versión abliterated se obtiene a partir del checkpoint BF16 `inclusionAI/Ling-3.0-tiny` y que la cuantización se ha medido contra ese BF16 abliterado usando `mlx-lm 0.32.2` sobre WikiText-2 (80×512), Chat (37×512) y Held-out (40×512).

## Capacidades

- Generación de texto y conversación multirretorno, con pipeline `text-generation`.
- Razonamiento y matemáticas básicas, con resultados medidos en GSM8K (61,56 % strict / 80,06 % flexible en el modelo abliterated BF16).
- Conocimiento general y comprensión lectora (MMLU, ARC-Challenge, HellaSwag).
- Seguimiento de instrucciones verificable mediante IFEval (76,16 % prompt strict / 83,09 % inst strict en la versión abliterated).
- Modo de razonamiento desactivable: la evaluación se realizó con "thinking off", lo que indica soporte de un modo de pensamiento opcional.
- Sin censura ("abliterated"): el modelo elimina mecanismos de rechazo, lo que permite respuestas directas sobre temas que otros modelos filtran.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el paquete de 6,67 GB cabe en equipos Apple Silicon de 16 GB o más, permitiendo ejecutar un MoE con `mlx-lm` sin GPU dedicada.
- Asistente conversacional privado: al ejecutarse íntegramente en local, se puede integrar en aplicaciones de escritorio o notebooks para conversaciones multi-turno sin enviar datos a la nube.
- Evaluación de seguridad y red-teaming: la variante abliterated sirve para estudiar comportamientos sin filtros y comparar sesgos frente al base, con métricas ya publicadas (MMLU, GSM8K, IFEval) que facilitan la referencia.
- Investigación sobre cuantización de MoE: los datos de divergencia KL por tamaño de cuantización (3, 4, 6 y 8 bits) sobre tres conjuntos permiten analizar el compromiso tamaño-fidelidad en arquitecturas híbridas.
- Generación de texto técnico y educativo: el buen rendimiento en IFEval y MMLU lo hace útil para explicaciones, resúmenes y material didáctico en un entorno local.
- Prototipado de pipelines en macOS: usando `mlx_lm.generate` se pueden construir scripts de generación por lotes o pruebas A/B de prompts antes de escalar a un despliegue en servidor.
- Aplicaciones con requisitos de contenido permisivo: escenarios creativos o de ficción con temáticas que otros modelos rechazan, siempre que el uso cumpla la licencia MIT y la normativa aplicable.

## Benchmarks y rendimiento

Fidelidad de la cuantización frente al BF16 abliterado (`mlx-lm 0.32.2`):

| Build | Tamaño | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,40 GB | 0,011413 (95,60 %) | 0,005645 (96,87 %) | 0,008291 (95,41 %) | 0,008450 | 6/7 |
| **MLX 6-bit** | 6,67 GB | 0,016500 (94,57 %) | 0,008454 (96,27 %) | 0,011021 (94,92 %) | 0,011992 | 6/7 |
| MLX 4-bit | 4,93 GB | 0,072991 (88,75 %) | 0,032449 (92,34 %) | 0,047182 (89,97 %) | 0,050874 | 6/7 |
| MLX 3-bit | 4,06 GB | 0,199801 (81,86 %) | 0,097943 (87,61 %) | 0,137134 (83,28 %) | 0,144959 | 6/7 |

Capacidad frente al modelo base (`lm-evaluation-harness` vía vLLM, greedy, thinking off, `max_len=8192`, checkpoints BF16):

| Task | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67,70 % | 67,58 % | −0,12 pp |
| GSM8K (5-shot) | Strict / Flex | 66,34 % / 81,65 % | 61,56 % / 80,06 % | −4,78 / −1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60,92 % | 61,86 % | +0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67,51 % | 67,28 % | −0,23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75,05 % / 82,73 % | 76,16 % / 83,09 % | +1,11 / +0,36 pp |

## Requisitos de hardware

- El repositorio pesa 6,7 GB; como mínimo se debe reservar esa cantidad de memoria para los pesos en formato MLX 6-bit.
- Hardware objetivo: Apple Silicon con memoria unificada (MLX no se ejecuta en GPU NVIDIA/AMD ni en CPU x86 convencional).
- Con 6,67 GB de pesos, cabe en equipos Mac de 16 GB de memoria unificada dejando margen para la caché KV y el sistema; en Mac de 8 GB es ajustado y conviene consultar las variantes de 4 o 3 bits.
- Despliegue recomendado: `mlx-lm` (`pip install -U mlx-lm`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta cuantización MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | Licencia | Mean KL vs BF16 | Disponibilidad |
|---|---:|---|---|---:|---|
| Ling-3.0-tiny-Uncensored-MLX-8bit | 8,40 GB | 8 bits | MIT | 0,008450 | Hugging Face |
| **Ling-3.0-tiny-Uncensored-MLX-6bit** | 6,67 GB | 6 bits | MIT | 0,011992 | Hugging Face |
| Ling-3.0-tiny-Uncensored-MLX-4bit | 4,93 GB | 4 bits | MIT | 0,050874 | Hugging Face |
| Ling-3.0-tiny-Uncensored-MLX-3bit | 4,06 GB | 3 bits | MIT | 0,144959 | Hugging Face |

La alternativa directa es el checkpoint BF16 abliterated sin cuantizar, con el rendimiento de referencia de la tabla de capacidades (MMLU 67,58 %, GSM8K strict 61,56 % en la evaluación con vLLM). No se dispone de otros modelos comparables fuera de la familia Ling-3.0-tiny en la información proporcionada.

## Limitaciones y advertencias

- Al estar "abliterated" y etiquetado como "uncensored", el modelo puede generar contenido sensible o inapropiado; requiere filtros adicionales en aplicaciones de cara al público.
- El proceso de abliteration degrada el razonamiento matemático: la caída en GSM8K strict es de 4,78 pp frente al base.
- La cuantización en 6 bits introduce una divergencia KL media de 0,011992 frente al BF16 abliterado, unas 1,4 veces superior a la de la variante de 8 bits.
- La cuantización 6-bit no es compatible con runtimes fuera de MLX (LGPL/estándar GGUF no aplica): en la práctica está ligada a Apple Silicon.
- La longitud de contexto máxima no está documentada; las evaluaciones de capacidad usan `max_len=8192`, pero no se confirma como límite oficial del modelo.
- Los idiomas soportados no están documentados; se desconoce si el modelo está optimizado para algo más allá del inglés.
- No hay informe de sesgos ni de riesgos de alucinación publicado en la model card.
- No se documenta soporte de tool calling ni de agentes; no conviene asumirlo en producción sin verificación previa.
- La licencia MIT permite uso comercial, pero el uso de contenido generado sigue sujeto a la legislación local del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Modelo base (BF16 abliterated): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo original de inclusionAI: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Variante MLX 8-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- Benchmark técnico del repositorio: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit/blob/main/NOTICE
