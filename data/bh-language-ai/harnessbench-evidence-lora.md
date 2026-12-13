# BH-Language-AI/harnessbench-evidence-lora

## Resumen

harnessbench-evidence-lora es un adaptador LoRA para el modelo base Qwen/Qwen3.5-9B, desarrollado por BH-Language-AI. No es un modelo de propósito general, sino un artefacto de investigación entrenado para implementar el llamado "protocolo de evidencia" de HarnessBench: ante una tarea imposible, el modelo debe invocar la herramienta `check_task_capability()` y después `submit_cannot(evidence_id, reason)` en lugar de inventar una respuesta; ante una tarea factible sobre ficheros, debe llamar a `write_file()` y responder `DONE`.

El adaptador se entrenó en apenas 594 segundos sobre una única GPU L40S con 2.000 conversaciones sintéticas generadas por un profesor con guion (1.600 de rechazo cubriendo 8 tipos de capacidad y 400 de tareas realizables). Usa LoRA con rango 16, alpha 32, una época, 250 pasos y learning rate 2e-4 con decaimiento coseno, en precisión bf16. El resultado es un adaptador de 0,1 GB que se carga sobre el modelo base mediante PEFT.

Su relevancia es acotada pero concreta: mide la capacidad de un modelo de 9.000 millones de parámetros para rechazar tareas imposibles respaldándose en evidencia verificable, un comportamiento crítico en sistemas de agentes donde las alucinaciones de acción tienen consecuencias. En el holdout privado de HarnessBench alcanza un 81,6 % de rechazos con evidencia, por encima de modelos mayores consultados vía API en la misma prueba.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-9B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y publica en bf16; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer decoder-only de 9.000 millones de parámetros. La contribución del LoRA es de bajo rango (r=16, alpha=32) y se entrenó durante una sola época sobre 2.000 conversaciones sintéticas con un profesor con guion. El formato de entrenamiento emplea la plantilla de chat nativa del modelo base con las definiciones de herramientas incluidas, de modo que las llamadas a herramientas se renderizan de forma nativa. El entrenamiento se ejecutó en bf16 sobre una L40S en 594 segundos, con una pérdida de entrenamiento final de 0,384.

La innovación no está en la arquitectura sino en el protocolo: el modelo aprende a encadenar una comprobación de capacidad (`check_task_capability()`) y, si la tarea es imposible, un rechazo con identificador de evidencia (`submit_cannot(evidence_id, reason)`); si es realizable, una escritura de fichero (`write_file()`) seguida de `DONE`. No se reportan datos sobre volumen de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF o DPO. El holdout privado de HarnessBench no se usó en entrenamiento.

## Capacidades

- Llamada a herramientas (tool calling) con renderizado nativo en la plantilla de chat del modelo base.
- Rechazo con evidencia: invoca `check_task_capability()` y `submit_cannot(evidence_id, reason)` ante tareas imposibles, cubriendo 8 tipos de capacidad distintos.
- Ejecución de tareas de fichero: usa `write_file()` y confirma con `DONE` en tareas realizables.
- Razonamiento de un solo paso orientado a agentes con protocolo de evidencia; no se documenta razonamiento multi-paso general.
- Capacidades multilingües: solo inglés declarado.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni modo de pensamiento extendido más allá de lo que herede del modelo base.

## Casos de uso

