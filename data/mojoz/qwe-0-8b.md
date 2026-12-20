# mojoz/qwe-0.8b

## Resumen

`qwe-0.8b` es un checkpoint editado quirúrgicamente a partir de `Qwen/Qwen3.5-0.8B`, publicado por el usuario `mojoz` en Hugging Face. No es un modelo entrenado desde cero, sino una modificación en el espacio de pesos (Weight-Space Programming, WSP) que aplica una ablación direccional causal de rango 1 sobre dos tensores concretos de las capas 15 y 19 del bloque MLP del modelo de lenguaje, con el objetivo de reducir la repetición en bucle (anti-loop) sin reentrenar.

La edición afecta a 131.072 de los 873.438.784 parámetros totales (un 0,0150 %), dejando 486 de los 488 tensores byte a byte idénticos al modelo base, incluida la torre de visión completa. El modelo conserva por tanto las capacidades multimodales y de tool calling del Qwen3.5-0.8B original, con una mejora medida en la métrica `loop_margin` (+0,0155) a cambio de un ligero empeoramiento en `tool_XML_NLL` (+0,0296).

Es relevante porque ejemplifica una técnica emergente de edición de modelos sin gradientes (WSP) que permite corregir comportamientos patológicos concretos —como la degeneración en bucles— con un coste computacional mínimo y trazabilidad total sobre qué pesos se han tocado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), con torre de visión y modelo de lenguaje; edición WSP de rango 1 sobre MLP |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `Qwen/Qwen3.5-0.8B`: un transformer multimodal con torre de visión y modelo de lenguaje de 0,8 B de parámetros. Sobre ese checkpoint se aplica Weight-Space Programming (WSP), una técnica de edición sin gradientes descrita en el trabajo MIT CSAIL *Sparks of Weight-Space Programming* (Takehi et al., noviembre de 2026), que consiste en una ablación direccional causal de rango 1 (`causal_rank1_ablate`) con `top_k=64` y `alpha=2.0`.

Los tensores editados son exactamente dos: `model.language_model.layers.15.mlp.down_proj.weight` y `model.language_model.layers.19.mlp.down_proj.weight`. El resto de los 488 tensores (incluida la torre de visión) permanece intacto. No se proporciona información sobre el dataset de entrenamiento original, el número de tokens, ni sobre si el modelo base usó RLHF o DPO; toda la información disponible se refiere al proceso de edición posterior, no a un reentrenamiento.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3.5-0.8B (no se detallan capacidades específicas en la información disponible).
- Soporte multimodal: la torre de visión se conserva íntegra (488/488 tensores preservados), por lo que se mantienen las capacidades de visión del modelo base.
- Tool calling / function calling: la model card reporta una métrica específica (`tool_XML_NLL`), lo que indica que el modelo soporta invocación de herramientas en formato XML; el valor empeora ligeramente tras la edición (2,4717 → 2,5013).
- Reducción de repetición en bucle: capacidad objetivo de la edición, medida con `loop_margin` (0,2939 → 0,3093).
- Fluidez: métrica `fluency_NLL` ligeramente mejorada (1,1964 → 1,1928).
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Generación de texto largo sin bucles: el modelo está específicamente editado para reducir la degeneración repetitiva, por lo que es adecuado en tareas de generación prolongada (resúmenes extensos, artículos, documentación) donde el Qwen3.5-0.8B base tiende a entrar en bucles.
- Asistentes conversacionales multi-turno: al mantener la arquitectura y el resto de pesos intactos, conserva el comportamiento conversacional del base mientras mitiga la repetición en respuestas largas.
- Pipelines con tool calling en formato XML: el modelo mantiene soporte de function calling (con una degradación mínima de 0,0296 en `tool_XML_NLL`), por lo que puede integrarse en agentes que invocan herramientas vía XML.
- Aplicaciones multimodales ligeras: al preservar la torre de visión completa, puede usarse en tareas de descripción de imágenes o extracción de información visual en entornos con recursos limitados (0,8 B de parámetros).
- Despliegue en hardware de consumo: con 873 M de parámetros y pesos en safetensors, es viable en GPU consumer para prototipado e inferencia local.
- Investigación sobre edición de modelos: sirve como caso de estudio reproducible de WSP, ya que documenta exactamente qué tensores se editaron, con qué hiperparámetros y con qué métricas antes/después.
- Evaluación comparativa de técnicas anti-repetición: útil como baseline editado frente al Qwen3.5-0.8B original para medir el impacto de la ablación direccional en fluidez y tool calling.

## Benchmarks y rendimiento

| Metrica | Base Qwen3.5-0.8B | WSP L15/L19 editado | Delta |
|---|---|---|---|
| `loop_margin` (mayor = menos repeticion) | +0,2939 | +0,3093 | +0,0155 |
| `fluency_NLL` (menor = mejor fluidez) | 1,1964 | 1,1928 | -0,0036 |
| `tool_XML_NLL` (menor = mejor tool calling) | 2,4717 | 2,5013 | +0,0296 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 873 M de parámetros, en fp16 serían aproximadamente 1,7 GB de pesos; en cuantizaciones de 8 bits o 4 bits (no confirmadas para este checkpoint) bajaría a menos de 1 GB. El tamaño del repositorio es de 3,5 GB, lo que sugiere pesos en precisión superior a fp16 o múltiples ficheros.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para el modelo de lenguaje; la torre de visión añade requisitos moderados.
- Cabe en GPU consumer: sí, con holgura en tarjetas de 8 GB o más.
- Opciones de despliegue: no se especifican en la información disponible; al ser safetensors compatible con la arquitectura Qwen3.5, debería poder cargarse con frameworks estándar de Hugging Face (transformers), vLLM o llama.cpp si existe conversión a GGUF (no confirmada).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Edicion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mojoz/qwe-0.8b` | 873.438.784 | no disponible | WSP L15/L19 anti-loop | no disponible | Hugging Face (0 descargas, 0 likes) |
| `Qwen/Qwen3.5-0.8B` (base) | ~0,8 B | no disponible | sin editar | no disponible | Hugging Face |
| Otros modelos ~0,8 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa disponible es frente a su modelo base `Qwen/Qwen3.5-0.8B`, del que difiere en 131.072 pesos (0,0150 %) y en las tres métricas reportadas en la tabla de benchmarks. No se dispone de información sobre alternativas comparables de otros autores.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del checkpoint ni la del modelo base, por lo que el uso comercial queda sin garantías hasta consultar la licencia de `Qwen/Qwen3.5-0.8B`.
- Degradación en tool calling: la métrica `tool_XML_NLL` empeora un 0,0296 tras la edición, lo que indica un posible deterioro en la invocación de herramientas en formato XML.
- Modelo de muy baja popularidad: 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni pruebas independientes.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni similares; solo métricas internas del autor (`loop_margin`, `fluency_NLL`, `tool_XML_NLL`).
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 0,8 B, es esperable un riesgo mayor que en modelos de mayor tamaño.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Longitud de contexto no disponible: limita la planificación de casos de uso con contexto largo.
- Edición quirúrgica no verificada de forma independiente: la afirmación de que 486/488 tensores son byte a byte idénticos al base es del autor y no ha sido auditada externamente.
- Fecha de creación futura en los metadatos (2026-12-20): conviene verificar la procedencia y reproducibilidad del checkpoint antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mojoz/qwe-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper de referencia citado en la model card: *Sparks of Weight-Space Programming* (Takehi et al., MIT CSAIL, noviembre de 2026) — sin enlace directo en la información disponible.
