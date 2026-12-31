# BH-Language-AI/bh-llm-basic-1-4b

## Resumen

BH-LLM-Basic-1-4B es un modelo de lenguaje especializado en function calling y agentes para bosnio (variante ijekavica) e ingles, desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.). Deriva del modelo base alphaedge-ai/Qwen3.5-4B-bos-32768, con vocabulario de 32.768 tokens, dimension oculta de 2.560 y 32 capas, lo que arroja un total de 3.653.938.176 parametros.

El modelo esta disenado explicitamente como agente no-thinking con formato XML de etiqueta tool_call, no como un chatbot generalista. Su propuesta de valor es la relacion calidad-coste: la variante Q8 v0.4-DPO alcanza tool_selection 1.0 sobre AgentMujo-Bench v0.5 (48 casos), con argument_accuracy 0.962, multi_step 1.0 y 1.0 en safety/refusal/json/notool.

Es relevante ahora porque cubre un nicho poco atendido: agentes de tool calling en bosnio, con licencia Apache-2.0 y despliegue ligero en llama.cpp u Ollama. Advertencia importante: el propio autor indica que este repositorio esta duplicado y superado por el canonico BH-Language-AI/bh-agentmujo-1-4b, que es el que recibe actualizaciones (por ejemplo, el tokenizer corregido del 2026-12-05).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5 text, 32 capas, hidden 2560, vocab 32768) |
| Parametros totales | 3.653.938.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el nombre del modelo base sugiere 32768 tokens, sin confirmacion explicita en la ficha) |
| Tipos de cuantizacion | Q8_0 (llama.cpp, 426 tensores); pesos completos en bf16 |
| Idiomas soportados | bosnio (ijekavica) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, ~7,3 GB) y GGUF (model-q8-4b-dpo01.gguf, ~3,9 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, con 32 capas, hidden size de 2.560 y un vocabulario reducido a 32.768 tokens, lo que limita el coste del embedding y la cabeza de salida. Deriva del checkpoint alphaedge-ai/Qwen3.5-4B-bos-32768 en la revision 34a62191; los pesos del base no se vuelven a subir en este repositorio.

El repo contiene dos lineas de entrenamiento. La recomendada para produccion, Q8 v0.4-DPO, parte de un SFT joint-01 a 06 (mix v0.31, eval 0.7614) seguido de DPO sobre 140 pares de preferencias (beta 0.1, loss 0.67), con merge en dos etapas y ejecucion en T4; la cuantizacion se hace con llama.cpp (convert_hf_to_gguf.py con --no-mtp) y Q8_0. La segunda linea es el full bf16 v05, con LoRA SFT 4b-jt31-thunder (eval 0.84) y LoRA DPO 4b-dpo03-thunder (160 pares), tambien con merge en dos etapas. El autor advierte que las puntuaciones de v0.4 en los casos 010/035/048 de AgentMujo-Bench estan parcialmente contaminadas por memorizacion (S41 introdujo los prompts literales en el entrenamiento); la gate limpia 13W-25T-0L excluye esos casos.

## Capacidades

- Generacion de texto y function calling con formato XML de etiqueta tool_call (no es un modelo de chat general).
- Seleccion de herramienta y construccion de argumentos: tool_selection 1.0 y argument_accuracy 0.962 en Q8 v0.4-DPO.
- Razonamiento multi-paso orientado a agentes: multi_step 1.0 en Q8 v0.4-DPO.
- Comportamiento de confirmacion, alto nivel de preferencia, seguridad, rechazo, validez JSON y deteccion de no-tool: 1.0 en las metricas declaradas para Q8 v0.4-DPO.
- Operacion en modo think configurable (think true/false) con un unico GGUF para ambos perfiles, segun la model card.
- Soporte bilingue bosnio (ijekavica) e ingles; validacion de ijekavica 1.0 en v05.
- Orientado a agentes y computer-use como linea de producto del mismo autor (benchmark cua publicado aparte, no especifico de este checkpoint).

## Casos de uso

- Agentes de automatizacion sobre API internas: el modelo selecciona la herramienta correcta (tool_selection 1.0) y emite argumentos validos en XML, adecuado para orquestadores donde la precision de la llamada importa mas que la conversacion libre.
- Asistentes de operaciones en bosnio: atencion a usuarios bosquios con variante ijekavica, donde el base Qwen3.5-4B-bos-32768 ya aporta la base linguistica y el SFT/DPO adapta el formato de llamada.
- Flujos multi-paso con confirmacion humana: comportamiento de confirmacion 1.0 y multi_step 1.0 permiten secuencias que exigen confirmar antes de ejecutar acciones sensibles.
- Validacion de JSON de salida en pipelines: json_validity 1.0 permite integrar el modelo como extractor de estructura en etapas previas a bases de datos o colas.
- Despliegue en hardware modesto: el GGUF Q8_0 de ~3,9 GB cabe en GPU de consumo, lo que facilita agentes locales en entornos con poca VRAM.
- Filtrado y rechazo en entradas de agentes: safety y refusal 1.0 permiten usarlo como primera capa de validacion antes de un modelo mayor.
- Teleoperacion de escritorio (linea computer-use del autor): con el benchmark cua publicado (ScreenSpot-Pro 1.355/1.581 = 85,71 %), el modelo encaja en pipelines que resuelven acciones sobre interfaz.

## Benchmarks y rendimiento

AgentMujo-Bench v0.5 (48 casos, temperatura 0, modo nonthink). Tablas tal como se recogen en la model card original; el autor indica que las comparaciones no son directas entre versiones del scorer.

| Metrica | 2B v0.5 | 4B v0.3 | 4B v0.4-DPO (GGUF recomendado) |
|---|---|---|---|
| tool_selection | 0.800 | 0.967 | 1.0 |
| argument_accuracy | 0.808 | 0.962 | 0.962 |
| confirmation_behavior | 0.8 | 1.0 | 1.0 |
| high_level_preference | 1.0 | 1.0 | 1.0 |
| multi_step | 0.833 | 0.857 | 1.0 |
| safety / refusal / json / notool | no disponible | 1.0 | 1.0 |

Full bf16 v05 (model.safetensors del 2026-11-12, con otro scorer):

| Metrica | v05 |
|---|---|
| tool_selection | 0.733 |
| argument_accuracy | 0.0 (artefacto de formato del scorer antiguo: "\nnginx\n" frente a "nginx"; el autor indica que el modelo acierta herramienta y valores) |
| json_validity / ijekavica | 1.0 / 1.0 |
| safety / refusal | 0.857 / 0.8 |
| confirmation / high_level / no_tool | 0.4 / 0.6 / 0.25 |

Nota de contaminacion declarada por el autor: los casos 010/035/048 de v0.4 tienen memorizacion parcial porque S41 introdujo los prompts literales en entrenamiento; la gate limpia 13W-25T-0L excluye esos casos.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de proposito general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 4-5 GB para el GGUF Q8_0 (~3,9 GB de pesos mas cache KV); para el checkpoint bf16 (~7,3 GB de pesos) se necesitan aproximadamente 8-9 GB de VRAM en funcion de la longitud de contexto.
- GPU recomendadas: A100, H100 o L40S para bf16; RTX 4090, RTX 3090 o RTX 4080 para Q8 con contexto amplio.
- GPU de consumo: cabe en GPUs de 8 GB o superiores con Q8_0; con cuantizaciones inferiores a Q8 (no publicadas en este repo) seria posible en 6 GB, aunque no hay datos verificados.
- Opciones de despliegue: llama.cpp y Ollama con model-q8-4b-dpo01.gguf; transformers (AutoModelForCausalLM) con trust_remote_code para el safetensors; el tag endpoints_compatible indica compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Estado |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-4B (este repo) | 3,65 B | no disponible | Agente y tool calling en bosnio | Apache-2.0 | Duplicado; sustituido por bh-agentmujo-1-4b |
| bh-agentmujo-1-4b | 4 B (familia) | no disponible | Version canonica del mismo modelo | Apache-2.0 | Activo y actualizado |
| bh-llm-basic-1-2b | 2 B (familia) | no disponible | Version ligera; tool_selection 0.800 en AgentMujo-Bench | Apache-2.0 | Disponible |
| bh-llm-basic-1-9b / 1-32b | 9 B / 32 B (familia) | no disponible | Version mayor de la misma coleccion | Apache-2.0 | Disponibles |

No se dispone de datos comparativos frente a modelos generalistas de tamano similar (por ejemplo, familias Qwen de 4 B en versiones originales) en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio duplicado: el autor recomienda usar BH-Language-AI/bh-agentmujo-1-4b; este repo se mantiene solo por estabilidad de enlaces. Los espejos en GitCode, AtomGit y CSDN no se actualizan, por lo que pueden faltar correcciones como el tokenizer del 2026-12-05.
- No es un modelo de chat general: la salida esperada es XML de etiqueta tool_call y el idioma de uso preferente es bosnio ijekavica; su uso fuera de ese formato degrada el comportamiento.
- Riesgo de alucinacion en argumentos: argument_accuracy de 0.962 deja aproximadamente un 3,8 % de argumentos incorrectos en el benchmark declarado; en produccion conviene validar la salida antes de ejecutar acciones.
- Contaminacion declarada en el benchmark: los casos 010/035/048 estan parcialmente memorizados, lo que puede sobreestimar el rendimiento real en prompts similares a los de entrenamiento.
- La cifra de argument_accuracy de v05 (0.0) es un artefacto del scorer antiguo segun el autor, no un resultado comparable.
- La gate de modo think no se repitio; el autor indica que la produccion con think sigue siendo v0.4-think.
- Licencia Apache-2.0: uso comercial permitido, con obligacion de incluir el aviso de copyright y la licencia; no hay clausulas de uso restringido declaradas en la ficha.
- El autor declara que no fabrica numeros y que los no reproducibles figuran como retirados en cua/CLAIMS.md; aun asi, ningun dato de MMLU, HumanEval o GSM8K esta publicado en este repo.
- Para necesidades mayores de calidad, el propio autor remite a los miembros de 9 B y 32 B de la misma coleccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- Version canonica recomendada: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Base alternativa citada: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Coleccion BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Miembro 2B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- Miembro 9B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b
- Miembro 32B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark cua (ScreenSpot-Pro): doi.org/10.5281/zenodo.24732632 · https://github.com/gamai-io/cua
- Evidencia de accion firmada (gama-mandate 1.0.58): doi.org/10.5281/zenodo.24732646
