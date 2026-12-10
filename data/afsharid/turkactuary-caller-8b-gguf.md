# afsharid/turkactuary-caller-8b-GGUF

## Resumen

TurkActuary-Caller-8B es un modelo de tool calling especializado en seguros y calculo actuarial en turco, desarrollado por el usuario afsharid. Se construye a partir de Qwen/Qwen3-8B (commit b968826d9c46dd6066d109eabc6255188de91218) mediante un calentamiento de esquema con LoRA seguido de 80 pasos de RL con GRPO, usando como recompensa la ejecucion verificable de tipo Decimal directamente contra el servidor TurkActuary MCP (v0.2.0), que expone 22 herramientas deterministicas de calculo actuarial y legislacion.

El modelo resuelve un problema concreto: permitir que agentes locales y completamente offline (Ollama, LM Studio) invoquen con alta fidelidad de esquema las herramientas del servidor MCP sin enviar datos a APIs externas. Esta orientado a entornos con 8-16 GB de RAM/VRAM y se distribuye unicamente en formato GGUF cuantizado Q4_K_M (4,79 GiB), con licencia Apache-2.0.

La relevancia actual reside en su enfoque de entrenamiento: en lugar de ajuste supervisado clasico, emplea RL con recompensa verificable sobre la ejecucion real de las herramientas, lo que reduce errores de esquema en llamadas a funciones. Segun la model card, reduce los errores de esquema del Qwen3-8B base de 6 a 2 y eleva la validez de esquema al primer intento del 84,1 % al 93,2 %. El modelo soporta turco e ingles y esta pensado exclusivamente como soporte a la decision, no como sustituto de un experto humano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-8B) con ajuste LoRA + RL GRPO |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16K tokens (contexto usado en la evaluacion; la model card no declara contexto maximo nativo) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors solo como dato de parametros del modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de 8.190 millones de parametros. Sobre esa base se aplica primero un calentamiento de esquema mediante LoRA, orientado a familiarizar al modelo con la estructura JSON de las llamadas a herramientas del servidor TurkActuary MCP. Despues se ejecutan 80 pasos de aprendizaje por refuerzo con GRPO, donde la recompensa es la ejecucion verificable de las operaciones con tipo Decimal contra el propio servidor MCP: la recompensa solo se concede si la llamada es sintacticamente valida y produce un resultado correcto al ejecutarse.

Los datos de entrenamiento consisten en 352 tareas parametricas sinteticas con control de fuga, que cubren las 22 herramientas deterministicas del servidor. No se incluye texto de jurisprudencia del Tribunal de Casacion turco (Yargitay) y se verifica que el solapamiento de 8-gramas con los conjuntos de evaluacion publicos y privados sea inferior a 0,25. La recompensa GRPO convergio desde 0,7975 hasta 1,25 sobre un maximo de 1,25. No se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional con soporte de tool calling y function calling orientado a servidores MCP.
- Invocacion de las 22 herramientas deterministicas de calculo actuarial y seguros del servidor TurkActuary MCP con alta conformidad de esquema.
- Razonamiento multi-paso para encadenar llamadas a herramientas dentro de un flujo de agente.
- Capacidades multilingues limitadas a turco e ingles.
- Ejecucion local y offline, sin dependencia de APIs externas.
- Integracion con Ollama y LM Studio como cliente MCP.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido mas alla de las heredadas del modelo base.

## Casos de uso

- Calculo actuarial offline en aseguradoras: el modelo invoca las herramientas deterministicas de prima, reserva y siniestralidad del servidor MCP localmente, manteniendo los datos sensibles dentro de la infraestructura de la entidad.
- Atencion al cliente en turco para seguros: gestiona conversaciones multi-turno e invoca calculadoras de cotizacion y cobertura, con contexto de 16K tokens para hilos largos.
- Agentes locales de cumplimiento normativo: consulta las herramientas de legislacion del servidor MCP y responde sobre requisitos regulatorios sin enviar informacion a la nube.
- Automatizacion de back-office en corredurias: encadena varias llamadas a herramientas para generar resumenes de poliza y comparativas de cobertura a partir de parametros estructurados.
- Asistente de soporte a actuarios: el modelo propone y ejecuta calculos verificables, y el actuario valida los resultados numericos antes de su uso.
- Despliegue en estaciones de trabajo con 8-16 GB de VRAM: permite a analistas ejecutar un agente de herramientas actuariales en portatiles con GPU de consumo, sin infraestructura de servidor.
- Integracion en pipelines de agentes MCP: sirve como capa de enrutamiento de llamadas a funciones en sistemas que ya usan el protocolo MCP con el servidor TurkActuary.

