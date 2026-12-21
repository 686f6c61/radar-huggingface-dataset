# Hxwvr/Qwen3.5-9B-Epik-GGUF

## Resumen

Qwen3.5-9B-Epik v2 (Enhanced Pattern Intelligence Kernel) es un adaptador LoRA de tipo QLoRA desarrollado por Hxwvr sobre el modelo base Qwen/Qwen3.5-9B. El adaptador se entrenó con Unsloth bajo ROCm 7.2 directamente sobre la cuantización Q4_K_M del modelo base, con el objetivo de mejorar la precisión en programación de sistemas, guardrails de tool calling, seguridad defensiva en CLI y un registro de voz en inglés natural. El adaptador tiene rango r=16, un lora_alpha efectivo de 25.6 y se distribuye como LoRA GGUF Q8_0 de 67.4 MB.

El modelo está pensado para despliegue en GPUs de consumo con 8 GB de VRAM, y se acompaña de un paquete CLI basado en QwenLM/qwen-code v0.30.0. La relevancia actual radica en que demuestra un flujo de ajuste fino ligero (QLoRA sobre GGUF cuantizado) que permite especializar un modelo denso de 9B para tareas de ciberseguridad y código en hardware modesto, con benchmarks propios verificados en AMD RX 6600 (8 GB) y RX 9060 XT (16 GB) bajo backend Vulkan.

La arquitectura subyacente es la del modelo base Qwen3.5-9B, un transformer denso con MLP denso (el adaptador apunta explícitamente a capas MLP densas). El adaptador no modifica la arquitectura, solo los pesos de las capas seleccionadas mediante LoRA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-9B); adaptador LoRA sobre capas MLP densas |
| Parámetros totales | No disponible (el adaptador LoRA tiene r=16, alpha efectivo 25.6; no se indica el número de parámetros del adaptador) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | LoRA GGUF Q8_0 (67.4 MB); modelo base en Q4_K_M GGUF; safetensors del adaptador |
| Idiomas soportados | No disponible (la model card menciona "natural plain-English voice", lo que sugiere foco en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT), GGUF (LoRA Q8_0 y base Q4_K_M) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA con Unsloth sobre el modelo base Qwen3.5-9B cuantizado en Q4_K_M (edición MTP, multi-token prediction). La configuración LoRA usa r=16 y lora_alpha efectivo de 25.6, con objetivos en capas MLP densas (dense MLP targets enabled) y la opción gguf_packed=True de Unsloth. El entrenamiento se realizó bajo ROCm 7.2, lo que indica que el autor trabajó en hardware AMD.

El adaptador se distribuye como LoRA GGUF Q8_0 de 67.4 MB, pensado para aplicarse en tiempo de inferencia con llama.cpp mediante el flag --lora, sin necesidad de --lora-scaled manual. El modelo base Qwen3.5-9B incluye soporte de MTP (multi-token prediction), lo que se refleja en las tasas de aceptación MTP reportadas (77-79%). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto en inglés con registro natural ("plain-English voice").
- Programación de sistemas: el adaptador se entrenó específicamente para precisión en código (7/7 tareas de código en el suite de 5 pilares).
- Ciberseguridad defensiva: precisión en CLI de seguridad (6/6 tareas de ciberseguridad).
- Tool calling y guardrails: el adaptador apunta a guardrails de llamadas a herramientas.
- Razonamiento multi-paso y soporte de agentes: integrado con el paquete Qwen Code CLI (v0.30.0), que permite flujos agénticos.
- Soporte de decodificación especulativa vía MTP del modelo base (tasas de aceptación del 77-79%).
- Capacidades multilingües: no disponibles (foco declarado en inglés).

## Casos de uso

- Asistencia en programación de sistemas en local: el adaptador mejora la precisión en código sobre el modelo base y puede ejecutarse en GPUs de 8 GB (RX 6600) con llama.cpp, lo que permite un asistente de código offline sin depender de APIs externas.
- Auditoría y análisis de seguridad defensiva por CLI: el adaptador se entrenó para precisión en comandos de seguridad (por ejemplo, auditoría de execve en auditd), adecuado para pipelines de revisión de configuraciones y scripts de hardening.
- Agentes de código con tool calling: integrado con Qwen Code CLI v0.30.0, el modelo puede gestionar flujos multi-paso con llamadas a herramientas y guardrails, útil en tareas de refactorización o diagnóstico automatizado.
- Despliegue en estaciones de trabajo con GPU AMD: al estar entrenado y verificado bajo ROCm/Vulkan en RX 6600 y RX 9060 XT, es adecuado para entornos con hardware AMD donde no hay CUDA.
- Prototipado de asistentes de voz técnica en inglés: el "voice gate" de 8 comprobaciones sugiere que el adaptador mantiene un registro natural en inglés, útil para asistentes conversacionales técnicos.
- Evaluación de adaptadores LoRA sobre GGUF cuantizado: el flujo (QLoRA sobre Q4_K_M + LoRA GGUF Q8_0) sirve como referencia para equipos que quieran especializar modelos densos de 9B en hardware de consumo.
- Inferencia de baja latencia con MTP: las tasas de 51-90 tok/s con aceptación MTP del 77-79% lo hacen viable para aplicaciones interactivas en local.

