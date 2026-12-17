# jayyun98/Looped-Qwen4-35B-A3B-MLX

## Resumen

Looped-Qwen4-35B-A3B-MLX es un adaptador experimental de tipo "looped transformer" sobre el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario jayyun98 en Hugging Face. Su innovación principal es que repite el bloque de capas 12 a 27 dos veces compartiendo los mismos pesos (depth recurrente), lo que incrementa la profundidad efectiva de la red sin añadir parámetros nuevos. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), no el modelo completo.

El paquete está orientado a Apple Silicon mediante la librería MLX y se distribuye con licencia Apache 2.0. El autor reporta resultados propios en tareas de código, instrucciones y planificación comparando distintas variantes del adaptador (Trained T2, Cold T2, Titus T3, etc.) sobre un equipo Apple M5 Pro con 64 GiB de memoria unificada. Es un proyecto de investigación, con 0 descargas y 2 likes en el momento de la consulta, sin resultados de benchmarks publicados fuera del propio repositorio.

La relevancia radica en explorar técnicas de profundidad recurrente sobre un modelo MoE de 35B parámetros totales y 3B activos, y en ofrecer variantes de despliegue para MLX, GGUF, FP8 y BF16, aunque ninguna de ellas cuenta con validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con profundidad recurrente (capas 12-27 repetidas dos veces con pesos compartidos) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B; el adaptador añade pesos de bajo rango) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (variante principal), 8-bit MLX, FP8, BF16, GGUF (17,43 GB MaxQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), GGUF, FP8, BF16 |

## Arquitectura y entrenamiento

El adaptador implementa una técnica de "looped transformer" o profundidad recurrente: las capas 12 a 27 del modelo base se ejecutan dos veces compartiendo los mismos pesos, de modo que la red efectiva tiene más capas de las que tiene el modelo original sin aumentar el número de parámetros. El autor indica que se requiere un runner específico que aplique el bucle; el ejemplo genérico `mlx_lm.load` de la interfaz de Hugging Face no lo aplica.

El repositorio incluye varias variantes de adaptador: Trained T2 (entrenado), Cold T2 (superposición original configurable), Complete Answer T2 y Contrast T2, entre otras. El autor menciona 32 releases en total y una comparativa entre ellos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica la naturaleza exacta del ajuste (LoRA, adaptador completo u otra) más allá de la etiqueta `base_model_relation: adapter`.

## Capacidades

- Generación de texto en el modelo base Qwen4-35B-A3B.
- Razonamiento y resolución de problemas de código: el autor reporta 16/24 en tareas de Python de competición y 31/32 en HumanEvalFix con la variante Trained T2.
- Seguimiento de instrucciones: 19/40 en IFEval estricto con Trained T2.
- Selección de herramientas (tool calling): 13/16 en BFCL v3.
- Planificación de estados: 5/6 en un panel de planificación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento o razonamiento extendido: no disponible explícitamente, aunque el autor menciona que el bucle nativo de Strata "repite durante el thinking".
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Generación y reparación de código Python en local sobre Apple Silicon: el adaptador Trained T2 en 4-bit MLX resuelve 31/32 tareas de HumanEvalFix con 3.101 tokens generados, lo que lo hace adecuado para asistentes de programación en un Mac con memoria unificada.
- Atención al cliente automatizada: el modelo base Qwen4-35B-A3B puede gestionar conversaciones multi-turno, aunque la longitud de contexto no está documentada y debe verificarse antes de producción.
- Agentes con selección de herramientas: el resultado de 13/16 en BFCL v3 sugiere viabilidad para pipelines de function calling, siempre que se use el runner correcto que aplique el bucle.
- Planificación de tareas multi-paso: el panel de planificación de estados (5/6) indica capacidad para descomponer problemas, útil en asistentes de automatización.
- Investigación sobre arquitecturas recurrentes: el repositorio permite reproducir experimentos de profundidad recurrente sobre un MoE de 35B, con variantes comparadas por el autor.
- Despliegue en CPU mediante GGUF: la variante GGUF de 17,43 GB permite chat local en equipos sin GPU, con el adaptador de CPU entrenado incluido.
- Evaluación comparativa de adaptadores: el autor publica 32 releases y comparativas que pueden servir de base para estudios de ablación sobre profundidad recurrente.

## Benchmarks y rendimiento

Resultados reportados por el autor en ejecuciones emparejadas en 4-bit MLX (Trained T2 frente a Titus v2.2 T3), con límite de 1.024 tokens en las tareas de Python:

| Workload | Trained T2 | Titus v2.2 T3 |
|---|---:|---:|
| Contest Python | 16/24 · 9.872 tokens | 11/24 · 14.839 tokens |
| HumanEvalFix Python | 31/32 · 3.101 tokens | 28/32 · 3.578 tokens |
| IFEval strict | 19/40 · 12.478 tokens | 22/40 · 13.237 tokens |
| BFCL v3 tool selection | 13/16 · 2.535 tokens | 13/16 · 2.472 tokens |
| State planning | 5/6 · 4.431 tokens | 6/6 · 4.652 tokens |

