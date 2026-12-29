# NateqApp/Nateq-7B-v1-Preview

## Resumen

Nateq-7B-v1-Preview es un checkpoint estático en formato MLX bf16 derivado de `humain-ai/ALLaM-7B-Instruct-preview`, un modelo de 7B parámetros orientado al árabe. Lo publica el usuario NateqApp como destilación del profesor ELR (un modelo con bucle recurrente en profundidad: capas 8–23 compartidas y repetidas k=2 veces) hacia un estudiante Llama estándar de 32 capas, de modo que el resultado pueda ejecutarse en motores convencionales como LM Studio o `mlx_lm` sin necesidad de soporte para bucles recurrentes.

El modelo hereda una ventana de contexto de 65.536 tokens mediante extensión YaRN (factor 16 sobre los 4.096 originales) e incorpora LoRA (r=16, α=32 sobre las proyecciones q/k/v/o/gate/up/down) fusionada en los pesos. Su interés radica en que combina tres elementos poco habituales en un 7B abierto: destilación desde un profesor recurrentemente profundo, contexto largo por YaRN y un objetivo de entrenamiento mixto (KL por chunks más entropía cruzada) que mejora el estudiante frente al modelo base en 7 de los 12 benchmarks evaluados.

Está orientado a generación de texto conversacional en árabe e inglés, con un tamaño de ~14 GB en bf16 y vocabulario de 64.000 tokens. El repositorio se creó el 29 de diciembre de 2026 y, en el momento de la consulta, no registra descargas ni «likes».

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama estándar, 32 capas, dimensión oculta 4096 |
| Parámetros totales | ~7B (tamaño de referencia de la familia 7B; recuento no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (YaRN factor 16; original 4.096; beta_fast=32, beta_slow=1, mscale=1, mscale_all_dim=0) |
| Tipos de cuantización | bf16 en este repositorio; conversión GGUF disponible en `NateqApp/Nateq-7B-v1-Preview-GGUF` |
| Idiomas soportados | Árabe (ar), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bf16); GGUF en repositorio separado |

Otros datos: plantilla de chat estilo Llama-3 (`<s> [INST] ... [/INST]`) embebida en `tokenizer_config.json`; vocabulario de 64.000 tokens; tamaño del repositorio 14,0 GB; librería declarada `mlx`; pipeline `text-generation`.

## Arquitectura y entrenamiento

El modelo es un estudiante Llama estándar de 32 capas (dimensión oculta 4096) destilado a partir de un profesor ELR con profundidad recurrente: capas de entrada 0–7, un bloque compartido 8–23 que se aplica k=2 veces y capas de salida 24–31. El profesor se construyó sobre `humain-ai/ALLaM-7B-Instruct-preview`. El estudiante parte de ese mismo modelo base, al que se le añade un adaptador LoRA (r=16, α=32 sobre q/k/v/o/gate/up/down) que después se fusiona en los pesos, y se exporta como un checkpoint plano para que sea compatible con LM Studio y `mlx_lm`.

El objetivo de entrenamiento combinó KL(profesor‖estudiante) con temperatura T=1 aplicada por chunks, más un término de entropía cruzada con peso 0,3 sobre las etiquetas. Se entrenó durante 550 pasos, con la CE de validación SFT bajando de 1,75 a 1,10. Los ficheros `elr_meta.json` y `fuse_info.json` documentan la procedencia (`static: true`, `lmstudio_ready: true`). Los detalles sobre la composición exacta del dataset de destilación, el número de tokens vistos y si hubo fases de RLHF o DPO no están disponibles en la información proporcionada. La extensión de contexto se aplica mediante YaRN con factor 16 sobre una ventana original de 4.096 tokens.

## Capacidades

