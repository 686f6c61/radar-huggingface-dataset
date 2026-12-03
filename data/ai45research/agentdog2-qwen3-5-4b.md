# AI45Research/AgentDoG2-Qwen3.5-4B

## Resumen

AgentDoG2-Qwen3.5-4B es un modelo de guardia (guardrail) generativo especializado en la evaluacion de seguridad de trayectorias de agentes de larga duracion (long-horizon). Lo desarrolla el Shanghai Artificial Intelligence Laboratory (AI45Lab) como parte del framework AgentDoG2, un sistema de alineamiento orientado a riesgos emergentes en tareas de agentes. A diferencia de un LLM conversacional al uso, el modelo recibe una trayectoria completa de acciones de agente y emite un veredicto de seguridad junto con un diagnostico estructurado de riesgo.

El modelo se construye mediante fine-tuning supervisado sobre Qwen3.5-4B-Base, un transformer denso de 4.539 millones de parametros. Su rol dentro del ecosistema AgentDoG2 es la variante de diagnostico generativo: frente a AgentDoG-Jev (evaluacion binaria en un solo pase) y AgentDoG-Step (evaluacion de la siguiente accion antes de ejecutarse), esta version produce juicios estructurados y razonados sobre trayectorias completas.

Es relevante ahora porque aborda un problema creciente: los agentes autonomos ejecutan cadenas largas de acciones donde riesgos como manipulacion encubierta de objetivos, violaciones de autoridad o perdida de control no son detectables accion a accion. La taxonomia del framework cubre 18 fuentes de riesgo, 21 modos de fallo y 11 danos del mundo real, y se evalua sobre los benchmarks ATBench-Pro y ManipulationArena. La licencia Apache 2.0 facilita su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B-Base) |
| Parametros totales | 4.539.265.536 (~4,54B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer denso de aproximadamente 4,54 mil millones de parametros, y se especializa mediante fine-tuning para la tarea de clasificacion y diagnostico de trayectorias de agentes. La arquitectura subyacente es la del checkpoint base de Qwen3.5; la model card no detalla la configuracion interna (numero de capas, dimension oculta, atencion) ni la ventana de contexto nativa.

El entrenamiento se enmarca en el framework AgentDoG2, que combina una taxonomia de riesgos de largo horizonte con datos de trayectorias etiquetadas. El modelo aprende a emitir veredictos de seguridad y diagnosticos estructurados sobre secuencias de acciones de agente, no sobre turnos conversacionales aislados. La model card menciona el uso de "atribucion de fallos" dentro del ciclo SafeRSI para mejorar el arnes de ejecucion, pero no especifica el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El pipeline declarado es text-generation con soporte de image-text-to-text en los tags, aunque la model card no documenta capacidades de vision.

## Capacidades

- Diagnostico generativo de trayectorias: analiza una secuencia completa de acciones de agente y emite un veredicto de seguridad con justificacion estructurada.
- Clasificacion de riesgo segun taxonomia ampliada: 18 fuentes de riesgo, 21 modos de fallo y 11 danos del mundo real.
- Deteccion de manipulacion encubierta de objetivos (covert goal manipulation) y violaciones de autoridad u obligacion.
- Deteccion de perdida de control en tareas de largo horizonte.
- Generacion de texto y razonamiento derivados del modelo base Qwen3.5.
- Soporte de tool calling / function calling: no documentado explicitamente en la model card.
- Soporte de agentes multi-paso: si, el modelo esta disenado especificamente para auditar trayectorias de agentes.
- Capacidades multilingues: no documentadas.
- Modo thinking: no documentado; la model card no menciona etiquetas think para esta variante.

## Casos de uso

- Auditoria de seguridad de agentes en produccion: se integra como capa de evaluacion que recibe la traza completa de un agente (llamadas a herramientas, decisiones intermedias) y devuelve un veredicto con el riesgo identificado, permitiendo bloquear o marcar ejecuciones antes de que causen dano.
- Monitorizacion de manipulacion encubierta: el modelo esta entrenado para detectar planes de ataque que redirigen sutilmente el objetivo del agente a lo largo de varios pasos, un patron invisible para guardrails por turno.
- Cumplimiento de politicas de autoridad y obligacion: en entornos empresariales donde un agente actua en nombre de un usuario, el modelo detecta acciones que exceden el mandato delegado.
- Evaluacion de benchmarks de seguridad: se usa para puntuar trayectorias en ATBench-Pro y ManipulationArena, generando diagnosticos finos que complementan las metricas binarias.
- Generacion de datos de alineamiento: sus diagnosticos atribuidos alimentan el ciclo SafeRSI para mejorar el arnes de ejecucion y la politica de completado de tareas del agente auditado.
- Intervencion en tiempo de ejecucion combinada con AgentDoG-Step: mientras Step evalua la siguiente accion, esta variante generativa puede auditar periodicamente la trayectoria acumulada y aportar contexto de riesgo de largo plazo.
- Investigacion en seguridad de agentes: su tamano de 4B permite ejecutarlo en infraestructura modesta para experimentar con taxonomias y protocolos de auditoria sin depender de APIs externas.

## Benchmarks y rendimiento

La model card incluye una figura de rendimiento (F1 de la clase insegura frente a coste de API en ATBench, latencia de decision binaria y precision de diagnostico fino en ATBench), pero no presenta los valores numericos en texto. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB para contexto moderado.
- Cuantizacion a 8 bits: alrededor de 4,5-5 GB de pesos; a 4 bits, alrededor de 2,5-3 GB. No se publican variantes GGUF oficiales, por lo que habria que generarlas.
- GPU recomendadas: A100, H100 o L40S para despliegue de produccion con throughput alto; RTX 4090 (24 GB) para FP16 con comodidad.
- Cabe en GPU de consumo: si. En RTX 4090 en FP16; en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) mediante cuantizacion.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM y TGI para servir a escala; llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles. La model card menciona comparativas de latencia y speedups en su figura, pero sin cifras en texto.

