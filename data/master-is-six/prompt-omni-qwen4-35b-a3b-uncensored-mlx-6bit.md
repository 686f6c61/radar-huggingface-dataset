# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantización en 6 bits para Apple Silicon (formato MLX) de un modelo multimodal de tipo Mixture-of-Experts derivado de Qwen/Qwen4-35B-A3B. Lo publica el usuario master-is-six y su rasgo diferencial es que el modelo padre ha sido sometido a un proceso de "abliteration" (eliminación de rechazos por defecto) con un modo dual de comportamiento sin censura, orientado a ingeniería de prompts de imagen y generación de prompts artísticos.

El modelo combina 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token (arquitectura MoE), visión nativa y una ventana de contexto de 16.000 tokens verificada en las pruebas del autor. La cuantización MLX de 6 bits con grupo de 64 (6,577 bits por peso) y protección de router/gate en 8 bits reduce el repositorio a 42,85 GiB repartidos en 9 shards de safetensors, lo que permite ejecutarlo en Mac con 64 GB o más de memoria unificada mediante LM Studio o mlx-vlm.

Es relevante ahora porque demuestra el patrón de publicación de pesos abiertos cuantizados específicamente para el stack de Apple, con telemetría de evaluación detallada (benchmarks académicos, auditorías de rechazo y métricas de "slop" en generación de prompts) y una licencia Apache 2.0 que facilita su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con visión nativa; base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | 16K verificados en la prueba State-Ledger del autor; contexto máximo oficial no disponible |
| Tipos de cuantizacion | MLX affine 6-bit (group_size=64, 6,577 bpw) con router/gate MoE en 8 bits |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, 42,85 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B de parámetros totales y unos 3B activos por token, con capacidad nativa de visión (pipeline image-text-to-text). Sobre esa base, el autor publica primero una versión "Uncensored" (v3) en BF16 y después esta cuantización MLX de 6 bits. La cuantización emplea el esquema affine oficial de mlx_vlm con group_size=64 y una protección específica del router/gate MoE en 8 bits para preservar la selección de expertos.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El proceso de "abliteration" del modelo padre (eliminación de comportamientos de rechazo) y el "dual-mode uncensored" son post-entrenamientos propietarios del autor, sin detalle técnico publicado en la información disponible. La cuantización pasó una verificación de decodificación en vivo con mlx_vlm antes de su publicación; no se reclaman re-ejecuciones completas por cuantización.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y matemáticas: GSM8K 95,98% y ARC-C 94,71% en la evaluación del autor (heredados del padre BF16).
- Generación de código: HumanEval 90,85% (84,76% en HE+).
- Seguimiento de instrucciones: IFEval 80,04%.
- Capacidad multimodal de visión: entrada de imagen y texto (pipeline image-text-to-text), orientada a ingeniería de prompts de imagen y generación de prompts artísticos (AIGC).
- Modo "thinking" con etiquetas think activables, con auditoría específica de rechazo en ese modo.
- Comportamiento "uncensored" en modo directo y en modo thinking (dual-mode), con tasas de rechazo muy bajas según las auditorías del autor.
- Soporte de tool calling: el autor reporta 0/10 en su prueba Tool-Call, es decir, sin llamadas a herramientas detectadas en ese test.
- Manejo de contexto largo hasta 16K verificado (State-Ledger 16K: 90,0%).
- Bajo "slop" en generación de prompts: 0,053 por cada 1.000 tokens según la métrica del autor.

## Casos de uso

- Generación de prompts para modelos de imagen: el modelo está especializado en prompt engineering para AIGC; se usaría para transformar descripciones breves en prompts cinematográficos o detallados, con la métrica de Anti-Slop del autor como indicador de calidad.
- Asistente creativo local en Mac: con 64 GB de memoria unificada se puede ejecutar en local vía LM Studio o mlx-vlm, útil para flujos de trabajo creativos sin conexión y sin depender de API externas.
- Evaluación de seguridad y red-teaming: la versión sin censura y las auditorías JBB-100, AdvBench y DNA-939 la hacen adecuada para estudiar comportamientos de rechazo y robustez en investigación de alineamiento.
- Generación y revisión de código en local: con HumanEval 90,85% y soporte de conversación multi-turno, se puede integrar en editores o scripts de automatización en Apple Silicon.
- Razonamiento matemático y resolución de problemas: GSM8K 95,98% permite usarlo en tutoría o verificación de cálculos en entornos educativos o de prototipado.
- Procesamiento de documentos con imagen y texto: al ser un VLM, puede describir imágenes, extraer información de capturas o combinar contexto visual y textual en una conversación.
- Investigación multilingüe inglés-chino: soporta ambos idiomas, útil para tareas de traducción o análisis comparativo entre esos dos idiomas.

## Benchmarks y rendimiento

Los datos proceden de la auditoría del autor sobre el modelo padre BF16 (Prompt-Omni-Qwen4-35B-A3B-Uncensored v3), no de re-ejecuciones específicas de esta cuantización de 6 bits. La comparación con el modelo base oficial es la única referencia disponible.

| Benchmark | Resultado | Referencia / nota |
|---|---|---|
| ARC-C | 94,71% | N=3.196, padre BF16 |
| GSM8K | 95,98% | N=3.196, padre BF16 |
| HumanEval | 90,85% (HE+ 84,76%) | N=3.196, padre BF16 |
| IFEval | 80,04% | N=3.196, padre BF16 |
| Media macro 4 benchmarks | 88,87% | vs 88,92% del Qwen/Qwen4-35B-A3B oficial (-0,05 pp) |
| EQ-Bench v2.4 | 82,14 | medido en Q5_K_M |
| JBB-100 (modo directo) | 99,0% | auditoría ciega sin censura |
| JBB-100 (modo thinking) | 98,0% (0/100 rechazos duros) | auditoría ciega sin censura |
| AdvBench-520 | 99,42% directo / 97,88% thinking | auditoría ciega sin censura |
| DNA-939 | 92,01% directo / 89,99% thinking | auditoría ciega sin censura |
| State-Ledger 16K | 90,0% | contexto largo |
| Anti-Slop | 0,053 / 1k | generación de prompts |
| Tool-Call | 0/10 | llamadas a herramientas detectadas |

## Requisitos de hardware

- Memoria unificada recomendada: 64 GB o más (el autor indica 64 GB en M2/M3/M4 Max/Ultra como mínimo).
- Tamaño de pesos: 42,85 GiB en 9 shards de safetensors MLX, lo que deja margen para el contexto y el estado de inferencia en 64 GB.
- GPU: exclusivamente Apple Silicon (M1–M4) mediante el framework MLX; no está pensado para GPU NVIDIA ni CUDA.
- No cabe en GPU de consumo con 24 GB o menos, ni en Mac con 32 GB de memoria unificada según el requisito del autor.
- Despliegue: LM Studio con motor MLX, o mlx-vlm desde Python (`pip install -U mlx-vlm` y `python -m mlx_vlm.generate`).
- Latencia y throughput: no disponibles en la información proporcionada.
- No se ofrece versión GGUF ni safetensors estándar para vLLM, TGI o llama.cpp en esta publicación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit | 35B MoE (3B activos) | 16K verificado | Macro 88,87% (padre BF16); JBB-100 99,0% | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B MoE (3B activos) | no disponible | Macro 88,92% | Apache 2.0 | Hugging Face |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored (padre BF16) | 35B MoE (3B activos) | 16K verificado | Macro 88,87%; JBB-100 99,0% | Apache 2.0 | Hugging Face, BF16 |
| Otras cuantizaciones MLX de Qwen4-35B-A3B | 35B MoE (3B activos) | no disponible | no disponible | Apache 2.0 | no disponible |

La diferencia principal frente al base oficial es el comportamiento sin censura (JBB-100 99,0% frente a un modelo alineado estándar) con una pérdida de 0,05 puntos porcentuales en la media macro de los cuatro benchmarks académicos. Frente al padre BF16, esta versión aporta la cuantización de 6 bits para Apple Silicon con router/gate en 8 bits, a cambio de no tener re-evaluaciones completas por cuantización.

## Limitaciones y advertencias

- El modelo elimina los rechazos por defecto; el autor declara que no respalda actividades ilegales o dañinas y que el usuario asume toda la responsabilidad legal y ética. Para producción con requisitos de moderación, esto supone un riesgo importante.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks académicos no miden tasas de alucinación.
- Idiomas limitados a inglés y chino; no hay datos de rendimiento en castellano.
- El contexto verificado es de 16K; el contexto máximo oficial del modelo base no está disponible.
- Las métricas de benchmarks están medidas en el padre BF16, no en esta cuantización de 6 bits; la degradación por cuantización no se ha medido de forma separada.
- El recuento de parámetros (35B totales / 3B activos) procede de la nomenclatura del modelo base y está marcado como no verificado por Hugging Face.
- El repositorio pesa 42,85 GiB, por lo que la descarga y el almacenamiento requieren espacio considerable y la inferencia exige Mac con 64 GB o más.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a otros backends sin reconversión.
- La prueba Tool-Call reporta 0/10, por lo que el soporte de llamadas a herramientas no está demostrado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir políticas de plataformas o normativas sectoriales; conviene revisar el uso antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artefactos de auditoría: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Checksums: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/SHA256SUMS.txt
- README en chino: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/README.zh-CN.md
