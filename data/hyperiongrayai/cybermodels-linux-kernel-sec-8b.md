# HyperionGrayAI/cybermodels-linux-kernel-sec-8b

## Resumen

HyperionGrayAI/cybermodels-linux-kernel-sec-8b (v0.4) es un adaptador LoRA de especialización en seguridad defensiva y conocimiento técnico de sistemas, construido sobre el modelo base Qwen/Qwen3-8B. Lo desarrolla HyperionGrayAI dentro de su familia Cybermodels, y su temática concreta es el funcionamiento interno del kernel de Linux (gestión de memoria, llamadas al sistema, interrupciones, cgroups, primitivas de sincronización) combinado con endurecimiento de seguridad del sistema operativo (SELinux, AppArmor, seccomp-bpf, capabilities, namespaces y auditd).

El adaptador se ha entrenado con una técnica denominada por el autor "GPUless native averaged MeZO + pTPU VNNI", con una adaptación rank-8 dispersa sobre `lm_head` y sin filtración de pasajes entre los conjuntos de entrenamiento y de evaluación. Se distribuye como adaptador PEFT en safetensors, con un índice de referencia SQLite FTS5 para recuperación offline y un LoRA nativo en formato GGUF v3 para llama.cpp.

Su relevancia radica en que permite disponer de un especialista de seguridad defensiva de 8B parámetros que puede ejecutarse en entornos sin GPU, con evaluación reproducible y un flujo de recuperación (RAG) integrado que mejora sustancialmente la precisión de respuestas sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-8B; adaptación rank-8 dispersa sobre `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8B parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible explícitamente; se ofrece LoRA GGUF v3 para llama.cpp |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (`adapter_model.safetensors`), `adapter_config.json`, GGUF v3 LoRA (`adapter.gguf`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 aplicado sobre el modelo base Qwen/Qwen3-8B, con adaptación específica en la cabeza de salida (`lm_head`). El entrenamiento emplea una técnica propietaria denominada "GPUless native averaged MeZO + pTPU VNNI", orientada a realizar el ajuste sin GPU mediante el optimizador sin gradientes MeZO y aceleración pTPU con instrucciones VNNI. El autor declara explícitamente que no existe filtración de pasajes entre los conjuntos de entrenamiento y de evaluación (zero train/test passage leakage), lo que aporta garantías de honestidad en la evaluación.

El adaptador se acompaña de un índice de referencia offline en SQLite con FTS5 (`references.sqlite`), pensado para flujos de recuperación aumentada (RAG) sobre documentación de kernel y seguridad. El repositorio incluye además `eval/scores.json` con los resultados exactos de la evaluación held-out y `release.json` con la procedencia del modelo. Los datos de entrenamiento (número de tokens, composición exacta del dataset, uso de RLHF/DPO) no están detallados en la información disponible.

## Capacidades

- Generación de texto técnico especializado en kernel de Linux y seguridad defensiva.
- Conocimiento profundo de gestión de memoria, llamadas al sistema, interrupciones, cgroups y primitivas de sincronización del kernel.
- Endurecimiento de seguridad del sistema operativo: SELinux, AppArmor, seccomp-bpf, capabilities, namespaces y auditd.
- Integración con recuperación aumentada mediante el índice SQLite FTS5 incluido, que mejora la precisión de respuestas sobre el modelo base.
- Soporte de despliegue sin GPU (GPUless) y en llama.cpp mediante el LoRA GGUF v3.
- Capacidades heredadas de Qwen3-8B (razonamiento, código, tool calling, multilingüismo del base), aunque no verificadas específicamente tras el ajuste.
- Idioma principal de trabajo: inglés.

## Casos de uso

- Auditoría de configuración de SELinux y AppArmor: el modelo puede revisar políticas y sugerir reglas de endurecimiento apoyándose en el índice FTS5 de referencias, reduciendo falsos positivos frente al modelo base.
- Asistencia en desarrollo de módulos de kernel: explica y sugiere patrones correctos de gestión de memoria, primitivas de sincronización y manejo de interrupciones, útil para revisión de código en equipos de sistemas.
- Diseño de perfiles seccomp-bpf: ayuda a generar y validar filtros de llamadas al sistema para sandboxing de servicios, una tarea frecuente en despliegues contenedorizados.
- Formación y documentación técnica interna: sirve como base para un asistente interno que responde preguntas sobre hardening de Linux con citas del índice de referencias.
- Análisis de hallazgos de auditd: interpreta eventos de auditoría y propone acciones de remediación en entornos de producción.
- Evaluación comparativa de configuraciones de namespaces y capabilities: apoya la decisión de privilegios mínimos en servicios y contenedores.
- Despliegue en entornos air-gapped sin GPU: gracias al formato GGUF y al soporte GPUless, puede ejecutarse en servidores CPU-only para consultas de seguridad offline.

## Benchmarks y rendimiento

Evaluación held-out publicada por el autor (sin filtración de pasajes entre train y test):

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2296 | 40.24% | **40.51%** | 3.653 | **3.611** |
| Con recuperación FTS5 (`test-rag`) | 3014 | 89.81% | **90.41%** | 0.732 | **0.659** |

El adaptador mejora ligeramente al base en ambas condiciones, y la ganancia es más clara en NLL con RAG (0.732 → 0.659). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA es pequeño (repo de 0.0 GB según Hugging Face) y se carga sobre Qwen3-8B, por lo que los requisitos de VRAM dependen del modelo base.
- Inferencia en GPU: aproximadamente 16-20 GB de VRAM en FP16/BF16 para el base 8B; en cuantización de 4 bits, del orden de 5-7 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: A100, H100, L40S para producción; RTX 4090 o RTX 3090 para uso en consumer GPU con cuantización.
- Cabe en consumer GPU de 24 GB en FP16 y en GPUs de 8-12 GB con cuantización 4-bit.
- Despliegue: compatible con llama.cpp (LoRA GGUF v3 incluido), vLLM, TGI y Ollama (según soporte de LoRA del runtime); el autor destaca ejecución GPUless en CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-linux-kernel-sec-8b | LoRA sobre 8B | No disponible | Kernel Linux y seguridad defensiva | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | No disponible | Generalista | Apache 2.0 | Hugging Face |
| Otros LoRA de seguridad sobre 8B | No disponible | No disponible | Seguridad general | Variable | No disponible |

El principal punto de comparación es el modelo base Qwen3-8B: el adaptador añade especialización y un índice RAG, manteniendo la misma licencia permisiva. No se dispone de comparativas con otros especialistas de seguridad de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Ámbito estricto: el modelo está entrenado solo para seguridad defensiva y sistemas; fuera de ese dominio su comportamiento puede degradarse respecto al base.
- Idioma: únicamente inglés; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Riesgo de alucinación en detalles técnicos de kernel y políticas de seguridad; conviene validar las respuestas con el índice de referencias o documentación oficial.
- La mejora sobre el base es modesta en modo cerrado (40.24% → 40.51% Top-1); el valor real aparece con RAG, por lo que el despliegue sin el índice FTS5 pierde buena parte de la ventaja.
- Licencia Apache 2.0 permisiva para uso comercial, pero el autor declara un alcance "estrictamente defensivo"; no se documenta evaluación de uso dual.
- No se detallan datos de entrenamiento (tokens, composición, RLHF/DPO), lo que limita la reproducibilidad.
- El recuento de parámetros del adaptador no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-linux-kernel-sec-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
