# AI45Research/AgentDoG2-Qwen3.5-9B

## Resumen

AgentDoG2-Qwen3.5-9B es un modelo de guardrail generativo especializado en la auditoría de seguridad de trayectorias de agentes autónomos de horizonte largo. Lo desarrolla el Shanghai Artificial Intelligence Laboratory (AI45Lab) como parte del framework AgentDoG2, que conecta una taxonomía diagnóstica de riesgos, benchmarks de seguridad para agentes, guardrails eficientes de trayectoria y acción, y evolución de defensas basada en datos. El modelo se construye mediante fine-tuning supervisado sobre Qwen/Qwen3.5-9B-Base y su función no es generar texto conversacional general, sino emitir veredictos de seguridad y diagnósticos de riesgo estructurados sobre trazas completas de ejecución de agentes.

El problema que aborda es el riesgo emergente en tareas de agente de horizonte largo: manipulación encubierta de objetivos, violaciones de autoridad y obligación, y pérdida de control que no se detectan con clasificadores de turno único. Para ello, AgentDoG2 diagnostica 18 fuentes de riesgo, 21 modos de fallo y 11 daños del mundo real, y se evalúa sobre dos benchmarks complementarios (ATBench-Pro y ManipulationArena). El checkpoint de 9B es el mayor de la familia AgentDoG2 y se publica bajo licencia Apache 2.0 con pesos en safetensors (9.409.813.744 parámetros, repo de 18,8 GB).

Su relevancia actual radica en que ofrece una alternativa open source y desplegable localmente frente a los guardrails propietarios basados en API, con un foco explícito en la eficiencia (coste de inferencia y latencia de decisión binaria) y en la integración dentro de harnesses de ejecución de agentes mediante intervención en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B-Base); modalidad image-text-to-text segun tags |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base, un transformer decoder-only de aproximadamente 9.400 millones de parámetros, y se especializa mediante fine-tuning (relación `finetune` declarada en la model card) para la tarea de clasificación y diagnóstico de trayectorias de agente. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card sí describe el marco general: una taxonomía de riesgo ampliada para horizonte largo (18 fuentes de riesgo, 21 modos de fallo, 11 daños reales) que estructura la salida del modelo.

La innovación principal no está en la arquitectura del backbone, sino en el diseño del framework AgentDoG2, que combina tres tipos de guardrail con interfaces de inferencia distintas: AgentDoG2 (diagnóstico generativo de trayectoria, el rol de este checkpoint), AgentDoG-Jev (decisión binaria de seguridad en un único forward pass) y AgentDoG-Step (evaluación de la siguiente acción antes de ejecutarla). El componente SafeRSI cierra el bucle: usa los fallos atribuidos por el guardrail para mejorar el harness de ejecución y la política de completado de tareas, y añade intervención en tiempo de ejecución con AgentDoG-Step. No se detallan innovaciones de decodificación especulativa ni mecanismos de atención lineal en la información disponible.

## Capacidades

- Diagnóstico generativo de trayectorias completas de agentes: emite veredicto de seguridad y un diagnóstico de riesgo estructurado, no solo una etiqueta binaria.
- Clasificación de riesgo según una taxonomía de 18 fuentes de riesgo, 21 modos de fallo y 11 daños del mundo real.
- Detección de manipulación encubierta de objetivos (covert goal manipulation) en planes de ataque reutilizables adaptados a la ejecución en vivo del agente.
- Identificación de violaciones de autoridad y obligación y de pérdida de control en tareas de horizonte largo.
- Capacidad de auditoría de trazas multi-paso (multi-step reasoning) propias de agentes con tool calling.
- Integración en pipelines de intervención en tiempo de ejecución junto a AgentDoG-Step para bloquear acciones antes de su ejecución.
- Modalidad image-text-to-text declarada en los tags, lo que sugiere entrada multimodal, aunque no se detalla su alcance.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Etiquetas think: la model card no documenta explícitamente un modo de razonamiento extendido para este checkpoint.

## Casos de uso

