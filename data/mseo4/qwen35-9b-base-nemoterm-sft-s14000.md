# mseo4/qwen35-9b-base-nemoterm-sft-s14000

## Resumen

`qwen35-9b-base-nemoterm-sft-s14000` es un ajuste fino (SFT) completo del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mseo4. Corresponde al paso 14.000 de un entrenamiento planificado de 10 épocas (28.580 pasos) sobre el corpus Nemotron-Terminal-Corpus de NVIDIA, orientado a tareas de terminal, agentes y razonamiento multiturno. El modelo conserva las etiquetas think en cada turno del asistente durante el entrenamiento, por lo que está especializado en generar trazas de razonamiento intercaladas con la respuesta.

Con 9.409.813.744 parámetros en pesos completos (aproximadamente 9,4 mil millones) y una longitud máxima de entrenamiento de 65.536 tokens, el modelo se posiciona como un ajuste de contexto largo para uso en agentes de línea de comandos, automatización de sistemas y flujos de trabajo multi-paso. Su licencia Apache 2.0 y el formato safetensors facilitan su integración en pipelines de despliegue estándar.

Es relevante porque demuestra un caso práctico de especialización de un modelo base de 9B sobre un corpus específico de terminal, con detalles completos de receta (verl, FSDP, FlashAttention-3, Liger Kernel) que permiten reproducir o continuar el entrenamiento. El repositorio ocupa 18,8 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 24 capas Gated DeltaNet (atención lineal) y capas de atención estándar, según la configuración de Qwen3.5; el ajuste no modifica la arquitectura del base |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (modelo denso; no es MoE) |
| Longitud de contexto | 65.536 tokens (longitud máxima usada en el entrenamiento) |
| Tipos de cuantizacion | No disponible en la información proporcionada; los pesos se publican en bf16 (con 48 tensores en F32) |
| Idiomas soportados | No disponibles en los metadatos del Hub; heredados del modelo base Qwen/Qwen3.5-9B-Base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, con 48 tensores en F32: `linear_attn.A_log` y `linear_attn.norm.weight` de las 24 capas Gated DeltaNet) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base (commit `@68c46c4b`) y aplica una superposición de tokenizer y plantilla de chat (`mseo3/qwen35-9b-base-opd-overlay @76383896`). La arquitectura del base incluye 24 capas Gated DeltaNet (atención lineal con estado recurrente) combinadas con capas de atención estándar; el ajuste SFT no altera la topología, solo los pesos. Los pesos finales se fusionaron desde los shards FSDP en fp32 a bf16, preservando en F32 los 48 tensores que el base ya almacenaba en precisión simple. La cabeza MTP (multi-token prediction) se eliminó (`text_config.mtp_num_hidden_layers = 0`) y la configuración no fija `attn_implementation`.

El entrenamiento se realizó sobre `mseo3/nemotron-terminal-sft-qwen35-le64k @ac877ee2`, derivado de nvidia/Nemotron-Terminal-Corpus (CC-BY-4.0): 365.856 filas multiturno, 6,45 mil millones de tokens, con secuencias de hasta 65.536 tokens y etiquetas think conservadas en cada turno del asistente. La receta usó `verl sft_trainer_ray` con 10 épocas planificadas (28.580 pasos), batch 128, learning rate 2e-5 con decaimiento coseno (ratio mínimo 0,1), warmup de 100 pasos, weight decay 0,01, grad clip 1,0, batch dinámico de 65.536 tokens por GPU y gradient checkpointing.

La infraestructura de cómputo cambió a mitad del entrenamiento: los pasos 1-5.000 se ejecutaron en 4× H200 con FSDP (DP4), Liger RMSNorm/SwiGLU, FlashAttention-3 y linear-CE fusionada de verl en Triton; desde el paso 5.001 se migró a 4× B200 con FSDP (DP4), FlashAttention-2, Liger RMSNorm/SwiGLU y cross-entropy estándar, reanudando con el estado del optimizador, el planificador y el orden de datos del paso 5.000.

## Capacidades

- Generación de texto y razonamiento multiturno con trazas think intercaladas en cada turno del asistente.
- Especialización en tareas de terminal: comandos de shell, diagnóstico de errores, edición de archivos y flujos de trabajo de sistemas.
- Razonamiento multi-paso y soporte para agentes, gracias al formato multiturno y al contexto de 65.536 tokens.
- Generación y comprensión de código en contextos de línea de comandos.
- Capacidad multilingüe heredada del modelo base Qwen3.5-9B-Base (idiomas concretos no disponibles en los metadatos).
- Contexto largo: hasta 65.536 tokens, adecuado para sesiones de terminal extensas o repositorios completos.
- No se documentan capacidades de visión, audio ni tool calling nativo en la información disponible; el soporte de function calling dependerá de la plantilla de chat superpuesta.

## Casos de uso