- Generación de texto conversacional multi-turno en árabe e inglés, con plantilla estilo Llama-3.
- Razonamiento matemático y resolución de problemas aritméticos a nivel moderado (GSM8K 52,2 % en el checkpoint estático).
- Generación de código en Python y resolución de problemas de programación (HumanEval+ 25,0 %, MBPP+ 37,3 %).
- Seguimiento de instrucciones evaluado con IFEval (56,0 strict / 59,0 loose) e IFBench (18,0 strict / 20,7 loose).
- Ventana de contexto larga de hasta 65.536 tokens mediante YaRN, útil para documentos extensos y conversaciones largas.
- Soporte de modo conversacional integrado por la plantilla de chat; no se documenta soporte explícito de tool calling ni de function calling.
- No se documentan capacidades de visión, audio, ni un modo «thinking» explícito.

## Casos de uso

- Asistencia en árabe para atención al cliente: el modelo mantiene conversaciones multi-turno y, con 65.536 tokens de contexto, puede conservar el historial completo de una sesión larga o adjuntar documentación de referencia sin truncar.
- Resumen y análisis de documentos legales o administrativos en árabe: la ventana YaRN de 64K permite procesar contratos completos o expedientes extensos en una sola pasada.
- Generación de código auxiliar en pipelines internos: con HumanEval+ y MBPP+ superiores al modelo base, es viable como autocompletado y generación de funciones para scripts de automatización, aunque no se recomienda en tareas de ingeniería de software complejas.
- Tutoring educativo de matemáticas en árabe: el rendimiento en GSM8K (52,2 %) lo hace apto para problemas de primaria y secundaria, con supervisión humana en producción.
- Prototipado local en Apple Silicon: al ser un checkpoint MLX ejecutable en LM Studio, sirve para demos y pruebas sin depender de la nube, con la ventaja de que los datos no salen del dispositivo.
- Evaluación y benchmarking de técnicas de destilación: el par (profesor ELR recurrente, estudiante estático) y sus 12 benchmarks publicados lo convierten en punto de partida para experimentos de investigación en destilación con profundidad recurrente.
- Traducción asistida árabe-inglés en documentos técnicos: aunque no se ha evaluado específicamente en tareas de traducción, la exposición bilingüe y el contexto largo lo hacen útil como primera pasada en procesamiento de documentación bilingüe.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificación greedy, temperatura 0, mismos prompts y presupuestos de tokens, ejecutados en MLX sobre M1 Ultra de 128 GB):

| Benchmark | Base (ALLaM-7B-Instruct + YaRN-16) | Static (Nateq-7B v1 Preview) | ELR looped (k=2) |
|---|---|---|---|
| MATH-500 | 11,6 % (58/500) | 15,6 % (78/500) | 9,6 % (48/500) |
| GSM8K | 47,1 % (621/1319) | 52,2 % (688/1319) | 42,3 % (558/1319) |
| AIME 2025 | 0,0 % (0/30) | 0,0 % (0/30) | 0,0 % (0/30) |
| GPQA Diamond | 14,6 % (29/198) | 14,1 % (28/198) | 19,2 % (38/198) |
| HumanEval+ | 12,2 % (20/164) | 25,0 % (41/164) | 18,3 % (30/164) |
| MBPP+ | 17,7 % (67/378) | 37,3 % (141/378) | 22,2 % (84/378) |
| LiveCodeBench (test6) | 1,1 % (2/175) | 3,4 % (6/175) | 2,3 % (4/175) |
| BigCodeBench-Hard | 0,0 % (0/148) | 0,0 % (0/148) | 0,7 % (1/148) |
| IFEval (strict / loose) | 51,6 / 56,8 | 56,0 / 59,0 | 50,3 / 52,9 |
| IFBench (strict / loose) | 16,3 / 20,3 | 18,0 / 20,7 | 17,7 / 21,3 |
| SWE-bench Verified (12-subset) | 0/12 | 0/12 | 0/12 |
| Terminal-Bench 2 (10-subset) | 0/10 | 0/10 | 0/10 |

