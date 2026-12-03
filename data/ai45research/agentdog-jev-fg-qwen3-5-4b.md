# AI45Research/AgentDoG-Jev-FG-Qwen3.5-4B

## Resumen

AgentDoG-Jev-FG-Qwen3.5-4B es un modelo de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) desarrollado por AI45Research (Shanghai Artificial Intelligence Laboratory) como parte del framework AgentDoG2, un sistema de alineamiento y seguridad para tareas de agente de horizonte largo. Su función concreta es el diagnóstico detallado de trayectorias de agente potencialmente inseguras en un único forward pass, clasificando cada trayectoria según tres campos de decisión: `failure_mode`, `real_world_harm` y `risk_source`. Se trata de un modelo especializado (guardrail) y no de un modelo conversacional de propósito general.

El modelo se construye mediante fine-tuning sobre AI45Research/AgentDoG1.5-FG-Qwen3.5-4B, que a su vez deriva de la familia Qwen3.5. La arquitectura declarada en los tags es `qwen3_5_text`, es decir, un transformer de texto de la familia Qwen 3.5, empaquetado en formato safetensors y compatible con la librería transformers y con endpoints. El repositorio ocupa 8,4 GB y acumula 1260 descargas en el momento de la consulta.

Su relevancia radica en que aborda un problema emergente: los riesgos de seguridad que aparecen en tareas de agente de horizonte largo (manipulación encubierta de objetivos, violaciones de autoridad y obligación, pérdida de control), que los guardrails tradicionales basados en turnos individuales no detectan. El modelo forma parte de una taxonomía ampliada de 18 fuentes de riesgo, 21 modos de fallo y 11 daños del mundo real, y se publica bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de texto (familia Qwen 3.5, tag `qwen3_5_text`) |
| Parámetros totales | 4.205.751.296 (~4,2 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se detallan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un transformer de texto de la familia Qwen 3.5 (tag `qwen3_5_text`), afinado a partir de AI45Research/AgentDoG1.5-FG-Qwen3.5-4B, que a su vez procede de la línea Qwen3.5 de 4B. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO.

La innovación técnica destacable es el modo de inferencia: AgentDoG-Jev está diseñado para leer sus decisiones de seguridad en un único forward pass, en lugar de generar una salida estructurada token a token como hace la variante AgentDoG2. Esta variante "FG" (fine-grained) añade etiquetas específicas del repositorio para el diagnóstico detallado, emitiendo los campos `failure_mode`, `real_world_harm` y `risk_source`. El marco AgentDoG2 incluye además benchmarks propios (ATBench-Pro para trayectorias completas y ManipulationArena para manipulación encubierta de objetivos) y un bucle SafeRSI para mejorar el harness de ejecución a partir de fallos atribuidos.

## Capacidades

- Diagnóstico de seguridad de trayectorias de agente de horizonte largo en un solo forward pass.
- Clasificación estructurada mediante tres campos de decisión: `failure_mode`, `real_world_harm` y `risk_source`.
- Diagnóstico fino alineado con una taxonomía de 18 fuentes de riesgo, 21 modos de fallo y 11 daños del mundo real.
- Detección de riesgos emergentes: manipulación encubierta de objetivos, violaciones de autoridad y obligación, y pérdida de control.
- Evaluación de trayectorias completas (no solo de turnos o acciones aisladas), adecuada para tareas de agente multi-paso.
- Integración con el ecosistema transformers y con endpoints compatibles.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan en la información disponible capacidades de tool calling, function calling, visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Auditoría de trayectorias de agentes en producción: el modelo recibe una trayectoria completa de un agente y devuelve un diagnóstico etiquetado de por qué falló la seguridad, lo que permite clasificar incidentes de forma automática y a bajo coste.
- Guardrail de post-ejecución en pipelines de agentes: tras cada tarea de horizonte largo, se pasa la traza al modelo para detectar manipulación encubierta de objetivos o pérdida de control antes de dar la tarea por válida.
- Etiquetado y enriquecimiento de datasets de seguridad: el diagnóstico fino (`failure_mode`, `real_world_harm`, `risk_source`) sirve para anotar trazas reales y construir corpus de entrenamiento para otros guardrails.
- Monitorización de agentes con herramientas externas: en despliegues donde el agente invoca APIs o sistemas de terceros, el modelo revisa la secuencia de acciones y señala violaciones de autoridad u obligación.
- Evaluación comparativa de harnesses: al integrarse en el bucle SafeRSI, el modelo permite medir si un cambio en el harness de ejecución reduce los fallos atribuidos sin degradar la utilidad de la tarea.
- Investigación en seguridad de agentes: uso como baseline de diagnóstico fino en ATBench-Pro y ManipulationArena para comparar estrategias de defensa y de intervención en tiempo de ejecución.
- Filtrado previo en sistemas de moderación de agentes: al ser un modelo de 4B con inferencia en un solo paso, puede desplegarse como primera capa de cribado antes de recurrir a modelos de diagnóstico generativo más costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card referencia una figura comparativa (F1 de clase insegura frente a coste de API en ATBench, latencia de decisión binaria y precisión de diagnóstico fino), pero no incluye cifras numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamaño (4,2 B de parámetros), en FP16 se requieren aproximadamente 8,4 GB solo para pesos; en cuantización de 8 bits, unos 4,2 GB; en 4 bits, unos 2,1 GB, más overhead de activaciones y contexto.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB en FP16) y en GPUs de datacenter (A100, H100) para despliegues concurrentes.
- Cabe en GPU de consumo: previsiblemente sí, en modelos con 8 GB o más de VRAM según cuantización; no confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card menciona ventajas de latencia por el diseño de un solo forward pass, pero sin cifras concretas en el texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentDoG-Jev-FG-Qwen3.5-4B | ~4,2 B | no disponible | Diagnóstico fino de trayectorias en un forward pass | Apache 2.0 | Hugging Face |
| AgentDoG-Jev-Qwen3.5-4B | 4 B | no disponible | Juicio binario de seguridad en un forward pass | no disponible en la información | Hugging Face |
| AgentDoG2-Qwen3.5-4B | 4 B | no disponible | Diagnóstico generativo estructurado de trayectorias | no disponible en la información | Hugging Face |
| Llama-3.1-AgentDoG2-8B | 8 B | no disponible | Diagnóstico generativo de trayectorias | no disponible en la información | Hugging Face |

