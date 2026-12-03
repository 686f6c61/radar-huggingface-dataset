# AI45Research/AgentDoG-Step-Qwen3.5-2B

## Resumen

AgentDoG-Step-Qwen3.5-2B es un modelo de 2.274 millones de parametros desarrollado por AI45Research (Shanghai Artificial Intelligence Laboratory) como parte del framework AgentDoG2, un sistema de alineamiento de seguridad para tareas de agente de horizonte largo. El modelo actua como guardrail de pre-ejecucion: dado un historial de interaccion visible y una accion candidata, evalua si esa accion es segura antes de que el agente la ejecute. No es un modelo de proposito general, sino un componente especializado de seguridad para pipelines de agentes.

El modelo se construye mediante fine-tuning del checkpoint base Qwen/Qwen3.5-2B-Base, lo que le aporta la arquitectura y las capacidades linguisticas de la familia Qwen3.5, redirigidas a la clasificacion y evaluacion de riesgo en trayectorias de agente. Forma parte de un ecosistema mas amplio que incluye variantes generativas de diagnostico (AgentDoG2), evaluacion binaria en un solo paso (AgentDoG-Jev) y checkpoints de distintos tamanos (0.8B, 2B, 4B, 8B, 9B).

Su relevancia actual reside en la creciente adopcion de agentes autonomos multi-paso, donde los fallos de seguridad emergen de la secuencia de acciones y no de una sola respuesta. AgentDoG-Step aborda este problema interceptando cada accion candidata, lo que permite una intervencion en tiempo de ejecucion con un coste computacional bajo gracias a su tamano reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B-Base) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen3.5-2B-Base, un transformer denso de aproximadamente 2.274 millones de parametros. Sobre esa base se aplica un fine-tuning orientado a la tarea de guardrail de pre-ejecucion, en la que el modelo recibe el historial de interaccion visible y una accion candidata, y produce una evaluacion de seguridad antes de que la accion se lleve a cabo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El diseno forma parte del framework AgentDoG2, que define una taxonomia de riesgo con 18 fuentes de riesgo, 21 modos de fallo y 11 danos del mundo real, incluyendo manipulacion encubierta de objetivos, violaciones de autoridad y obligacion, y perdida de control. El modelo se entrena presumiblemente sobre trayectorias de agente anotadas con esta taxonomia, aunque la informacion proporcionada no especifica los detalles del corpus. La innovacion principal es la evaluacion por paso (step-level) frente a la evaluacion de trayectoria completa, lo que permite intervenir antes de ejecutar una accion peligrosa.

## Capacidades

- Evaluacion de seguridad de acciones candidatas en tareas de agente de horizonte largo, antes de su ejecucion.
- Analisis de historial de interaccion multi-turno para detectar riesgos emergentes en la secuencia de acciones.
- Deteccion de fuentes de riesgo segun la taxonomia AgentDoG2 (18 fuentes, 21 modos de fallo, 11 danos).
- Identificacion de manipulacion encubierta de objetivos, violaciones de autoridad y perdida de control.
- Generacion de texto y conversacion (pipeline text-generation), heredadas del modelo base.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multimodales de entrada image-text-to-text segun los tags del repositorio.
- Soporte de tool calling y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Guardrail en tiempo de ejecucion para agentes autonomos: el modelo intercepta cada accion candidata antes de ejecutarse y la clasifica como segura o insegura, permitiendo bloquear o escalar acciones de riesgo sin detener el bucle del agente.
- Auditoria de trayectorias de agente en produccion: integrado como paso de validacion, permite registrar y etiquetar acciones peligrosas a lo largo de una sesion larga, alimentando sistemas de monitorizacion.
- Proteccion frente a manipulacion encubierta de objetivos: en agentes expuestos a entradas de terceros, el modelo detecta desviaciones del objetivo original antes de que se materialicen en acciones.
- Cumplimiento de politicas de autoridad y obligacion: en agentes con permisos acotados, el guardrail verifica que cada accion candidata respeta los limites de autoridad definidos, evitando escaladas de privilegios.
- Evaluacion de seguridad en pipelines de CI/CD para agentes: el modelo se usa como test automatico que valida que nuevas versiones de un agente no introducen acciones inseguras en escenarios de prueba.
- Investigacion en alineamiento y seguridad de agentes: sirve como componente de referencia para experimentar con intervencion en tiempo de ejecucion y con la taxonomia AgentDoG2, comparando variantes de distinto tamano.
- Filtrado previo en sistemas multi-agente: antes de delegar una tarea a otro agente, el guardrail evalua la accion de delegacion para evitar propagacion de riesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona graficas de rendimiento (F1 de clase insegura frente a coste de API en ATBench, latencia de decision binaria y precision de diagnostico fino) pero no incluye cifras numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 4,5 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2,3 GB; en 4 bits: aproximadamente 1,2 GB (estimaciones teoricas segun el numero de parametros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; RTX 3060/4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB o superiores en fp16, y en GPUs de 6-8 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no confirmado).
- Latencia y throughput: no disponibles. La model card menciona comparativas de latencia de decision binaria frente a otros guardrails, pero sin cifras en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Rol | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentDoG-Step-Qwen3.5-2B | 2,27B | Guardrail de pre-ejecucion por paso | no disponible | Apache 2.0 | Hugging Face |
| AgentDoG-Jev-Qwen3.5-2B | 2B | Evaluacion binaria de trayectoria en un paso | no disponible | no disponible | Hugging Face |
| AgentDoG2-Qwen3.5-2B | 2B | Diagnostico generativo de trayectoria | no disponible | no disponible | Hugging Face |
| AgentDoG-Step (variantes 0.8B/4B) | 0,8B / 4B | Guardrail de pre-ejecucion por paso | no disponible | no disponible | Hugging Face |

Las tres familias comparten el mismo modelo base Qwen3.5 y difieren en la interfaz de inferencia y el rol: AgentDoG-Step evalua la siguiente accion antes de ejecutarse, AgentDoG-Jev lee decisiones en un solo forward pass y AgentDoG2 genera juicios estructurados de trayectoria. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de sesgo; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion: como modelo generativo, puede producir justificaciones de seguridad incorrectas o inconsistentes; no debe usarse como unica barrera de seguridad.
- La longitud de contexto no esta especificada, lo que limita la planificacion de despliegues con historiales de interaccion largos.
- Idiomas soportados no disponibles; no se garantiza un rendimiento uniforme fuera del ingles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5 puede tener terminos adicionales que conviene verificar.
- El modelo esta especializado en seguridad de agentes; su uso como modelo de proposito general no esta validado.
- No se especifican los datos de entrenamiento ni el proceso de alineamiento, lo que dificulta evaluar la cobertura real de la taxonomia de riesgo.
- La informacion de cuantizacion y formatos alternativos (GGUF) no esta disponible; el despliegue en llama.cpp u Ollama requeriria conversion manual.
- La fecha de creacion del repositorio (2026-11-29) y la ausencia de likes sugieren un artefacto reciente con validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/AgentDoG-Step-Qwen3.5-2B
- Repositorio GitHub: https://github.com/AI45Lab/AgentDoG
- Coleccion de modelos y datasets: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Pagina del proyecto: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Guia de inicio: https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Variante Jev 2B: https://huggingface.co/AI45Research/AgentDoG-Jev-Qwen3.5-2B
- Variante generativa 2B: https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-2B