En las tareas de competición que ambos modelos resolvieron, Trained T2 empleó 948 tokens visibles frente a 2.935 de Titus T3. Titus lideró IFEval estricto y el panel de planificación de seis casos; Trained T2 lideró un panel separado de planificación de 24 casos. No se han publicado resultados de benchmarks independientes fuera del propio repositorio.

## Requisitos de hardware

- Memoria unificada: el autor probó con un Apple M5 Pro con 64 GiB de memoria unificada y un modelo base de texto de 31,26 GB.
- Variante 4-bit MLX: requiere Apple Silicon con memoria unificada suficiente para el modelo base más el adaptador.
- Variante GGUF: 17,43 GB (MaxQ), apta para CPU.
- Variantes FP8 y BF16: orientadas a GPU NVIDIA, aunque no se detallan requisitos de VRAM.
- Opciones de despliegue: MLX (librería principal), GGUF para CPU y chat en navegador, oMLX, Strata (GGUF de escritorio), y runners específicos que apliquen el bucle.
- Latencia y throughput: no disponibles. El autor menciona que la variante Auto de rapid-mlx promedió 2,21 pasadas de decodificación por token en 12 peticiones, pero no ofrece cifras de velocidad absolutas.
- No se documentan requisitos para A100, H100 ni RTX 4090 en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-MLX (Trained T2) | 35B totales / 3B activos | no disponible | 16/24 Contest Python, 31/32 HumanEvalFix, 19/40 IFEval | Apache 2.0 | Hugging Face (0 descargas) |
| Titus v2.2 plain T3 | 35B / 3B | no disponible | 11/24 Contest Python, 28/32 HumanEvalFix, 22/40 IFEval | no disponible | Hugging Face (sliderforthewin) |
| rapid-mlx Adaptive-Looped 4-bit | 35B / 3B | no disponible | 6/8 en pantalla de desarrollo; 2,21 pasadas por token | no disponible | Hugging Face (rapid-mlx) |
| Loop4-HC v3.0 | 35B / 3B | no disponible | 8/12 en casos de desarrollo; menos tokens en subconjunto de herramientas | no disponible | Hugging Face (0xBakeer) |
| Filmier-Qwen4-35B-A3B-Looped | 35B / 3B | no disponible | 3/4 en pantalla compartida; 4/4 en reparación Python | no disponible | Hugging Face (ModelsLab) |

Todas las variantes derivan del mismo modelo base Qwen4-35B-A3B y comparten arquitectura MoE con profundidad recurrente; las diferencias están en el adaptador entrenado y el formato de despliegue.

## Limitaciones y advertencias

- Proyecto experimental con 0 descargas y 2 likes: no hay validación independiente de los resultados reportados por el autor.
- Los benchmarks provienen exclusivamente del propio repositorio y de paneles pequeños (6 a 40 casos), por lo que la significancia estadística es limitada.
- El adaptador no funciona con el cargador genérico `mlx_lm.load`; requiere runners específicos que apliquen el bucle, lo que complica la integración en producción.
- La longitud de contexto y los idiomas soportados no están documentados.
- El repositorio solo contiene el adaptador (0,1 GB); es imprescindible descargar el modelo base Qwen/Qwen4-35B-A3B por separado.
- Riesgo de alucinación no cuantificado; no hay datos de sesgos conocidos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación independiente y el carácter experimental desaconsejan su uso en producción sin validación propia.
- Algunas variantes (Stage2) requieren la tabla n-gram omitida del modelo base, según el autor.
- El autor advierte que la variante nativa de Strata repite durante el modo de pensamiento, lo que puede afectar a la latencia.

## Enlaces

- Repositorio principal: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX
- Variante GGUF: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-GGUF
- Variante 8-bit MLX: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX-8bit
- Variante FP8 NVIDIA: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-FP8
- Variante BF16 NVIDIA: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-BF16
- Colección de releases: https://huggingface.co/collections/jayyun98/looped-qwen4-35b-a3b-6b1b2aac0967d060769816f8
- Titus v2.2 T3: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B/tree/1574631bdf25566d969a65292cc41234da4228c8
- rapid-mlx 4-bit: https://huggingface.co/rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX/tree/94b68597b3085984977f986cbcf6bb1167dbe59b
- Loop4-HC v3.0: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B/tree/4799cbc439b405d1bed9a0762da4fbe05c8da6c2
- Filmier: https://huggingface.co/ModelsLab/Filmier-Qwen4-35B-A3B-Looped/tree/4d84724247e2fe51e52bef2375a958ea2e32c4a0
- Pi T4: https://huggingface.co/xdannys9/Qwen4-35B-A3B-looped-pi-adapted/tree/c6b9c63ae9daff0bae407b4c8ded40632e9c4029
- Arrosam oMLX: https://huggingface.co/Arrosam/Looped-Qwen4-35B-A3B-oQ6e-mtp-max-context/tree/d12e017f6494bf56e842561b3486f2884565ac08
- Strata (GGUF de escritorio): https://github.com/Niko1221/Strata/releases/tag/v0.2.28
- Stage2: https://huggingface.co/jayasuryajsk/Looped-Qwen4-35B-A3B-Stage2/tree/98cc85d779fc877e4511f83cea1ef20167591c13