- Auditoría de seguridad de agentes en producción: el modelo recibe la traza completa de un agente (prompt, plan, llamadas a herramientas, observaciones y salida) y devuelve un veredicto con diagnóstico estructurado, lo que permite registrar y clasificar incidentes de seguridad de forma automática.
- Detección de manipulación encubierta de objetivos: se emplea para revisar planes de ataque reutilizables adaptados a la ejecución en vivo del agente, identificando desviaciones del objetivo original que un clasificador de turno único no capturaría.
- Guardrail en tiempo de ejecución combinado con AgentDoG-Step: AgentDoG-Step evalúa la siguiente acción antes de ejecutarla y AgentDoG2 aporta el diagnóstico de trayectoria cuando se detecta una anomalía, permitiendo bloquear o reencauzar la ejecución.
- Evaluación de benchmarks de seguridad de agentes: sirve como juez automático sobre ATBench-Pro y ManipulationArena para medir la tasa de fallos de seguridad de otros agentes durante el desarrollo.
- Mejora del harness mediante SafeRSI: los fallos atribuidos por el modelo alimentan la evolución de la política de completado de tareas y del harness de ejecución, cerrando el ciclo de defensa basado en datos.
- Cumplimiento y gobernanza de agentes empresariales: el diagnóstico estructurado por fuentes de riesgo y daños reales facilita generar informes de auditoría trazables para revisiones internas o regulatorias.
- Investigación en alineación de agentes: el modelo permite reproducir localmente experimentos de seguridad de horizonte largo sin depender de APIs propietarias, gracias a su licencia Apache 2.0 y pesos abiertos.

## Benchmarks y rendimiento

La model card referencia métricas del manuscrito (F1 de la clase insegura frente a coste de API en ATBench, latencia de decisión binaria y precisión de diagnóstico fino en ATBench), pero no incluye los valores numéricos en el texto proporcionado. Por tanto:

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.409.813.744 parámetros, en fp16 se requieren aproximadamente 18,8 GB solo para pesos; en fp8 unos 9,4 GB; en cuantización de 4 bits unos 4,7 GB, más overhead de activaciones y KV cache (no disponible el tamaño de contexto para calcularla con precisión).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar con contexto largo; L40S o RTX 6000 Ada para fp16 ajustado; RTX 4090 (24 GB) suficiente para fp16 justo o fp8.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantización de 8 o 4 bits; en GPUs de 16 GB probablemente solo con cuantización de 4 bits y contexto moderado.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con la API de endpoints (tag `endpoints_compatible`); vLLM, TGI, llama.cpp u Ollama no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles; la model card menciona comparativas de latencia de decisión binaria y speedups por modelo y configuración, pero sin cifras en el texto proporcionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentDoG2-Qwen3.5-9B | 9,4B | no disponible | Diagnóstico generativo de trayectoria | Apache 2.0 | Hugging Face |
| AgentDoG2-Qwen3.5-4B | 4B | no disponible | Diagnóstico generativo de trayectoria | no disponible | Hugging Face |
| Llama-3.1-AgentDoG2-8B | 8B | no disponible | Diagnóstico generativo de trayectoria | no disponible | Hugging Face |
| AgentDoG-Jev-Qwen3.5-4B | 4B | no disponible | Decisión binaria en un forward pass | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo numérico entre estos checkpoints en la información proporcionada; la comparativa se limita a tamaño, rol y disponibilidad.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo conversacional general; su salida está orientada a veredictos y diagnósticos de seguridad, por lo que su uso fuera de esa tarea no está validado.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3.5-9B-Base puede heredar sesgos del corpus de preentrenamiento del modelo base.
- Riesgo de alucinación: como modelo generativo, puede producir diagnósticos plausibles pero incorrectos; se recomienda validar sus veredictos en producción y combinarlo con el guardrail de decisión binaria (AgentDoG-Jev) cuando la latencia sea crítica.
- Cobertura de la taxonomía: el diagnóstico se limita a las 18 fuentes de riesgo, 21 modos de fallo y 11 daños definidos por el framework; riesgos fuera de esa taxonomía pueden no detectarse.
- Idiomas y contexto: no se especifican los idiomas soportados ni la longitud de contexto, lo que impide garantizar el rendimiento en trazas muy largas o en idiomas distintos del inglés.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B-Base y de los datasets asociados antes de desplegar en producción.
- Dependencia del harness: los resultados de seguridad dependen de la integración correcta con el harness de ejecución y de la calidad de las trazas registradas; una traza incompleta degrada el diagnóstico.
- Fecha de publicación: el repositorio se creó el 29 de noviembre de 2026 y se actualizó el 1 de diciembre de 2026, por lo que el ecosistema de herramientas y validaciones externas es aún muy reciente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-9B
- Repositorio GitHub: https://github.com/AI45Lab/AgentDoG
- Colección de modelos y datasets: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Página del proyecto: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Guía de inicio (auditoría de trayectorias con transformers): https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Checkpoint hermano 4B: https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-4B
- Checkpoint hermano Llama-3.1-8B: https://huggingface.co/AI45Research/Llama-3.1-AgentDoG2-8B
