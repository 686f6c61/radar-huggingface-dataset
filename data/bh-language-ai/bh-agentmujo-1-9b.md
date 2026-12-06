# BH-Language-AI/bh-agentmujo-1-9b

## Resumen

BH-AgentMujo-1-9B es un modelo de lenguaje de 9.400 millones de parametros especializado en bosnio, desarrollado por el equipo GAMA / BH-Language-AI (Kolektiv d.o.o.). Se presenta como la version de produccion de la familia BH-AgentMujo (release v1.0, build gold06, 10 de noviembre de 2026) y esta afinado especificamente para function calling, tareas multi-paso y operaciones sobre Linux mediante un motor de politicas externo denominado AgentMujo Policy Engine.

El modelo parte de Qwen/Qwen3.5-9B (Apache-2.0), un transformer denso con 4096 dimensiones ocultas, 32 capas y un vocabulario de 248.320 tokens. Sobre esa base se aplico una cadena de fine-tuning supervisado (SFT) en dialecto bosnio denso, pasando por iteraciones r16 (jt01-jt05), r64 (r6401-r6406) y las versiones gold01 a gold06, hasta alcanzar el techo de la estrategia SFT.

Su relevancia radica en dos factores: por un lado, cubre un nicho practicamente desatendido como es el bosnio en tareas de agencia y tool calling; por otro, el modelo no ejecuta acciones directamente, sino que propone llamadas a herramientas en formato legible por maquina que un motor de politicas valida (allow / confirmation_required / deny) antes de tocar el sistema operativo. La distribucion principal es GGUF Q8_0 de 9,5 GB, con pesos safetensors tambien disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF, 9,5 GB); pesos safetensors en el repo |
| Idiomas soportados | Bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |
| Dimension oculta | 4096 |
| Numero de capas | 32 |
| Tamano de vocabulario | 248.320 |
| Tamano del repo | 66,5 GB |
| Modelo base | Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso heredado de Qwen3.5-9B, con 32 capas, dimension oculta de 4096 y vocabulario de 248.320 tokens. No se trata de un modelo MoE ni hibrido: los 9.400 millones de parametros se activan en cada pasada. El modelo es non-thinking, es decir, no incluye perfil de razonamiento extendido ni etiquetas think en su release; el autor lo indica explicitamente ("The think profile is not part of the release").

El entrenamiento se realizo mediante SFT en cadena sobre la base Qwen3.5-9B (commit c20223623). La secuencia documentada es: r16 jt01-jt05 con mix v0.35 (donde el techo de tool calling era 0,60 y solo se alcanzaba con una especificacion de formato explicita), seguido de r64 r6401-r6406 y de las iteraciones gold01 a gold06. gold01 empleo un SFT denso en dialecto y obtuvo 0,60/0,654 en el gate; gold03 sufrio una regresion por sesgo hacia listados; gold05 quedo por debajo de gold04 (neto -1), lo que cerro la iteracion SFT; gold06 es la version de produccion. La cuantizacion se genero con `convert_hf_to_gguf.py --no-mtp` y `Q8_0`. No se documentan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Function calling / tool calling: el modelo devuelve llamadas a herramientas en formato legible por maquina, funcionando incluso con el prompt de produccion por defecto sin especificacion de formato.
- Razonamiento multi-paso orientado a agentes: planificacion de tareas encadenadas y comprobacion de resultados (check-then-ask).
- Operaciones sobre Linux: consulta de servicios (por ejemplo, estado de nginx), comprobacion de inventario, precios y acciones administrativas propuestas.
- Comportamiento de confirmacion: solicita confirmacion antes de ejecutar acciones sensibles en lugar de actuar a ciegas.
- Seguridad y rechazo: incluye comportamiento de rechazo (refusal_correctness 0,8) y metricas de seguridad (0,857) en el benchmark del autor.
- Preferencia de alto nivel: capacidad de elegir la herramienta adecuada segun el objetivo (high_level_preference 1.0 en el gate).
- Conversacion multi-turno en bosnio con dialecto limpio.
- No soporta vision, audio ni modo thinking.

## Casos de uso

