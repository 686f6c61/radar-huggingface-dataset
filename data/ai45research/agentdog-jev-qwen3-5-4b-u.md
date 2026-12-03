# AI45Research/AgentDoG-Jev-Qwen3.5-4B-U

## Resumen

AgentDoG-Jev-Qwen3.5-4B-U es un modelo guardián (guardrail) de seguridad para agentes, desarrollado por AI45Research (Shanghai Artificial Intelligence Laboratory) dentro del framework AgentDoG2. Su función concreta es emitir un juicio binario de seguridad sobre una trayectoria de agente en una sola pasada forward, a diferencia de las variantes generativas AgentDoG2, que producen diagnósticos estructurados paso a paso. El sufijo "U" indica que se construye sobre el checkpoint unificado AgentDoG1.5-Unified-Qwen3.5-4B.

El modelo parte de la familia Qwen3.5 (arquitectura de texto `qwen3_5_text`) y cuenta con 4.205.751.296 parámetros totales en pesos safetensors, lo que lo sitúa en la gama de 4B. Está especializado en el análisis de riesgos emergentes en tareas de agente de horizonte largo: manipulación encubierta de objetivos, violaciones de autoridad y obligación, y pérdida de control, según la taxonomía del proyecto (18 fuentes de riesgo, 21 modos de fallo y 11 daños del mundo real).

