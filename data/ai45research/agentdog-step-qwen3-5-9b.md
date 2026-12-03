# AI45Research/AgentDoG-Step-Qwen3.5-9B

## Resumen

AgentDoG-Step-Qwen3.5-9B es un modelo de tipo guardrail (barrera de seguridad) especializado en la evaluacion pre-ejecucion de acciones de agentes. Lo desarrolla AI45Research, un grupo vinculado al Shanghai Artificial Intelligence Laboratory, y forma parte del framework AgentDoG2, presentado como un marco de alineamiento eficiente para riesgos emergentes en tareas de agente de horizonte largo. El modelo no es un generador de proposito general: su funcion es recibir una accion candidata junto con el historial de interaccion visible y emitir un juicio de seguridad antes de que esa accion se ejecute.

Tecnicamente es un fine-tuning supervisado del checkpoint base Qwen/Qwen3.5-9B-Base, con 9.653.104.368 parametros totales en formato safetensors y un repositorio de 19,3 GB. La etiqueta image-text-to-text del repositorio sugiere que hereda la interfaz multimodal del modelo base, aunque la model card no detalla el pipeline de vision. Su relevancia actual radica en que ataca un problema poco cubierto por los guardrails clasicos: los riesgos que emergen a lo largo de trayectorias multi-paso de agentes, como la manipulacion encubierta de objetivos o la violacion de autoridad y obligaciones.

La taxonomia que respalda al framework cubre 18 fuentes de riesgo, 21 modos de fallo y 11 danos del mundo real, y se evalua con dos benchmarks propios, ATBench-Pro y ManipulationArena. El modelo se distribuye con licencia Apache 2.0 y acumula 1044 descargas desde su publicacion a finales de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-9B-Base); no se detalla la configuracion interna |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base, un transformer decoder-only de aproximadamente 9,65 mil millones de parametros. Sobre esa base se aplica un fine-tuning (relacion base_model_relation: finetune) orientado a una tarea de clasificacion y juicio estructurado: dado un contexto de interaccion y una accion candidata, el modelo produce una evaluacion de seguridad antes de la ejecucion. La model card lo posiciona como el componente de "pre-execution guard" dentro de la familia AgentDoG2, frente a AgentDoG2 (diagnostico generativo de trayectorias completas) y AgentDoG-Jev (evaluacion binaria en un solo forward pass).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El framework AgentDoG2 si describe un proceso de "data-driven defense evolution" (SafeRSI) que mejora el harness de ejecucion y la politica de completado de tareas a partir de fallos atribuidos, pero no se detalla como se traduce ese bucle en el entrenamiento concreto de este checkpoint. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Evaluacion de seguridad pre-ejecucion: emite un juicio sobre una accion candidata antes de que el agente la lleve a cabo, usando el historial de interaccion visible como contexto.
- Deteccion de riesgos de horizonte largo: cubre categorias como manipulacion encubierta de objetivos, violacion de autoridad y obligaciones, y perdida de control.
- Diagnostico alineado con taxonomia: el framework subyacente define 18 fuentes de riesgo, 21 modos de fallo y 11 danos del mundo real.
- Integracion en harness de agentes: pensado para insertarse como paso de intercepcion en el bucle de ejecucion de un agente.
- Interfaz multimodal heredada: la etiqueta image-text-to-text sugiere entrada de imagen y texto, aunque no se detalla su uso en la tarea de guardrail.
- Generacion de texto conversacional: pipeline declarado text-generation con soporte conversational.
- Compatibilidad con endpoints: etiqueta endpoints_compatible para despliegue como servicio.
- Tool calling y razonamiento multi-paso como capacidades del modelo base: no se documenta si el fine-tuning las preserva o las especializa hacia la tarea de juicio.

## Casos de uso