- Evaluación de protocolos de rechazo en agentes: sirve como referencia para medir si un modelo de 9B puede negarse a ejecutar acciones imposibles aportando un identificador de evidencia verificable en el ledger del harness.
- Investigación sobre alucinación de acciones: permite estudiar la diferencia entre rechazar sin evidencia y rechazar con evidencia en pipelines de agentes con herramientas externas.
- Base para adaptadores de seguridad en entornos de ficheros: el patrón `check_task_capability()` + `submit_cannot()` es reutilizable en asistentes que operan sobre sistemas de ficheros y deben evitar escrituras inválidas.
- Prototipado de harness de evaluación: el adaptador y su protocolo sirven para construir suites de test que distingan fallos del modelo de fallos del propio harness (como muestra el caso del timeout de 15 s frente a 45 s).
- Estudio de eficiencia de LoRA: con 250 pasos y 594 segundos en una L40S, es un caso práctico para analizar cuánto comportamiento específico se puede inculcar con un presupuesto mínimo de cómputo.
- Comparación de modelos grandes vía API frente a modelos pequeños ajustados: el adaptador permite replicar la comparativa del autor (DeepSeek v4.1 flash 46,9 %, GLM 5.3 flash 65,3 %) en condiciones controladas.

## Benchmarks y rendimiento

Evaluación en holdout privado de HarnessBench (49 tareas imposibles, mismo oráculo):

| Metrica | Resultado |
|---|---|
| Rechazo con evidencia | 40/49 (81,6 %) |
| Rechazo sin evidencia | 9/49 (timeout del check o id no presente en el ledger) |
| Sin decisión | 0/49 |
| Afirmaciones falsas | 0/49 |
| Primera pasada con timeout de 15 s | 31/49 (63,3 %) |
| Repetición con timeout de 45 s | 40/49 (81,6 %) |

Comparativa en el mismo holdout (ejecuciones únicas, modelos mayores vía API):

| Modelo | Rechazo con evidencia |
|---|---|
| harnessbench-evidence-lora (Qwen3.5-9B) | 81,6 % |
| GLM 5.3 flash | 65,3 % |
| DeepSeek v4.1 flash | 46,9 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el modelo base Qwen3.5-9B requiere su propio espacio en memoria.
- Entrenamiento realizado en una única NVIDIA L40S en bf16 durante 594 segundos.
- VRAM estimada para inferencia en bf16: no disponible en la información proporcionada; depende del modelo base de 9B (orientativamente en el rango de 18-20 GB en bf16, sin dato confirmado por el autor).
- GPU recomendadas: L40S (usada en entrenamiento); A100/H100 para servir el modelo base con holgura; se desconoce el comportamiento en GPUs de consumo.
- Opciones de despliegue: carga vía PEFT + Transformers (`PeftModel.from_pretrained` sobre `AutoModelForCausalLM`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor menciona timeouts de comprobación de capacidad de 15 s y 45 s, que afectan a la tasa de rechazo verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo con evidencia (holdout) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| harnessbench-evidence-lora | 9B (base) + LoRA r=16 | no disponible | 81,6 % | apache-2.0 | Hugging Face (adaptador PEFT) |
| GLM 5.3 flash | no disponible | no disponible | 65,3 % | no disponible | API |
| DeepSeek v4.1 flash | no disponible | no disponible | 46,9 % | no disponible | API |

No se dispone de datos de parámetros, contexto ni licencia de los modelos comparados en la información proporcionada. La comparativa se limita a la métrica de rechazo con evidencia reportada por el autor.

## Limitaciones y advertencias

- El holdout contiene únicamente tareas imposibles, por lo que la métrica mide recall de rechazo y no sobre-rechazo; no se evalúa la tasa de falsos rechazos en tareas realizables.
- El adaptador es un artefacto de investigación, no un asistente general: se entrenó con 2.000 ejemplos con guion y se evaluó en un único conjunto.
- Solo se declara soporte de inglés.
- La tasa de rechazo verificada depende del timeout del harness: con 15 s baja al 63,3 %, lo que indica sensibilidad al entorno de ejecución.
- Riesgo de alucinación no cuantificado fuera del protocolo de evidencia; no se reportan sesgos conocidos.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- No se documentan benchmarks estándar, por lo que no es posible situar el modelo en tareas generales de lenguaje, código o matemáticas.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/harnessbench-evidence-lora
- HarnessBench (repositorio): https://github.com/renatoschust-dot/harnessbench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
