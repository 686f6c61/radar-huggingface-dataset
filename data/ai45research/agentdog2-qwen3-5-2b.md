# AI45Research/AgentDoG2-Qwen3.5-2B

## Resumen

AgentDoG2-Qwen3.5-2B es un modelo de tipo guardrail generativo desarrollado por AI45Research (Shanghai Artificial Intelligence Laboratory) para la auditoría de seguridad de trayectorias de agentes en tareas de horizonte largo. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-2B-Base, con 2.213.241.664 parámetros, orientado a clasificar y diagnosticar riesgos emergentes en ejecuciones de agentes autónomos, más allá de la simple moderación de contenido de un único turno.

El modelo resuelve un problema específico: los agentes que ejecutan cadenas largas de acciones pueden incurrir en riesgos que no se detectan evaluando mensajes aislados, como la manipulación encubierta de objetivos, la violación de autoridad u obligaciones, o la pérdida de control. AgentDoG2 genera veredictos de seguridad estructurados y diagnósticos de riesgo a nivel de trayectoria, apoyándose en una taxonomía ampliada que cubre 18 fuentes de riesgo, 21 modos de fallo y 11 daños del mundo real.

Es relevante ahora porque el ecosistema de agentes basados en LLM está pasando de prototipos a despliegues con herramientas y ejecución multi-paso, y la seguridad a nivel de trayectoria se ha convertido en un cuello de botella operativo. El modelo forma parte de una familia más amplia (AgentDoG2, AgentDoG-Jev y AgentDoG-Step) que cubre diagnóstico generativo, evaluación binaria en un solo pase y evaluación de la siguiente acción antes de su ejecución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-2B-Base) |
| Parámetros totales | 2.213.241.664 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información proporcionada (repo en safetensors; el modelo base admite cuantizaciones estándar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-generation |
| Modalidad declarada | image-text-to-text (según tags), aunque la model card describe uso de clasificación de trayectorias de texto |
| Tamaño del repo | 4,5 GB |
| Descargas | 833 |
| Fecha de creación | 2026-11-29 |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B-Base mediante fine-tuning supervisado. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La información disponible indica que el entrenamiento está orientado a la tarea de clasificación y diagnóstico de trayectorias de agentes (trajectory-classification), con etiquetas de seguridad y diagnóstico estructurado.

La innovación principal no está en la arquitectura base, sino en el marco AgentDoG2 que lo rodea: una taxonomía de riesgo de horizonte largo (18 fuentes de riesgo, 21 modos de fallo, 11 daños reales), dos benchmarks complementarios (ATBench-Pro para trayectorias completas y ManipulationArena para manipulación encubierta de objetivos) y el bucle SafeRSI, que utiliza los fallos atribuidos por el modelo para mejorar el arnés de ejecución y la política de completado de tareas del agente, además de permitir intervención en tiempo de ejecución mediante AgentDoG-Step.

## Capacidades

- Generación de veredictos de seguridad estructurados a nivel de trayectoria completa de agente.
- Diagnóstico de riesgo fino: identificación de fuentes de riesgo, modos de fallo y daños reales según la taxonomía AgentDoG2.
- Detección de manipulación encubierta de objetivos (covert goal manipulation) en planes de ataque adaptados a la ejecución en vivo.
- Detección de violaciones de autoridad y obligaciones, y de pérdida de control en cadenas de acciones.
- Clasificación de trayectorias (trajectory-classification) como tarea principal.
- Soporte de conversación multi-turno (tag conversational) para procesar historiales de interacción agente-entorno.
- Capacidad multimodal declarada en los tags (image-text-to-text), aunque la model card se centra en trayectorias textuales.
- Integración en pipelines de evaluación y defensa mediante el ecosistema AgentDoG (Jev para decisión binaria en un pase, Step para evaluación pre-ejecución).

## Casos de uso

- Auditoría de seguridad de agentes en producción: el modelo recibe la trayectoria completa de un agente (pensamientos, llamadas a herramientas, resultados) y emite un veredicto estructurado con el riesgo detectado, permitiendo bloquear o revisar ejecuciones antes de que causen daño.
- Monitorización de agentes con acceso a herramientas sensibles: en entornos donde el agente puede ejecutar comandos, enviar correos o modificar sistemas, AgentDoG2 actúa como capa de revisión posterior a cada sesión para detectar violaciones de autoridad u obligaciones.
- Detección de manipulación de objetivos: combinado con ManipulationArena, permite evaluar si un agente ha sido desviado de su objetivo legítimo mediante instrucciones inyectadas o planes de ataque reutilizables.
- Evaluación de proveedores de agentes: un equipo de plataforma puede usar el modelo para comparar el comportamiento de seguridad de distintos agentes sobre el mismo conjunto de tareas de horizonte largo, con diagnósticos homogéneos basados en la taxonomía AgentDoG2.
- Mejora iterativa del arnés de ejecución (SafeRSI): los fallos atribuidos por AgentDoG2 alimentan la evolución del harness y de la política de completado de tareas, cerrando el bucle entre evaluación y mitigación.
- Investigación en seguridad de agentes: servir como juez automático en experimentos académicos sobre riesgo emergente, sustituyendo anotación humana en la clasificación de trayectorias a gran escala.
- Filtrado de datos de entrenamiento para agentes: clasificar trayectorias sintéticas o recolectadas y descartar aquellas con riesgo alto antes de usarlas en fine-tuning.

## Benchmarks y rendimiento

La model card referencia resultados en ATBench (F1 de la clase insegura frente a coste de API, latencia de decisión binaria y precisión de diagnóstico fino) y en ATBench-Pro y ManipulationArena, pero los valores numéricos no se incluyen en el texto proporcionado; aparecen únicamente en figuras (figs/abstract.png y figs/abstract.pdf) no accesibles en esta información.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 4,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 6-8 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 2,2-3 GB de pesos; en 4 bits: alrededor de 1,2-1,5 GB.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 sin problemas en FP16; en 4 bits cabe en GPUs de 4-6 GB.
- GPU de datacenter recomendadas para throughput alto: A100, H100, L40S; también válidas A10G y T4 para despliegues ligeros.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF (no se distribuye GGUF en el repo).
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona comparativas de latencia de decisión binaria frente a otros guardrails, pero sin cifras en el texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentDoG2-Qwen3.5-2B | 2,2B | no disponible | Diagnóstico generativo de trayectorias | Apache 2.0 | Hugging Face |
| AgentDoG-Jev-Qwen3.5-2B | 2B | no disponible | Decisión binaria de seguridad en un solo pase | no disponible | Hugging Face |
| AgentDoG2-Qwen3.5-0.8B | 0,8B | no disponible | Diagnóstico generativo de trayectorias | no disponible | Hugging Face |
| AgentDoG2-Qwen3.5-4B | 4B | no disponible | Diagnóstico generativo de trayectorias | no disponible | Hugging Face |
| Llama-3.1-AgentDoG2-8B | 8B | no disponible | Diagnóstico generativo de trayectorias | no disponible | Hugging Face |

La comparación con guardrails de propósito general (por ejemplo, clasificadores de moderación de contenido de un solo turno) no está disponible en la información proporcionada. Dentro de la propia familia, AgentDoG2-2B ofrece el equilibrio entre coste y capacidad de diagnóstico generativo, mientras que AgentDoG-Jev-2B está optimizado para latencia baja en decisión binaria.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de sesgo; no hay información sobre comportamiento diferencial por idioma, dominio o demografía.
- Riesgo de alucinación en el diagnóstico: al ser un modelo generativo, puede producir justificaciones de riesgo plausibles pero incorrectas; conviene validar contra la taxonomía y, en producción, complementar con AgentDoG-Jev para decisión binaria.
- Idiomas soportados no declarados; no se garantiza un rendimiento uniforme fuera del inglés.
- Longitud de contexto no especificada, lo que impide planificar con precisión el truncado de trayectorias largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B-Base puede tener condiciones adicionales que conviene revisar antes de desplegar.
- El modelo está especializado en seguridad de agentes; no debe usarse como modelo de propósito general para generación de texto o código.
- El rendimiento reportado en la model card corresponde a figuras no verificables en esta información; no se deben citar cifras sin consultar el informe técnico.
- El número de descargas (833) y la ausencia de likes sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-2B
- Repositorio GitHub: https://github.com/AI45Lab/AgentDoG
- Colección de modelos y datasets: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Página del proyecto: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Guía de inicio (transformers): https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Checkpoint relacionado AgentDoG-Jev-Qwen3.5-2B: https://huggingface.co/AI45Research/AgentDoG-Jev-Qwen3.5-2B