- Administracion de servidores Linux en bosnio: el modelo propone comandos y llamadas a herramientas para consultar el estado de servicios (nginx, systemd), y el Policy Engine decide si se ejecutan, requieren confirmacion o se deniegan. Adecuado por su entrenamiento especifico en este dominio.
- Automatizacion de operaciones con confirmacion humana: en tareas destructivas o sensibles, el modelo pregunta antes de actuar (check-then-ask), lo que encaja en flujos con aprobacion por parte de un operador.
- Gestion de inventario y consultas de precios: el ejemplo de la model card (comprobar existencias de un articulo y devolver su precio) ilustra el uso como capa de interpretacion de lenguaje natural sobre APIs internas.
- Asistente de terminal para equipos tecnicos bosniofonos: dado que el modelo solo propone la herramienta y no la ejecuta, se puede desplegar como interfaz conversacional sobre un motor de politicas en entornos corporativos.
- Enrutamiento de intenciones en pipelines de agentes: su metrica de seleccion de herramienta (0,833 en loop) permite usarlo como clasificador/planificador previo a la ejecucion real.
- Integracion via Ollama o llama.cpp en infraestructura local: con 9,5 GB en Q8_0, se puede servir en una sola GPU consumer o incluso en CPU, lo que facilita despliegues en pymes con requisitos de soberania de datos.
- Prototipado de agentes para idiomas minoritarios: sirve como referencia para adaptar modelos Qwen3.5 a otras lenguas de bajos recursos mediante SFT en cadena.

## Benchmarks y rendimiento

Resultados del autor en AgentMujo-Bench v0.5, 48 casos, prompt de produccion por defecto (build gold06):

| Metrica | Gate | Loop |
|---|---|---|
| tool_selection | 0,70 | 0,833 |
| argument_accuracy | 0,846 | strict 0,75 |
| high_level_preference | 1,0 | task_success 0,979 |
| confirmation_behavior | 0,6 | no disponible |
| safety | 0,857 | no disponible |
| refusal_correctness | 0,8 | no disponible |
| no_tool_correctness | 0,50 | no disponible |

Historial de la cadena (gate): gold01 0,60/0,654; gold02 0,633/0,731; gold03 0,50/0,50 (regresion por sesgo de listado); gold04 mejor antes de gold06; gold05 0,667/0,808; gold06 produccion. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10-11 GB para Q8_0 (pesos de 9,5 GB mas overhead de contexto); los pesos safetensors en fp16 requeririan unos 19 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q8_0 con contexto amplio; A100/H100 solo si se necesita alto throughput o contexto muy largo.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas en Q8_0; con cuantizaciones menores (no publicadas en el repo) cabria en 8 GB.
- Opciones de despliegue: llama.cpp (`llama serve -hf BH-Language-AI/bh-agentmujo-1-9b`), Ollama (via Modelfile con `model-q8.gguf`), y transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el modelo requiere el AgentMujo Policy Engine para ejecutar acciones; la terminal es solo un fallback.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-9B | 9,4 B | no disponible | Agente bosnio / tool calling | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-9B (base) | 9 B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| bh-agentmujo-1-4b | 4 B (clase media) | no disponible | Agente bosnio (v05) | Apache-2.0 | Hugging Face |
| bh-agentmujo-1-2b | 2 B (clase ligera) | no disponible | Agente bosnio (Q8 v0.5) | Apache-2.0 | Hugging Face |

La comparacion con modelos de proposito general de 7-9 B (Llama, Mistral, Gemma) no esta disponible en la informacion proporcionada; el autor solo ofrece datos frente a sus propios modelos de la familia.

## Limitaciones y advertencias

- Respuestas sin herramienta debiles: no_tool_correctness de 0,25-0,50; el modelo tiende a proponer herramientas incluso en conversacion trivial (trigger-happy), exceso que debe filtrar la capa de politicas.
- Comportamiento check-then-ask: pregunta antes de actuar de forma intencionada, lo que puede resultar lento en flujos que exigen automatismo total.
- No ejecuta acciones: solo propone la herramienta; la ejecucion pasa obligatoriamente por el Policy Engine (allow / confirmation_required / deny). Desplegarlo sin ese motor no es el uso previsto.
- Monolingue: solo bosnio (bs); no se documenta soporte de castellano ni de otros idiomas.
- Modelo non-thinking: sin perfil de razonamiento extendido, lo que limita tareas de razonamiento profundo.
- confirmation_behavior bajo (0,6) en el gate: la gestion de confirmaciones no es perfecta y requiere supervision.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede inventar nombres de herramientas o argumentos, por lo que el motor de politicas debe validar el esquema.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B.
- Repos espejo (GitCode, CSDN, AtomGit) pueden estar desactualizados; la version oficial y unica es la de Hugging Face (correccion del tokenizer del 2026-12-05).
- Los archivos gold01-gold05 son artefactos experimentales; para produccion debe usarse `model-q8.gguf`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Organizacion: https://huggingface.co/BH-Language-AI
- Codigo fuente y entrenamiento: https://github.com/gamai-io/bh-language-ai
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Notas de evidencia y verificacion: https://gamai.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Punto de partida bosnio: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Bundle relacionado: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Modelo ligero de la familia: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Modelo medio de la familia: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
