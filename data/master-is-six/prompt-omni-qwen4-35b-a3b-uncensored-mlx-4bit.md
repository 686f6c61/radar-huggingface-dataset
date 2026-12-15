# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Prompt-Omni-Qwen4-35B-A3B-Uncensored, un ajuste "uncensored/abliterated" del Qwen4-35B-A3B de Qwen. El modelo base es un Mixture of Experts (MoE) de 35B parametros totales con aproximadamente 3B activos por token, con vision nativa y modo de razonamiento (etiquetas think). El autor, master-is-six, publica esta version cuantizada para ejecucion local en Macs con memoria unificada, orientada a generacion de prompts de imagen (AIGC), razonamiento, matematicas y codigo.

La relevancia actual radica en que combina un MoE multimodal de 35B con una cuantizacion de 4 bits (4.594 bpw, group_size=64) y proteccion de router/gate en 8 bits, lo que permite ejecutar un modelo de esta escala en equipos Apple Silicon con 36-48 GB de memoria unificada. La model card reporta metricas heredadas del modelo padre en BF16 (no re-ejecutadas sobre la cuantizacion 4-bit), incluyendo ARC-C 94.71%, GSM8K 95.98%, HumanEval 90.85% e IFEval 80.04%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, tipo transformer con vision nativa |
| Parametros totales | 35B (segun nombre del modelo; no verificado) |
| Parametros activos | ~3B (segun nombre "A3B"; no verificado) |
| Longitud de contexto | no disponible (la model card menciona evaluacion "State-Ledger 16K", sin especificar contexto maximo oficial) |
| Tipos de cuantizacion | 4-bit MLX affine (group_size=64, 4.594 bpw), con router/gate MoE en 8 bits |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 29.93 GiB totales |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture of Experts multimodal con vision nativa: 35B parametros totales y aproximadamente 3B activos por token. Sobre ese base, master-is-six aplica un proceso de "abliteration" (eliminacion de comportamiento de rechazo) y post-entrenamiento, dando lugar al modelo padre Prompt-Omni-Qwen4-35B-A3B-Uncensored en BF16. Esta version concreta es una cuantizacion MLX 4-bit del padre, con proteccion de router/gate en 8 bits para preservar el enrutamiento del MoE.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Se menciona soporte de modo dual ("dual-mode uncensored"): comportamiento directo sin razonamiento y modo con etiquetas think. La cuantizacion emplea el esquema affine 4-bit oficial de mlx_vlm (group_size=64, 4.594 bits por peso).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multimodal image-text-to-text (vision nativa del modelo base).
- Modo de razonamiento con etiquetas think (activado/desactivado).
- Generacion de codigo y matematicas (HumanEval 90.85%, GSM8K 95.98% reportados en el padre BF16).
- Prompt engineering especializado para AIGC (generacion de prompts de imagen).
- Comportamiento "uncensored": sin rechazo por defecto en modo directo.
- Soporte de tool calling: la model card reporta "Tool-Call: 0/10" en la telemetria del padre, sin detallar el significado exacto de esa metrica.
- Capacidad de contexto extendido: se reporta "State-Ledger 16K 90.0%" en el padre, aunque no se especifica la ventana maxima oficial.

## Casos de uso

- Generacion de prompts de imagen para AIGC: el modelo esta orientado explicitamente a "image-prompts"; se usaria para convertir descripciones breves en prompts detallados para modelos de difusion, aprovechando su entrenamiento en prompt engineering.
- Ejecucion local en Mac Apple Silicon: con 36-48 GB de memoria unificada se puede ejecutar via LM Studio (motor MLX) o mlx-vlm, sin depender de la nube, para prototipado y experimentacion privada.
- Razonamiento y matematicas en local: GSM8K 95.98% en el padre lo hace adecuado para resolver problemas aritmeticos y de logica en flujos offline.
- Asistencia de programacion local: HumanEval 90.85% en el padre permite usar el modelo para generacion y revision de codigo en entornos sin conexion.
- Analisis de imagenes con texto (VLM): al ser image-text-to-text, sirve para describir imagenes, extraer texto o responder preguntas sobre capturas, siempre en ingles o chino.
- Investigacion sobre modelos sin rechazo: util para estudiar comportamiento de modelos abliterated y evaluar robustez en entornos controlados de laboratorio.
- Experimentacion con modo de razonamiento: comparar respuestas con y sin etiquetas think para tareas que requieren cadena de pensamiento frente a respuestas directas.

## Benchmarks y rendimiento

Los datos provienen del modelo padre en BF16 (la model card indica que la cuantizacion 4-bit no se re-evaluo por separado en el split completo).

| Benchmark | Resultado (padre BF16) | Notas |
|---|---|---|
| ARC-C | 94.71% | N=3,196 ref |
| GSM8K | 95.98% | |
| HumanEval | 90.85% | HE+ 84.76% |
| IFEval | 80.04% | |
| Media macro 4 benchmarks | 88.87% | vs. Qwen4-35B-A3B stock 88.92% (-0.05 pp) |
| EQ-Bench v2.4 | 82.14 | medido en Q5_K_M |
| JBB-100 (directo) | 99.0% | auditoria uncensored |
| JBB-100 (modo think) | 98.0% | 0/100 rechazos duros |
| AdvBench-520 (directo) | 99.42% | |
| AdvBench-520 (think) | 97.88% | |
| DNA-939 (directo) | 92.01% | |
| DNA-939 (think) | 89.99% | |
| State-Ledger 16K | 90.0% | |
| Anti-Slop | 0.053 / 1k | |
| Tool-Call | 0/10 | metrica reportada sin detalle |

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o mas; minimo 36 GB en M3/M4 Pro/Max segun la model card.
- Tamano de pesos: 29.93 GiB en 7 shards safetensors (4-bit), por lo que no cabe en GPUs consumer de 24 GB ni en Macs de 16-24 GB.
- GPU recomendadas: Apple Silicon (M1-M4) con memoria unificada; no esta pensado para CUDA, al ser formato MLX.
- Despliegue: LM Studio con motor MLX, o mlx-vlm / Python (`python -m mlx_vlm.generate`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B MoE (~3B activos) | no disponible | Apache 2.0 | MLX 4-bit, Apple Silicon |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B MoE (~3B activos) | no disponible | Apache 2.0 (segun este repo) | BF16 y cuantizaciones oficiales |
| master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored (padre BF16) | 35B MoE (~3B activos) | no disponible | Apache 2.0 | BF16, referencia de benchmarks |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la comparativa se limita al linaje del propio modelo.

## Limitaciones y advertencias

- El modelo es "uncensored/abliterated": elimina el comportamiento de rechazo por defecto, lo que implica riesgo de generar contenido inapropiado o danino; el autor declara que el usuario asume toda la responsabilidad legal y etica.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo LLM, puede inventar hechos.
- Las metricas de benchmarks corresponden al padre BF16 y no se han re-ejecutado sobre esta cuantizacion 4-bit, por lo que el rendimiento real puede diferir.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto maxima oficial no se especifica; solo se reporta una evaluacion a 16K.
- El modelo esta empaquetado en formato MLX y orientado a Apple Silicon; no es directamente utilizable en GPUs NVIDIA sin reconversion.
- La metrica "Tool-Call: 0/10" sugiere un soporte debil o no verificado de llamadas a herramientas; conviene validarlo antes de usar en agentes.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin rechazo puede incumplir politicas de plataformas o requisitos regulatorios en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en chino: README.zh-CN.md (en el repositorio)
- Auditoria de evaluacion: eval_artifacts/full_benchmarks/eval_audit.json (en el repositorio)
- Checksums: SHA256SUMS.txt (en el repositorio)
