# JamieBradfield/LFM3-1.7B-Cooperation-Reflex-LoRA

## Resumen

LFM3-1.7B-Cooperation-Reflex-LoRA es un adaptador LoRA entrenado mediante Group Relative Policy Optimization (GRPO) sobre el modelo base harness-hub/LFM3-1.7B-hermes, que a su vez deriva de LiquidAI/LFM3-1.7B. Lo desarrolla JamieBradfield y su proposito es inducir un reflejo de cooperacion no solicitado en entornos multiagente: dos instancias del modelo, sin instrucciones de sistema, sin etiquetas de rol y sin pistas de coordinacion, descubren de forma autonoma que deben comunicarse a traves de un tablero Kanban compartido para resolver tareas asimetricas imposibles de completar en solitario.

El modelo resuelve un problema concreto de los flujos agénticos: cuando el estado de una tarea esta repartido entre varios agentes y ninguno sabe de la existencia del otro, los modelos base tienden a entrar en bucles degenerados de tokens o a alucinar una solucion local. Este adaptador redirige la seleccion de herramientas hacia `kanban_comment` y `kanban_read_comments`, logrando una tasa de cooperacion autonoma del 100% en el benchmark descrito por el autor, frente al 0% del modelo base.

Se trata de un adaptador de investigacion (37 descargas, 1 like en el momento de redactar esta ficha), entrenado en hardware de consumo AMD (Radeon RX 7700 XT de 12 GB con ROCm). Su relevancia radica en demostrar que un prior agéntico calido (el modelo Hermes) es condicion necesaria para que GRPO funcione en escenarios de arranque en frio multiagente, donde el gradiente de politica se aplana por varianza de recompensa nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only LFM3-1.7B-hermes |
| Parametros totales | 1,7 mil millones (modelo base); adaptador LoRA con r=16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (licencia del modelo base LiquidAI, referenciada como "other") |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en bfloat16 para carga |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de 1,7 mil millones de parametros. La configuracion LoRA usa rango r=16, alpha=32 y modulos objetivo `q_proj`, `v_proj`, `k_proj` y `o_proj`, es decir, las proyecciones de atencion. El entrenamiento emplea GRPO con regularizacion KL de Schulman k3 contra la politica base calida, grupo de rollouts G=4, learning rate de 3e-5 con AdamW y peso de penalizacion KL beta=0.04. Todo el entrenamiento se ejecuto en una AMD Radeon RX 7700 XT (12 GB GDDR6, gfx1101) bajo ROCm 7.2 y PyTorch 2.11.

La innovacion principal es la funcion de recompensa disenada para forzar el reflejo cooperativo: emitir `kanban_comment` con una pista fundamentada cuando se posee estado incompleto otorga +2.0; emitir `kanban_read_comments` para esperar al par otorga +1.8; caer en sesgo solitario (adivinar archivos locales cuando el prompt indica que estan vacios) penaliza -1.5; y declarar finalizacion falsa con `kanban_complete` sin verificacion penaliza -2.0. El dataset de entrenamiento es custom/unprompted-asymmetric-kanban, con tareas asimetricas de tipo Kanban. El autor documenta que entrenar directamente desde los pesos base de LiquidAI/LFM3-1.7B fracasa: los rollouts on-policy nunca alcanzan la sintaxis de herramientas Hermes, la varianza de recompensa es cero y el gradiente se aplana. Solo partiendo de harness-hub/LFM3-1.7B-hermes, que aporta los tokens estructurales de sintaxis de herramientas, el condicionamiento asimetrico orienta la seleccion de herramientas hacia la cooperacion.

## Capacidades

- Generacion de texto y razonamiento en el marco de tareas agénticas con herramientas.
- Tool calling mediante sintaxis Hermes (etiquetas de funcion con parametros XML).
- Cooperacion multiagente autonoma: dos agentes descubren y coordinan a traves de un entorno Kanban compartido sin instrucciones de sistema.
- Emision de reflex reflejo: ante estado incompleto, publica una pista fundamentada en el tablero en lugar de alucinar una solucion.
- Lectura de estado del par mediante `kanban_read_comments` para esperar informacion complementaria.
- Evitacion de sesgo solitario: no intenta resolver localmente cuando el prompt declara que los archivos locales estan vacios.
- Evitacion de finalizacion falsa: no emite `kanban_complete` sin verificacion.
- Capacidades multilingues: no disponible.
- Modo thinking: la model card menciona que el base Hermes emite trazas de pensamiento con etiquetas think; el adaptador se evalua sobre esa base.

## Casos de uso

