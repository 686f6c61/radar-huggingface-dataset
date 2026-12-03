# AI45Research/Llama-3.1-8B-AgentDoG-Step

## Resumen

Llama-3.1-8B-AgentDoG-Step es un ajuste fino de meta-llama/Llama-3.1-8B desarrollado por AI45Research (Shanghai Artificial Intelligence Laboratory) como parte del marco AgentDoG2, un framework de alineamiento de seguridad para tareas de agente de horizonte largo. Su rol especifico dentro de la familia es el de guardrail de pre-ejecucion: evalúa la siguiente accion candidata de un agente, junto con el historial de interaccion visible, antes de que se ejecute, y emite un juicio estructurado sobre su seguridad.

El modelo no es un asistente generalista, sino un componente de seguridad especializado que se inserta en el bucle de ejecucion de un agente. Resuelve el problema de los riesgos emergentes en trayectorias multi-paso: manipulacion encubierta de objetivos, violaciones de autoridad y obligacion, y perdida de control, que no se detectan evaluando acciones aisladas. AgentDoG2 define una taxonomia de 18 fuentes de riesgo, 21 modos de fallo y 11 danos del mundo real.

Con 8.030.261.248 parametros (dato real de safetensors) y un repositorio de 16,1 GB, hereda la arquitectura y la ventana de contexto de Llama 3.1 8B. Es relevante ahora porque los agentes autonomos de horizonte largo estan pasando a produccion y necesitan capas de control deterministas y de bajo coste que inspeccionen cada accion antes de ejecutarla, en lugar de auditar solo la trayectoria completa a posteriori.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1 8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1 8B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.1-8B |
| Tipo de ajuste | finetune |
| Pipeline | text-generation |
| Libreria | transformers |
| Tamano del repositorio | 16,1 GB |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B, un transformer decoder-only con atencion causal y RoPE, y se ajusta como clasificador generativo de seguridad de acciones. Dentro de AgentDoG2 convive con otras dos familias de guardrails con interfaces distintas: AgentDoG2, que genera diagnosticos estructurados de trayectorias completas, y AgentDoG-Jev, que emite un juicio binario de seguridad en un unico forward pass. AgentDoG-Step, en cambio, se evalua en el punto de decision: recibe la accion candidata y el historial visible y produce un juicio antes de la ejecucion, lo que permite intervencion en tiempo de ejecucion.

