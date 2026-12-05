# Kukie-AI/Kause-K8s-27B-FP8

## Resumen

Kause-K8s-27B-FP8 es un modelo de lenguaje especializado en diagnóstico de fallos en clústeres de Kubernetes, desarrollado por Kukie-AI. Se trata de un fine-tuning mediante LoRA del modelo base Qwen/Qwen3.8-27B, fusionado y re-cuantizado en formato FP8 con el mismo esquema de bloques 128×128 e4m3 que el checkpoint oficial Qwen/Qwen3.8-27B-FP8. El modelo resuelve un problema concreto: dado un síntoma ("¿por qué se reinicia el pod de checkout?") y un conjunto de herramientas de solo lectura tipo `kubectl` (list, describe, logs, events), investiga el clúster paso a paso y devuelve el objeto raíz del fallo (kind/namespace/name), la categoría de causa (`bad-command`, `probe-misconfig`, `oom`, `rbac`, `selector-mismatch`, etc.), evidencia citada de la salida de las herramientas y comandos de corrección sugeridos para revisión humana.

La relevancia actual radica en su enfoque de agente de razonamiento multi-paso con tool calling sobre infraestructura real: fue entrenado con investigaciones completas (llamadas a herramientas, salidas reales y respuesta final) recogidas en clústeres kind desechables, no con datos sintéticos de texto. Con 27.781 millones de parámetros y un contexto de entrenamiento de 32k tokens, cabe en una única GPU de 48 GB (L40S, RTX 6000 Ada) con vLLM, lo que lo hace desplegable en infraestructura de gama profesional sin necesidad de clúster multi-GPU.