Notas de los autores: AIME 2025 da 0/30 en los tres modelos. Los resultados de SWE-bench Verified (12 tareas) y Terminal-Bench 2 (10 tareas) provienen de subconjuntos locales de diagnóstico con agente bash de 10 turnos y sin Docker; en SWE-bench los modelos generaron parches en 12/12 tareas pero no pasaron los tests F2P, y no resolvieron ninguna tarea de Terminal-Bench. No son resultados oficiales de los benchmarks. El checkpoint estático supera al base en 7 de 12 benchmarks, empata en 4 y queda ligeramente por debajo solo en GPQA Diamond.

## Requisitos de hardware

- VRAM estimada: ~14 GB en bf16, que es el tamaño del repositorio y de los pesos en ese formato. En cuantizaciones de menor precisión (GGUF Q4/Q8) la huella sería menor, pero el tamaño exacto no está disponible.
- GPU recomendadas: el checkpoint está pensado para Apple Silicon vía MLX; el benchmark se ejecutó en un M1 Ultra de 128 GB. Para GPUs NVIDIA o AMD habría que usar la conversión GGUF de `NateqApp/Nateq-7B-v1-Preview-GGUF` con llama.cpp, Ollama o vLLM.
- Cabida en GPU de consumo: en bf16 (≈14 GB) no cabe cómodamente en tarjetas de 8–12 GB; requiere al menos 16 GB (e.g. RTX 4080/4090) o una versión GGUF cuantizada. El tamaño de las cuantizaciones GGUF no está disponible.
- Opciones de despliegue: LM Studio (motor MLX en Apple Silicon), `mlx_lm` (con `python -m mlx_lm.generate`), y la versión GGUF para llama.cpp, Ollama y LM Studio con motor estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | GSM8K | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Nateq-7B-v1-Preview (Static) | ~7B | 65.536 | 15,6 % | 52,2 % | 25,0 % | Apache 2.0 | MLX bf16 + GGUF |
| ALLaM-7B-Instruct-preview + YaRN-16 (base) | ~7B | 65.536 | 11,6 % | 47,1 % | 12,2 % | Apache 2.0 | HF (modelo base) |
| Nateq ELR looped k=2 | ~7B | 65.536 | 9,6 % | 42,3 % | 18,3 % | Apache 2.0 | HF (`Nateq-7B-v1-Preview-looped`) |

El checkpoint estático mejora al modelo base y al profesor recursivo en matemáticas, código y seguimiento de instrucciones, a costa de perder algo de rendimiento en GPQA Diamond frente al profesor looped. Comparativas frente a modelos de la misma categoría fuera de esta familia (p. ej. otros 7B para árabe) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de 7B: en matemáticas y programación en inglés queda por detrás del rendimiento en árabe, según los propios autores.
- Las tareas de contexto largo multi-paso fuera de la ventana de entrenamiento de 4K–8K son limitadas, a pesar del contexto nominal de 65.536 tokens vía YaRN.
- Riesgo de alucinación inherente a un modelo de 7B destilado; no se han publicado evaluaciones de factibilidad o tasas de alucinación.
- Los resultados de SWE-bench Verified y Terminal-Bench 2 provienen de subconjuntos locales de diagnóstico sin Docker y no son resultados oficiales; no deben citarse como rendimiento de nivel agente.
- Licencia Apache 2.0: permite uso comercial y modificación, pero requiere conservar el aviso de licencia y el de atribución de la distribución original; conviene revisar también las condiciones del modelo base `humain-ai/ALLaM-7B-Instruct-preview`.
- El modelo ELR genuino (looped) no funciona en LM Studio estándar; para reproducir el profesor hay que usar `NateqApp/Nateq-7B-v1-Preview-looped` con `ask_looped.py`.
- En el momento de la consulta el repositorio tiene 0 descargas y 0 «likes»: el modelo está en fase de preview, sin validación comunitaria amplia.
- Sesgos conocidos: no están documentados en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NateqApp/Nateq-7B-v1-Preview
- Repositorio GGUF: https://huggingface.co/NateqApp/Nateq-7B-v1-Preview-GGUF
- Equivalente ELR looped: https://huggingface.co/NateqApp/Nateq-7B-v1-Preview-looped
- Modelo base: https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview
