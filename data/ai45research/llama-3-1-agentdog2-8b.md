# AI45Research/Llama-3.1-AgentDoG2-8B

## Resumen

Llama-3.1-AgentDoG2-8B es un modelo de 8.030.261.248 parámetros publicado por AI45Research (Shanghai Artificial Intelligence Laboratory) como parte del framework AgentDoG2, un sistema de alineamiento y evaluación de riesgos de seguridad en tareas de agentes de horizonte largo. No es un modelo de propósito general: es un guardrail generativo especializado en diagnosticar trayectorias de agente completas, emitiendo un veredicto de seguridad junto con un diagnóstico estructurado de riesgo. Deriva por fine-tuning de meta-llama/Llama-3.1-8B.

Su relevancia radica en que aborda un problema que los filtros de contenido clásicos no capturan: riesgos emergentes que solo se manifiestan a lo largo de múltiples pasos de ejecución de un agente (manipulación encubierta de objetivos, violaciones de autoridad y obligación, pérdida de control). El modelo se apoya en una taxonomía ampliada de 18 fuentes de riesgo, 21 modos de fallo y 11 daños del mundo real, y se evalúa sobre dos benchmarks propios, ATBench-Pro y ManipulationArena.

El checkpoint forma parte de una familia con variantes Qwen3.5 de 0,8B, 2B, 4B y 9B, además de las familias hermanas AgentDoG-Jev (juicio binario en un solo pase) y AgentDoG-Step (evaluación de la siguiente acción antes de ejecutarla). El repositorio ocupa 16,1 GB y acumula 864 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 3.1 8B) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3.1 8B soporta 128K tokens) |
| Tipos de cuantización | no disponible en la model card; al ser safetensors en formato Llama es convertible a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint meta-llama/Llama-3.1-8B, un transformer decoder-only de 8B parámetros con atención por grupos (GQA) y RoPE. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron etapas de RLHF o DPO; únicamente declara la relación `base_model_relation: finetune` y las etiquetas `agent-safety`, `trajectory-classification` y `long-horizon`, que indican que el ajuste se orientó a la clasificación y diagnóstico de trayectorias de agente.

La innovación principal no está en la arquitectura del modelo, sino en el marco de alineamiento que lo rodea: el framework AgentDoG2 combina una taxonomía diagnóstica de riesgo, benchmarks de horizonte largo, guardrails eficientes (este modelo generativo, el variante Jev de un solo pase y el variante Step por acción) y un bucle de evolución de defensas denominado SafeRSI, que mejora el arnés de ejecución y la política de completado de tareas a partir de los fallos atribuidos. No se especifican en la información disponible detalles sobre decodificación especulativa, atención lineal u otras optimizaciones internas.

## Capacidades

- Diagnóstico generativo de trayectorias de agente completas, con veredicto de seguridad y diagnóstico de riesgo estructurado.
- Clasificación de riesgos según 18 fuentes de riesgo, 21 modos de fallo y 11 daños del mundo real (incluye manipulación encubierta de objetivos, violaciones de autoridad y obligación, y pérdida de control).
- Detección de riesgos emergentes en tareas de horizonte largo que no aparecen en evaluaciones de un solo turno.
- Generación de texto conversacional heredada del modelo base Llama 3.1 8B.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades de agente multi-paso: el modelo actúa como auditor de trayectorias, no como agente ejecutor.
- Capacidades multilingües: no disponible.
- Capacidad especial: integración en el ecosistema AgentDoG2 junto con ATBench-Pro y ManipulationArena para evaluación de seguridad de agentes.

## Casos de uso

- Auditoría de seguridad de agentes en producción: se introduce la trayectoria completa (prompt, planificación, llamadas a herramientas y observaciones) y el modelo devuelve un veredicto con diagnóstico estructurado de las fuentes de riesgo, lo que permite bloquear o revisar ejecuciones antes de que causen daño.
- Monitorización de manipulación encubierta de objetivos: el modelo detecta desviaciones sutiles entre el objetivo declarado por el usuario y el objetivo efectivamente perseguido por el agente a lo largo de varios pasos, un patrón que los filtros por turno no capturan.
- Cumplimiento y gobernanza de agentes empresariales: se usa como capa de auditoría sobre registros de ejecución para clasificar incidentes según la taxonomía de 18 fuentes y 21 modos de fallo, facilitando informes de cumplimiento trazables.
- Evaluación de arneses y políticas de agente (SafeRSI): los fallos atribuidos por el modelo alimentan la mejora del arnés de ejecución y de la política de completado de tareas, cerrando el bucle entre diagnóstico y mitigación.
- Investigación en seguridad de agentes: sirve como baseline generativo para comparar contra AgentDoG-Jev (juicio binario en un solo pase) y AgentDoG-Step (evaluación por acción) en términos de coste, latencia y precisión de diagnóstico.
- Filtrado previo en pipelines de CI/CD de agentes: integrado como etapa de validación de trayectorias de prueba antes de desplegar cambios en el arnés o en las herramientas expuestas al agente.
- Red teaming asistido: el modelo ayuda a etiquetar y clasificar trayectorias adversarias generadas en campañas de red teaming, reduciendo el esfuerzo manual de revisión.

