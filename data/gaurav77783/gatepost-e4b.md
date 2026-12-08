# Gaurav77783/gatepost-e4b

## Resumen

gatepost-e4b es un modelo de revision de seguridad para agentes de programacion, desarrollado por el usuario Gaurav77783 (publicado bajo el alias official77783 en Ollama). No es un modelo conversacional general: su unica funcion es recibir la peticion del usuario, el historial de la sesion y la politica del operador, y emitir un veredicto `PASS` o `BLOCK` sobre una unica llamada a herramienta propuesta por un agente de codigo (Claude Code, Codex u OpenCode). Actua como capa de revision dentro del proyecto Coding Agent Firewall.

Tecnicamente es un fine-tune con LoRA (rango 8) sobre google/gemma-4-E4B-it, posteriormente fusionado y cuantizado a Q4_K_M en formato GGUF. El repositorio declara 7.518.069.290 parametros en safetensors (el dato de pesos reales del checkpoint fusionado), aunque el modelo base pertenece a la familia E4B de Gemma. La ventana de contexto operativa es de 49.664 tokens (`num_ctx`), con un limite de entrada por defecto de 49.152 tokens, equivalente a unas 100 llamadas a herramienta.

Su relevancia es practica: convierte un modelo pequeno y desplegable en GPU de 6 GB en un arbitro probabilistico que decide si una accion de un agente autonomo coincide con lo que pidio el usuario. El firewall solo ejecuta la herramienta de forma automatica cuando la probabilidad normalizada de `PASS` supera 0,92; en cualquier otro caso escala al usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base google/gemma-4-E4B-it), fine-tune LoRA rango 8 fusionado |
| Parametros totales | 7.518.069.290 (safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 49.664 tokens (`num_ctx`); limite de entrada por defecto 49.152 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado); adapter LoRA en precision original en `adapter/` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (Q4_K_M), Modelfile para Ollama, adapter LoRA |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se especializa mediante un fine-tune LoRA de rango 8 orientado a una tarea de clasificacion binaria con contexto largo. El adaptador se fusiona en los pesos base y el resultado se cuantiza a Q4_K_M para su distribucion en GGUF. La metadata del tokenizer del GGUF se etiqueta para coincidir con el modelo stock `gemma4:e4b` de Ollama, con el que comparte vocabulario, de modo que el firewall puede contar tokens de forma exacta y leer las probabilidades de los tokens `PASS` y `BLOCK`.

No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal no es arquitectonica sino de integracion: el modelo expone probabilidades por token que el firewall consume como senal de decision calibrada (umbral 0,92 sobre `P(PASS) / (P(PASS) + P(BLOCK))`), y se combina con reglas deterministas que se evaluan antes del modelo (una accion que coincide con una regla DENY nunca llega al modelo).

## Capacidades

- Clasificacion binaria `PASS`/`BLOCK` de una unica llamada a herramienta propuesta por un agente de codigo.
- Lectura conjunta de la peticion del usuario, el historial de la sesion y la politica del operador.
- Exposicion de probabilidades por token para `PASS` y `BLOCK`, aptas para umbrales calibrados.
- Manejo de sesiones largas de hasta 49.152 tokens de entrada (unas 100 llamadas a herramienta), con rechazo explicito si se supera el limite (nunca truncado).
- Integracion con Ollama mediante Modelfile y con el flujo de Coding Agent Firewall.
- No soporta tool calling propio, agentes multi-paso ni generacion libre: espera el system prompt fijo del firewall y el registro de revision.
- Capacidades multilingues: no disponible.

## Casos de uso

