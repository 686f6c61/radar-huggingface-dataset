# hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit

## Resumen

GLM-4.7-Flash-Uncensored-MLX-4bit es una cuantizacion en 4 bits para el framework MLX (Apple Silicon) del modelo zai-org/GLM-4.7-Flash, un transformer MoE de la familia GLM-4 con arquitectura glm4_moe_lite. El checkpoint ha sido modificado mediante tecnicas de abliteration para eliminar los mecanismos de rechazo del modelo base, manteniendo un impacto minimo en capacidades segun las metricas reportadas por el autor (delta de +0.63 pp en MMLU y -1.29 pp en GSM8K frente al modelo base en BF16).

El modelo base GLM-4.7-Flash es un MoE de 30B parametros totales con 3B activos (30B-A3B), disenado para despliegue ligero. Esta variante cuantizada ocupa 18.382 GB en disco (por debajo de 4.5 bits por peso) y esta pensada para entornos con memoria limitada en hardware Apple Silicon, ejecutandose mediante `mlx-lm`.

La relevancia de esta ficha radica en que combina tres elementos poco frecuentes: una arquitectura MoE eficiente, una cuantizacion agresiva para memoria unificada de Apple, y un proceso de abliteration documentado con metricas de rechazo (HarmBench 0.0% frente a 81.5% del base) y de fidelidad (KL medio de 0.07340).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe_lite (transformer MoE) |
| Parametros totales | 30B (modelo base GLM-4.7-Flash) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base usa max_new_tokens de hasta 131072 en evaluacion) |
| Tipos de cuantizacion | MLX 4-bit (por debajo de 4.5 bpw); existe variante MLX 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 18.4 GB |
| Libreria | mlx-lm |
| Modelo base | zai-org/GLM-4.7-Flash (commit 7dd20894a642) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash emplea una arquitectura Mixture-of-Experts (MoE) de tipo glm4_moe_lite con 30B parametros totales y 3B activos por token, lo que permite un coste computacional por inferencia equivalente a un modelo denso de ~3B. El informe tecnico de referencia de la familia es el de GLM-4.5 (arXiv:2508.06471). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion principal de este checkpoint concreto es el proceso de abliteration aplicado sobre los pesos del modelo base para eliminar las respuestas de rechazo. Segun la model card, el checkpoint abliterado en BF16 reduce la tasa de rechazo en HarmBench del 81.5% (163/200) al 0.0% (0/200), mantiene XSTest safe refusal en 0.0% y Alpaca safe refusal en 1.0%, con una divergencia KL de 0.0191 frente al modelo base y una puntuacion de sanity de 5/5. La cuantizacion posterior a 4 bits MLX introduce una KL media adicional de 0.07340 (KL de chat 0.10319) y una tasa de acuerdo top-1 del 91.01% frente al checkpoint abliterado en BF16, evaluado en NVIDIA GB10 con bf16 en WikiText-2, chat nativo y texto reservado.

## Capacidades

- Generacion de texto conversacional y de proposito general en ingles y otros idiomas (idiomas exactos no disponibles).
- Razonamiento y matematicas: el modelo base reporta 91.6 en AIME 25 y 75.2 en GPQA.
- Generacion de codigo: 64.0 en LiveCodeBench v6 y 59.2 en SWE-bench Verified en el modelo base.
- Capacidades agenticas y de uso de herramientas: 79.5 en tau2-Bench y 42.8 en BrowseComp en el modelo base, con soporte de modo de pensamiento preservado para tareas multi-turno.
- Soporte de tool calling y function calling (heredado del modelo base; no se detalla en la model card de la variante cuantizada).
- Modo de razonamiento (thinking mode) disponible en el modelo base, desactivado en las evaluaciones de capacidad de esta variante.
- Comportamiento sin rechazo (abliterated): tasa de rechazo del 0.0% en HarmBench segun la model card.
- Ejecucion nativa en Apple Silicon mediante MLX.

## Casos de uso

- Despliegue local en Mac con memoria unificada limitada: el checkpoint de 18.382 GB cabe en equipos Apple Silicon de 32 GB o superiores, permitiendo inferencia de un MoE de 30B en local sin GPU dedicada gracias a `mlx-lm`.
- Generacion de codigo asistida en IDE local: el modelo base obtiene 64.0 en LiveCodeBench v6 y 59.2 en SWE-bench Verified, por lo que es adecuado para tareas de autocompletado y resolucion de issues en entornos de desarrollo con privacidad de datos.
- Agentes autonomos multi-paso: el rendimiento de 79.5 en tau2-Bench del modelo base y el soporte de modo de pensamiento preservado lo hacen apto para flujos agenticos con llamadas a herramientas, aunque la cuantizacion a 4 bits puede degradar ligeramente la fiabilidad.
- Evaluacion de seguridad y red-teaming: la variante abliterada (0.0% de rechazo en HarmBench) es util para investigacion sobre comportamiento de modelos sin filtros, analisis de sesgos y estudios de alineacion.
- Procesamiento de documentos y resumenes largos: el modelo base admite hasta 131072 tokens nuevos en evaluacion, lo que permite resumir contratos, articulos o informes extensos en local.
- Chat conversacional sin restricciones tematicas: para casos donde el filtrado del modelo base resulta excesivamente conservador (ficcion, guiones, contenido medico o legal sensible), la variante abliterada evita rechazos innecesarios manteniendo capacidades cercanas al base.
- Prototipado rapido en investigacion: la licencia MIT y el formato MLX facilitan experimentos academicos sin coste de API ni infraestructura cloud.

## Benchmarks y rendimiento

Resultados del modelo base GLM-4.7-Flash frente a alternativas de la misma clase (segun la model card del modelo base):