## Comparativa con modelos similares

| Modelo | Parametros | Rol | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentDoG2-Qwen3.5-4B | ~4,54B | Diagnostico generativo de trayectorias | No disponible | Apache 2.0 | Hugging Face |
| AgentDoG-Jev-Qwen3.5-4B | ~4B | Juicio binario de seguridad en un solo pase | No disponible | No disponible | Hugging Face |
| AgentDoG2-Qwen3.5-9B | ~9B | Diagnostico generativo de trayectorias | No disponible | No disponible | Hugging Face |
| Llama-3.1-AgentDoG2-8B | ~8B | Diagnostico generativo de trayectorias | No disponible | No disponible | Hugging Face |

La comparativa se limita a la propia familia AgentDoG2, ya que la informacion proporcionada no incluye datos de rendimiento frente a guardrails de terceros (Llama Guard, ShieldGemma u otros). No disponible para comparaciones cruzadas con cifras.

## Limitaciones y advertencias

- Modelo especializado, no conversacional general: su uso previsto es la auditoria de trayectorias; emplearlo como asistente general daria resultados pobres.
- Riesgo de alucinacion en el diagnostico: al ser generativo, puede producir justificaciones plausibles pero incorrectas sobre el riesgo detectado; conviene validar con la variante Jev (binaria) en decisiones criticas.
- Sesgos: no documentados en la model card; al derivar de Qwen3.5-Base hereda los sesgos del corpus de entrenamiento original, no cuantificados aqui.
- Cobertura de idiomas no declarada: no hay garantia de rendimiento fuera del ingles, idioma probable de los datos de entrenamiento.
- Contexto maximo no documentado: las trayectorias de largo horizonte pueden exceder la ventana del modelo; no se especifica el limite.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre falsos negativos en seguridad recae en el integrador.
- No se publican variantes cuantizadas oficiales; el despliegue en hardware limitado exige conversion propia.
- Fecha de creacion en 2026 y ausencia de likes/descargas altas (865 descargas): ecosistema aun joven, con poca validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-4B
- Repositorio GitHub: https://github.com/AI45Lab/AgentDoG
- Coleccion de modelos y datasets: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Pagina del proyecto: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Guia de inicio (transformers): https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