La versión actual es v0.2 (segunda ronda de entrenamiento); las rondas posteriores se publican en el mismo repositorio con etiquetas (`v0.2`, `v0.3`, etc.). El modelo se entrenó con system prompts y explicaciones en coreano, por lo que responde en coreano por defecto; las preguntas en inglés funcionan pero no se han medido formalmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), fine-tuning LoRA fusionado |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k tokens (contexto de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | FP8 (bloques 128×128, esquema e4m3); el base bf16 se usa solo durante el entrenamiento |
| Idiomas soportados | coreano (por defecto), inglés (no medido) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B en bf16 y se entrena con LoRA de rango 32, alpha 16, aplicado a todas las capas lineales, con learning rate 1e-4, batch 16, 2 épocas (70 pasos previstos) y contexto de 32k tokens sobre 551 conversaciones. El entrenamiento se detuvo en el paso 44 por un chequeo preestablecido demasiado pequeño (9 problemas); tras re-medir con 60 ejecuciones sin detectar caída, se reanudó desde el adaptador del paso 35 con un optimizador nuevo. La fusión a FP8 aplica `W' = W_bf16 + (alpha / r)·B·A` en cada capa adaptada y re-cuantiza con el mismo esquema de bloques 128×128 e4m3 del checkpoint oficial; los tensores no tocados se copian byte a byte (script `code/merge_lora_fp8.py`).

Los datos de entrenamiento se generaron haciendo que el modelo base resolviera unas 1.040 escenarios sintéticos de fallo en clústeres kind desechables mediante un agente de diagnóstico de solo lectura, con 3 intentos por escenario y un intento adicional con pista si los 3 fallaban. Solo se conservaron ejecuciones con causa raíz correcta y con evidencia real citada de la salida de herramientas, descartando las que acertaban por adivinación. El conjunto final son 551 conversaciones que cubren 47 tipos de fallo (errores de arranque de contenedor, conectividad de servicios, recursos y memoria, NetworkPolicy, Secret/ConfigMap, probes, almacenamiento, estado de rollout, admisión y permisos). Solo se entrena sobre los turnos del propio modelo (llamadas a herramientas y respuesta final), unos 0,66 M de 6,5 M tokens totales; el promedio es de 5,4 llamadas a herramientas por conversación (rango 1 a 18).

## Capacidades

- Diagnóstico de causa raíz en Kubernetes: identifica el objeto culpable (kind/namespace/name) y la categoría de causa entre un conjunto definido (`bad-command`, `probe-misconfig`, `oom`, `rbac`, `selector-mismatch`, entre otras).
- Tool calling / function calling sobre herramientas de solo lectura tipo `kubectl` (list, describe, logs, events).
- Razonamiento agéntico multi-paso: planifica la investigación, encadena llamadas a herramientas y cita evidencia extraída de las salidas reales.
- Generación de comandos de corrección sugeridos para revisión humana.
- Capacidad conversacional multi-turno con contexto de hasta 32k tokens.
- Multilingüe limitado: coreano (idioma principal de entrenamiento) e inglés (funcional pero no evaluado).
- No se han documentado capacidades de visión, audio ni modo de razonamiento extendido más allá del bucle agéntico.

## Casos de uso

- Triaje automatizado de incidencias en producción: ante una alerta de pod en CrashLoopBackOff, el modelo consulta eventos, logs y describe del workload y devuelve la causa raíz con evidencia, reduciendo el tiempo medio de diagnóstico del equipo de guardia.
- Asistente de SRE en guardias: integrado en un bot de chat interno, permite al ingeniero de guardia preguntar en lenguaje natural por qué falla un servicio y recibir un informe estructurado con objeto culpable, categoría y comandos de remediación para revisar.
- Enriquecimiento de tickets de incidentes: conectado a un sistema de ticketing, el modelo adjunta automáticamente el diagnóstico y la evidencia al ticket, facilitando el post-mortem y la trazabilidad.
- Validación pre-despliegue en CI/CD: ejecutado contra clústeres efímeros kind en pipelines, detecta configuraciones defectuosas (probes mal configuradas, selectores erróneos, Secret ausentes) antes de promover un manifiesto a producción.
- Formación y simulación de incidentes: sirve como motor de un entorno de prácticas donde el equipo resuelve fallos inyectados y el modelo actúa como evaluador del diagnóstico humano o como compañero de investigación.
- Auditoría de configuraciones en clústeres existentes: barrido periódico de workloads con herramientas de solo lectura para detectar patrones de riesgo (HPA con máximo bajo, deadline de Job demasiado corto, volúmenes RWX no soportados) sin modificar el clúster.
- Automatización de runbooks: el modelo puede seleccionar y adaptar el runbook adecuado a partir del diagnóstico, proponiendo la secuencia de comandos de corrección concreta para el operador.

## Benchmarks y rendimiento

Métrica: precisión de causa raíz (una ejecución cuenta solo si acierta tanto el objeto como la categoría de causa). Mismo arnés, mismo agente (commit `51b380f`), hasta 50 peticiones por ejecución, FP8 en una L40S con vLLM `v0.32.0`, 3 repeticiones por problema. Base = Qwen/Qwen3.8-27B-FP8 oficial.

| Conjunto | Descripción | Base | Ronda 2 | Cambio (IC 95%) |
|---|---|---:|---:|---|
| A | 44 problemas de benchmarks públicos (30 clústeres), nunca usados en entrenamiento | 52,3% | **58,3%** | +6,1 pp (+0,8, +12,0) |
| B | ITBench, 14 problemas | 54,8% | 69,0% | +14,3 pp (+2,4, +28,6) |
| C | Variantes con señuelos de un set público (33 problemas × 3 rondas) | 93,3% | 95,6% | +2,4 pp (−1,3, +5,7) |
| D | Semillas retenidas del generador propio, 20 problemas | 35,0% | 51,7% | +16,7 pp (−1,7, +36,7) |
| Hidden | 12 problemas (11 fallos + 1 sano), abierto solo para confirmación | 78,8% | 75,8% | −3,0 pp (−9,1, 0,0) |

El veredicto se fijó antes del entrenamiento sobre el conjunto A con bootstrap por clúster (10.000 remuestreos, semilla 292); el límite inferior supera 0, por lo que A cuenta como mejora. Las dos comprobaciones de guarda pasaron: sin caída en C y reducción de respuestas erróneas con confianza en A (42,4% → 37,1%). B procede de una ejecución anterior del mismo montaje y sus problemas ya se habían inspeccionado, por lo que se reporta pero no se usa para afirmaciones. D comparte familia de generador con los datos de entrenamiento y solo indica dirección. El conjunto oculto es pequeño (11 problemas puntuables, aproximadamente 9 puntos por problema) y solo verifica que nada colapsó (regla: caída superior a 25 puntos); no colapsó y no muestra ganancia. Falsas alarmas en clúster sano: 0/3 en ambos modelos sobre el conjunto oculto.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 30,9 GB en FP8, por lo que la inferencia requiere aproximadamente 31 GB solo para pesos, más overhead de KV cache y activaciones para contexto de 32k.
- Cabe en una única GPU de 48 GB: L40S o RTX 6000 Ada, tal como se validó en la evaluación.
- GPU recomendadas: L40S, RTX 6000 Ada (48 GB); A100 80 GB y H100 para mayor margen de contexto y concurrencia.
- En GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 sin cuantización adicional; sería necesaria una cuantización de 4 bits no publicada por el autor.
- Despliegue: vLLM `v0.32.0` es la opción validada; el modelo es compatible con transformers y con endpoints compatibles (tag `endpoints_compatible`). No se ha documentado soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kause-K8s-27B-FP8 | 27,78 B | 32k | Diagnóstico K8s con tool calling | Apache 2.0 | Hugging Face (FP8) |
| Qwen/Qwen3.8-27B-FP8 (base) | 27,78 B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (bf16) | 27,78 B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |

El modelo base es la referencia directa: mismo tamaño y licencia, pero sin especialización en diagnóstico de Kubernetes; en el conjunto A obtiene 52,3% frente al 58,3% del fine-tuning. No se dispone en la información proporcionada de otros modelos especializados en SRE/Kubernetes con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Idioma: entrenado con system prompts y explicaciones en coreano; responde en coreano por defecto. El rendimiento en inglés no se ha medido.
- Sesgo de dominio: solo cubre 47 tipos de fallo de Kubernetes; fallos fuera de esas categorías (por ejemplo, problemas de red a nivel de CNI, fallos de nodo o de plano de control) pueden no diagnosticarse correctamente.
- Riesgo de alucinación: aunque el entrenamiento filtró ejecuciones que adivinaban, el modelo puede citar evidencia incorrecta o proponer comandos de corrección inadecuados; los comandos sugeridos requieren revisión humana antes de ejecutarse.
- Conjunto oculto pequeño: 11 problemas puntuables implican que una diferencia de un solo problema equivale a unos 9 puntos; las conclusiones sobre el conjunto oculto tienen baja potencia estadística.
- Datos de entrenamiento sintéticos: los escenarios provienen de clústeres kind desechables y de un generador propio; el conjunto D muestra solo dirección de mejora, no generalización confirmada a clústeres reales.
- El conjunto B se reporta pero no se usa para afirmaciones por posible contaminación de inspección previa.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el autor no ofrece garantías sobre el comportamiento en producción; se recomienda validación en un entorno controlado antes de integrarlo en flujos de remediación automatizada.
- Dependencia de herramientas de solo lectura: el modelo asume acceso a list, describe, logs y events; sin esas herramientas o con permisos RBAC restringidos, su capacidad de diagnóstico se degrada.
- Formato FP8: requiere hardware con soporte de FP8 (L40S, RTX 6000 Ada, H100) o una conversión adicional para GPUs sin esa capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kukie-AI/Kause-K8s-27B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint FP8 oficial del base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Dataset de entrenamiento: https://huggingface.co/datasets/Kukie-AI/Kause-K8s-train-v0.2
- Script de fusión LoRA a FP8: `code/merge_lora_fp8.py` (incluido en el repositorio del modelo)
- kind (Kubernetes in Docker): https://kind.sigs.k8s.io/
- vLLM: https://github.com/vllm-project/vllm
- ITBench: no disponible en la información proporcionada
