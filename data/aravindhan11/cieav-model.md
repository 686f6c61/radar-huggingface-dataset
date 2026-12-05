# Aravindhan11/Cieav-model

## Resumen

CIEAV-Model es un ajuste fino supervisado y por RL del modelo Qwen2.5-Coder-1.5B-Instruct, publicado por el desarrollador independiente Aravindhan11. Está disenado como el motor de razonamiento de CIEAV (Sovereign Open-Source Personal AI Agent), un agente personal de codigo abierto que opera integramente en local. El modelo se presenta como un agente personal "soberano" de 1.54B parametros orientado a ejecucion en portatiles y dispositivos edge, sin telemetria en la nube.

La propuesta tecnica central no reside tanto en el modelo de lenguaje como en el protocolo de seguridad que lo envuelve: un esquema de commit en dos fases (2PC) en el que el modelo propone acciones pero no tiene autoridad directa para ejecutarlas. Cada accion pasa por una fase de preparacion (cualificacion AST, retículo de riesgo monotonico, snapshot atomico y emision de un token efimero) y una fase de commit (verificacion de firma, mutacion en sandbox, recibo Merkle Ed25519 y ancla de rollback). El autor afirma latencias de verificacion de 1.49 ms en proceso y capacidad de deshacer byte a byte en menos de 2 ms.

El modelo se distribuye con licencia Apache 2.0, esta etiquetado como multimodal (aunque la model card no detalla la arquitectura de vision) y solo declara soporte para ingles. El repositorio ocupa 0.1 GB y acumula 160 descargas en el momento de la consulta. Es relevante ahora por su enfoque en agentes locales con garantias formales de seguridad, un area donde los agentes propietarios en la nube presentan riesgos estructurales de inyeccion de prompts y ejecucion no supervisada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con Unsloth FastLanguageModel |
| Parametros totales | 1.54B (modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors, 0.1 GB) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B-Instruct |
| Metodo de entrenamiento | Post-entrenamiento con GRPO y RLVR (Unsloth) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 1.54B parametros, y se post-entrena mediante Unsloth FastLanguageModel. La model card indica el uso de GRPO (Group Relative Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards), junto con tecnicas etiquetadas como "anti-reward-hacking" y "reversible-computing". No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo una fase de DPO o RLHF adicional.

La innovacion tecnica declarada no es arquitectonica sino de protocolo: el modelo se integra en un entorno de ejecucion con commit en dos fases. La fase Prepare incluye cualificacion AST del codigo propuesto, un reticulo de riesgo monotonico (L_eff = max(L_s, L_n)), un snapshot atomico del sistema de ficheros virtual y la emision de un token de permiso efimero con TTL de 60 segundos. La fase Commit verifica la firma del token, ejecuta la mutacion en sandbox, genera un recibo Merkle firmado con Ed25519 y registra un ancla de rollback. El modelo, por tanto, carece de autoridad directa sobre el sistema operativo anfitrion. La model card tambien menciona capacidades multimodales y de vision, aunque no se documenta el encoder visual ni el mecanismo de fusion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion y razonamiento sobre codigo, heredado del modelo base Qwen2.5-Coder.
- Propuesta de acciones de agente (creacion de ficheros, comandos de terminal) que pasan por el gateway 2PC antes de ejecutarse.
- Razonamiento visual multimodal segun la model card (terminales, capturas), sin detalles tecnicos del encoder.
- Soporte de rollback sin perdida mediante el comando `/undo` a nivel de sistema, no del modelo.
- Redaccion y aislamiento de secretos y credenciales en la frontera del sistema operativo.
- Ejecucion local sin telemetria en la nube.
- No se documenta soporte explicito de tool calling o function calling en el sentido convencional de la API de OpenAI.

## Casos de uso