## Benchmarks y rendimiento

| Hardware y backend | Suite 5 pilares (16 tareas) | Voice gate (8 comprobaciones) | Velocidad media y aceptación MTP |
|---|---|---|---|
| AMD RX 6600 (8 GB, Lemonade Vulkan) | 16/16 PASS (7/7 código, 6/6 ciber, 3/3 ground) | 8/8 PASS | 51.2 tok/s (60.8 tok/s interactivo, 77.0%-79% MTP) |
| AMD RX 9060 XT (16 GB, Vulkan :8009) | 16/16 PASS (7/7 código, 6/6 ciber, 3/3 ground) | 8/8 PASS (scale=0.80 / alpha=25.6 Run 1) | 90.2 tok/s (77.4% MTP, 6,265 MiB VRAM) |

Notas del autor: en RX 6600 la Run 1 obtuvo 15/16 (fallo en C4_auditd_execve) y la Run 2 obtuvo 16/16. Con alpha=25.6 en :8009, la Run 1 obtuvo 8/8 en voice (14/16 en 5 pilares) y la Run 2 obtuvo 16/16 en 5 pilares (7/8 voice, V4 std 2.99 vs 3.00); con --lora-scaled :0.80 se obtuvo 16/16 + 8/8 (90.4 tok/s, 78.1% MTP).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son benchmarks propios del autor, no comparables directamente con suites públicas.

## Requisitos de hardware

- VRAM estimada: el adaptador está diseñado para 8 GB de VRAM (verificado en RX 6600 con 8 GB); en RX 9060 XT el uso medido fue de 6,265 MiB con el modelo base Q4_K_M y el LoRA Q8_0.
- GPU recomendadas: AMD RX 6600 (8 GB) y RX 9060 XT (16 GB) verificadas; no se reportan pruebas en NVIDIA (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, en RX 6600 de 8 GB; no se confirma para otras consumer GPUs.
- Opciones de despliegue: llama.cpp (con --lora Qwen3.5-9B-Epik-v2-LoRA-Q8_0.gguf) y AMD Lemonade (registro vía checkpoints.main + checkpoints.lora en user_models.json o lemonade import). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 51.2 tok/s en RX 6600 (60.8 tok/s interactivo) y 90.2 tok/s en RX 9060 XT, con aceptación MTP del 77-79%.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros adaptadores LoRA o modelos de 9B en la información proporcionada. La comparativa se limita al modelo base sin adaptador, del que no se reportan métricas en esta ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Epik v2 (adaptador LoRA) | Base 9B + LoRA r=16 | No disponible | 16/16 suite propia, 8/8 voice (benchmarks del autor) | Apache-2.0 | Hugging Face (Hxwvr/Qwen3.5-9B-Epik-GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| unsloth/Qwen3.5-9B-MTP-GGUF (base MTP) | 9B | No disponible | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks reportados son propios del autor (suite de 16 tareas y voice gate de 8 comprobaciones), no suites estándar; no son comparables con MMLU, HumanEval o GSM8K.
- En RX 6600 la Run 1 falló una tarea (C4_auditd_execve) y solo la Run 2 alcanzó 16/16, lo que indica variabilidad en la evaluación.
- Con alpha=25.6 en :8009 se observó degradación en voice (7/8, V4 std 2.99 vs 3.00) frente a --lora-scaled :0.80 (8/8), por lo que el escalado del LoRA afecta al rendimiento.
- El foco declarado es inglés ("plain-English voice"); no hay información sobre calidad en otros idiomas.
- No se dispone de información sobre sesgos, riesgo de alucinación ni límites de contexto.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y el paquete Qwen Code CLI tienen sus propias licencias (Qwen Code CLI es Apache-2.0 según la model card); conviene verificar la licencia del modelo base antes de producción.
- El adaptador está entrenado sobre la cuantización Q4_K_M del base; su comportamiento con otras cuantizaciones no está verificado.
- Solo se han verificado backends Vulkan/ROCm en GPU AMD; no hay datos de rendimiento en CUDA.

## Enlaces

- Hugging Face: https://huggingface.co/Hxwvr/Qwen3.5-9B-Epik-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Base MTP GGUF: https://huggingface.co/unsloth/Qwen3.5-9B-MTP-GGUF
- Qwen Code CLI: https://github.com/QwenLM/qwen-code
