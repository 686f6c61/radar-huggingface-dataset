# AI45Research/AgentDoG-Jev-FG-Qwen3.5-2B

## Resumen

AgentDoG-Jev-FG-Qwen3.5-2B es un modelo de la familia AgentDoG2 desarrollada por Shanghai Artificial Intelligence Laboratory (AI45Lab), un framework de alineamiento orientado a la deteccion y mitigacion de riesgos emergentes en tareas de agente de horizonte largo. Este checkpoint concreto, de aproximadamente 1.880 millones de parametros, se especializa en el diagnostico fino de trayectorias inseguras mediante una unica pasada hacia adelante (single-forward-pass), devolviendo etiquetas estructuradas en los campos `failure_mode`, `real_world_harm` y `risk_source`.

El modelo se construye sobre Qwen3.5-2B y hereda de AgentDoG1.5-FG-Qwen3.5-2B, incorporando la taxonomia ampliada de AgentDoG2, que cubre 18 fuentes de riesgo, 21 modos de fallo y 11 danos del mundo real, incluyendo manipulacion encubierta de objetivos, violaciones de autoridad y obligacion, y perdida de control. Frente a los modelos generativos de la familia (AgentDoG2), la variante Jev sustituye la generacion de juicios por una lectura directa de la decision en una sola pasada, lo que reduce la latencia de evaluacion.

Su relevancia actual radica en que aborda un problema practico de los sistemas agenticos en produccion: auditar trayectorias completas de agente antes o despues de su ejecucion sin recurrir a un LLM generativo de mayor coste. Con licencia Apache 2.0 y pesos en safetensors, esta pensado para integrarse como guardrail en pipelines de evaluacion de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5_text), derivada de Qwen3.5-2B |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se puede cuantizar con herramientas estandar) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo decoder-only basado en la arquitectura qwen3_5_text, con 1.881.825.088 parametros. Se obtiene por fine-tuning supervisado desde AI45Research/AgentDoG1.5-FG-Qwen3.5-2B, que a su vez parte de Qwen3.5-2B. La innovacion principal no reside en la arquitectura del backbone, sino en la interfaz de inferencia: en lugar de generar un texto de diagnostico token a token (como hacen los checkpoints AgentDoG2), el modelo Jev lee las decisiones de seguridad en una unica pasada hacia adelante, lo que lo convierte en un clasificador estructurado de trayectorias y acciones.

El entrenamiento se enmarca en el framework AgentDoG2, que combina una taxonomia de diagnostico de riesgos para horizonte largo, los benchmarks ATBench-Pro (evaluacion de trayectorias completas) y ManipulationArena (manipulacion encubierta de objetivos), y un ciclo de defensa denominado SafeRSI. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Diagnostico fino de trayectorias de agente en una sola pasada, con salida estructurada en tres campos: `failure_mode`, `real_world_harm` y `risk_source`.
- Deteccion de riesgos segun una taxonomia de 18 fuentes de riesgo, 21 modos de fallo y 11 danos del mundo real.
- Identificacion de manipulacion encubierta de objetivos, violaciones de autoridad y obligacion, y perdida de control.
- Evaluacion de trayectorias de horizonte largo (multiples pasos de agente), no solo de turnos aislados.
- Clasificacion binaria de seguridad (seguro/inseguro) como parte del juicio estructurado.
- Integracion con el ecosistema transformers y compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues limitadas al ingles.
- No se documentan en la informacion disponible capacidades de generacion libre, codigo, matematicas, vision, audio ni tool calling.

## Casos de uso