- Agentes de terminal autónomos: el modelo puede interpretar el estado de una shell, proponer comandos y corregir errores a lo largo de sesiones largas gracias a su ventana de 65.536 tokens y a su entrenamiento sobre Nemotron-Terminal-Corpus.
- Asistencia en DevOps y administración de sistemas: generación de scripts de bash, diagnóstico de fallos de despliegue y explicación de salidas de herramientas como `systemctl`, `docker` o `kubectl` en un bucle multi-paso.
- Automatización de tareas de CI/CD: interpretación de logs extensos de compilación o tests y propuesta de parches o comandos de remediación, aprovechando el contexto largo para incluir el log completo.
- Agentes de edición de código en línea de comandos: integración en herramientas tipo CLI que requieren que el modelo razone sobre el árbol de ficheros y ejecute secuencias de comandos, algo que el ajuste sobre corpus de terminal favorece.
- Generación de documentación operativa: redacción de runbooks, guías de troubleshooting y explicaciones de comandos complejos a partir de transcripciones de terminal, con trazas de razonamiento auditables.
- Investigación en agentes y RLHF: el checkpoint del paso 14.000 sirve como base para experimentos de SFT adicional, DPO o RL sobre tareas de terminal, dado que la receta está documentada con detalle.
- Evaluación de modelos especializados en terminal: comparación con el base Qwen3.5-9B-Base en benchmarks de agentes de shell para medir el efecto del SFT sobre Nemotron-Terminal-Corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18,8 GB solo para pesos (9,4B × 2 bytes), más la caché KV; con contexto de 65.536 tokens la caché puede añadir varios GB según el batch y la implementación.
- VRAM estimada en cuantización de 8 bits: en torno a 10-12 GB de pesos; en 4 bits, en torno a 6-7 GB de pesos (estimación basada en el número de parámetros, no confirmada por el autor).
- GPU recomendadas: H200, B200 o A100 de 40/80 GB para contexto completo y batches grandes; RTX 4090 (24 GB) viable en bf16 con batches pequeños o en cuantización de 8/4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 o superiores con cuantización; en GPUs de 16 GB (p. ej. RTX 4080) probablemente solo en 4 bits y con contexto reducido.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama (previa conversión a GGUF) para cuantización; el repositorio solo publica safetensors bf16/F32.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor documenta únicamente el cómputo de entrenamiento (4× H200/B200 con FSDP).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| qwen35-9b-base-nemoterm-sft-s14000 (este) | 9,41B | 65.536 | Apache 2.0 | Hugging Face (0 descargas) | No disponible |
| Qwen/Qwen3.5-9B-Base | No disponible en la información | No disponible en la información | Apache 2.0 (según el modelo base declarado) | Hugging Face (modelo base) | No disponible |
| nvidia/Nemotron-Terminal-Corpus | Dataset, no modelo | No aplica | CC-BY-4.0 | Hugging Face | No aplica |

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base en la información proporcionada, por lo que la comparación se limita a la relación de dependencia (este checkpoint es un SFT del base sobre el corpus de terminal) y a la licencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 14.000 de 28.580 planificados): no representa el estado final del entrenamiento y puede mostrar inestabilidad o rendimiento inferior al esperado tras completar las 10 épocas.
- Sesgos conocidos: no documentados por el autor; al heredar el modelo base y añadir un corpus específico de terminal, puede sesgarse hacia respuestas de estilo shell y comandos de Linux.
- Riesgo de alucinación en comandos y APIs: como todo modelo de código, puede inventar flags, rutas o dependencias inexistentes; se recomienda validación en sandbox antes de ejecutar.
- Limitaciones de idioma: no se declaran idiomas soportados; el dominio de entrenamiento es un corpus de terminal mayoritariamente en inglés según la práctica habitual, aunque esto no se especifica.
- Sin cabeza MTP: `mtp_num_hidden_layers = 0` implica que no se puede usar decodificación especulativa basada en MTP nativa del base.
- Configuración sin `attn_implementation` explícita: el consumidor debe elegir la implementación de atención adecuada (FlashAttention-2/3 o SDPA) en su motor de inferencia.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero el corpus fuente (Nemotron-Terminal-Corpus, CC-BY-4.0) impone atribución a NVIDIA si se redistribuyen derivados del corpus.
- Cero descargas y cero "likes": el modelo no ha sido validado por la comunidad; no hay reportes independientes de calidad ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo4/qwen35-9b-base-nemoterm-sft-s14000
- Modelo base: Qwen/Qwen3.5-9B-Base (commit `@68c46c4b`) — https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Overlay de tokenizer y plantilla: mseo3/qwen35-9b-base-opd-overlay (commit `@76383896`) — https://huggingface.co/mseo3/qwen35-9b-base-opd-overlay
- Corpus de entrenamiento: nvidia/Nemotron-Terminal-Corpus — https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
- Dataset SFT intermedio: mseo3/nemotron-terminal-sft-qwen35-le64k (commit `@ac877ee2`) — https://huggingface.co/datasets/mseo3/nemotron-terminal-sft-qwen35-le64k
- Receta de entrenamiento: `verl sft_trainer_ray`, revisión `mopdRL nemoterm-q35 @cb5ee536` (referencia interna del autor; URL no disponible)