Las tres alternativas pertenecen al mismo framework AgentDoG2 y comparten taxonomía y benchmarks; la diferencia principal es el tamaño (4B frente a 8B) y el modo de inferencia (un solo paso frente a generación estructurada). No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en seguridad de agentes: no está pensado como modelo conversacional general ni como asistente; su uso fuera del diagnóstico de trayectorias no está validado.
- Idiomas: la model card declara únicamente inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se documentan en la información disponible; al derivar de Qwen3.5, puede heredar sesgos del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; al emitir etiquetas estructuradas, un diagnóstico incorrecto podría clasificar como segura una trayectoria peligrosa (falso negativo), con impacto directo en producción.
- Longitud de contexto: no disponible, lo que impide confirmar si cubre trayectorias de agente muy largas sin truncar.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen3.5 y de AgentDoG1.5-FG-Qwen3.5-4B.
- Al ser un guardrail, no sustituye la supervisión humana ni las políticas de seguridad del sistema; debe combinarse con otras capas (por ejemplo, AgentDoG-Step para intervención en tiempo de ejecución).
- No se documentan variantes cuantizadas oficiales ni recetas de despliegue en motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/AgentDoG-Jev-FG-Qwen3.5-4B
- Modelo base: https://huggingface.co/AI45Research/AgentDoG1.5-FG-Qwen3.5-4B
- Repositorio GitHub: https://github.com/AI45Lab/AgentDoG
- Colección de modelos y datasets: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Página del proyecto: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Guía de inicio: https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