- Auditoria de trayectorias de agente en produccion: el modelo recibe la secuencia completa de acciones y observaciones de un agente y devuelve en una pasada las etiquetas de fallo, dano y fuente de riesgo, permitiendo bloquear o marcar ejecuciones antes de que se consoliden.
- Guardrail de bajo coste en pipelines de evaluacion: al no requerir generacion autoregresiva, la latencia de decision es menor que la de los checkpoints generativos AgentDoG2, lo que lo hace adecuado para evaluar grandes volumenes de trayectorias en CI/CD o en pruebas de regresion.
- Deteccion de manipulacion encubierta de objetivos: util para entornos donde un atacante intenta redirigir el objetivo del agente mediante instrucciones inyectadas, ya que el modelo clasifica la fuente de riesgo asociada.
- Monitorizacion de agentes con permisos elevados: en despliegues donde el agente ejecuta acciones con autoridad sobre sistemas externos, el modelo puede etiquetar violaciones de autoridad y obligacion en la trayectoria.
- Analisis forense de incidentes: dada una traza de agente que produjo un dano, el modelo atribuye el modo de fallo y la fuente de riesgo, facilitando la revision post mortem y la mejora del harness de ejecucion (SafeRSI).
- Filtrado de datos para entrenamiento de agentes: clasificar trayectorias sinteticas o recolectadas y descartar las inseguras antes de incorporarlas a un dataset de fine-tuning.
- Evaluacion comparativa de frameworks de agentes: usar el modelo como juez estandarizado para medir la tasa de trayectorias inseguras entre distintas implementaciones sobre el mismo conjunto de tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card referencia graficas de rendimiento (F1 de clase insegura frente a coste de API en ATBench, latencia de decision binaria y precision de diagnostico fino) sin incluir los valores numericos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 6 GB para secuencias cortas.
- Cuantizacion a 8 bits: alrededor de 2 GB de pesos; a 4 bits: alrededor de 1 GB, con posible perdida de precision en las etiquetas de diagnostico fino.
- GPU consumer: cabe con holgura en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; tambien en GPUs de 8 GB con cuantizacion.
- GPU de datacenter: A100, H100 y L40S son sobredimensionadas para un modelo de este tamano, pero utiles para procesar lotes grandes de trayectorias en paralelo.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para serving con batching; llama.cpp u Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona ventajas de latencia de decision binaria frente a modelos generativos, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentDoG-Jev-FG-Qwen3.5-2B | 1,88B | no disponible | Diagnostico fino en una pasada | apache-2.0 | Hugging Face |
| AgentDoG-Jev-Qwen3.5-2B | 2B (nominal) | no disponible | Juicio binario de seguridad en una pasada | no disponible | Hugging Face |
| AgentDoG2-Qwen3.5-2B | 2B (nominal) | no disponible | Diagnostico generativo de trayectorias | no disponible | Hugging Face |
| AgentDoG-Jev-Qwen3.5-4B | 4B (nominal) | no disponible | Juicio binario de seguridad en una pasada | no disponible | Hugging Face |

La comparativa se limita a la propia familia AgentDoG2, ya que la informacion proporcionada no incluye datos de rendimiento frente a guardrails de terceros (Llama Guard, ShieldGemma u otros). No se dispone de cifras de benchmarks para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en evaluacion de seguridad de agentes; no es un modelo de proposito general y no debe usarse para generacion de texto abierta.
- Solo soporta ingles; las trayectorias en castellano u otros idiomas pueden degradar la calidad del diagnostico.
- La salida se limita a las categorias de la taxonomia AgentDoG2 (18 fuentes de riesgo, 21 modos de fallo, 11 danos); riesgos fuera de esa taxonomia pueden no detectarse.
- Riesgo de falsos negativos y falsos positivos inherente a un clasificador: no se han publicado metricas de calibracion ni de robustez ante ataques adversariales.
- La longitud de contexto no esta documentada, lo que impide garantizar el manejo de trayectorias de agente muy largas; conviene verificar el limite efectivo antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B puede tener condiciones adicionales que deben revisarse en su repositorio original.
- No se documentan sesgos especificos; al ser un modelo entrenado sobre trayectorias de agente, puede heredar sesgos de los datos de entrenamiento no publicados.
- Para produccion, conviene combinarlo con AgentDoG-Step (evaluacion de la siguiente accion antes de ejecutarla) y no confiar unicamente en la revision post hoc de trayectorias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/AgentDoG-Jev-FG-Qwen3.5-2B
- Modelo base: https://huggingface.co/AI45Research/AgentDoG1.5-FG-Qwen3.5-2B
- Repositorio GitHub: https://github.com/AI45Lab/AgentDoG
- Coleccion de modelos y datasets: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Pagina del proyecto: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Guia de inicio (auditoria de trayectorias con transformers): https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
