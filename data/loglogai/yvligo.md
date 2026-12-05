# loglogai/yvligo

## Resumen

yvligo es un adaptador LoRA sobre el modelo base DeepSeek-V4.1-Flash-1017, desarrollado por loglogai, que convierte al modelo en un agente capaz de gestionar campanas publicitarias de X (Twitter) mediante el uso de herramientas. Dado un briefing de cliente, el modelo configura campanas a traves de la API de X Ads, las monitoriza durante su vuelo y ajusta segmentacion, pujas y presupuestos, cerrando con un resumen al cliente. El modelo esta especializado en un dominio muy concreto: la operacion de publicidad programatica en la plataforma de X.

Tecnicamente es un adaptador PEFT de rango 32 entrenado con supervised fine-tuning sobre trazas expertas generadas en un entorno simulado de X Ads. El repositorio ocupa 13,9 GB y se distribuye en formato safetensors con licencia MIT. El modelo hereda la arquitectura y la ventana de contexto del modelo base, que en las trazas de entrenamiento alcanza hasta 262.144 tokens por ejecucion completa (briefing, pasos de razonamiento, llamadas a herramientas, resultados y resumen final).

Su relevancia radica en que demuestra que un ajuste fino ligero sobre un modelo abierto puede superar a agentes propietarios de primer nivel en una tarea agentica acotada y medible, como es la gestion de campanas publicitarias, segun los resultados reportados por el propio autor en el benchmark AdVal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer DeepSeek-V4.1-Flash-1017 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no disponible |
| Rango LoRA | 32 (alpha 32, sobre todas las capas lineales) |
| Longitud de contexto | hasta 262.144 tokens por traza de entrenamiento (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft |
| Tamano del repositorio | 13,9 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-V4.1-Flash-1017, un transformer que en este setup opera con modo de razonamiento (thinking) a esfuerzo bajo, conservando el razonamiento de turnos anteriores en el contexto. El adaptador LoRA tiene rango 32 y alpha 32, aplicado sobre todas las capas lineales del modelo base. El entrenamiento se realizo en Tinker con perdida sobre cada turno del asistente, optimizador Adam (β1 0,9, β2 0,95, ε 1e-8), 8 trazas por paso, tasa de aprendizaje 1e-4 con decaimiento lineal sobre 117 pasos planificados (tres epocas). El checkpoint publicado corresponde al paso 39 (una epoca, unos 24M de tokens); el checkpoint del paso 59 fue descartado por romper el formato de llamada a herramientas. La perdida de validacion sobre 22 trazas reservadas bajo de 0,415 a 0,366.

Los datos de entrenamiento consisten en 312 trazas expertas derivadas de 444 campanas ejecutadas por un agente experto en un entorno simulado de X Ads (222 briefings, dos semillas de rollout cada uno). Una ejecucion solo se conservaba si terminaba, alcanzaba al menos el rendimiento de referencia (par), igualaba o superaba al modelo base en el mismo briefing y semilla, y pasaba las comprobaciones de reglas del briefing. Cada traza es una ejecucion completa de hasta 262.144 tokens que incluye el briefing, cada paso de razonamiento, cada llamada a herramienta con su resultado y el resumen final. El formato de chat replica token a token el renderer de la API de DeepSeek mediante tinker-cookbook.

## Capacidades

- Gestion completa de campanas publicitarias en X: creacion de campanas, grupos de anuncios y anuncios a traves de la API de X Ads.
- Ajuste dinamico durante el vuelo de la campana: modificacion de segmentacion, pujas y presupuestos.
- Uso de herramientas (tool calling) mediante 78 herramientas MCP bajo el prefijo `mcp__ads__*`, mas `mcp__scheduler__wait_until` para pausar hasta un momento posterior de la campana.
- Razonamiento multi-paso orientado a agentes: planificacion, ejecucion, monitorizacion y cierre de sesion.
- Generacion de resumenes finales precisos al cliente (el autor reporta resumenes correctos en las 45 pruebas del benchmark).
- Razonamiento en modo thinking a esfuerzo bajo, con retencion del razonamiento de turnos previos en el contexto.
- Capacidad de respetar restricciones legales de politica de X (por ejemplo, segmentacion de edad minima para anuncios de alcohol en EE. UU.).
- Capacidad de seguir reglas de briefing (mercados, plataformas, edades minimas), con limitaciones documentadas en el cumplimiento de algunas de ellas.

## Casos de uso

- Gestion automatizada de campanas de X Ads: el modelo recibe el briefing del cliente y configura la estructura completa de campana (campanas, grupos de anuncios, anuncios) mediante las herramientas de la API, adecuado por su entrenamiento especifico en este flujo.
- Optimizacion de pujas y presupuestos en vuelo: durante la campana, el agente consulta el estado y ajusta pujas y presupuestos, aprovechando la herramienta de espera programada para operar en momentos concretos del vuelo.
- Ajuste de segmentacion por mercados y plataformas: el modelo aplica los mercados y plataformas indicados en el briefing, una tarea en la que el autor reporta que no comete errores.
- Generacion de informes de cierre para el cliente: al finalizar la sesion, el modelo produce un resumen con el estado y los resultados de la campana, util para reporting automatizado.
- Prototipado de agentes publicitarios en entornos simulados: el adaptador sirve como referencia para construir agentes que operan APIs de anuncios en un sandbox, gracias a su integracion con herramientas MCP.
- Evaluacion comparativa de agentes: puede integrarse en pipelines de evaluacion tipo AdVal para medir agentes que ejecutan campanas publicitarias en un mercado simulado.
- Automatizacion de tareas de cumplimiento de politica publicitaria: el modelo incorpora en su entrenamiento la distincion entre requisitos legales de X y reglas del briefing, util para flujos donde se necesita respetar restricciones legales de segmentacion.

## Benchmarks y rendimiento

Resultados reportados por el autor en el benchmark AdVal (45 briefings, misma semilla de rollout para todos los agentes, ningun briefing presente en entrenamiento). La metrica es la media geometrica de conversiones dividida por el rendimiento de referencia (par) de un baseline con un grupo de anuncios, reglas del briefing y puja AUTO por defecto de X.

| Agente | Conversiones / par | yvligo / agente (EE) | Briefings donde yvligo gana |
|---|---|---|---|
| Experto (fuente de las trazas) | 1,349 | x0,972 (x1,025) | 47% |
| yvligo | 1,311 | - | - |
| Gemini 4 Argon (Antigravity) | 1,198 | x1,094 (x1,034) | 67% |
| GPT-6.1 Sol (Codex) | 1,145 | x1,145 (x1,035) | 73% |
| DeepSeek-V4.1-Flash sin entrenar | 1,095 | x1,196 (x1,036) | 80% |
| Grok 4.7 (Grok Build) | 1,087 | x1,206 (x1,038) | 80% |
| Claude Opus 5.5 (Claude Code) | 1,068 | x1,228 (x1,033) | 89% |
| GPT-6 Astra (Codex) | 1,058 | x1,239 (x1,036) | 82% |
| Muse Spark 1.3 (Muse Code) | 1,041 | x1,259 (x1,040) | 89% |
| Inkling 2 Small (Claude Code on Tinker) | 1,023 | x1,282 (x1,032) | 91% |
| Claude Haiku 5.5 (Claude Code) | 1,012 | x1,295 (x1,037) | 89% |
| Muse Wonder 1.0 (Muse Code) | 1,007 | x1,302 (x1,040) | 89% |
| Claude Sonnet 5.5 (Claude Code) | 0,930 | x1,409 (x1,043) | 96% |
| GPT-6 Luna (Codex) | 0,738 | x1,775 (x1,244) | 93% |
| Nemotron 3.5 Lightning (Claude Code on OpenRouter) | 0,213 | x6,147 (x1,469) | 96% |

Datos adicionales reportados: en los 45 briefings, yvligo nunca puntuo por debajo de 0,8 de par (minimo 0,842), escribio un resumen correcto en todas las ejecuciones, el 2,3% de sus llamadas a herramientas devolvieron error (frente al 1,6% del experto), rompio una regla (igual que el experto, en un briefing de solo moviles anuncio tambien en escritorio) y aplico la edad minima del briefing en 5 de los 11 briefings que la establecian (el experto nunca lo hizo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base DeepSeek-V4.1-Flash-1017 y de la cuantizacion elegida, dato no especificado.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: cualquier stack que sirva el modelo base con adaptadores LoRA. El autor documenta Transformers con PEFT (`AutoModelForCausalLM` + `PeftModel`). Otros servidores compatibles con PEFT (vLLM, TGI) no se mencionan en la informacion.
- Latencia y throughput: no disponibles.
- Tamano del adaptador en repositorio: 13,9 GB.

## Comparativa con modelos similares

Comparacion en la tarea de agente publicitario (benchmark AdVal) segun los datos del autor:

| Modelo | Tipo | Conversiones / par | Licencia | Disponibilidad |
|---|---|---|---|---|
| yvligo | LoRA sobre DeepSeek-V4.1-Flash | 1,311 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash (base sin entrenar) | Modelo base | 1,095 | no disponible | Hugging Face |
| Gemini 4 Argon | Agente propietario | 1,198 | propietaria | Antigravity |
| Claude Opus 5.5 | Agente propietario | 1,068 | propietaria | Claude Code |
| GPT-6.1 Sol | Agente propietario | 1,145 | propietaria | Codex |

No se dispone de datos de parametros, contexto o cuantizacion de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador esta entrenado exclusivamente para operar campanas de X Ads como agente con herramientas; su comportamiento fuera de ese flujo no esta validado.
- Solo ingles: el modelo esta etiquetado unicamente para ingles, por lo que no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Dependencia de un setup concreto: fue entrenado y medido con el system prompt del agente headless de DeepSeek Harness, las 78 herramientas MCP de X Ads y el modo thinking a esfuerzo bajo con razonamiento previo en contexto; desviarse de ese setup puede degradar el comportamiento.
- Cumplimiento imperfecto de reglas: el autor reporta que rompio una regla del briefing (anuncio en escritorio en un briefing de solo moviles) y que solo aplico la edad minima en 5 de 11 briefings que la establecian.
- Tasa de error en herramientas: el 2,3% de las llamadas a herramientas devolvieron error, ligeramente superior al 1,6% del experto.
- Riesgo de alucinacion: no evaluado explicitamente en la informacion; al operar sobre APIs reales, conviene validar las acciones antes de ejecutarlas en produccion.
- Checkpoint intermedio: el adaptador publicado es el paso 39 de un plan de 117; el paso 59 se descarto por romper el formato de llamada a herramientas.
- Licencia MIT: permite uso comercial, pero el modelo base DeepSeek-V4.1-Flash-1017 tiene su propia licencia que debe verificarse por separado.
- Entorno simulado: los resultados se obtuvieron en un mercado simulado de X Ads, no en campanas reales con presupuesto real.

## Enlaces

- Hugging Face: https://huggingface.co/loglogai/yvligo
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio AdVal (benchmark): https://github.com/loglogai/AdVal
- Blog de presentacion de AdVal: https://loglog.ai/blog/introducing-adval
- Tinker (plataforma de entrenamiento): https://thinkingmachines.ai/tinker/
