# Hxwvr/Qwen3.5-9B-Epik-LoRA

## Resumen

Qwen3.5-9B-Epik-LoRA es un adaptador LoRA de tipo QLoRA entrenado por el usuario Hxwvr sobre el modelo base Qwen/Qwen3.5-9B. Se comercializa como "Enhanced Pattern Intelligence Kernel" (EPIK v2) y está orientado a programación de sistemas, salvaguardas en tool calling, precisión en herramientas CLI de seguridad defensiva y un estilo de respuesta en inglés natural. El adaptador se publica en formato PEFT (safetensors) y también como GGUF cuantizado en Q8_0 para su uso con llama.cpp.

El entrenamiento se realizó con Unsloth bajo ROCm 7.2 directamente sobre la versión cuantizada Q4_K_M del modelo base, con rango `r=16`, `lora_alpha` efectivo de 25.6 y objetivos en las capas MLP densas. El repositorio ocupa 0.3 GB e incluye el adaptador y un pack de CLI basado en QwenLM/qwen-code. La propuesta principal es ofrecer un ajuste ligero que quepa en GPUs de 8 GB de VRAM (RX 6600) y mejore tareas de código y ciberseguridad sin reentrenar el modelo completo.

La relevancia actual radica en la combinación de un adaptador pequeño con un modelo base de 9B de la familia Qwen3.5, lo que permite despliegues en hardware de consumo con velocidades declaradas de 51 a 90 tok/s según la GPU. No obstante, la información pública es escasa (0 likes, 121 descargas) y los benchmarks son autoinformados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre transformer denso Qwen3.5-9B; objetivos en capas MLP densas |
| Parametros totales | No disponible (el adaptador LoRA Q8_0 GGUF pesa 67.4 MB; el modelo base Qwen3.5-9B no detalla su conteo en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (LoRA GGUF); el modelo base se usa en Q4_K_M |
| Idiomas soportados | No disponible (la model card menciona "natural plain-English voice") |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT) y GGUF (LoRA Q8_0) |

## Arquitectura y entrenamiento

El adaptador se entrena con Unsloth (`gguf_packed=True`, objetivos MLP densos activados) bajo ROCm 7.2 sobre `Qwen3.5-9B-Q4_K_M.gguf`. La configuración LoRA es `r=16` con `lora_alpha` efectivo de 25.6, lo que da una escala de 1.6. El adaptador resultante en GGUF Q8_0 ocupa 67.4 MB y se aplica en inferencia mediante llama.cpp con `--lora`, sin necesidad de `--lora-scaled` manual.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que el objetivo del ajuste son la programación de sistemas, las salvaguardas de tool calling, la precisión en CLI de seguridad defensiva y la voz en inglés natural. El modelo base Qwen3.5-9B no se describe en detalle (arquitectura interna, atención, contexto) en la información proporcionada.

## Capacidades

- Generación de texto en inglés con estilo natural ("plain-English voice").
- Programación de sistemas y generación de código (el autor reporta 7/7 en tareas de código en su suite).
- Ciberseguridad defensiva y precisión en herramientas CLI (6/6 en la suite del autor).
- Salvaguardas en tool calling y function calling (mencionado como objetivo de entrenamiento).
- Razonamiento en tareas de "grounding" (3/3 en la suite del autor).
- Integración con el CLI QwenLM/qwen-code v0.30.0 incluido como pack.
- Compatibilidad con llama.cpp y AMD Lemonade para inferencia local.
- Soporte de MTP (multi-token prediction) heredado del modelo base GGUF de Unsloth, con tasas de aceptación declaradas del 77-79%.

## Casos de uso

- Asistente de programación de sistemas en local: el adaptador se aplica sobre Qwen3.5-9B-Q4_K_M con llama.cpp y cabe en una GPU de 8 GB (RX 6600), permitiendo autocompletado y generación de código C/ensamblador/scripts sin depender de la nube.
- Auditoría de seguridad defensiva en CLI: el ajuste está orientado a precisión en herramientas como auditd o execve; se usaría como copiloto que interpreta salidas de comandos y propone acciones de remediación.
- Agente con tool calling en pipelines internos: las salvaguardas de function calling permiten integrar el modelo en flujos donde debe invocar herramientas de forma controlada y evitar llamadas mal formadas.
- Despliegue en estaciones de trabajo con GPU AMD: al entrenarse y probarse bajo ROCm y Vulkan, es adecuado para entornos Linux con GPUs Radeon donde no hay CUDA.
- Integración en Qwen Code CLI: el pack incluye qwen-code v0.30.0, por lo que puede usarse como backend local de un asistente de terminal para tareas de código y diagnóstico.
- Prototipado rápido de asistentes técnicos en inglés: el estilo de voz natural y el tamaño reducido permiten iterar prompts y evaluar respuestas en hardware de consumo antes de pasar a modelos mayores.
- Evaluación de adaptadores LoRA en producción: sirve como caso de estudio de cómo aplicar un LoRA Q8_0 sobre un GGUF Q4_K_M sin reentrenar el modelo base.

