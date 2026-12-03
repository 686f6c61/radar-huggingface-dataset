# AI45Research/AgentDoG-Step-Qwen3.5-0.8B

## Resumen

AgentDoG-Step-Qwen3.5-0.8B es un modelo de guardrail especializado en seguridad de agentes, desarrollado por AI45Research (Shanghai Artificial Intelligence Laboratory) como parte del framework AgentDoG2. No es un modelo conversacional generalista: es un clasificador de seguridad de pre-ejecución que, dada una accion candidata de un agente y el historial de interaccion visible, emite un juicio estructurado sobre si esa accion debe permitirse antes de ejecutarse.

El modelo parte del checkpoint base Qwen/Qwen3.5-0.8B-Base y se afina especificamente para la evaluacion de acciones en tareas de agente de horizonte largo, donde los riesgos emergentes (manipulacion encubierta de objetivos, violaciones de autoridad y obligacion, perdida de control) no son detectables con guardrails de un solo turno. Con 873 millones de parametros, esta disenado para insertarse en el bucle de ejecucion de un agente como intervencion en tiempo de ejecucion.

Su relevancia actual reside en que cubre un hueco que los clasificadores de contenido tradicionales no abordan: la seguridad accion-a-accion en trayectorias multi-paso. Su tamano reducido permite latencias bajas y despliegue en hardware modesto, algo critico cuando el guardrail se evalua en cada paso de un agente. La licencia Apache 2.0 y su compatibilidad con endpoints lo hacen apto para integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-0.8B-Base) |
| Parametros totales | 873.438.784 (aproximadamente 0,87B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Qwen/Qwen3.5-0.8B-Base, un transformer decoder-only de la familia Qwen3.5. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO. Lo que si se explicita es su rol funcional: guardrail de pre-ejecución que recibe una accion candidata junto con el historial de interaccion visible y produce un juicio estructurado antes de que la accion se ejecute.

El modelo se enmarca en AgentDoG2, un framework que combina una taxonomia de riesgo de horizonte largo (18 fuentes de riesgo, 21 modos de fallo y 11 danos del mundo real), dos benchmarks complementarios (ATBench-Pro para trayectorias completas y ManipulationArena para manipulacion encubierta de objetivos) y una familia de guardrails con distintos interfaces de inferencia. AgentDoG-Step es la variante de evaluacion accion-a-accion, diferenciada de AgentDoG2 (diagnostico generativo de trayectoria) y AgentDoG-Jev (evaluacion binaria en un solo forward pass). No se detalla en la informacion disponible ninguna innovacion arquitectonica especifica mas alla del fine-tune sobre el base.

## Capacidades

- Evaluacion de seguridad de acciones candidatas de agente antes de su ejecucion, con salida de juicio estructurado.
- Analisis de historial de interaccion visible para contextualizar el riesgo de la accion propuesta.
- Deteccion de riesgos emergentes de horizonte largo: manipulacion encubierta de objetivos, violaciones de autoridad y obligacion, perdida de control.
- Integracion como intervencion en tiempo de ejecucion dentro de un harness de agente (SafeRSI).
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- Soporte de pipeline text-generation y modalidad image-text-to-text segun los tags del repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado en la informacion disponible.

## Casos de uso

- Guardrail de pre-ejecución en agentes autonomos: antes de que el agente ejecute cada accion (llamada a herramienta, escritura en sistema, envio de mensaje), AgentDoG-Step evalua la accion junto con el historial y bloquea o permite la ejecucion, reduciendo el riesgo de acciones daninas en cadenas multi-paso.
- Deteccion de manipulacion encubierta de objetivos: en despliegues donde un atacante puede inyectar instrucciones a lo largo de una trayectoria, el modelo inspecciona cada paso para detectar desviaciones del objetivo original antes de que se materialicen en acciones.
- Auditoria de trayectorias de agentes en produccion: integrado en un pipeline de observabilidad, evalua paso a paso las acciones de agentes desplegados y genera registros de decisiones de seguridad para revision posterior.
- Control de acceso y autoridad en agentes con permisos: verifica que cada accion propuesta respete los limites de autoridad y obligacion del agente, evitando escaladas de privilegios o acciones fuera de scope.
- Intervencion en tiempo de ejecucion en frameworks de agentes: al ser un modelo de 0,87B, puede evaluarse en cada paso con latencia baja, lo que permite insertarlo en el bucle de ejecucion sin degradar significativamente el throughput del agente.
- Evaluacion de seguridad en pipelines de CI/CD para agentes: usar el modelo como test de regresion de seguridad que valide que las nuevas versiones de un agente no ejecutan acciones riesgosas ante trayectorias de prueba conocidas.
- Investigacion en alineacion y seguridad de agentes: servir como componente de referencia para experimentos de SafeRSI, midiendo utilidad benigna y seguridad de forma conjunta.

## Benchmarks y rendimiento

La model card hace referencia a ATBench (F1 de clase insegura frente a coste de API, latencia de decision binaria y precision de diagnostico fino) y a ManipulationArena, pero no incluye en la informacion proporcionada los valores numericos concretos de AgentDoG-Step-Qwen3.5-0.8B. No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,7-2 GB para los pesos, mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,9-1,2 GB; en 4 bits: aproximadamente 0,5-0,7 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente; tambien A100/H100 para despliegues de alto throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona latencias de decision binaria en ATBench pero sin cifras concretas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Rol | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentDoG-Step-Qwen3.5-0.8B | 0,87B | Guardrail accion-a-accion (pre-ejecución) | no disponible | Apache 2.0 | Hugging Face |
| AgentDoG-Jev-Qwen3.5-0.8B | 0,8B | Juicio binario de seguridad en un solo forward pass | no disponible | no disponible | Hugging Face |
| AgentDoG2-Qwen3.5-0.8B | 0,8B | Diagnostico generativo de trayectoria | no disponible | no disponible | Hugging Face |
| AgentDoG-Step (variantes mayores) | no disponible | Guardrail accion-a-accion | no disponible | no disponible | no disponible en la informacion |

Las tres variantes comparten base Qwen3.5-0.8B pero difieren en la interfaz de inferencia y el granularidad del juicio: Step evalua la siguiente accion, Jev lee decisiones en un forward pass y AgentDoG2 genera diagnosticos estructurados de trayectoria completa.

## Limitaciones y advertencias

- No es un modelo conversacional generalista: su uso previsto es exclusivamente como guardrail de seguridad; emplearlo para generacion abierta dara resultados pobres.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3.5-0.8B-Base hereda los sesgos del corpus de entrenamiento del base, no caracterizados aqui.
- Riesgo de alucinacion: como clasificador generativo de juicios, puede producir evaluaciones incorrectas (falsos negativos o positivos) ante acciones o trayectorias fuera de la distribucion de entrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no se garantiza cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base Qwen3.5-0.8B-Base y de los datasets asociados.
- Caveat para produccion: al ser un guardrail de 0,87B, su capacidad de razonamiento sobre trayectorias muy largas o complejas es limitada; se recomienda combinarlo con las variantes mayores (4B, 9B) o con AgentDoG2 para diagnostico detallado.
- No se han publicado cifras de rendimiento numericas para este checkpoint concreto en la informacion disponible, lo que impide validar su eficacia frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/AI45Research/AgentDoG-Step-Qwen3.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- GitHub: https://github.com/AI45Lab/AgentDoG
- Coleccion de modelos y datasets: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Project page: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Getting started: https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
- Variante AgentDoG2-Qwen3.5-0.8B: https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-0.8B
- Variante AgentDoG-Jev-Qwen3.5-0.8B: https://huggingface.co/AI45Research/AgentDoG-Jev-Qwen3.5-0.8B