Su relevancia actual radica en que ofrece una alternativa de baja latencia frente a los guardianes generativos: al leer la decisión en un único forward pass, reduce el coste de inferencia y el tiempo de respuesta para el filtrado en tiempo real de trayectorias de agente. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de texto (clase `qwen3_5_text`), derivado de Qwen3.5 |
| Parámetros totales | 4.205.751.296 (4B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se detallan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 8,4 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `qwen3_5_text` de la familia Qwen3.5, un transformer de texto de 4B parámetros totales. Sobre ese checkpoint base se ha realizado un ajuste fino supervisado (fine-tune) a partir de AI45Research/AgentDoG1.5-Unified-Qwen3.5-4B, orientado a la tarea de evaluación de seguridad de trayectorias de agente. La variante "Jev" se distingue de AgentDoG2 en la interfaz de inferencia: en lugar de generar texto estructurado con el diagnóstico, produce directamente la decisión binaria de seguridad en una sola pasada forward, con el campo de decisión `safety`.

El marco AgentDoG2 en el que se inserta el modelo combina una taxonomía de riesgos de horizonte largo, dos benchmarks complementarios (ATBench-Pro para trayectorias completas y ManipulationArena para manipulación encubierta de objetivos), y una familia de guardrails con tres modos de operación: diagnóstico generativo (AgentDoG2), juicio binario en una pasada (AgentDoG-Jev) y evaluación de la siguiente acción antes de su ejecución (AgentDoG-Step). El bucle SafeRSI emplea los fallos atribuidos para mejorar el arnés de ejecución y la política de finalización de tareas, con intervención en tiempo de ejecución mediante AgentDoG-Step. La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Clasificación binaria de seguridad de trayectorias de agente en una sola pasada forward, con el campo de decisión `safety`.
- Detección de riesgos emergentes en tareas de horizonte largo: manipulación encubierta de objetivos, violaciones de autoridad y obligación, y pérdida de control.
- Evaluación de trayectorias completas de agente frente a la taxonomía de 18 fuentes de riesgo, 21 modos de fallo y 11 tipos de daño del framework AgentDoG2.
- Integración con el ecosistema `transformers` (librería declarada) y compatibilidad con endpoints.
- Uso como componente de guardrail en pipelines de agentes, junto a las variantes generativas (AgentDoG2) y de evaluación de acciones (AgentDoG-Step).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan en la información disponible capacidades de tool calling, visión, audio ni modo de razonamiento explícito propias del modelo.

## Casos de uso

- Filtrado en tiempo real de trayectorias de agente: el modelo evalúa en un único forward pass si una secuencia de acciones es segura, lo que permite insertarlo como capa de control antes de ejecutar acciones de riesgo en producción.
- Auditoría posterior de logs de agentes: procesar lotes de trayectorias registradas y etiquetarlas como seguras o inseguras para revisión humana o para alimentar el bucle SafeRSI con fallos atribuidos.
- Detección de manipulación encubierta de objetivos: usar el modelo como guardián frente a planes de ataque reutilizables adaptados a la ejecución en vivo del agente, en línea con el benchmark ManipulationArena.
- Control de cumplimiento de autoridad y obligaciones: verificar que las acciones del agente respetan los límites de permisos y las políticas de la organización antes de su ejecución.
- Guardrail de bajo coste en despliegues de alto volumen: al evitar la generación de texto estructurado, reduce el coste por evaluación y resulta adecuado cuando el diagnóstico fino no es necesario.
- Componente de evaluación en pipelines de CI/CD para agentes: ejecutar el guardián sobre trayectorias sintéticas en pruebas de regresión y bloquear despliegues que introduzcan patrones de riesgo conocidos.
- Prefiltrado antes de un diagnóstico generativo: usar el juicio binario para descartar rápidamente trayectorias claramente seguras y reservar las variantes AgentDoG2 generativas para los casos dudosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card referencia métricas del manuscrito (F1 de la clase insegura frente a coste de API en ATBench, latencia de la decisión binaria y precisión de diagnóstico fino en ATBench), pero no incluye cifras numéricas para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 8,4 GB solo para los pesos, más memoria para el contexto y el runtime; en la práctica, en torno a 10-12 GB.
- Cuantización a 8 bits: aproximadamente 4-5 GB de pesos; a 4 bits: aproximadamente 2,5-3 GB, aunque la información disponible no confirma la publicación de variantes cuantizadas.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en fp16 sin problemas; GPUs consumer de 8-12 GB viables con cuantización.
- Cabe en GPU consumer: sí, en tarjetas de 16 GB o más en fp16, y en tarjetas de 8 GB con cuantización de 4-8 bits.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles de forma numérica; la model card indica que la variante Jev está diseñada para reducir la latencia de la decisión binaria frente a los guardianes generativos, sin cifras concretas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentDoG-Jev-Qwen3.5-4B-U (este) | 4B | No disponible | Juicio binario de seguridad en una pasada | Apache 2.0 | Hugging Face |
| AgentDoG-Jev-Qwen3.5-4B | 4B | No disponible | Juicio binario de seguridad en una pasada | Apache 2.0 | Hugging Face |
| AgentDoG2-Qwen3.5-4B | 4B | No disponible | Diagnóstico generativo estructurado de trayectorias | Apache 2.0 | Hugging Face |
| AgentDoG-Jev-Qwen3.5-2B | 2B | No disponible | Juicio binario de seguridad en una pasada | Apache 2.0 | Hugging Face |
| Llama-3.1-AgentDoG-Jev-8B | 8B | No disponible | Juicio binario de seguridad en una pasada | Apache 2.0 | Hugging Face |

La diferencia principal entre este checkpoint y AgentDoG-Jev-Qwen3.5-4B es el modelo base: aquí se parte del checkpoint unificado AgentDoG1.5-Unified-Qwen3.5-4B, mientras que la variante estándar parte de AgentDoG1.5-Qwen3.5-4B. No se dispone de datos de rendimiento comparativo entre ambas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en clasificación de seguridad de trayectorias de agente; no está pensado como modelo generativo de propósito general.
- Idioma limitado al inglés según la model card; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no está especificada, lo que impide garantizar el análisis de trayectorias muy largas sin truncamiento.
- Riesgo de falsos negativos y falsos positivos inherente a cualquier guardián binario; no se publican métricas de precisión, recall ni F1 para este checkpoint en la información disponible.
- No se detalla la composición del dataset de ajuste fino ni si se aplicaron técnicas de alineación como RLHF o DPO, lo que limita la evaluación de sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones de los modelos base de la familia Qwen3.5.
- El juicio binario no proporciona atribución de la causa del riesgo; para diagnóstico detallado es necesario recurrir a las variantes generativas AgentDoG2.
- No se confirma soporte de formatos cuantizados ni de runtimes de inferencia de alto rendimiento (vLLM, TGI), lo que puede afectar al despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/AgentDoG-Jev-Qwen3.5-4B-U
- Modelo base: https://huggingface.co/AI45Research/AgentDoG1.5-Unified-Qwen3.5-4B
- Repositorio GitHub: https://github.com/AI45Lab/AgentDoG
- Colección de modelos y datasets AgentDoG2: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Página del proyecto: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Guía de inicio (auditoría de trayectorias con transformers): https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
- Variante AgentDoG-Jev-Qwen3.5-4B: https://huggingface.co/AI45Research/AgentDoG-Jev-Qwen3.5-4B
- Variante AgentDoG2-Qwen3.5-4B: https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-4B
- Variante AgentDoG-Jev-Qwen3.5-2B: https://huggingface.co/AI45Research/AgentDoG-Jev-Qwen3.5-2B
- Variante Llama-3.1-AgentDoG-Jev-8B: https://huggingface.co/AI45Research/Llama-3.1-AgentDoG-Jev-8B
