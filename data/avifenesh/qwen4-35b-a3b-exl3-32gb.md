# Avifenesh/Qwen4-35B-A3B-EXL3-32GB

## Resumen

`Avifenesh/Qwen4-35B-A3B-EXL3-32GB` es una cuantizacion EXL3 de 5,45 bits por peso (bpw) del modelo MoE `Qwen/Qwen4-35B-A3B`, publicada por el usuario Avifenesh y optimizada especificamente para ejecutarse integra en una unica GPU de 32 GB (RTX 5090 o RTX PRO 4500 Blackwell) con ExLlamaV3 sin modificaciones. El checkpoint ocupa 25,0 GB en disco y consume 26,013 GiB de VRAM incluyendo una cache KV de 65.536 tokens, dejando 5,83 GiB libres para contexto de 128K, el drafter especulativo MTP y el compositor de escritorio.

El modelo base es un transformer MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token, con 40 capas y una arquitectura que combina capas GatedDeltaNet y QSA. La cuantizacion emplea una escalera 2D por capas sobre los expertos SwiGLU enrutados, manteniendo el backbone denso y la cabeza de salida a 8 bits, y deja la tabla de embeddings PLE (`ng8`, 20,80 GB) residente en RAM del sistema.

Su relevancia radica en que demuestra que un MoE de 35B puede caber en una GPU de consumo de 32 GB con contexto de 64K-128K y decodificacion especulativa, con una perdida de fidelidad medida de 0,01835 nats de KLD medio y 96,81% de acuerdo top-1 frente al modelo BF16 de referencia, superando a checkpoints EXL3 publicos de mayor bitrate en dominios agenticos y estructurados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas GatedDeltaNet y QSA, 40 capas |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | 64K-128K con cache KV; evaluado a 65.536 tokens |
| Tipos de cuantizacion | EXL3 5,45 bpw (escalera 2D SwiGLU); expertos enrutados a 5,0/6,0 bits, capas tempranas L00-L06 a 6,0/6,0, backbone denso y lm_head a 8,0 bits, shared_expert a 8,0 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |
| Tamano del repo | 25,0 GB |
| VRAM en inferencia | 26,013 GiB con cache KV de 64K; 5,83 GiB libres en GPU de 31,84 GiB |
| RAM del sistema requerida | 48-64 GB DDR5 (tabla PLE `ng8` de 20,80 GB residente en CPU) |
| Drafter especulativo | MTP 5-bit (`mtp5.safetensors`) |
| Calibracion | 294.912 tokens limpios multidominio |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` es un transformer de mezcla de expertos con 40 capas que alterna capas GatedDeltaNet (30 capas) y capas QSA (10 capas), con 256 expertos SwiGLU enrutados por capa (10.240 en total) mas un `shared_expert` por capa. El checkpoint cuantizado no ha sido reentrenado: es una cuantizacion post-entrenamiento generada con la herramienta `drinkme` (`--door rtx5090-32g --model qwen4-35b-a3b`) sobre 294.912 tokens de calibracion que combinan texto no aleatorio multidominio y conversaciones Qwen4 disjuntas.

La innovacion tecnica principal es la escalera 2D por capas sobre los expertos SwiGLU enrutados con `MultiLinear-Fused Per-Layer 2D SwiGLU +1 Staircase`: un sondeo de MSE en la capa 12 determino que la configuracion (5,0, 6,0) reduce la distorsion un 42,8% frente a (5,0, 5,0) por solo +0,333 bpw. Las capas L00-L06 usan (6,0, 6,0) y L07-L39 usan (5,0, 6,0), con `down_proj` siempre a K_down = 6,0. Se aplica Schur-Kronecker two-sided `ldlq_2hess`, `SwiGLU-GPTAQ` y un refit de escala `w2` con Hessiano cruzado sobre los 10.240 expertos y los 40 modulos `shared_expert` (K = 8,0), con ponderacion RTAQ 2x sobre tokens de decision. El backbone denso (GatedDeltaNet y QSA), la torre de vision (`model.visual.*`), la tabla PLE `ng8` y el drafter `mtp5` se mantienen a 8 bits o 5 bits segun el caso, y `lm_head` (248.320 x 2048) se cuantiza a K = 8,0 secuencialmente contra los estados ocultos finales tras la capa 39.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de 64K-128K tokens.
- Codigo y tareas de software: el checkpoint obtiene 97,54% de acuerdo top-1 en el dominio `software` (12,6K posiciones evaluadas).
- Razonamiento agentico y multi-paso: 97,18% top-1 en el dominio `agentic` (12,0K posiciones).
- Salidas estructuradas (JSON, formatos tabulares): 97,53% top-1 en el dominio `structured`.
- Capacidad multilingue: 95,61% top-1 en el dominio `multilingual` (8,5K posiciones), aunque la lista de idiomas no esta detallada en la informacion disponible.
- Prosa y generacion abierta: 95,90% top-1 en el dominio `prose`.
- Vision: la torre de vision (`model.visual.*`) se conserva en el checkpoint, aunque no se detallan las tareas visuales soportadas.
- Decodificacion especulativa mediante drafter MTP de 5 bits (`mtp5.safetensors`).
- Compatibilidad con ExLlamaV3 >= 1.7.4 con `support_fused = True` en las 40 capas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en estacion de trabajo local: con 97,54% de acuerdo top-1 en el dominio `software`, el modelo puede autocompletar, explicar y refactorizar codigo en un IDE con 64K-128K de contexto, sin salir de una unica RTX 5090.
- Agentes autonomos locales: el dominio `agentic` obtiene 0,01481 de KLD, mejor que el checkpoint de 6,08 bpw de turboderp; es adecuado para bucles de razonamiento multi-paso con tool calling en entornos de desarrollo.
- Generacion de salidas estructuradas: con 97,53% top-1 en `structured`, sirve para producir JSON validado, extraccion de entidades y transformacion de documentos en pipelines de datos.
- Atencion al cliente automatizada: la ventana de 64K-128K permite conversaciones multi-turno largas con historial extenso, y el drafter MTP reduce la latencia en respuestas cortas.
- Procesamiento multilingue: 95,61% top-1 en el dominio `multilingual` lo hace util para traduccion, resumen y clasificacion en varios idiomas en un unico equipo.
- Investigacion sobre cuantizacion MoE: el checkpoint y la metodologia `drinkme` sirven como referencia reproducible para estudiar escaleras 2D de bits en expertos SwiGLU y su impacto en KLD.
- Despliegue en estaciones de trabajo con GPU Blackwell: al consumir 26,013 GiB con cache de 64K, cabe junto al compositor de escritorio y deja margen para contexto de 128K y el drafter.

## Benchmarks y rendimiento

Evaluacion frente a checkpoints EXL3 publicos sobre 49.749 posiciones de asistente no vistas, cache KV de 64K, referencia BF16 con PPL 1,2763:

| Checkpoint | VRAM (+64K KV) | KLD medio | Top-1 | PPL asst | software KLD / Top-1 | agentic KLD / Top-1 | prose KLD / Top-1 | structured KLD / Top-1 | multilingual KLD / Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Avifenesh/Qwen4-35B-A3B-EXL3-32GB (5,45 bpw) | 26,013 GiB | 0,01835 | 96,81% | 1,2775 | 0,01034 / 97,54% | 0,01481 / 97,18% | 0,02236 / 95,90% | 0,01674 / 97,53% | 0,03221 / 95,61% |
| turboderp/Qwen4-35B-A3B-exl3 (5,13 bpw) | 24,269 GiB | 0,02193 | 96,41% | 1,2798 | 0,01199 / 97,30% | 0,01855 / 96,57% | 0,02734 / 95,47% | 0,01912 / 97,27% | 0,03792 / 95,17% |
| turboderp/Qwen4-35B-A3B-exl3 (6,08 bpw) | 28,019 GiB | 0,01730 | 96,85% | 1,2757 | 0,00888 / 97,56% | 0,01552 / 97,05% | 0,02048 / 96,28% | 0,01720 / 97,73% | 0,02894 / 95,39% |
| Avifenesh/Qwen4-35B-A3B-EXL3-24GB (3,98 bpw) | 20,394 GiB | 0,03504 | 95,54% | 1,2905 | 0,01774 / 96,82% | 0,02727 / 96,06% | 0,04640 / 93,82% | 0,03057 / 96,74% | 0,06296 / 93,76% |

El checkpoint de 5,45 bpw reduce el KLD un 16,33% frente al de 5,13 bpw y captura el 77,3% de la ganancia de KLD entre 5,13 y 6,08 bpw con menos de la mitad del incremento de VRAM. Frente al de 6,08 bpw, gana en `agentic` (-4,56% KLD), `structured` (-2,71% KLD) y top-1 multilingue (95,61% vs 95,39%) ahorrando 2,01 GiB de VRAM. El p99 de KLD es 0,3001.

## Requisitos de hardware

- VRAM estimada: 26,013 GiB con cache KV de 65.536 tokens, incluyendo el drafter MTP; con contexto de 128K se anaden aproximadamente 1,25 GiB de cache KV.
- GPU recomendadas: NVIDIA GeForce RTX 5090 (31,84 GiB) o RTX PRO 4500 Blackwell; el checkpoint se diseno para una unica GPU de 32 GB con tope CUDA de 31,5 GiB.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; no cabe en GPUs de 24 GB sin reducir contexto o usar el checkpoint de 24 GB.
- RAM del sistema: 48-64 GB DDR5 obligatorios, porque la tabla PLE `ng8` de 20,80 GB permanece en CPU (`prefer_cpu = True`, 0 VRAM).
- Opciones de despliegue: ExLlamaV3 >= 1.7.4 con `support_fused = True`; no se mencionan otros runtimes (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponible; se emplea decodificacion especulativa con `mtp5.safetensors` de 5 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD medio / Top-1 | VRAM | Licencia |
|---|---|---|---|---|---|
| Avifenesh/Qwen4-35B-A3B-EXL3-32GB | 35B totales, 3B activos | 64K-128K | 0,01835 / 96,81% | 26,013 GiB | Apache 2.0 |
| turboderp/Qwen4-35B-A3B-exl3 (5,13 bpw) | 35B totales, 3B activos | 64K | 0,02193 / 96,41% | 24,269 GiB | Apache 2.0 (derivada) |
| turboderp/Qwen4-35B-A3B-exl3 (6,08 bpw) | 35B totales, 3B activos | 64K | 0,01730 / 96,85% | 28,019 GiB | Apache 2.0 (derivada) |
| Avifenesh/Qwen4-35B-A3B-EXL3-24GB (3,98 bpw) | 35B totales, 3B activos | no disponible | 0,03504 / 95,54% | 20,394 GiB | Apache 2.0 |

Los cuatro checkpoints derivan del mismo modelo base `Qwen/Qwen4-35B-A3B`; la comparativa mide fidelidad frente a BF16 y consumo de VRAM, no capacidad absoluta.

## Limitaciones y advertencias

- Requiere ExLlamaV3 >= 1.7.4 con `support_fused = True`; no es portable a otros runtimes sin reconversion.
- La tabla PLE `ng8` de 20,80 GB exige 48-64 GB de RAM del sistema; con menos RAM el modelo no carga.
- El checkpoint de 6,08 bpw alcanza 29,59 GiB de pico antes de cargar `mtp6`, cache de 128K o el compositor de escritorio; este de 5,45 bpw deja 5,83 GiB libres, margen ajustado si se anaden procesos graficos.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de seguridad ni de sesgos en la informacion disponible.
- La lista de idiomas soportados no esta detallada; el rendimiento multilingue se evaluo solo con 8,5K posiciones.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base `Qwen/Qwen4-35B-A3B`.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.
- La cuantizacion degrada mas en prosa y multilingue (KLD 0,02236 y 0,03221) que en software y agentico (0,01034 y 0,01481).

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-EXL3-32GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint hermano de 24 GB: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-EXL3-24GB
- Repositorio de cuantizacion `drinkme`: https://github.com/avifenesh/drinkme
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
