# hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit

## Resumen
kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit es una cuantización de 8 bits en formato MLX (grupo de 64, 32,79 GB) del modelo hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored, un MoE derivado de la familia Kanana 2 de Kakao, publicado por el usuario hletrd el 12 de diciembre de 2026 y actualizado el 24 de diciembre de 2026. El modelo original es una variante "abliterated" o sin censura, orientada a generación de texto conversacional para coreano e inglés.

La cuantización emplea la librería mlx, por lo que está destinada a Apple Silicon (Apple M1 a M4 y superiores) que ejecutan mlx-lm. El modelo base tiene 30 000 millones de parámetros nominales según el identificador ("30b-a3b", equivalente a arquitectura MoE con 3 000 millones de parámetros activos), lo que lo hace viable en GPU de gama alta con memoria unificada. El repositorio ocupa 32,8 GB en total.

Es relevante porque permite ejecutar un modelo MoE de gran tamaño con cuantización 8-bit en hardware Apple con casi sin degradación de calidad: los resultados reportados por el autor indican una divergencia KL media de 0,0086 frente al checkpoint BF16 abliterado, con 95,43% de coincidencia top-1 en WikiText-2 y 7/7 en la tarea de respuesta utilizada para evaluar. La licencia está sujeta al Kanana License Agreement, que debe revisarse antes de uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (deepseek_v3), transformer Mixture-of-Experts |
| Parametros totales | 30B nominales (según identificador; no verificado en la ficha) |
| Parametros activos | 3B nominales (según identificador "a3b") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit, group_size=64 (32,79 GB) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | kanana-license-agreement (licencia "other") |
| Formato de pesos | MLX safetensors (8-bit quantized) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura DeepSeek-V3 (etiqueta `deepseek_v3`) en su variante MoE, con expertos enrutados y una ventana de parámetros activos reducida (3B) respecto del total (30B). El checkpoint deriva de `kakaocorp/kanana-2-30b-a3b-instruct-2601`, un modelo instructivo de la familia Kanana 2 de Kakao Corp., que fue modificado mediante la técnica "abliteration" para eliminar la censura interna y producir la variante Uncensored. Sobre esa variante se generó la cuantización MLX 8-bit presentada.

No se dispone de datos sobre la composición del dataset de entrenamiento (número de tokens, idiomas, mezcla de datos) ni sobre el uso de RLHF o DPO en la model card proporcionada. Solo se documentan los resultados de la evaluación de la variante abliterated frente al base original: MMLU pasa de 75,05% a 75,15% (+0,10 pp), GSM8K sube de 83,78% a 84,23% (+0,45 pp), IFEval empeora de 86,88% a 83,92% (-2,96 pp), ARC-Challenge baja de 68,60% a 67,66% (-0,94 pp) y HellaSwag baja de 82,67% a 82,05% (-0,63 pp).

## Capacidades
- Generación de texto conversacional en coreano e inglés.
- Razonamiento, código y matemáticas (evaluado en GSM8K, MMLU, ARC-Challenge, HellaSwag e IFEval).
- Soporte de instrucciones (modelo instruct, evaluado con IFEval).
- Capacidad de ejecución local en Apple Silicon mediante mlx-lm.
- Variante uncensored/abliterated: rechazo reducido de temas sensibles.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito o thinking: no disponible.

## Casos de uso
- Asistente conversacional local en coreano e inglés sobre Apple Silicon: el modelo puede ejecutarse con `mlx_lm.generate` en equipos con M1/M2/M3/M4 de 64 GB o más gracias al tamaño de 32,79 GB del checkpoint 8-bit.
- Análisis de contenido sensible sin filtros: al ser una variante abliterated, es adecuado para investigación en sesgos, seguridad y estudios de lenguaje donde el rechazo automático distorsiona los resultados.
- Generación de código y soporte de programación: con resultados GSM8K del 84,23% en la variante uncensored, puede usarse como asistente técnico en entornos locales offline.
- Evaluación comparativa de cuantizaciones: el autor publica KL-divergence frente a BF16 en tres benchmarks (WikiText-2, Chat, Held-out), por lo que sirve como referencia para medir el impacto de 8-bit frente a BF16 en un MoE de 30B.
- Desarrollo de asistentes privados: al ejecutarse localmente en mlx-lm, permite conversaciones médicas, legales o corporativas sin enviar datos a la nube.
- Experimentación con arquitectura MoE en Apple Silicon: útil para investigadores que necesitan un MoE grande cuantizado sin salir del ecosistema MLX.

## Benchmarks y rendimiento

Precisión de la cuantización 8-bit MLX frente al checkpoint BF16 abliterado (mlx-lm 0.32.2):

| Build | Size | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 32,79 GB | 0,009611 (95,43%) | 0,006358 (96,56%) | 0,009979 (96,44%) | 0,008649 | 7/7 |

Capacidad del modelo uncensored frente al base original (`kakaocorp/kanana-2-30b-a3b-instruct-2601`), evaluado con lm-evaluation-harness en vLLM (greedy, max_len=8192) sobre checkpoints BF16:

| Task | Metric | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 75,05% | 75,15% | +0,10 pp |
| GSM8K (5-shot) | Strict / Flex | 83,78% / 76,04% | 84,23% / 73,16% | +0,45 / -2,88 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 68,60% | 67,66% | -0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,67% | 82,05% | -0,63 pp |
| IFEval (0-shot) | Prompt / Inst strict | 86,88% / 90,89% | 83,92% / 88,85% | -2,96 / -2,04 pp |

## Requisitos de hardware
- VRAM / memoria unificada: 32,79 GB para el checkpoint 8-bit según la model card; se recomienda al menos 48-64 GB de memoria unificada para cargar el modelo con margen para caché KV y contexto.
- GPU recomendadas: Apple Silicon con 64 GB o más (M2 Ultra, M3 Max, M4 Max). En Apple Silicon se ejecuta a través de mlx-lm.
- ¿Cabe en consumer GPU? En GPUs NVIDIA consumer como RTX 4090 (24 GB) no cabe el formato MLX 8-bit (32,79 GB) en VRAM; en RTX 5090 con 32 GB resulta ajustado. En GPUs consumer muy grandes con memoria alta podría caber, pero la librería objetivo es MLX (solo Apple Silicon).
- Opciones de despliegue: mlx-lm (oficial para este checkpoint). El formato MLX no es directamente compatible con vLLM, llama.cpp, Ollama o TGI, que esperan GGUF o safetensors de PyTorch. Para esos servidores habría que usar el modelo base abliterated o un GGUF derivado.
- Latencia y throughput: no disponible (la model card no reporta mediciones de tokens/s ni latencia).

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit | 30B / 3B | no disponible | MMLU 75,15%, GSM8K 84,23% (variante uncensored BF16) | kanana-license-agreement | MLX 8-bit, repo 32,8 GB |
| kakaocorp/kanana-2-30b-a3b-instruct-2601 | 30B / 3B | no disponible | MMLU 75,05%, GSM8K 83,78% | kanana-license-agreement | BF16, modelo oficial |
| hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored | 30B / 3B | no disponible | MMLU 75,15%, GSM8K 84,23% | kanana-license-agreement | BF16, base de esta cuantización |
| deepseek-v3 (referencia de arquitectura) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de más modelos comparables de parámetros equivalentes y licencia abierta evaluados en los benchmarks proporcionados.

## Limitaciones y advertencias
- Sesgos: el proceso de "abliteration" puede incrementar la producción de contenido ofensivo o sensible; no se publican evaluaciones de sesgo tras el proceso.
- Alucinación: no se reportan mediciones de tasas de alucinación específicas; el modelo base ya tiene limitaciones típicas de un MoE de 30B con 3B activos.
- El proceso uncensored introduce pérdidas medibles: IFEval cae 2,96 pp en prompt strict y 2,04 pp en inst strict, ARC-Challenge -0,94 pp y HellaSwag -0,63 pp, por lo que no conviene emplearlo donde el cumplimiento de instrucciones estrictas sea crítico.
- Idioma: solo coreano e inglés según la model card; el rendimiento en español u otros idiomas no está evaluado.
- Licencia: Kanana License Agreement (LICENSE y NOTICE en el repo); debe revisarse para uso comercial. Es una licencia "other", no estándar, y puede incorporar restricciones sobre atribución, uso o redistribución.
- Formato: solo compatible con MLX/mlx-lm, orientado a Apple Silicon; no universal.
- Contexto: no disponible en la información proporcionada; conviene verificar el valor exacto en el repositorio base.
- La cuantización es de 8 bits con group_size=64, con divergencia KL media de 0,0086 frente a BF16; es pequeña, pero en producción debe considerarse.
- No se dispone de evaluación de seguridad, calidad en producción ni latencias.

## Enlaces
- Modelo HF: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored
- Modelo original Kakao: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct-2601
- Licencia: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit/blob/main/NOTICE
- Benchmarks detallados: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Gráfico KL vs tamaño: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit/resolve/main/accuracy-mean-kl-dark.png
- Gráfico top-1: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png