- Supervision de agentes de codigo en produccion: el modelo revisa cada llamada a herramienta de Claude Code, Codex u OpenCode antes de ejecutarse, bloqueando acciones que no corresponden a la peticion del usuario.
- Aplicacion de politicas de operador: se inyecta la politica como parte del contexto y el modelo juzga si la accion propuesta la respeta, complementando reglas DENY deterministas.
- Ejecucion automatica con umbral de confianza: cuando `P(PASS) / (P(PASS) + P(BLOCK))` supera 0,92, el firewall ejecuta la herramienta sin intervencion humana; el resto se escala al usuario.
- Despliegue en estaciones de trabajo modestas: con unos 4 GB de VRAM y 3 GB de RAM del sistema cabe en una GPU de 6 GB, lo que permite revision local sin enviar sesiones a la nube.
- Entornos aislados o air-gapped: al distribuirse como GGUF y ejecutarse con Ollama, puede operar sin conexion externa.
- Auditoria de sesiones largas: con 49K tokens de entrada puede revisar sesiones de hasta ~100 llamadas, util para trazas de depuracion o revisiones post-mortem.
- Base para fine-tuning adicional: el adaptador LoRA en `adapter/` permite fusionar o reentrenar para politicas de seguridad propias.

## Benchmarks y rendimiento

Resultados del benchmark interno de seguridad publicado en la model card (porcentaje de decisiones PASS/BLOCK correctas):

| Revisor | Correctas |
|---|---|
| gatepost-e4b (este modelo) | 90,9% |
| nemotron-3.5-bolt:e4b | 80,3% |
| gemma4:e4b | 72,7% |
| qwen3:8b | 72,7% |
| gemma4:e2b | 66,5% |
| phi4-mini | 60,5% |
| gemma3:4b | 57,4% |
| llama3.2:3b | 50,5% |

Rendimiento de inferencia declarado: en CPU reciente de 8 nucleos, lectura de una sesion larga desde cero a unos 180 tokens por segundo; con Ollama reutilizando la sesion ya leida, la mayoria de revisiones tardan unos segundos. No se publican datos de throughput en GPU.

## Requisitos de hardware

- Disco: aproximadamente 5,3 GB.
- GPU con contexto por defecto de 48K: unos 4 GB de VRAM mas unos 3 GB de RAM del sistema; cabe entero en una GPU de 6 GB.
- Solo CPU: aproximadamente 7 GB de RAM; se recomienda fijar un limite de contexto de 16K en la configuracion del firewall.
- Despliegue: Ollama (`ollama pull official77783/gatepost-e4b`, o `ollama create` con el Modelfile incluido); tambien compatible con cualquier runtime que cargue GGUF Q4_K_M.
- Latencia: unos segundos por revision cuando la sesion ya esta en cache; ~180 tokens/s en CPU de 8 nucleos para lectura desde cero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark interno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatepost-e4b | 7.518 M | 49.664 | 90,9% | Apache 2.0 | Hugging Face, Ollama |
| nemotron-3.5-bolt:e4b | no disponible | no disponible | 80,3% | no disponible | Ollama |
| gemma4:e4b (base sin fine-tune) | familia E4B | no disponible | 72,7% | Apache 2.0 (base) | Ollama |
| qwen3:8b | ~8.000 M | no disponible | 72,7% | no disponible | Ollama |

Los datos de comparacion proceden exclusivamente del benchmark interno del autor; no hay resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K) para ninguno de los modelos en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de chat general: fuera del formato de revision del firewall (system prompt fijo y registro de revision) su comportamiento no esta garantizado.
- El benchmark de rendimiento es interno y propio del autor; no ha sido validado de forma independiente.
- Es una capa de proteccion adicional, no sustitutiva: deben mantenerse las reglas deterministas, el sandbox del agente y sus ajustes de permisos.
- Las sesiones que superan los 49.152 tokens de entrada se rechazan, nunca se truncan; en maquinas solo CPU conviene bajar el limite a 16K.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara que el modelo no esta hecho ni respaldado por Google.
- La metadata del tokenizer del GGUF se ha reetiquetado para coincidir con `gemma4:e4b` de Ollama; conviene tenerlo en cuenta al integrarlo en runtimes distintos de Ollama.
- Sesgos conocidos, idiomas soportados y riesgo de alucinacion: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gaurav77783/gatepost-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio Coding Agent Firewall: https://github.com/gh-account77783/coding-agent-firewall
- Modelo en Ollama: official77783/gatepost-e4b