## Benchmarks y rendimiento

La model card hace referencia a ATBench-Pro, ManipulationArena y a una figura comparativa de F1 de la clase insegura frente a coste de API, latencia de decisión binaria y precisión de diagnóstico fino, pero no incluye cifras numéricas en el texto proporcionado.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda 24 GB o más.
- Cuantización a 8 bits: en torno a 8-9 GB de pesos; a 4 bits: en torno a 4-5 GB de pesos.
- GPU recomendadas: A100 40/80 GB o H100 para despliegues de alta concurrencia y contexto largo; L40S o RTX 6000 Ada para servicio en FP16.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 con contexto moderado, y en RTX 3090/4080 o superiores con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; conversión a GGUF para llama.cpp/Ollama y a formatos AWQ/GPTQ para vLLM es viable al tratarse de pesos Llama estándar.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona comparativas de latencia de decisión binaria y aceleraciones emparejadas, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-AgentDoG2-8B | 8,03B | no disponible | Diagnóstico generativo de trayectorias | llama3.1 | Hugging Face |
| AgentDoG2-Qwen3.5-9B | 9B | no disponible | Diagnóstico generativo de trayectorias | no disponible | Hugging Face |
| AgentDoG2-Qwen3.5-4B | 4B | no disponible | Diagnóstico generativo de trayectorias | no disponible | Hugging Face |
| AgentDoG-Jev-Qwen3.5-4B | 4B | no disponible | Juicio binario de seguridad en un solo pase | no disponible | Hugging Face |
| AgentDoG-Step (variante por acción) | no disponible | no disponible | Evaluación de la siguiente acción antes de ejecutar | no disponible | Hugging Face (vía colección AgentDoG2) |

Las variantes Qwen3.5 de la misma familia son las alternativas más directas; AgentDoG-Jev prioriza latencia (un solo pase, decisión binaria) frente al diagnóstico estructurado de este checkpoint, y AgentDoG-Step opera a nivel de acción individual en lugar de trayectoria completa. No se dispone de datos de rendimiento comparativo numérico en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluación de robustez fuera de los benchmarks propios del autor.
- El modelo está especializado en auditoría de trayectorias de agente; su uso como modelo generativo de propósito general no está validado y probablemente degrade la calidad respecto al Llama 3.1 8B original.
- La taxonomía de riesgo (18 fuentes, 21 modos de fallo, 11 daños) es propia de AgentDoG2; su cobertura fuera de ese marco no está garantizada.
- Los benchmarks ATBench-Pro y ManipulationArena son desarrollados por el mismo laboratorio que el modelo, por lo que existe riesgo de sesgo de evaluación; se recomienda validación independiente.
- Idiomas soportados no declarados: el comportamiento multilingüe es incierto y debe validarse antes de desplegar en entornos no ingleses.
- Licencia llama3.1: uso comercial permitido bajo la Llama 3.1 Community License, con obligaciones de atribución, restricciones de uso (incluida la cláusula de 700 millones de usuarios mensuales para licencia adicional) y requisitos de denominación; revisar el texto completo antes de producción.
- Longitud de contexto efectiva no documentada para este fine-tuning; aunque el modelo base soporta 128K, el ajuste podría haber alterado el comportamiento en contextos largos.
- Al ser un guardrail, sus falsos negativos tienen consecuencias de seguridad directas; se recomienda combinarlo con AgentDoG-Step a nivel de acción y con validación humana en flujos críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/Llama-3.1-AgentDoG2-8B
- Repositorio GitHub de AgentDoG: https://github.com/AI45Lab/AgentDoG
- Colección de modelos y datasets AgentDoG2: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Página del proyecto AgentDoG2: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Guía de inicio (auditoría de trayectorias con transformers): https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