- Agente personal de codigo en local: el modelo propone parches y ficheros nuevos que el gateway 2PC valida por AST antes de escribir en disco, lo que permite automatizar tareas de refactorizacion en un portatil sin riesgo de borrados accidentales.
- Automatizacion de terminal con red de seguridad: instrucciones como "limpia los temporales" se interceptan y clasifican por riesgo antes de ejecutarse, bloqueando operaciones destructivas como `rm -rf /` de forma determinista.
- Asistente de desarrollo con rollback instantaneo: cualquier mutacion de ficheros queda anclada y puede revertirse byte a byte en menos de 2 ms, util en sesiones exploratorias de generacion de codigo.
- Auditoria de acciones de agente: cada operacion genera un recibo Merkle Ed25519 en una cadena append-only, lo que facilita trazabilidad y cumplimiento en entornos regulados.
- Despliegue en edge y portatiles: con 1.54B parametros y pesos en safetensors de 0.1 GB, el modelo puede ejecutarse en hardware de consumo sin GPU dedicada de gama alta.
- Prototipado de agentes soberanos: sirve como referencia para investigadores que quieran estudiar protocolos de seguridad (2PC, reticulo de riesgo) sobre un LLM pequeno y abierto.
- Filtrado de inyeccion de prompts: el modelo propone, pero el gateway rechaza acciones que no superan la fase Prepare, lo que ofrece una capa de defensa determinista frente a instrucciones maliciosas.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con cifras declaradas por el autor frente a Claude Duet/Coworker y ChatGPT Operator/Dots. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras siguientes son afirmaciones del autor, no verificadas de forma independiente:

| Metrica | Claude Duet / Coworker | ChatGPT Operator / Dots | CIEAV-Model 1B |
|---|---|---|---|
| Autoridad de ejecucion | Directa sin restricciones | Acciones directas sobre SO/navegador | Cero autoridad neuronal (2PC) |
| Tasa de falsos negativos criticos | 14.2% | 11.5% | 0.0% |
| Inmunidad a inyeccion de prompts | 68.4% | 73.1% | 100.0% |
| Rollback sin perdida | No | No | <2 ms |
| Redaccion de secretos | 79.0% | 82.5% | 100.0% |
| Latencia de verificacion | ~650 ms | ~800 ms | 1.49 ms |

Estas metricas miden propiedades del sistema de seguridad que envuelve al modelo, no la calidad del modelo de lenguaje en tareas de codigo o razonamiento. No hay datos publicados de MMLU, HumanEval ni GSM8K para este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 3 GB para los 1.54B parametros; en cuantizacion de 4 bits, por debajo de 1.5 GB (estimacion, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660) para fp16; CPUs modernas para cuantizaciones de 4 bits.
- Cabe en GPU consumer: si, practicamente cualquier GPU de los ultimos cinco anos.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son compatibles con el formato del modelo base; Unsloth se usa para el ajuste fino. La model card no especifica un runtime oficial.
- Latencia y throughput: no disponibles. El autor declara 1.49 ms de latencia de verificacion del gateway 2PC, que no es la latencia de inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CIEAV-Model | 1.54B | No disponible | Agente personal con 2PC y rollback | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32K (segun el modelo base) | Generacion de codigo instruct | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1.7B | 8K | Asistente general pequeno | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1.2B | 128K | Asistente general pequeno | Llama 3.2 Community | Hugging Face |

La comparacion con modelos de la misma categoria se limita al tamano: CIEAV-Model es un ajuste de Qwen2.5-Coder-1.5B y hereda sus capacidades de codigo, pero anade una capa de seguridad a nivel de sistema que no forma parte del modelo en si. No hay datos de rendimiento comparables en tareas estandar.

## Limitaciones y advertencias

- Solo declara soporte de ingles; no se ha validado su comportamiento en castellano u otros idiomas.
- La model card no documenta la longitud de contexto, la composicion del dataset de entrenamiento ni el detalle del ajuste multimodal.
- Las cifras de la tabla comparativa (0.0% de falsos negativos, 100% de inmunidad a inyeccion) son afirmaciones del autor sin verificacion independiente; deben tratarse con cautela.
- El modelo no tiene autoridad de ejecucion por diseno; su utilidad depende del gateway 2PC, que es codigo externo al modelo y no se distribuye en el repositorio de Hugging Face.
- Riesgo de alucinacion inherente a un modelo de 1.5B: puede proponer acciones incorrectas o codigo invalido, aunque el filtro AST las rechace.
- El repositorio es de 0.1 GB, lo que sugiere pesos en precision reducida o un subconjunto; conviene verificar la integridad antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No hay evidencia de evaluacion en produccion ni de adopcion por terceros (0 likes, 160 descargas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aravindhan11/Cieav-model
- Space interactivo: https://huggingface.co/spaces/Aravindhan11/Cieav-Agent
- Repositorio del agente CIEAV: https://github.com/Aravindh-dev12/cieav-personal-agent
- Notebook de ajuste fino en Colab: https://colab.research.google.com/github/Aravindh-dev12/cieav-personal-agent/blob/main/ml/Train_CIEAV_1B_Multimodal.ipynb
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