## Benchmarks y rendimiento

Los únicos datos disponibles son los autoinformados por el autor en la model card:

| Hardware y backend | Suite 5 pilares (16 tareas) | Voice Gate (8 checks) | Velocidad y aceptación MTP |
|---|---|---|---|
| AMD RX 6600 (8 GB, Lemonade Vulkan) | 16/16 PASS (7/7 código, 6/6 ciber, 3/3 grounding) | 8/8 PASS | 51.2 tok/s (60.8 tok/s interactivo, 77.0%-79% MTP) |
| AMD RX 9060 XT (16 GB, Vulkan :8009) | 16/16 PASS (7/7 código, 6/6 ciber, 3/3 grounding) | 8/8 PASS (scale=0.80 / alpha=25.6 Run 1) | 90.2 tok/s (77.4% MTP, 6,265 MiB VRAM) |

Notas del autor: en la RX 6600, la ejecución 1 obtuvo 15/16 (fallo en `C4_auditd_execve`) y la ejecución 2, 16/16. Con `alpha=25.6` en `:8009`, la ejecución 1 dio 8/8 en voz y 14/16 en los 5 pilares; la ejecución 2 dio 16/16 en los 5 pilares y 7/8 en voz (`V4` std 2.99 frente a 3.00). Con `--lora-scaled :0.80` idéntico se obtuvo 16/16 y 8/8 (90.4 tok/s, 78.1% MTP).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el adaptador está pensado para GPUs de 8 GB de VRAM; en la RX 9060 XT (16 GB) el consumo medido es de 6,265 MiB con el modelo base en Q4_K_M.
- GPU recomendadas: AMD RX 6600 (8 GB) y RX 9060 XT (16 GB), ambas con Vulkan/ROCm. No se aportan datos para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, según el autor, en GPUs AMD de 8 GB o más.
- Opciones de despliegue: llama.cpp con `--lora Qwen3.5-9B-Epik-v2-LoRA-Q8_0.gguf` sobre `Qwen3.5-9B-Q4_K_M.gguf` (edición MTP); AMD Lemonade mediante `checkpoints.main` + `checkpoints.lora` en `user_models.json` o `lemonade import`.
- Latencia y throughput: 51.2 tok/s (60.8 tok/s interactivo) en RX 6600; 90.2 tok/s en RX 9060 XT, con aceptación MTP del 77-79%.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros adaptadores LoRA ni con modelos de la misma categoría (9B de código/seguridad). Los únicos puntos de referencia son el modelo base Qwen/Qwen3.5-9B y la versión GGUF de Unsloth (unsloth/Qwen3.5-9B-MTP-GGUF), pero no se aportan métricas comparativas entre ellos y el adaptador.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; las cifras varían entre ejecuciones (por ejemplo, 15/16 frente a 16/16 en la RX 6600).
- No se dispone de datos sobre sesgos, idiomas soportados ni evaluación en tareas estándar (MMLU, HumanEval, GSM8K).
- La model card solo menciona inglés natural; no hay confirmación de capacidades multilingües.
- El adaptador se entrenó sobre una versión cuantizada (Q4_K_M) del modelo base, lo que puede introducir diferencias de comportamiento frente a usar pesos en precisión completa.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por separado para confirmar compatibilidad de licencias.
- El repositorio tiene muy poca tracción (121 descargas, 0 likes) y fue creado en diciembre de 2026; la madurez y el soporte comunitario son limitados.
- La longitud de contexto del modelo base no se detalla en la información disponible, por lo que no se puede garantizar el rendimiento en ventanas largas.
- El despliegue documentado se centra en AMD (ROCm/Vulkan); no hay instrucciones ni pruebas para CUDA/NVIDIA.
- Riesgo de alucinación no evaluado en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Hxwvr/Qwen3.5-9B-Epik-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Base GGUF MTP (Unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-MTP-GGUF
- CLI Qwen Code: https://github.com/QwenLM/qwen-code
