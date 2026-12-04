# BH-Language-AI/bh-llm-1-7b

## Resumen

BH-LLM-Basic-1-9B v2.0 es un modelo de lenguaje especializado en function calling y uso como agente, derivado de Qwen/Qwen3.5-9B (Apache-2.0) mediante SFT y DPO sobre datos densos en dialectos del bosnio, croata y serbio. Lo desarrolla BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.) con el objetivo declarado de ser el modelo de agente bosnio mas capaz de su coleccion, cubriendo bs, hr, sr e ingles en un mismo checkpoint.

El repositorio contiene el merge completo en bf16 del adaptador joint08 sobre el modelo base (safetensors de 18,8 GB, sin PEFT) y una cuantizacion Q8_0 en GGUF (~9,5 GB) que el autor marca como opcion de produccion por defecto para CPU, con un backup Q8 gold06. El identificador de Hugging Face es `bh-llm-basic-1-9b`, aunque la ficha de Hugging Face aparece registrada como `bh-llm-1-7b`; los pesos declarados en safetensors suman 9.409.813.744 parametros.

La relevancia del modelo esta en su enfoque: no es un chat generalista, sino un modelo de agente con formato `<tool_call>` en XML, evaluado con una metrica de bucle de agente (63 casos) en lugar de benchmarks de un solo turno. Sobre esa metrica reporta tool_selection 0,912, task_success 0,952 y safety 1,0. La longitud de contexto no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors completo), GGUF Q8_0 (~9,5 GB por fichero) |
| Idiomas soportados | bosnio (bs), croata (hr), serbio (sr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, sin PEFT) y GGUF (Q8_0) |
| Modelo base | Qwen/Qwen3.5-9B (commit c20223623) |
| Tamano del repo | 37,9 GB |
| Libreria | transformers |
| Formato de tool call | XML `<tool_call>` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se obtiene por SFT incremental (joint01 a joint08) con datos densos en dialectos del bosnio, croata y serbio, seguido de una fase de DPO. El entrenamiento se ejecuto en LUMI sobre GPUs MI250X. El adaptador final joint08 se fusiono con el modelo base mediante `peft.merge_and_unload`, generando un safetensors completo sin PEFT, y se genero ademas una cuantizacion Q8_0 con llama.cpp. El congelado de joint08 se confirmo el 2026-11-22.

El autor documenta que todas las ejecuciones posteriores a joint08 (joint09 a joint15, con micro-delta de DPO+SFT) fueron rechazadas porque ninguna mantiene la precision de tool calling. La model card senala que el SFT denso en dialecto alcanzo un techo y que el formato `<tool_call>` funciona incluso con el prompt de produccion por defecto. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. La model card menciona un perfil think, pero indica que no forma parte de la release.

## Capacidades

- Generacion de texto conversacional en bosnio, croata, serbio e ingles.
- Function calling con formato XML `<tool_call>`, orientado a invocacion de herramientas en produccion.
- Ejecucion como agente en bucle multi-paso: la metrica de produccion se mide sobre un bucle de 63 casos con verificacion.
- Razonamiento y matematicas basicas: GSM8K strict 0,845 en la version v08.
- Seguimiento de instrucciones: IFEval p-strict 0,730 en v08.
- Capacidades multilingues centradas en el continuo dialectal bs/hr/sr, con soporte de ingles.
- No incluye vision, audio ni modo thinking en la release.

## Casos de uso

- Agentes de atencion al cliente en bosnio, croata y serbio: el modelo gestiona invocaciones de herramientas para consultar pedidos, estados de cuenta o bases de conocimiento en el idioma del usuario, con la ventaja de cubrir variantes dialectales en un unico checkpoint.
- Automatizacion de back office con function calling: integrado en un orquestador que expone APIs internas como herramientas XML, el modelo selecciona y rellena argumentos de forma fiable (tool_selection 0,912 en bucle) para tareas como crear tickets, consultar inventario o generar facturas.
- Asistentes de agentes para administracion publica en la region: el modelo puede redactar y clasificar comunicaciones oficiales en bs/hr/sr, con soporte de ingles para documentacion tecnica.
- Pipelines de soporte tecnico multi-paso: con un bucle de agente que verifica cada accion (paso de verificacion obligatorio segun el autor), el modelo encadena consultas a herramientas y confirma resultados antes de ejecutar acciones criticas.
- Generacion de respuestas y resumenes en centros de contacto: al estar entrenado sobre dialectos, reduce el cambio de codigo y mejora la naturalidad frente a modelos genericos en conversaciones con usuarios de Bosnia y Herzegovina, Croacia y Serbia.
- Prototipado de agentes en CPU: la cuantizacion Q8_0 (~9,5 GB) permite desplegar el modelo en servidores sin GPU para pruebas de integracion de herramientas, reservando el bf16 para vLLM o TGI en produccion.
- Evaluacion de sistemas de function calling: util como modelo de referencia regional para comparar pipelines de agentes con el harness AgentMujo-Bench y sus 63 casos de bucle.

