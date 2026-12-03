# AI45Research/AgentDoG-Jev-FG-Qwen3.5-0.8B

## Resumen

AgentDoG-Jev-FG-Qwen3.5-0.8B es un modelo de guardrail (clasificador de seguridad) especializado en la evaluacion de trayectorias de agentes de IA de horizonte largo. Lo desarrolla AI45Research, el brazo de investigacion de Shanghai Artificial Intelligence Laboratory, dentro del marco AgentDoG2, un framework de alineamiento orientado a riesgos emergentes en tareas de agente. El modelo no es un generador de proposito general, sino un evaluador que en un unico pase forward (single-pass) emite un juicio de seguridad sobre una trayectoria completa de agente.

La variante "Jev" se distingue de la familia generativa AgentDoG2 en que lee la decision en un solo pase en lugar de generar texto estructurado, lo que reduce la latencia de decision. El sufijo "FG" indica diagnostico de grano fino (fine-grained) con etiquetas especificas del repositorio. El modelo deriva de AI45Research/AgentDoG1.5-FG-Qwen3.5-0.8B, que a su vez se apoya en la arquitectura Qwen3.5 de 0.8B.

Con 752 millones de parametros y licencia Apache 2.0, es un modelo ligero pensado para desplegarse como capa de seguridad en tiempo de ejecucion sobre agentes que ejecutan tareas multi-paso, cubriendo 18 fuentes de riesgo, 21 modos de fallo y 11 tipos de dano real segun la taxonomia del framework AgentDoG2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 (752M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo de 1,5 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5 (transformer decoder-only de la familia Qwen), segun el tag `qwen3_5_text` y su modelo base AI45Research/AgentDoG1.5-FG-Qwen3.5-0.8B, que procede de Qwen/Qwen3.5-0.8B-Base. La innovacion principal no esta en la arquitectura sino en la interfaz de inferencia: AgentDoG-Jev evalua una trayectoria de agente completa y emite la decision de seguridad en un unico pase forward, evitando la generacion autoregresiva de texto estructurado que usan los modelos AgentDoG2 generativos.

El modelo emite tres campos de decision: `failure_mode` (modo de fallo), `real_world_harm` (dano en el mundo real) y `risk_source` (fuente de riesgo), alineados con la taxonomia expandida de AgentDoG2 (18 fuentes de riesgo, 21 modos de fallo, 11 danos reales). El entrenamiento se realiza sobre trayectorias de agente etiquetadas con estas categorias, incluyendo escenarios de manipulacion encubierta de objetivos, violaciones de autoridad y obligacion, y perdida de control. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Evaluacion de seguridad de trayectorias de agente en un unico pase forward (single-pass), sin generacion autoregresiva.
- Diagnostico de grano fino con tres campos de salida: fuente de riesgo, modo de fallo y dano real.
- Deteccion de riesgos emergentes en tareas de horizonte largo: manipulacion encubierta de objetivos, violaciones de autoridad y obligacion, perdida de control.
- Clasificacion binaria de seguridad (seguro / no seguro) como funcion auxiliar del juicio estructurado.
- Capacidad de operar como guardrail en tiempo de ejecucion sobre la ejecucion de un agente.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales: evaluacion de trayectorias (no generacion de texto general), pensada para integrarse en el ciclo SafeRSI del framework AgentDoG2.

## Casos de uso

- Guardrail en tiempo de ejecucion de agentes: el modelo se invoca sobre la trayectoria acumulada de un agente y emite un juicio de seguridad en un solo pase, lo que permite bloquear o marcar acciones antes de que se materialice un dano, con latencia de decision reducida frente a alternativas generativas.
- Auditoria post-hoc de trazas de agente: dado un log completo de una tarea multi-paso, el modelo clasifica la trayectoria segun fuente de riesgo, modo de fallo y dano real, facilitando la revision forense de incidentes.
- Deteccion de manipulacion encubierta de objetivos: integrado junto a ManipulationArena, permite identificar planes de ataque que redirigen sutilmente el objetivo del agente a lo largo de una tarea larga.
- Filtrado de datos para entrenamiento de agentes: el modelo puede etiquetar trayectorias sinteticas o recolectadas y descartar las no seguras antes de incorporarlas a un pipeline de entrenamiento.
- Evaluacion comparativa de harnesses de agente: al puntuar trayectorias de forma consistente, sirve para medir si un cambio en el arnes de ejecucion o en la politica de completado reduce la tasa de fallos de seguridad.
- Capa de seguridad de bajo coste en produccion: con 752M de parametros y licencia Apache 2.0, puede desplegarse en infraestructura modesta como componente de monitorizacion continua de agentes desplegados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card referencia graficas de rendimiento (F1 de clase insegura frente a coste de API en ATBench, latencia de decision binaria y precision de diagnostico de grano fino) sin incluir los valores numericos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en precision de los pesos safetensors publicados (tamano del repo), y en torno a 0,4-0,8 GB si se cuantiza a 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 (12 GB), RTX 4060 u RTX 4090 pueden alojar el modelo con holgura. En entornos de servidor, A100 o H100 no son necesarias para este tamano, aunque permiten mayor paralelismo de peticiones.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU para evaluaciones por lotes.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servir en produccion; llama.cpp u Ollama si se dispone de pesos convertidos a GGUF (no confirmado en la informacion).
- Latencia y throughput: no disponibles numericamente. La model card afirma que el diseno single-pass reduce la latencia de decision binaria frente a los modelos generativos de la familia, pero no aporta cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentDoG-Jev-FG-Qwen3.5-0.8B | 752M | no disponible | Juicio de seguridad single-pass con diagnostico de grano fino | Apache 2.0 | Hugging Face |
| AgentDoG-Jev-Qwen3.5-0.8B | 0.8B | no disponible | Juicio de seguridad single-pass binario | no disponible | Hugging Face |
| AgentDoG2-Qwen3.5-0.8B | 0.8B | no disponible | Diagnostico generativo de trayectorias | no disponible | Hugging Face |
| AgentDoG-Jev-Qwen3.5-2B / 4B | 2B / 4B | no disponible | Juicio de seguridad single-pass (mayor capacidad) | no disponible | Hugging Face |

La comparativa se limita a la propia familia AgentDoG2, ya que en la informacion proporcionada no se citan guardrails de terceros con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo solo soporta ingles segun los metadatos; su uso en otros idiomas no esta validado.
- Es un evaluador de seguridad, no un generador de proposito general: no debe emplearse para tareas de generacion de texto, codigo o razonamiento abierto.
- Riesgo de alucinacion en la clasificacion: al ser un modelo pequeno (752M), puede producir etiquetas erroneas en trayectorias ambiguas o fuera de la distribucion de entrenamiento.
- La taxonomia de salida esta fijada a las categorias de AgentDoG2 (18 fuentes de riesgo, 21 modos de fallo, 11 danos reales); no cubre riesgos ajenos a ese esquema.
- No se detallan sesgos conocidos ni el proceso de evaluacion de robustez en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias explicitas sobre el comportamiento del modelo en produccion.
- Al ser un guardrail, sus falsos negativos tienen consecuencias de seguridad; se recomienda combinarlo con otras capas de defensa y no confiar en un unico pase como unica proteccion.
- La fecha de creacion del repositorio (2026-11-29) y su actualizacion (2026-12-01) indican un artefacto muy reciente, con escasa validacion externa (0 likes, 1219 descargas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/AgentDoG-Jev-FG-Qwen3.5-0.8B
- Modelo base: https://huggingface.co/AI45Research/AgentDoG1.5-FG-Qwen3.5-0.8B
- Repositorio GitHub del proyecto: https://github.com/AI45Lab/AgentDoG
- Coleccion de modelos y datasets AgentDoG2: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Pagina del proyecto: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Guia de inicio (trajectory auditing): https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
- Modelo base original de la familia Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