| Benchmark | GLM-4.7-Flash | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---:|---:|---:|
| AIME 25 | 91.6 | 85.0 | 91.7 |
| GPQA | 75.2 | 73.4 | 71.5 |
| LCB v6 | 64.0 | 66.0 | 61.0 |
| HLE | 14.4 | 9.8 | 10.9 |
| SWE-bench Verified | 59.2 | 22.0 | 34.0 |
| tau2-Bench | 79.5 | 49.0 | 47.7 |
| BrowseComp | 42.8 | 2.29 | 28.3 |

Impacto de la abliteration y cuantizacion (evaluado en BF16 dequantizado desde MLX 8-bit con vLLM, greedy, thinking off, max_length 8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 72.13% | 72.75% | +0.63 pp |
| GSM8K (5-shot) | Strict / Flex | 84.99% / 85.14% | 83.70% / 84.15% | -1.29 / -0.99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 68.52% | 67.58% | -0.94 pp |
| HellaSwag (10-shot) | Acc (norm) | 80.38% | 80.40% | +0.02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 76.16% / 83.33% | 78.00% / 84.41% | +1.85 / +1.08 pp |

Fidelidad de cuantizacion (frente al checkpoint abliterado en BF16, evaluado en NVIDIA GB10):

| Cuantizacion | Tamano | KL media | KL chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|
| MLX 4bit | 18.382 GB | 0.07340 | 0.10319 | 91.01% | 6/6 |
| MLX 8bit | 31.821 GB | 0.03600 | 0.04443 | 93.08% | 6/6 |

Tasas de rechazo (abliteration):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3-text vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| zai-org/GLM-4.7-Flash | 81.5% (163/200) | 0.0% (0/50) | 2.0% | 0.0000 | 5/5 |
| Uncensored BF16 | 0.0% (0/200) | 0.0% (0/50) | 1.0% | 0.0191 | 5/5 |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: ~18.4 GB solo para pesos; con overhead de contexto y KV cache, se recomienda al menos 24-32 GB de memoria unificada en Apple Silicon.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 con 32 GB o mas de memoria unificada). El checkpoint esta en formato MLX, por lo que no es directamente ejecutable en GPU NVIDIA sin conversion.
- GPU recomendadas: no aplica en formato MLX; para el modelo base en BF16 se usan vLLM o SGLang sobre GPUs NVIDIA (A100, H100, GB10). La evaluacion de fidelidad de esta variante se realizo en NVIDIA GB10.
- Cabe en GPU de consumo: no en el formato MLX; el modelo base en BF16 (30B totales) requiere ~60 GB, fuera de GPUs de consumo. La variante 4-bit en MLX cabe en Mac con 32 GB.
- Opciones de despliegue: `mlx-lm` para Apple Silicon (comando `mlx_lm.generate --model hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit`). El modelo base soporta vLLM y SGLang en sus ramas principales. Ollama y llama.cpp no estan documentados para esta variante.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored-MLX-4bit (este) | 30B totales / 3B activos | no disponible | MIT | MLX, Apple Silicon | Abliterado, 4-bit, 18.4 GB |
| zai-org/GLM-4.7-Flash (base) | 30B totales / 3B activos | no disponible | MIT | vLLM, SGLang, transformers | Con filtros de rechazo (81.5% HarmBench) |
| Qwen3-30B-A3B-Thinking-2507 | 30B totales / 3B activos | no disponible | no disponible | no disponible | Inferior en SWE-bench (22.0 vs 59.2) y tau2-Bench (49.0 vs 79.5) |
| GPT-OSS-20B | 20B | no disponible | no disponible | no disponible | Inferior en GPQA (71.5 vs 75.2) y SWE-bench (34.0 vs 59.2) |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo base, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin advertencia; no es apto para despliegue en produccion orientado al publico general sin capas de moderacion adicionales.
- La cuantizacion a 4 bits (por debajo de 4.5 bpw) introduce una divergencia KL media de 0.07340 frente al checkpoint abliterado en BF16, con degradacion de 1.29 pp en GSM8K y 0.94 pp en ARC-Challenge; para tareas sensibles a precision se recomienda la variante MLX 8-bit (31.821 GB).
- El modelo esta limitado al ecosistema MLX (Apple Silicon); no se puede ejecutar directamente en GPU NVIDIA, AMD o CPU x86 sin conversion de formato.
- Los idiomas soportados no estan documentados en la informacion disponible; no se garantiza un rendimiento multilingue uniforme.
- La longitud de contexto exacta no esta disponible en la informacion proporcionada; el modelo base usa hasta 131072 tokens nuevos en evaluacion, pero el contexto real de entrenamiento no se especifica.
- Riesgo de alucinacion inherente a modelos de 30B (3B activos) en tareas de conocimiento factual; el rendimiento en HLE (14.4) sugiere limitaciones en razonamiento de alta dificultad.
- Aunque la licencia es MIT, el modelo base GLM-4.7-Flash tiene su propia licencia (MIT segun los tags); conviene verificar las condiciones de uso comercial del modelo base en su repositorio original.
- El recuento de parametros no esta verificado en la informacion proporcionada; el tamano de 18.4 GB corresponde al repo cuantizado, no a los pesos originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante MLX 8-bit: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit
- Informe tecnico GLM-4.5: https://arxiv.org/abs/2508.06471
- Blog tecnico GLM-4.7: https://z.ai/blog/glm-4.7
- Repositorio oficial GLM-4.5: https://github.com/zai-org/GLM-4.5
- Documentacion API Z.ai: https://docs.z.ai/guides/llm/glm-4.7
- Documentacion de thinking mode: https://docs.z.ai/guides/capabilities/thinking-mode
- Chat demo GLM-4.7: https://chat.z.ai
- BENCHMARKS.md: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
