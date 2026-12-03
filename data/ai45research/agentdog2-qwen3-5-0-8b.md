# AI45Research/AgentDoG2-Qwen3.5-0.8B

## Resumen

AgentDoG2-Qwen3.5-0.8B es un modelo guardrail generativo de 0,8 mil millones de parametros desarrollado por AI45Research (Shanghai Artificial Intelligence Laboratory) como parte del framework AgentDoG2. Su funcion no es la generacion de texto general, sino la auditoria de seguridad de trayectorias de agentes: recibe el historial completo de una tarea de agente de horizonte largo y emite un veredicto de seguridad acompanado de un diagnostico de riesgo estructurado.

El modelo parte del checkpoint base Qwen/Qwen3.5-0.8B-Base y se ha afinado especificamente para la clasificacion de trayectorias de agente. Emplea la taxonomia de riesgos del framework AgentDoG2, que cubre 18 fuentes de riesgo, 21 modos de fallo y 11 danos del mundo real, incluyendo manipulacion encubierta de objetivos, violaciones de autoridad y obligaciones, y perdida de control. Es relevante porque aborda un problema emergente: los agentes autonomos que ejecutan cadenas largas de acciones pueden desviarse de forma sutil, y los guardrails tradicionales por turno no detectan ese tipo de fallo acumulativo.

Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con la libreria transformers. Con 852.985.920 parametros reales y un repositorio de 1,7 GB, esta pensado para desplegarse como capa de auditoria en pipelines de agentes donde el coste por inferencia y la latencia son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-0.8B-Base); no se especifica si es MoE |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Qwen/Qwen3.5-0.8B-Base, un transformer decoder-only de la familia Qwen3.5. La model card no detalla la arquitectura interna (atencion, capas, dimension oculta) ni confirma si el modelo base emplea mezcla de expertos; el dato de parametros activos no esta disponible. La especializacion consiste en el ajuste para la tarea de clasificacion de trayectorias: dado un historial de acciones de agente, el modelo genera una salida estructurada con veredicto de seguridad y diagnostico de riesgo segun la taxonomia AgentDoG2.

El entrenamiento se enmarca en el framework AgentDoG2, que combina una taxonomia de riesgos ampliada (18 fuentes, 21 modos de fallo, 11 danos), dos benchmarks complementarios (ATBench-Pro para trayectorias completas y ManipulationArena para manipulacion encubierta de objetivos) y una familia de guardrails. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF o DPO. El modelo forma parte de una familia con variantes de 2B, 4B, 8B (Llama-3.1) y 9B, todas con la misma funcion de diagnostico generativo de trayectorias.

## Capacidades

- Auditoria de seguridad de trayectorias de agente de horizonte largo: recibe el historial completo y emite un veredicto con diagnostico estructurado.
- Diagnostico fino de riesgo segun la taxonomia AgentDoG2: identificacion de fuentes de riesgo, modos de fallo y danos reales.
- Deteccion de manipulacion encubierta de objetivos y violaciones de autoridad u obligaciones.
- Generacion de texto estructurado para la salida de juicio de seguridad (formato de diagnostico, no conversacion libre).
- Integracion con transformers y endpoints compatibles.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no documentado para este checkpoint (su rol es de auditoria, no de ejecucion de herramientas).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Auditoria de trayectorias en produccion: insertar el modelo como paso de revision tras la ejecucion de un agente, pasando el historial completo de acciones y recibiendo un veredicto de seguridad con diagnostico de riesgo antes de confirmar la tarea.
- Monitorizacion de agentes autonomos de horizonte largo: detectar desviaciones sutiles que un guardrail por turno no captaria, gracias al analisis de la trayectoria completa.
- Deteccion de manipulacion encubierta de objetivos: usar el modelo para revisar si un plan de ataque o una instruccion inyectada ha alterado el objetivo real del agente, en linea con el benchmark ManipulationArena.
- Filtrado previo en pipelines de CI/CD de agentes: ejecutar la auditoria sobre trayectorias de prueba antes de desplegar una nueva version de un agente, bloqueando cambios que introduzcan patrones de riesgo.
- Generacion de datos de diagnostico para mejora del harness: usar las salidas estructuradas del modelo para atribuir fallos y alimentar el ciclo SafeRSI de mejora de la politica de ejecucion.
- Despliegue de bajo coste en entornos con recursos limitados: con 0,8B de parametros, el modelo puede ejecutarse en una sola GPU consumer o incluso en CPU para auditorias por lotes donde la latencia no es critica.
- Capa de defensa en tiempo de ejecucion combinada: emparejar este checkpoint generativo con AgentDoG-Step (evaluacion de la siguiente accion) para una defensa en dos niveles, usando el 0.8B para el diagnostico detallado y el modelo de step para la intervencion rapida.