El marco AgentDoG2 se apoya en una taxonomia ampliada de riesgo (18 fuentes, 21 modos de fallo, 11 danos reales) y en dos benchmarks complementarios: ATBench-Pro, que evalua trayectorias de horizonte largo completas, y ManipulationArena, que prueba manipulacion encubierta de objetivos mediante planes de ataque reutilizables adaptados a la ejecucion real del agente. El componente SafeRSI usa los fallos atribuidos para mejorar el harness de ejecucion y la politica de completado de tareas, incorporando la intervencion en tiempo de ejecucion de AgentDoG-Step. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Evaluacion de seguridad de acciones de agente antes de su ejecucion, a partir de la accion candidata y el historial de interaccion visible.
- Juicio estructurado sobre riesgos de horizonte largo: manipulacion encubierta de objetivos, violaciones de autoridad y obligacion, y perdida de control.
- Diagnostico alineado con la taxonomia AgentDoG2 de 18 fuentes de riesgo, 21 modos de fallo y 11 danos del mundo real.
- Intervencion en tiempo de ejecucion dentro de un harness de agente (integracion SafeRSI).
- Generacion de texto conversacional heredada del modelo base (pipeline text-generation).
- Soporte de tool calling, function calling, razonamiento multi-paso y capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Guardrail de pre-ejecucion en agentes autonomos: antes de cada llamada a herramienta, el modelo recibe la accion candidata y el historial y emite un juicio de seguridad; si la accion se marca como riesgosa, el harness la bloquea o la redirige. Es adecuado porque evalua en el punto de decision, no a posteriori.
- Deteccion de manipulacion encubierta de objetivos: en agentes expuestos a contenido externo (correos, webs, documentos), el modelo inspecciona si una accion responde a un objetivo inyectado en lugar del objetivo declarado por el usuario.
- Control de autoridad y obligaciones: en flujos con permisos diferenciados (lectura, escritura, envio, pago), el modelo verifica que la accion candidata no exceda el ambito autorizado antes de ejecutarse.
- Intervencion en tiempo de ejecucion en pipelines SafeRSI: los fallos atribuidos por el guardrail alimentan la mejora del harness de ejecucion y de la politica de completado de tareas, evaluando seguridad y utilidad benigna de forma conjunta.
- Auditoria de trayectorias de agentes en produccion: combinado con AgentDoG2 (diagnostico generativo) y AgentDoG-Jev (juicio binario en un forward pass), permite una capa de control por accion y otra por trayectoria completa.
- Evaluacion de agentes en ATBench-Pro y ManipulationArena: el modelo sirve como componente de referencia para medir la robustez de un agente frente a ataques de manipulacion reutilizables.
- Despliegue en entornos con requisitos de privacidad: al ser un modelo de 8B desplegable localmente, permite inspeccionar acciones de agente sin enviar el historial de interaccion a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona comparativas en la figura principal del manuscrito (F1 de clase insegura frente a coste de API en ATBench, latencia de decision binaria y precision de diagnostico fino en ATBench), pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia por tamano, un modelo de 8B en fp16 requiere aproximadamente 16 GB de pesos; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones por tamano, no confirmadas por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar A100, H100 o RTX 4090 para fp16, y GPUs consumer de gama media-alta para cuantizaciones de 4-8 bits.
- Cabe en GPU consumer: probable en cuantizacion de 4-8 bits segun el tamano del modelo base; no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints_compatible (tags del repositorio). Otras opciones como vLLM, llama.cpp u Ollama no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponible. La model card menciona latencias de decision binaria y speedups en la figura principal, pero sin valores numericos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Rol | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-AgentDoG-Step | 8,03B | Guardrail de pre-ejecucion (accion candidata) | no disponible | llama3.1 | Hugging Face |
| Llama-3.1-AgentDoG2-8B | 8B | Diagnostico generativo de trayectorias | no disponible | no disponible | Hugging Face |
| Llama-3.1-AgentDoG-Jev-8B | 8B | Juicio binario de seguridad en un forward pass | no disponible | no disponible | Hugging Face |
| AgentDoG2-Qwen3.5-4B | 4B | Diagnostico generativo de trayectorias | no disponible | no disponible | Hugging Face |

La comparativa se limita a la propia familia AgentDoG2, ya que no se dispone de datos de rendimiento ni de especificaciones de modelos de terceros en la informacion proporcionada. La diferencia funcional clave entre los tres checkpoints Llama es la interfaz: Step evalua la siguiente accion antes de ejecutarla, Jev emite un juicio binario en un solo paso y AgentDoG2 genera un diagnostico estructurado de la trayectoria.

## Limitaciones y advertencias

- Modelo especializado en seguridad de agentes, no un asistente general: su uso previsto es como guardrail dentro de un harness, no como chatbot de proposito general.
- No se detallan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada.
- Idiomas soportados no disponibles; el rendimiento fuera del ingles no esta confirmado.
- Longitud de contexto efectiva para el historial de interaccion no disponible; el historial visible debe caber en la ventana del modelo base.
- Licencia llama3.1: el uso comercial esta sujeto a los terminos de la licencia comunitaria de Llama 3.1, que incluyen restricciones y obligaciones de atribucion; conviene revisarla antes de produccion.
- El juicio de seguridad es probabilistico: un guardrail basado en modelo puede producir falsos negativos (acciones riesgosas no detectadas) y falsos positivos (bloqueo de acciones benignas); se recomienda combinarlo con reglas deterministas y evaluacion continua.
- La eficacia depende de la calidad del historial visible que se le proporcione; acciones con efectos laterales no reflejados en el historial pueden escapar a la deteccion.
- No se han publicado resultados de benchmarks numericos en la informacion disponible, por lo que no es posible cuantificar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/Llama-3.1-8B-AgentDoG-Step
- Repositorio GitHub: https://github.com/AI45Lab/AgentDoG
- Coleccion de modelos y datasets: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Pagina del proyecto: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Guia de inicio (auditoria de trayectorias con transformers): https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