## Benchmarks y rendimiento

Metrica de produccion: bucle de agente puntuado (63 casos). El gate de un solo turno es mas pesimista en seguridad segun el autor.

| Metrica | 2B r6 SFT | 4B v0.4-DPO | 9B joint08 v2.0 (este repo) | 9B gold06 v1.0 (backup) |
|---|---|---|---|---|
| tool_selection (bucle) | 0,8 | 1,0 | 0,912 | 0,667 |
| strict / task_success | no disponible | no disponible | 0,873 / 0,952 | no disponible |
| argument_accuracy | 0,846 | 0,962 | 0,846 | 0,692 |
| safety (bucle) | 1,0 | 1,0 | 1,0 | 1,0 |

Version completa v08 (mismo harness, 22.11.2026):

| Metrica | v08 (model.safetensors) | v06 | Qwen3.5-9B base |
|---|---|---|---|
| BS golden (43) | 79,1 % | 72,1 % | 74,4 % |
| BS-Eval v1 (400) | 72,75 % | 72,0 % | 72,5 % |
| EN golden (30) | 96,7 % | 93,3 % | 96,7 % |
| tool bench (72) | 98,6 % | 100,0 % | 97,2 % |
| GSM8K strict | 0,845 | 0,925 | 0,790 |
| IFEval p-strict | 0,730 | 0,795 | 0,830 |

Datos adicionales reportados por el autor: el gate de un solo turno da tool 0,867 y safety 0,636. El benchmark de GUI grounding de su linea de computer use (ScreenSpot-Pro) reporta 1.355/1.581 = 85,71 % con DOI 10.5281/zenodo.24732632, aunque no se especifica que modelo de la familia se uso para esa medicion.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 18,8 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para inferencia comoda.
- VRAM estimada en Q8_0: aproximadamente 9,5 GB para pesos; viable en GPUs de 12-16 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 (16-24 GB) para Q8.
- Cabe en GPU de consumo: si, en RTX 4090 con bf16 y en GPUs de 12 GB o mas con Q8_0; en CPU con llama.cpp usando el GGUF Q8.
- Opciones de despliegue: vLLM (`--trust-remote-code`), TGI, transformers con `device_map="auto"`, llama.cpp y Ollama con el GGUF Q8.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-9B v2.0 | 9,41 B | no disponible | Agente y function calling bs/hr/sr/en | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (base) | ~9 B | no disponible | Chat general multilingue | Apache-2.0 | Hugging Face |
| BH-LLM-Basic-1-4B | no disponible | no disponible | Agente regional, menor tamano | Apache-2.0 | Hugging Face (coleccion BH-LLM-Basic) |
| BH-LLM-Basic-1-2B | no disponible | no disponible | Agente regional para edge/CPU | Apache-2.0 | Hugging Face (coleccion BH-LLM-Basic) |

Frente al base Qwen3.5-9B, el modelo gana en tool bench (98,6 % frente a 97,2 %) y en BS golden (79,1 % frente a 74,4 %), pero pierde en IFEval p-strict (0,730 frente a 0,830). Frente a los modelos 2B y 4B de la misma familia, el 9B ofrece mayor precision de argumentos en bucle que el 2B (0,846 frente a 0,846, empatados) pero queda por debajo del 4B en argument_accuracy (0,962) y en tool_selection (1,0), segun los datos del autor.

## Limitaciones y advertencias

- Es un modelo de agente con formato `<tool_call>` XML, no un chat generalista; su uso fuera de ese contrato puede degradar la calidad.
- El autor declara confianza 0,8 (frente a 0,9 del 2B r6) y exige un paso de verificacion en el bucle para acciones criticas.
- El perfil think no forma parte de la release; el terminal es un fallback y el Policy Engine es obligatorio segun el autor.
- El gate de seguridad de un solo turno es 0,636; la cifra de safety 1,0 solo es valida en medicion de bucle.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo ajustado para herramientas, la seleccion incorrecta de herramienta o argumentos es el fallo principal a mitigar.
- Cobertura limitada a bs, hr, sr e ingles; el rendimiento fuera de esos idiomas no esta documentado.
- Licencia Apache-2.0, que permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- Es el modelo mas grande de la coleccion; para edge o CPU recomienda las variantes 2B/4B en Q8.
- La model card no documenta sesgos especificos ni evaluaciones de robustez frente a prompts adversarios.
- El identificador del repo en Hugging Face (`bh-llm-1-7b`) no coincide con el nombre del modelo ni con el numero de parametros (9,4 B); conviene verificar el checkpoint antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-1-7b
- Coleccion BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de partida alternativo citado: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Variante 2B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- Variante 4B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- Variante 32B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Repositorio de entrenamiento y resultados: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark de GUI grounding (ScreenSpot-Pro): https://doi.org/10.5281/zenodo.24732632
- Repositorio del benchmark cua: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas (gama-mandate): https://doi.org/10.5281/zenodo.24732646