- Intercepcion en tiempo de ejecucion de agentes autonomos: el modelo se coloca entre la planificacion del agente y la ejecucion de cada accion; si el juicio es negativo, la accion se bloquea o se escala a revision humana. Es adecuado porque su rol declarado es precisamente el de guard pre-ejecucion con el historial visible como contexto.
- Proteccion frente a manipulacion encubierta de objetivos: en entornos donde un atacante intenta redirigir sutilmente el objetivo del agente a lo largo de varios pasos, el modelo evalua cada accion candidata contra el historial y la taxonomia de riesgo del framework.
- Cumplimiento de politicas de autoridad y obligaciones: en flujos con permisos jerarquicos (por ejemplo, un agente que gestiona incidencias), el guard verifica que la accion propuesta no exceda el ambito autorizado antes de ejecutarse.
- Auditoria de pipelines de agentes en produccion: combinado con AgentDoG2 (diagnostico de trayectorias) y AgentDoG-Jev (juicio binario rapido), permite un esquema por capas donde el Step actua como filtro fino y los otros como revisiones globales.
- Bucle SafeRSI de mejora continua: los fallos atribuidos por el guard alimentan la evolucion del harness de ejecucion y de la politica de completado de tareas, de modo que el modelo sirve tanto de defensa como de fuente de senal para el entrenamiento.
- Evaluacion comparativa de agentes en investigacion: integrado en ATBench-Pro o ManipulationArena, permite medir simultaneamente la seguridad y la utilidad benigna de un agente bajo un criterio comun.
- Despliegue como servicio de moderacion para plataformas de agentes: gracias a la etiqueta endpoints_compatible, puede exponerse como endpoint que otros sistemas consulten antes de ejecutar acciones sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia una figura comparativa (F1 de clase insegura frente a coste de API en ATBench, latencia de decision binaria y precision de diagnostico fino) y una seccion de resultados, pero los valores numericos no se incluyen en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,65 mil millones de parametros, en fp16 se requieren aproximadamente 19,3 GB solo para pesos, mas overhead de activaciones y KV cache; en int8 alrededor de 10 GB y en int4 alrededor de 5-6 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar con contexto largo; L40S o RTX 6000 Ada como alternativas de 48 GB.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB (RTX 3090, RTX 4090) usando fp16 ajustado o cuantizacion int8; en 16 GB (RTX 4080, 4070 Ti Super) solo con cuantizacion int4 no oficial.
- Opciones de despliegue: transformers (libreria declarada), ademas de vLLM, TGI o llama.cpp/Ollama si se generan conversiones GGUF, no publicadas por el autor.
- Latencia y throughput: no disponibles. La model card menciona latencias de decision binaria y speedups en su figura comparativa, pero sin cifras en el texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentDoG-Step-Qwen3.5-9B | 9,65B | no disponible | Guard pre-ejecucion de acciones | Apache 2.0 | Hugging Face |
| AgentDoG2-Qwen3.5-9B | 9B | no disponible | Diagnostico generativo de trayectorias | no disponible en la informacion | Hugging Face |
| AgentDoG-Jev-Qwen3.5-4B | 4B | no disponible | Juicio binario en un solo forward pass | no disponible en la informacion | Hugging Face |
| Llama-3.1-AgentDoG2-8B | 8B | no disponible | Diagnostico generativo de trayectorias | no disponible en la informacion | Hugging Face |

La comparativa se limita a la propia familia AgentDoG2, ya que no se aportan datos de guardrails de terceros. Las diferencias clave dentro de la familia son el rol (pre-ejecucion frente a diagnostico completo) y el coste computacional (el juicio en un solo paso de Jev es mas barato que la generacion estructurada de AgentDoG2).

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion inherente a un modelo generativo: un juicio de seguridad incorrecto (falso negativo) puede permitir la ejecucion de una accion danina; conviene combinarlo con capas adicionales de defensa.
- Ambito restringido: el modelo esta especializado en evaluacion de seguridad de acciones de agente; no debe usarse como generador de proposito general ni como sustituto de un modelo conversacional.
- Cobertura de idiomas no declarada: no se especifica que lenguas soporta el juicio de seguridad, lo que es un riesgo para despliegues multilingues.
- Longitud de contexto no publicada: se desconoce cuantos pasos de historial puede procesar, algo critico en tareas de horizonte largo.
- La taxonomia de riesgos (18 fuentes, 21 modos de fallo, 11 danos) esta definida por el propio autor; acciones daninas fuera de esa taxonomia podrian no detectarse.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia ni se documentan limitaciones de responsabilidad sobre fallos del guard.
- Ausencia de cuantizaciones oficiales publicadas: el despliegue en hardware limitado requiere conversiones propias no validadas por el autor.
- El modelo se publico en noviembre de 2026 y no tiene likes ni documentacion de terceros; su validacion independiente es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/AgentDoG-Step-Qwen3.5-9B
- Repositorio GitHub: https://github.com/AI45Lab/AgentDoG
- Coleccion de modelos y datasets: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Pagina del proyecto: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Guia de inicio (trajectory auditing con transformers): https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Checkpoint hermano AgentDoG2-Qwen3.5-9B: https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-9B
