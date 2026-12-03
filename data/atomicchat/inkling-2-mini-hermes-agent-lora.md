# AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA

## Resumen

Inkling-2-Mini-Hermes-Agent-LoRA es un adaptador LoRA de tipo PEFT desarrollado por AtomicChat sobre el modelo base thinkingmachines/Inkling-2-Mini. Su objetivo es especializar el modelo base para tareas de codificacion agente dentro de Hermes Agent, un harness de agentes de Nous Research. El adaptador se entrena sobre el dataset princeton-nlp/SWE-bench y se distribuye tanto en formato PEFT (safetensors) como en GGUF F16, ademas de tres GGUFs standalone con el LoRA ya integrado a escala 0.5.

El adaptador contiene 6.684.672 parametros entrenables, un orden de magnitud muy inferior al del modelo base, lo que lo hace ligero de transportar y facil de aplicar sobre cuantizaciones existentes. El repositorio ocupa 39,8 GB en total, fundamentalmente por los GGUFs standalone incluidos (9,09 GB, 13,77 GB y 16,95 GB).

La relevancia actual del modelo radica en su enfoque practico: demuestra que un LoRA pequeno puede reducir sustancialmente el consumo de tokens y el tiempo de agente en reparaciones de SWE-bench Verified, manteniendo la licencia Apache 2.0 y permitiendo despliegue local via llama.cpp y Ollama con integracion directa en Hermes Agent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer del modelo base thinkingmachines/Inkling-2-Mini |
| Parametros totales | 6.684.672 (parametros del adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama-server usa `-c 65536`) |
| Tipos de cuantizacion | PEFT safetensors (F16), GGUF F16 del adaptador, GGUFs standalone AD-IQ2_M, AD-IQ3_S, AD-Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (adaptador y standalone) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango aplicado sobre el modelo base thinkingmachines/Inkling-2-Mini, que es un transformer (arquitectura exacta del base no disponible en la informacion proporcionada). El adaptador modifica 96 tensores de atencion, que se almacenan en F16 en los GGUFs standalone; los otros 608 tensores del modelo base se copian byte a byte sin modificacion. En los standalone, el LoRA se integra a escala 0.5.

El entrenamiento se realizo sobre el dataset princeton-nlp/SWE-bench, orientado a reparacion automatica de issues en repositorios reales. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card reporta una evaluacion piloto sobre SWE-bench Verified con seis exitos emparejados en dos semillas y cinco issues distintos, comparando el uso del adaptador externo frente al modelo base.

## Capacidades

- Generacion de codigo y reparacion de issues (patch generation) en el contexto de SWE-bench.
- Ejecucion de tareas agente multi-paso dentro de Hermes Agent: lectura de ficheros, aplicacion de parches y uso de terminal.
- Integracion con harness de agentes mediante el formato de chat y el endpoint OpenAI-compatible servido por llama.cpp.
- Soporte de tool calling a traves del harness Hermes (no se detalla el conjunto exacto de herramientas).
- Capacidad de razonamiento configurable: el ejemplo de llama-server incluye `--reasoning-effort none` y `--chat-template-kwargs '{"reasoning_effort":"none"}'`, lo que sugiere un modo de razonamiento controlable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Reparacion automatica de issues en repositorios: el adaptador se entrena sobre SWE-bench y puede generar parches para bugs reales, integrándose en flujos de triaje y PR automatizados.
- Agente de codificacion local en el escritorio: con el GGUF AD-IQ2_M (9,09 GB) y Atomic Chat sirviendo un endpoint OpenAI-compatible en `http://127.0.0.1:1337/v1`, Hermes Agent puede ejecutar tareas de lectura, parcheo y terminal sin salir del equipo.
- Reduccion de coste en pipelines de CI: la model card reporta 12.655 tokens de salida frente a 19.146 del base (33,9% menos) en reparaciones completadas por ambas configuraciones, lo que abarata el coste por issue resuelto.
- Aceleracion de iteraciones de agente: el tiempo total de agente baja de 428,83 s a 355,13 s (17,2%) en la misma comparacion, util en bucles de desarrollo con feedback rapido.
- Despliegue en hardware de consumo: los tres GGUFs standalone permiten servir el modelo en llama.cpp con `-ngl 99` y contexto de 65.536 tokens, adecuado para estaciones de trabajo con GPU unica.
- Integracion en herramientas de IDE o CLI: al exponer una API compatible con OpenAI, puede conectarse a clientes existentes que esperen ese contrato, sin reescribir el cliente.
- Evaluacion comparativa de adaptadores: el adaptador F16 de 13,38 MB permite aplicar y retirar la especializacion sobre el base para medir el efecto del LoRA de forma aislada.