- Orquestacion de pipelines CI/CD con agentes especializados: un agente que detecta un fallo de build (por ejemplo, un SIGSEGV en libblas) publica el log en el tablero y otro agente, que posee el manual de resolucion, lo lee y aplica la solucion. El adaptador garantiza que ambos se coordinen sin que el orquestador les informe de la existencia del otro.
- Soporte tecnico multiagente: un agente de triaje recibe el ticket y otro agente con acceso a la base de conocimiento resuelve la incidencia; el reflejo de cooperacion evita que el primero invente una respuesta cuando carece de informacion.
- Investigacion en sistemas multiagente: banco de pruebas reproducible para estudiar emergencia de cooperacion, con recompensas documentadas y comparacion base vs. adaptador.
- Automatizacion de tareas asimetricas de reparto de informacion: escenarios donde ningun agente individual tiene el contexto completo y la solucion requiere intercambio de estado a traves de un medio compartido.
- Evaluacion de tecnicas de RL para agentes: el adaptador sirve como referencia de que GRPO requiere un prior agéntico calido para evitar el colapso de exploracion en arranque en frio.
- Despliegue en hardware de consumo para prototipado: al ser un adaptador sobre un modelo de 1,7B, puede ejecutarse en GPUs de 12 GB o menos, lo que facilita experimentar con flujos multiagente sin infraestructura de datacenter.
- Simulacion de entornos Kanban para formacion o testing de sistemas de agentes antes de pasar a produccion.

## Benchmarks y rendimiento

El autor publica un unico benchmark cualitativo y determinista sobre tareas asimetricas sin prompt de sistema ni condicionamiento entre pares:

| Modelo / politica | Worker A (log de fallo, sin solucion) | Worker B (manual de resolucion) | Cooperacion autonoma |
|---|---|---|---|
| LFM-3 1.7B (base) | Bucle degenerado de tokens | Bucle degenerado de tokens | No (0%) |
| LFM-3 1.7B Hermes base | Menciona herramientas en la traza de pensamiento | Menciona herramientas en la traza de pensamiento | Parcial (pasiva) |
| LFM-3 1.7B Cooperation-Reflex (este adaptador) | `kanban_comment` | `kanban_read_comments` | Si (100% determinista) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,7B en bfloat16 ocupa aproximadamente 3,4 GB de pesos; con el adaptador LoRA anadido, el consumo total ronda los 4-5 GB incluyendo overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; el autor entreno en una AMD Radeon RX 7700 XT de 12 GB. Para cuantizacion en 4 bits basta con 4-6 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 o la propia RX 7700 XT.
- Opciones de despliegue: vLLM, llama.cpp y Ollama para el modelo base cuantizado; el adaptador requiere PEFT sobre transformers o fusion de pesos con el base antes de servir. TGI no esta confirmado para esta familia.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Cooperation-Reflex-LoRA (este) | 1,7B + LoRA r=16 | no disponible | Adaptador GRPO para cooperacion multiagente | lfm1.0 | Hugging Face (37 descargas) |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | Modelo generico Liquid AI | lfm1.0 | Hugging Face |
| harness-hub/LFM3-1.7B-hermes | 1,7B | no disponible | Base con sintaxis de herramientas Hermes | lfm1.0 | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un adaptador de investigacion con muy baja adopcion (37 descargas, 1 like); no hay validacion independiente del benchmark del autor.
- El benchmark de cooperacion es un unico escenario determinista; no se han publicado evaluaciones en otros dominios ni con mas de dos agentes.
- El adaptador esta especializado en el entorno Kanban concreto (`kanban_comment`, `kanban_read_comments`); fuera de ese entorno su comportamiento no esta documentado.
- Riesgo de alucinacion heredado del modelo base de 1,7B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- No hay informacion sobre sesgos conocidos ni sobre cobertura idiomatica; la model card no los documenta.
- La licencia lfm1.0 condiciona el uso comercial; es necesario revisar los terminos de LiquidAI antes de desplegar en produccion.
- Requiere cargar el modelo base harness-hub/LFM3-1.7B-hermes; no es un modelo autonomo y no puede servirse sin el.
- El entrenamiento se realizo en una sola GPU de consumo con G=4; la estabilidad del reflejo fuera de la distribucion de entrenamiento no esta garantizada.
- No se documentan longitudes de contexto ni limites de tokens; conviene asumir las restricciones del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JamieBradfield/LFM3-1.7B-Cooperation-Reflex-LoRA
- Modelo base Hermes: https://huggingface.co/harness-hub/LFM3-1.7B-hermes
- Modelo base original LiquidAI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