## Benchmarks y rendimiento

Evaluacion sobre 44 casos sin fuga, mediante JSON-RPC por stdio, con temperature=0 y contexto de 16K:

| Modelo | Seleccion de herramienta | Esquema al primer intento | Esquema valido | Precision extremo a extremo | Errores totales de herramienta |
|---|---:|---:|---:|---:|---:|
| TurkActuary-Caller-8B (GRPO) | 95,5 % | 93,2 % | 93,2 % | 70,5 % | 2 |
| Qwen/Qwen3-8B (base) | 93,2 % | 84,1 % | 90,9 % | 65,9 % | 6 |
| Qwen/Qwen3-14B (base) | 100,0 % | 95,5 % | 100,0 % | 86,4 % | 2 |
| Qwen/Qwen3-32B (base) | 95,5 % | 95,5 % | 95,5 % | 84,1 % | 1 |

Frente al Qwen3-8B base, reduce los errores de esquema un 66,7 % (de 6 a 2) y mejora la conformidad de esquema al primer intento en 9,1 puntos (de 84,1 % a 93,2 %). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 8-16 GB segun la model card; el archivo Q4_K_M ocupa 4,79 GiB (5.027.783.776 bytes), por lo que cabe en equipos con 8 GB de memoria unificada o dedicada.
- GPU recomendadas: no se especifican modelos concretos; el rango de memoria indicado sugiere GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, asi como GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: si, segun el rango de 8-16 GB declarado por el autor.
- Opciones de despliegue: Ollama (`ollama run hf.co/afsharid/turkactuary-caller-8b-GGUF:Q4_K_M`), LM Studio con configuracion `mcp.json` apuntando a `uvx turkactuary-mcp`, y cualquier runtime compatible con GGUF (llama.cpp). No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision extremo a extremo (44 casos MCP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TurkActuary-Caller-8B | 8,19 B | 16K (evaluado) | 70,5 % | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible | 65,9 % | Apache-2.0 | safetensors y GGUF en Hugging Face |
| Qwen/Qwen3-14B (base) | 14 B aprox. | no disponible | 86,4 % | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-32B (base) | 32 B aprox. | no disponible | 84,1 % | Apache-2.0 | Hugging Face |

El modelo supera a su base de 8B en la tarea especifica de tool calling MCP, pero queda por debajo de los modelos base de 14B y 32B en precision extremo a extremo, a costa de un mayor consumo de memoria en estos ultimos. La ventaja del modelo especializado es su menor huella (4,79 GiB en Q4_K_M) y su mejor conformidad de esquema frente al 8B base.

## Limitaciones y advertencias

- Entrenado exclusivamente para las 22 herramientas del servidor TurkActuary MCP v0.2.0; su rendimiento fuera de ese dominio no esta evaluado.
- Solo soporta turco e ingles; no se documenta cobertura de otros idiomas.
- Riesgo de alucinacion en los resultados numericos: la model card advierte que las salidas deben verificarse siempre mediante la ejecucion de las herramientas y que el modelo es solo soporte a la decision.
- Evaluacion automatizada unicamente, sin validacion por expertos humanos.
- La evaluacion se realizo con 44 casos y contexto de 16K; el comportamiento con contextos mayores o entradas fuera de distribucion no esta documentado.
- Distribucion limitada a un unico archivo GGUF Q4_K_M; no hay variantes de mayor o menor cuantizacion publicadas.
- Licencia Apache-2.0, que permite uso comercial, pero el autor no ofrece garantias sobre la exactitud de los calculos actuariales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afsharid/turkactuary-caller-8b-GGUF
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Servidor TurkActuary MCP (GitHub): https://github.com/afsharid/turkactuary-mcp
- Paquete en PyPI: https://pypi.org/project/turkactuary-mcp/
- Script de evaluacion publica: https://github.com/afsharid/turkactuary-mcp/blob/main/tests/eval_public.py
- Modelo de embeddings complementario: https://huggingface.co/afsharid/turkactuary-embed-0.6b-GGUF