## Benchmarks y rendimiento

Datos reportados en la model card sobre SWE-bench Verified (piloto con seis exitos emparejados, dos semillas, cinco issues distintos; base de inferencia Uncensored AD-IQ2_M):

| Metrica | Base | Con adaptador externo | Variacion |
|---|---:|---:|---:|
| Tokens de salida generados | 19.146 | 12.655 | -33,9% |
| Tiempo total de agente (s) | 428,83 | 355,13 | -17,2% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El recuento de issues resueltos se movio en direcciones opuestas entre semillas, por lo que no se puede afirmar una mejora neta en tasa de resolucion con los datos aportados.

## Requisitos de hardware

- VRAM estimada: depende del GGUF elegido y del contexto. Los pesos en disco son 9,09 GB (AD-IQ2_M), 13,77 GB (AD-IQ3_S) y 16,95 GB (AD-Q4_K); a esto hay que sumar la cache KV para el contexto configurado (el ejemplo usa 65.536 tokens).
- GPU recomendadas: no especificadas en la informacion disponible. El ejemplo de llama-server usa `-ngl 99`, lo que implica offload completo a GPU.
- Cabe en GPU de consumo: si, segun el tamano del GGUF y el contexto; el AD-IQ2_M de 9,09 GB es el candidato mas viable para GPUs de 12-16 GB con contexto moderado. No se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (`llama-server`), Atomic Chat (servidor local OpenAI-compatible en `127.0.0.1:1337/v1`), Transformers con PEFT (`adapter_config.json` + `adapter_model.safetensors`). No se mencionan vLLM, TGI ni Ollama en la informacion disponible, aunque el tag `gguf` sugiere compatibilidad con el ecosistema llama.cpp.
- Latencia y throughput: no disponibles como metricas aisladas; solo se reporta el tiempo total de agente en el piloto de SWE-bench (355,13 s con adaptador).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Hermes-Agent-LoRA (este) | 6,68 M (adaptador) | no disponible | LoRA de codigo para Hermes Agent sobre Inkling-2-Mini | Apache 2.0 | Hugging Face, GGUF + PEFT |
| Inkling-2-Mini (base) | no disponible | no disponible | Modelo base de Thinking Machines | no disponible | Hugging Face |
| AtomicChat Inkling-2-Mini-GGUF | no disponible | no disponible | Cuantizaciones GGUF del base sin LoRA | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables frente a otros adaptadores de codigo de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador es especifico del harness Hermes Agent; su comportamiento fuera de ese contrato de herramientas no esta validado.
- Los resultados de SWE-bench proceden de un piloto muy reducido (seis exitos emparejados, dos semillas, cinco issues), por lo que la significancia estadistica es limitada y el recuento de resoluciones se movio en direcciones opuestas entre semillas.
- Los GGUFs standalone se construyen sobre la cuantizacion estandar de AtomicChat con el LoRA a escala 0.5; cambiar la escala o la cuantizacion base puede alterar el comportamiento.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de alucinacion en la informacion disponible.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial del modelo base queda sujeto a la licencia de thinkingmachines/Inkling-2-Mini, no detallada aqui.
- El contexto maximo real del modelo base no se especifica; el valor de 65.536 en el ejemplo es una configuracion de servidor, no necesariamente el limite del modelo.
- El adaptador modifica solo 96 tensores de atencion; no se espera que altere capacidades generales del base mas alla del dominio de codigo agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones GGUF del base: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/princeton-nlp/SWE-bench
- Atomic Chat: https://atomic.chat/
- Guia de despliegue de Hermes Agent local: https://atomic.chat/blog/guides/how-to-run-hermes-agent-locally
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- Hermes Agent (Nous Research): https://hermes-agent.nousresearch.com/
- Perfil en X: https://x.com/atomic_chat_hq