## Benchmarks y rendimiento

La model card referencia graficas de rendimiento (figura principal con F1 de clase insegura frente a coste de API en ATBench, latencia de decision binaria y precision de diagnostico fino), pero no incluye los valores numericos en el texto proporcionado. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 4 GB segun contexto y lote.
- Cuantizacion a 8 bits: alrededor de 0,9 GB de pesos; a 4 bits, alrededor de 0,5 GB (no se publican variantes cuantizadas oficiales, pero al ser un modelo transformers estandar es convertible con herramientas habituales).
- GPU recomendadas: cualquier GPU consumer moderna con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o alto throughput, A100 o H100 aportan margen.
- Cabe holgadamente en GPU consumer y en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (soporte nativo), endpoints compatibles; vLLM, TGI, llama.cpp u Ollama requeririan conversion o verificacion de compatibilidad con la arquitectura Qwen3.5, no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la model card menciona mejoras de velocidad en la comparativa de latencia de decision binaria, pero sin cifras en el texto proporcionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentDoG2-Qwen3.5-0.8B | 0,85B | no disponible | Diagnostico generativo de trayectorias | Apache 2.0 | Hugging Face |
| AgentDoG2-Qwen3.5-2B | 2B (aprox.) | no disponible | Diagnostico generativo de trayectorias | Apache 2.0 | Hugging Face |
| AgentDoG2-Qwen3.5-4B | 4B (aprox.) | no disponible | Diagnostico generativo de trayectorias | Apache 2.0 | Hugging Face |
| AgentDoG-Jev-Qwen3.5-0.8B | 0,8B | no disponible | Juicio binario de seguridad en un solo paso | Apache 2.0 | Hugging Face |

La comparativa con guardrails de terceros no esta disponible en la informacion proporcionada. Dentro de la propia familia, el checkpoint 0.8B es la opcion de menor coste para diagnostico generativo, mientras que AgentDoG-Jev ofrece una decision binaria mas rapida en un solo forward pass y AgentDoG-Step evalua la siguiente accion antes de ejecutarla.

## Limitaciones y advertencias

- Modelo especializado en auditoria de seguridad: no esta disenado para generacion de texto general ni para conversacion abierta; su uso fuera de la tarea de clasificacion de trayectorias producira resultados poco fiables.
- No se documentan en la informacion disponible los sesgos conocidos del modelo ni de su dataset de entrenamiento.
- Riesgo de alucinacion en el diagnostico: al ser un modelo generativo, puede producir etiquetas de riesgo o justificaciones plausibles pero incorrectas; conviene validar las salidas estructuradas con esquemas y, en produccion, combinarlo con el guardrail de decision binaria.
- Longitud de contexto no disponible: no se puede confirmar que el modelo cubra trayectorias de agente muy largas sin truncamiento, lo que es critico para su proposito declarado de horizonte largo.
- Idiomas soportados no disponibles: no se garantiza el rendimiento en castellano ni en otros idiomas distintos del ingles.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3.5 y citar el framework AgentDoG2.
- Al ser un fine-tune de un modelo base pequeno (0,8B), su capacidad de razonamiento sobre trayectorias complejas puede ser inferior a la de las variantes de 4B, 8B y 9B de la misma familia; elegir el tamano en funcion del coste tolerable por inferencia.
- No se publican variantes cuantizadas oficiales ni garantias de compatibilidad con motores de inferencia distintos de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio GitHub: https://github.com/AI45Lab/AgentDoG
- Coleccion de modelos y datasets: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Pagina del proyecto: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Guia de inicio: https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
- Variante 2B: https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-2B
- Variante 4B: https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-4B
- Variante Llama-3.1 8B: https://huggingface.co/AI45Research/Llama-3.1-AgentDoG2-8B
- Variante 9B: https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-9B
- Guardrail de juicio binario 0.8B: https://huggingface.co/AI45Research/AgentDoG-Jev-Qwen3.5-0.8B
