# meatlo4f/Jima-27B

## Resumen

Jima-27B es una cuantización de 2 bits del modelo Qwen3.8-27B, publicada por el usuario meatlo4f en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una adaptación del archivo de turboderp (Qwen3.8-27B-exl3 en revisión 2.00bpw) en la que el único cambio respecto al original es la compresión de la tabla de embeddings a int8, reduciendo el tamaño en disco de 10,04 GiB a 8,86 GiB. El resto de tensores se copia byte a byte, sin recuantizar.

El objetivo es hacer viable un modelo de 27B en Macs con Apple Silicon y memoria limitada, particularmente equipos de 16 GB. La cuantización EXL3 de 2 bits es obra de turboderp; el autor solo añade la compresión de embeddings (248.320 × 5.120, de 2,37 GiB en 16 bits a códigos int8 con una escala de 16 bits por fila, error relativo del 0,9 %).

El modelo requiere un fork propio de MLXL3 (no carga en la versión estándar) y está pensado exclusivamente para inferencia en Apple Silicon con macOS 26.2 o superior. Su relevancia radica en demostrar que un modelo denso de 27B puede ejecutarse en hardware de consumo con pérdida mínima de calidad medida en tareas de código y agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag qwen3_5) |
| Parámetros totales | 5.389.631.216 (según safetensors; el nombre comercial indica 27B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 64.000 tokens medidos; servidor configurable (ejemplo con 16.384) |
| Tipos de cuantización | EXL3 a 2,00 bits por peso; embeddings en int8 con escala de 16 bits por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 / MLXL3) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5. No incorpora mezcla de expertos, por lo que no hay expertos que podar: la adaptación de meatlo4f se limita a la tabla de embeddings. La cuantización EXL3 a 2,00 bpw proviene íntegramente de turboderp y se mantiene sin modificar; el autor copia el resto de tensores byte a byte para preservar el comportamiento del archivo original.

