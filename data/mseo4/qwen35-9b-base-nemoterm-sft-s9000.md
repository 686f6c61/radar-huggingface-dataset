# mseo4/qwen35-9b-base-nemoterm-sft-s9000

## Resumen

`mseo4/qwen35-9b-base-nemoterm-sft-s9000` es un fine-tuning por supervisión completa (SFT) del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mseo4 en el Hub de Hugging Face. Corresponde al paso 9000 de un entrenamiento planificado a 10 épocas sobre el dataset nvidia/Nemotron-Terminal-Corpus (licencia CC-BY-4.0), orientado a tareas de terminal, línea de comandos y entornos de tipo agente.

El modelo tiene 9.409.813.744 parámetros almacenados en pesos safetensors y emplea la arquitectura híbrida de Qwen3.5, que combina capas Gated DeltaNet (atención lineal) con capas de atención estándar. El entrenamiento se realizó con ventana de 65.536 tokens y conserva las etiquetas think en cada turno del asistente, por lo que está pensado para razonamiento multi-turno en entornos de terminal.

Es relevante porque representa un punto de control intermedio (paso 9000 de 28.580 planificados) de un receta reproducible sobre un corpus específico de terminal, útil para investigadores que quieran evaluar el efecto del SFT prolongado sobre Qwen3.5-9B-Base en tareas de shell y agentes de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (24 capas Gated DeltaNet + capas de atención estándar) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | 65.536 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, con 48 tensores de las capas Gated DeltaNet en fp32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 18,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-9B-Base: un transformer híbrido con 24 capas Gated DeltaNet (atención lineal) y capas de atención estándar. Los pesos se fusionaron desde los shards FSDP en fp32 a bf16, salvo 48 tensores que el modelo base también almacena en F32 (`linear_attn.A_log` y `linear_attn.norm.weight` de las 24 capas Gated DeltaNet), que se mantienen en F32. La cabecera MTP no está incluida (`text_config.mtp_num_hidden_layers = 0`) y la configuración no fija `attn_implementation`.

El entrenamiento es un SFT completo sobre nvidia/Nemotron-Terminal-Corpus (CC-BY-4.0), construido como `mseo3/nemotron-terminal-sft-qwen35-le64k`: 365.856 filas multi-turno, 6,45 mil millones de tokens, secuencias de hasta 65.536 tokens, conservando las etiquetas think en cada turno del asistente (tokenizer `sfttok-preserve`). La receta usa `verl sft_trainer_ray` (configuración `mopdRL nemoterm-q35`), 10 épocas planificadas (28.580 pasos), batch 128, learning rate 2e-5 coseno con ratio mínimo 0,1, warmup 100, weight decay 0,01, grad clip 1,0, batch dinámico de 65.536 tokens por GPU y gradient checkpointing. Los pasos 1-5000 se ejecutaron en 4x H200 (FSDP, DP4) con Liger RMSNorm/SwiGLU, FlashAttention-3 y cross-entropy fusionada de verl en Triton; desde el paso 5001, en 4x B200 (FSDP, DP4) con FlashAttention-2, Liger RMSNorm/SwiGLU y cross-entropy estándar, reanudando con optimizador, scheduler y orden de datos del paso 5000.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de hasta 65.536 tokens.
- Especialización en tareas de terminal y línea de comandos, derivada del corpus Nemotron-Terminal.
- Conserva las etiquetas think en los turnos del asistente, lo que permite modo de razonamiento explícito.
- Capacidad potencial de tool calling y flujos agente multi-paso (no verificada en la información disponible).
- Capacidades multilingües: no disponibles en los metadatos.
- Visión o audio: no disponibles en los metadatos.

## Casos de uso

- Asistencia en terminal: el modelo puede resolver tareas de shell, depuración de comandos y manipulación de ficheros gracias al SFT sobre Nemotron-Terminal-Corpus.
- Agentes de automatización de operaciones: la ventana de 65.536 tokens permite mantener el historial de comandos y salidas de una sesión larga.
- Generación de scripts de shell: adecuado para producir bash, zsh u otros scripts a partir de descripciones en lenguaje natural.
- Evaluación comparativa de receta de SFT: este punto de control intermedio (paso 9000) permite estudiar el efecto de las épocas en el rendimiento antes de la convergencia.
- Integración como base para RL posterior: al ser un SFT sobre base, sirve como punto de partida para RLHF/DPO específicos de dominio terminal.
- Razonamiento con etiquetas think: útil en pipelines que requieren trazas de razonamiento separables del output final en cada turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; por tamaño (9,4B parámetros) en bf16 se estiman ~18,8 GB de pesos, más KV cache y activaciones.
- GPU recomendadas: según la receta de entrenamiento, 4x H200 y 4x B200 en FSDP; para inferencia, GPUs con al menos ~24-40 GB de VRAM (p. ej. A100 40/80 GB, H100).
- Consumer GPU: no disponible confirmado; con cuantización en 4 bits podría caber en RTX 4090 (24 GB) de forma ajustada, pero no hay datos publicados.
- Opciones de despliegue: no se especifican en la información; como pesos safetensors en bf16 es compatible con vLLM y TGI siempre que soporten la arquitectura Qwen3.5, y potencialmente llama.cpp si existe conversión GGUF (no indicada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni comparativas publicadas para este punto de control. Como referencia estructural, el modelo base Qwen/Qwen3.5-9B-Base comparte arquitectura, parámetros y licencia apache-2.0 con esta versión, diferenciándose solo por el SFT adicional sobre Nemotron-Terminal-Corpus. Otras alternativas comparables (mismos parámetros o tarea de terminal) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es un punto de control intermedio (paso 9000 de 28.580 planificados), por lo que no representa el estado final de la receta.
- No hay benchmarks publicados que respalden el rendimiento; la calidad efectiva está sin verificar.
- La ausencia de cabecera MTP (`mtp_num_hidden_layers = 0`) puede limitar funciones avanzadas del base, como decodificación especulativa con MTP.
- El corpus de entrenamiento es específico de terminal, lo que puede degradar el rendimiento generalista respecto al base si se usa fuera de dominio.
- La configuración no fija `attn_implementation`, lo que puede requerir ajuste manual en motores de inferencia.
- Riesgo de alucinación inherente a modelos de 9B; no se dispone de evaluaciones al respecto.
- Licencia apache-2.0 permite uso comercial, aunque el corpus fuente (CC-BY-4.0) debe citarse si se redistribuye.
- Sesgos, idiomas soportados y limitaciones idiomáticas no están documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mseo4/qwen35-9b-base-nemoterm-sft-s9000
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Dataset usado: nvidia/Nemotron-Terminal-Corpus (CC-BY-4.0)
- Overlay de tokenizer/plantilla: mseo3/qwen35-9b-base-opd-overlay
- Dataset de SFT construido: mseo3/nemotron-terminal-sft-qwen35-le64k
- Configuración de entrenamiento: mopdRL nemoterm-q35 (verl `sft_trainer_ray`)
