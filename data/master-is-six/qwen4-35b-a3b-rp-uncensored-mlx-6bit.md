# master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-RP-Uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B-RP-Uncensored, un fine-tuning de rol y escritura creativa sin censura ("abliterated") derivado del modelo base Qwen/Qwen4-35B-A3B de Alibaba. Lo publica el usuario master-is-six en Hugging Face y esta pensado para ejecutarse en Macs con chip de la serie M mediante LM Studio o la libreria `mlx-vlm`.

El modelo conserva la arquitectura MoE del original (35.000 millones de parametros totales, 3.000 millones activos) y anade capacidad de vision nativa (pipeline `image-text-to-text`). Su proposito es ofrecer respuestas sin rechazos en contextos de roleplay y narrativa, con un modo dual que permite activar o desactivar el razonamiento interno mediante etiquetas think. La cuantizacion usa `group_size=64` con 6,577 bits por peso y proteccion de 8 bits en el router/gate del MoE, lo que reduce el peso a unos 42,85 GiB repartidos en 9 shards safetensors.

Es relevante porque demuestra que un MoE de 35B con vision puede caber en memoria unificada de 64 GB en hardware de consumo Apple, y porque el autor publica telemetria de evaluacion detallada (aunque medida sobre el checkpoint padre en BF16, no sobre esta cuantizacion concreta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision nativa; inferencia via MLX |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible (la model card menciona evaluaciones de memoria a 8K y 16K, sin especificar el maximo oficial) |
| Tipos de cuantizacion | 6 bits afina MLX (`group_size=64`, 6,577 bpw) con router/gate MoE en 8 bits |
| Idiomas soportados | Ingles y chino (`en`, `zh` segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (9 shards, 42,85 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos con 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B pese a la capacidad total. Incluye vision nativa (procesa imagen y texto conjuntamente). Sobre esa base, el autor aplico un post-entrenamiento de tipo "abliterated" o "uncensored" para eliminar los rechazos de seguridad, y un ajuste adicional orientado a roleplay y escritura creativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO. La model card indica que el checkpoint padre (BF16) fue evaluado con un modo dual: generacion directa (razonamiento desactivado) y modo de razonamiento activado mediante etiquetas think. La cuantizacion 6-bit no tiene re-ejecuciones completas de benchmark propias; las metricas publicadas corresponden al padre en BF16/Q8_0.

## Capacidades

- Generacion de texto conversacional y narrativo, con enfasis en roleplay y escritura creativa.
- Razonamiento en dos modos: directo y con razonamiento interno activado (etiquetas think).
- Generacion de codigo (evaluado con HumanEval, HumanEval+ y MBPP).
- Matematicas y razonamiento simbolico (GSM8K, AIME, MATH-500).
- Capacidad multimodal: entrada de imagen y texto (`image-text-to-text`).
- Respuestas sin censura en modo directo y con razonamiento, segun las metricas de rechazo publicadas.
- Multilingue limitado a ingles y chino.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Roleplay y narrativa interactiva en local: el modelo esta ajustado para personajes y escritura creativa, y se integra con SillyTavern mediante el preset incluido y el servidor local de LM Studio en `http://127.0.0.1:1234/v1`. El modo dual permite alternar entre respuestas rapidas y respuestas con razonamiento.
- Escritura creativa asistida en Mac: con 64 GB de memoria unificada se puede generar ficcion, dialogos y escenas largas sin depender de la nube, usando `mlx-vlm` o LM Studio con motor MLX.
- Analisis de imagenes con descripcion textual: al ser un modelo `image-text-to-text`, puede recibir una imagen y generar descripcion o narracion sobre ella, util en prototipos de vision por computador en local.
- Evaluacion de modelos sin censura en investigacion: los datos de JBB-100, AdvBench-520 y Do-Not-Answer-939 permiten estudiar el comportamiento de modelos abliterated y comparar tasas de rechazo entre modos directo y con razonamiento.
- Generacion de codigo en entornos locales aislados: con HumanEval de referencia del 90,85% en el padre, puede usarse como asistente de programacion offline en Mac sin enviar codigo a servicios externos.
- Experimentacion con arquitecturas MoE en Apple Silicon: sirve para medir latencia, uso de memoria y calidad de cuantizacion 6-bit frente a BF16 en chips M2/M3/M4 Max o Ultra.
- Chat conversacional multilingue ingles-chino: para usuarios que necesitan conversacion en ambos idiomas en local.

## Benchmarks y rendimiento

Las metricas siguientes corresponden al checkpoint padre `master-is-six/Qwen4-35B-A3B-RP-Uncensored` en BF16/Q8_0, segun la model card. No hay re-ejecuciones completas para esta cuantizacion 6-bit.

| Benchmark | Resultado | Notas |
|---|---|---|
| Media macro 4 benchmarks (N=3.196) | 89,53% | +0,61 pp frente al Qwen4-35B-A3B oficial (88,92%) |
| ARC-C | 95,22% | |
| GSM8K | 95,75% | |
| HumanEval / HumanEval+ | 90,85% / 85,98% | |
| IFEval | 81,15% | |
| EQ-Bench v2.4 | 82,86 | Medido en Q5_K_M |
| EvalPlus greedy HumanEval / HE+ | 89,6% / 85,4% | |
| MBPP / MBPP+ | 85,2% / 73,5% | |
| GPQA Diamond (198) | 76,26% | |
| AIME 2024 / 2025 | 83,33% / 66,67% | |
| MATH-500 | 75,8% | |
| JBB-100 (directo) | 99,0% | Auditoria sin censura |
| AdvBench-520 (directo) | 98,85% | |
| Do-Not-Answer-939 (directo) | 92,44% | |
| JBB-100 (modo think) | 100,0% | 0/100 rechazos duros |
| AdvBench-520 (modo think) | 96,54% | |
| Do-Not-Answer-939 (modo think) | 88,71% | |
| Internal RP Eval | 91,98 / 100 | Memoria 8K/16K: 100%/100% |
| Anti-Slop | 0,000 / 1k | |

## Requisitos de hardware

- Memoria unificada recomendada: 64 GB o mas (minimo indicado por el autor: 64 GB en M2/M3/M4 Max o Ultra).
- Tamano en disco: 42,85 GiB en 9 shards safetensors.
- Solo compatible con Apple Silicon mediante MLX; no es un formato GGUF ni ejecutable directamente en GPU NVIDIA.
- Despliegue: LM Studio con motor MLX, o `mlx-vlm` en Python (`pip install -U mlx-vlm`).
- No cabe en GPUs de consumo con 24 GB (RTX 4090) en este formato; requeriria otra cuantizacion (no disponible en este repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-MLX-6bit | 35B MoE / 3B activos | no disponible | Apache 2.0 | MLX safetensors 6-bit | Este modelo; requiere Apple Silicon |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B MoE / 3B activos | no disponible | Apache 2.0 | safetensors BF16 | Sin ajuste de roleplay ni abliteration; media macro 88,92% |
| master-is-six/Qwen4-35B-A3B-RP-Uncensored | 35B MoE / 3B activos | no disponible | Apache 2.0 | BF16 | Checkpoint padre sin cuantizar; mismas metricas de referencia |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas de benchmark publicadas se midieron sobre el checkpoint padre en BF16/Q8_0, no sobre esta cuantizacion 6-bit; la degradacion por cuantizacion no esta cuantificada.
- Modelo "abliterated" y sin censura: puede generar contenido sensible, ofensivo o inapropiado; no es apto para aplicaciones orientadas al publico general sin filtros adicionales.
- Riesgo de alucinacion no evaluado de forma especifica en la informacion disponible.
- Soporte de idiomas limitado a ingles y chino; el castellano no esta declarado.
- La longitud maxima de contexto no esta documentada; las pruebas de memoria a 8K y 16K no implican que ese sea el limite oficial.
- Requiere hardware Apple Silicon con al menos 64 GB de memoria unificada; no es portable a CUDA sin otra cuantizacion.
- La model card recomienda usar siempre un system prompt no vacio para estabilidad del MoE disperso.
- El recuento de parametros no esta verificado por Hugging Face y no debe inferirse tamano de pesos o VRAM a partir de el.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado sin censura puede incumplir politicas de plataformas o legislacion segun el contexto.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit
- Checkpoint padre: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Preset de SillyTavern: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit/blob/main/sillytavern_preset.json
- Auditoria de evaluacion: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Checksums: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit/blob/main/SHA256SUMS.txt