No se dispone de información sobre el entrenamiento original de Qwen3.8-27B (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. La innovación técnica destacable de esta ficha es la compresión de embeddings a int8 con escala por fila (error relativo del 0,9 %), que ahorra 1,18 GiB sin afectar a la perplejidad (6,533 frente a 6,534 en WikiText-2). El modelo emplea etiquetas think y un parámetro `reasoning_effort` con niveles none, low, medium y xhigh.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort`.
- Generación de código: 153/164 en HumanEval en modo greedy con esfuerzo por defecto.
- Razonamiento matemático y resolución de problemas multi-paso.
- Uso de herramientas y agentes: 144/168 tareas en AppWorld test_normal (85,7 %) con agente ReAct de código.
- Recuperación de código plantado y copia exacta de código en contextos de 32k y 64k tokens (64/64 y 16/16 respectivamente).
- Conversación multi-turno con contexto largo (hasta 64.000 tokens medidos).
- Compatibilidad con API OpenAI a través del servidor mlxl3-rs (chat completions).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de código en local para desarrolladores con Mac de 16 GB: el modelo cabe en 8,10 GiB tras la carga y mantiene 153/164 en HumanEval, lo que permite autocompletado y revisión de código sin conexión.
- Agentes autónomos en Apple Silicon: con 85,7 % en AppWorld test_normal, puede ejecutar tareas de automatización de escritorio y flujos multi-paso usando el servidor compatible con OpenAI.
- Análisis de repositorios grandes: la ventana de hasta 64k tokens y la copia exacta de código a 32k y 64k permiten razonar sobre múltiples archivos en una sola pasada.
- Prototipado de asistentes conversacionales: el servidor mlxl3-rs expone `/v1/chat/completions`, lo que facilita integrar el modelo en aplicaciones existentes que ya usan la API de OpenAI.
- Evaluación de cuantizaciones extremas: sirve como referencia para estudiar el impacto de 2 bits en tareas reales frente a modelos de precisión completa (Qwen3.6-35B-A3B obtuvo 123 en AppWorld bajo las mismas condiciones).
- Inferencia en entornos con memoria restringida: con 12,5 GiB disponibles simula un Mac de 16 GB con 3,0 GiB de margen a 8.000 tokens de prompt, adecuado para estaciones de trabajo modestas.
- Investigación sobre compresión de embeddings: el script `embed_q8.py` del repositorio trellis-fit permite reproducir y estudiar la técnica de cuantización int8 de la tabla de embeddings.

## Benchmarks y rendimiento

Mediciones del autor en Apple M5 Max (128 GB), comparando el archivo original de turboderp (2,00 bpw) con este:

| Medida | Original 2,00 bpw | Este archivo |
|---|---|---|
| Tamaño en disco | 10,04 GiB | 8,86 GiB |
| Memoria tras carga | 9,24 GiB | 8,10 GiB |
| Memoria pico a 8.086 / 33.874 tokens | 11,3 / 13,1 GiB | 10,1 / 12,2 GiB |
| Perplejidad WikiText-2 test | 6,533 | 6,534 |
| Velocidad de decodificación / lectura de prompt | 25 / 700 tok/s | 25 / 690 tok/s |
| HumanEval (164), greedy | 154 | 153 |
| MMLU muestra (150) | 126 | 124 |
| Recuperación de código plantado a 32k y 64k (64) | 64 | 64 |
| Copia exacta de código a 32k y 64k (16) | 16 | 16 |
| AppWorld test_normal (168 tareas) | 145 (86,3 %) | 144 (85,7 %) |

Condiciones de AppWorld: commit 42b5bcf, agente ReAct de código estándar, temperatura 1,0, top-k 20, esfuerzo de razonamiento medium, pensamiento previo conservado, límite de respuesta de 24.576 tokens, una ejecución sin semilla por archivo. Los dos archivos discrepan en 17 tareas (9 a favor de uno, 8 del otro). Bajo las mismas condiciones, Qwen3.6-35B-A3B en precisión completa obtuvo 123.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,10 GiB tras la carga; pico de 10,1 GiB con prompt de 8.086 tokens y 12,2 GiB con 33.874 tokens.
- Hardware objetivo: Apple Silicon (M5 Max validado; M1 a M4 no probados), macOS 26.2 o superior, Rust 1.89 o superior, Python 3.12.
- Cabe en Mac de 16 GB: en simulación con 12,5 GiB disponibles, 3,0 GiB de margen a 8.000 tokens y 1,1 GiB de margen con 0,45 GiB de swap a 35.000 tokens.
- No está pensado para GPU NVIDIA: requiere el fork de MLXL3 con backend MLX.
- Despliegue: compilar `mlxl3-rs` desde el fork de EnriqueGalindo/mlxl3; servidor compatible con OpenAI en el puerto configurado.
- Variable obligatoria `MLXL3_ALLOCATOR_CACHE_MIB=512`: sin ella, la memoria crece a 22,5 GiB con prompt de 8.000 tokens y 102 GiB con 34.000 tokens en una máquina de 128 GB.
- Latencia y throughput: 25 tok/s de decodificación y 690 tok/s de lectura de prompt en M5 Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jima-27B | 5.389.631.216 (nominal 27B) | hasta 64k medidos | EXL3 2,00 bpw + embeddings int8 | Apache 2.0 | Hugging Face, requiere fork MLXL3 |
| Qwen3.8-27B-exl3 (turboderp) | mismo modelo base | hasta 64k | EXL3 2,00 bpw | Apache 2.0 | Hugging Face, MLXL3 estándar |
| Kintsugi-27B (CaryPalmer) | mismo modelo base | no disponible | ~2 bits | no disponible | Hugging Face, 38 tok/s en Mac (76 con decodificación especulativa) |
| Qwen3.6-35B-A3B (precisión completa) | MoE, 35B nominales | no disponible | bf16 | no disponible | Hugging Face, 123 en AppWorld |

## Limitaciones y advertencias

- No se ha ejecutado en un Mac real de 16 GB ni en chips M1 a M4; la simulación no reproduce el límite de memoria GPU, el chip ni el disco de un equipo más pequeño.
- No hay medición de KL ni de acuerdo top-1 frente a precisión completa: el autor no descargó el modelo bf16.
- Una sola ejecución sin semilla de AppWorld por archivo, con muestreo top-k únicamente; no está emparejado con cifras de terceros.
- Más lento que Kintsugi-27B en Mac: 25 tok/s frente a 38 tok/s (76 con decodificación especulativa).
- No carga en MLXL3 estándar ni se espera que cargue en exllamav3 (no probado): requiere el fork con el loader de embeddings int8.
- El servidor rechaza `top_p`, `min_p` y `seed`; solo acepta `temperature`, `top_k`, `repetition_penalty`, `reasoning_effort` y `chat_template_kwargs`.
- El template de chat usa `xhigh` por defecto, lo que genera pensamiento mucho más largo; se recomienda `reasoning_effort: medium`.
- Si el cliente no reenvía el pensamiento de turnos anteriores, debe configurarse `preserve_thinking: false` para evitar bloques de pensamiento vacíos.
- Idiomas soportados no documentados.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del fork MLXL3 y de hardware Apple Silicon limita el despliegue en producción fuera de ese ecosistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meatlo4f/Jima-27B
- Modelo base cuantizado: https://huggingface.co/turboderp/Qwen3.8-27B-exl3
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Inspiración (Kintsugi-27B): https://huggingface.co/CaryPalmer/Kintsugi-27B
- Modelo relacionado (Jima-35B): https://huggingface.co/meatlo4f/Jima-35B
- Repositorio de scripts y cuaderno de laboratorio: https://github.com/EnriqueGalindo/trellis-fit
- Fork de MLXL3: https://github.com/EnriqueGalindo/mlxl3
