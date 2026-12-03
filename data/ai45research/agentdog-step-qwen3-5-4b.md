# AI45Research/AgentDoG-Step-Qwen3.5-4B

## Resumen

AgentDoG-Step-Qwen3.5-4B es un modelo guardrail especializado en seguridad de agentes, desarrollado por AI45Research (Shanghai Artificial Intelligence Laboratory) como parte del framework AgentDoG2. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-4B-Base, con 4.659.865.088 parametros totales, orientado a la evaluacion de seguridad de acciones de agentes antes de su ejecucion. Su funcion concreta es actuar como guardia de pre-ejecucion: recibe una accion candidata junto con el historial de interaccion visible y emite un juicio de seguridad.

El modelo aborda un problema creciente en el despliegue de agentes autonomos: los riesgos emergentes en tareas de horizonte largo, donde acciones individualmente inocuas pueden combinarse en trayectorias peligrosas. AgentDoG2 propone una taxonomia ampliada de 18 fuentes de riesgo, 21 modos de fallo y 11 danos del mundo real, e incluye dos benchmarks complementarios (ATBench-Pro y ManipulationArena) para evaluar trayectorias completas y manipulacion encubierta de objetivos.

Este checkpoint concreto (AgentDoG-Step) se distingue de las otras variantes de la familia (AgentDoG2 generativo y AgentDoG-Jev de una sola pasada) por evaluar la siguiente accion antes de ejecutarse, lo que permite intervencion en tiempo de ejecucion dentro de un harness de agente. La licencia Apache 2.0 y su tamano de 4B lo hacen desplegable en infraestructura moderada, y su integracion con SafeRSI permite mejorar tanto la seguridad como la utilidad de tarea de forma conjunta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B-Base), fine-tuning supervisado para guardrail |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9.3 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3.5-4B-Base |
| Tipo de tarea | image-text-to-text, agent-safety, guardrail |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer de 4B parametros, y se ajusta mediante fine-tuning para la tarea especifica de evaluacion de seguridad de acciones de agente. Segun la model card, AgentDoG-Step evalua la siguiente accion candidata junto con el historial de interaccion visible antes de su ejecucion, emitiendo un juicio que permite al harness del agente bloquear o permitir la accion. La familia AgentDoG2 incluye ademas variantes generativas de diagnostico de trayectoria (AgentDoG2) y de evaluacion binaria en una sola pasada (AgentDoG-Jev), lo que sugiere que AgentDoG-Step emplea un formato de salida estructurado orientado a la decision de seguridad.

El framework AgentDoG2 se apoya en una taxonomia de riesgos de horizonte largo (18 fuentes de riesgo, 21 modos de fallo, 11 danos reales) y en los benchmarks ATBench-Pro y ManipulationArena. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El componente SafeRSI del framework utiliza fallos atribuidos para mejorar el harness de ejecucion y la politica de completado de tareas, incorporando la intervencion en tiempo de ejecucion de AgentDoG-Step y evaluando conjuntamente seguridad y utilidad de tarea.

## Capacidades

- Evaluacion de seguridad de acciones de agente antes de su ejecucion (guardia de pre-ejecucion).
- Juicio de seguridad condicionado al historial de interaccion visible, no solo a la accion aislada.
- Deteccion de riesgos de horizonte largo: manipulacion encubierta de objetivos, violaciones de autoridad y obligacion, y perdida de control.
- Integracion en harness de agentes para intervencion en tiempo de ejecucion (bloqueo o permisos de acciones).
- Capacidad multimodal declarada en los tags (image-text-to-text), heredada del pipeline del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a supervision de agentes, no como agente autonomo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: forma parte del framework SafeRSI para mejora iterativa de politicas de seguridad.

## Casos de uso

- Guardia de pre-ejecucion en agentes autonomos: antes de que el agente ejecute una accion (llamada a herramienta, escritura en sistema, envio de mensaje), AgentDoG-Step evalua la accion candidata junto con el historial y permite bloquearla si se detecta riesgo, integrandose en el bucle de control del agente.
- Supervision de tareas de horizonte largo: en flujos multi-paso donde el riesgo emerge de la combinacion de acciones, el modelo aporta contexto del historial visible para detectar manipulacion encubierta de objetivos o violaciones de autoridad.
- Auditoria de trayectorias de agente en produccion: desplegado como capa de seguridad en pipelines de agentes empresariales, registra juicios por accion para trazabilidad y revision posterior.
- Evaluacion de seguridad en entornos de investigacion: utilizado junto con ATBench-Pro y ManipulationArena para medir la robustez de agentes frente a planes de ataque reutilizables adaptados a la ejecucion en vivo.
- Mejora iterativa del harness (SafeRSI): los fallos atribuidos por el guardrail alimentan la evolucion del harness de ejecucion y de la politica de completado de tareas, evaluando seguridad y utilidad de forma conjunta.
- Filtrado de acciones en asistentes con acceso a herramientas: en asistentes que ejecutan codigo, acceden a APIs o modifican sistemas, el modelo actua como capa de validacion previa de bajo coste (4B) frente a alternativas generativas de mayor tamano.
- Investigacion en alineacion y seguridad de agentes: checkpoint de referencia para estudiar guardrails de accion frente a guardrails de trayectoria completa (AgentDoG2) o de decision binaria en una pasada (AgentDoG-Jev).

## Benchmarks y rendimiento

La model card referencia una figura principal (figs/abstract) que compara en ATBench el F1 de la clase insegura frente al coste de API, la latencia de decision binaria y la precision de diagnostico fino. Sin embargo, no se proporcionan tablas numericas con valores concretos en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB en FP16/BF16 para los 4.66B parametros; alrededor de 5-6 GB en cuantizacion de 8 bits y 3-4 GB en 4 bits (estimaciones a partir del tamano de parametros; no confirmadas en la model card).
- GPU recomendadas: A100, H100 o L40S para despliegue de produccion con concurrencia; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, y en 16 GB o mas en precision completa.
- Opciones de despliegue: transformers (libreria declarada), ademas de vLLM, TGI, llama.cpp u Ollama si se generan conversiones GGUF (no confirmadas en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona comparativas de latencia de decision binaria en ATBench sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Rol | Base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentDoG-Step-Qwen3.5-4B | 4.66B | Guardia de pre-ejecucion de accion | Qwen3.5-4B-Base | apache-2.0 | Hugging Face |
| AgentDoG-Jev-Qwen3.5-4B | 4B | Juicio binario de seguridad en una pasada | AgentDoG1.5-Qwen3.5-4B | no disponible | Hugging Face |
| AgentDoG2-Qwen3.5-4B | 4B | Diagnostico generativo de trayectoria | Qwen3.5-4B-Base | no disponible | Hugging Face |
| Llama-3.1-AgentDoG2-8B | 8B | Diagnostico generativo de trayectoria | Llama-3.1-8B | no disponible | Hugging Face |

La comparativa se limita a la propia familia AgentDoG2, ya que no se dispone de datos de modelos guardrail externos en la informacion proporcionada. Las diferencias clave dentro de la familia son el rol (accion vs. trayectoria vs. decision binaria) y el tamano, no la arquitectura base.

## Limitaciones y advertencias

- Es un guardrail, no un modelo de proposito general: su uso previsto es la evaluacion de seguridad de acciones de agente, y emplearlo como generador general producira resultados pobres.
- Riesgo de alucinacion en los juicios: como modelo generativo, puede emitir diagnosticos incorrectos o inconsistentes; conviene calibrar umbrales y monitorizar falsos negativos en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los sesgos del modelo base Qwen3.5-4B-Base.
- Cobertura de la taxonomia: el modelo esta entrenado sobre 18 fuentes de riesgo, 21 modos de fallo y 11 danos reales; riesgos fuera de esa taxonomia pueden no detectarse.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible, lo que dificulta garantizar su comportamiento en conversaciones muy largas o en idiomas distintos del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-4B-Base y citar el framework AgentDoG2.
- Dependencia del harness: su eficacia depende de la integracion correcta en el bucle del agente; una implementacion defectuosa puede omitir acciones o bloquear acciones benignas.
- Datos de evaluacion limitados: no se publican cifras numericas de benchmarks en la informacion disponible, por lo que las afirmaciones de rendimiento deben verificarse de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/AgentDoG-Step-Qwen3.5-4B
- Repositorio GitHub: https://github.com/AI45Lab/AgentDoG
- Coleccion de modelos y datasets: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Pagina del proyecto: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Guia de inicio (trajectory auditing con transformers): https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Variante AgentDoG2-Qwen3.5-4B: https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-4B
- Variante AgentDoG-Jev-Qwen3.5-4B: https://huggingface.co/AI45Research/AgentDoG-Jev-Qwen3.5-4B
