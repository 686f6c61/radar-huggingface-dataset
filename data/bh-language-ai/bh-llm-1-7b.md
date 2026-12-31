# BH-Language-AI/bh-llm-1-7b

## Resumen

BH-LLM-1-7B es un modelo de generacion de texto para function calling y agentes derivado de Qwen/Qwen3.5-9B, publicado por BH-Language-AI y orientado a bosnio, croata, serbio e ingles. La model card avisa de que este repositorio es un duplicado byte a byte del repositorio canonico BH-Language-AI/bh-agentmujo-1-9b, que se mantiene solo por estabilidad de enlaces y no recibe actualizaciones; las figuras y rutas de pesos citadas en la model card corresponden a la familia BH-LLM-Basic-1-9B (fusion bf16 completa de 18,8 GB mas un GGUF Q8_0 de unos 9,5 GB).

El modelo resuelve la seleccion de herramientas y la ejecucion de bucles de agente en lenguas del espacio bosnio-croata-serbio, un nicho poco cubierto frente a los modelos generalistas. Segun las mediciones del autor en AgentMujo-Bench (63 casos), la variante joint08 alcanza tool_selection 0,912, strict 0,873, task_success 0,952 y safety 1,0; el propio autor marca estos numeros como no verificados porque no publica las trazas ni el conjunto exacto de 63 casos.

Es relevante ahora porque el modelo usa formato XML de etiquetas tool_call, esta disponible en safetensors y GGUF, y declara compatibilidad con transformers, vLLM y TGI, ademas de licencia Apache-2.0 heredada del modelo base. El identificador del repositorio (7b) no coincide con el modelo base (9B) y la model card no documenta parametros propios, por lo que el tamano exacto de este checkpoint queda sin confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-9B (familia qwen3_5); no se detalla si es densa o MoE |
| Parametros totales | No disponible (el ID indica 7b y el modelo base 9B; la card no documenta parametros propios) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (safetensors completo) y Q8_0 (GGUF, ~9,5 GB por archivo); la card menciona un backup Q8 gold06 |
| Idiomas soportados | bs (bosnio), hr (croata), sr (serbio), en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (Apache-2.0) y se obtiene mediante SFT en fases denominadas joint01 a joint08 con datos densos en dialecto, ejecutado en LUMI MI250X, seguido de una fase de DPO. El adaptador joint08 se fusiona en el modelo base con peft.merge_and_unload, generando un safetensors completo sin PEFT; la cuantizacion se realiza con llama.cpp en Q8_0. La fusion joint08 se congelo el 22 de noviembre de 2026. No se documentan tokens de entrenamiento, composicion del dataset ni detalles de la arquitectura interna.

La innovacion principal es el ajuste a un formato de herramienta concreto, XML de etiquetas tool_call, que segun la card funciona incluso con el prompt de produccion por defecto. El autor senala que el SFT denso en dialecto alcanzo un techo y que todas las ejecuciones posteriores a joint08 (joint09 a joint15, con micro-deltas de DPO y SFT) fueron rechazadas por no sostener la precision de herramienta.

## Capacidades

- Generacion de texto y razonamiento conversacional en bosnio, croata, serbio e ingles.
- Function calling mediante etiquetas tool_call en XML.
- Ejecucion de agentes con bucles de varios pasos y verificacion.
- Soporte de argumentos estructurados para llamadas a herramientas (argument_accuracy 0,846 en la medicion del autor).
- Capacidad multilingue limitada a bs, hr, sr y en.
- No se documenta modo de razonamiento extendido: la card indica que el perfil think no forma parte de la release.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Automatizacion de atencion al cliente en bosnio, croata y serbio: el modelo puede seleccionar herramientas (consulta de pedidos, cambios de reserva) con el formato XML de tool_call y mantener conversaciones en la lengua local.
- Integracion en pipelines de agentes con vLLM: la card indica compatibilidad con vLLM y TGI usando trust-remote-code, lo que permite desplegar el bf16 completo con llamadas a herramientas tipadas.
- Despliegue en CPU o entornos sin GPU: la variante GGUF Q8_0 de unos 9,5 GB se puede ejecutar con llama.cpp en maquinas con memoria suficiente.
- Prototipado de agentes sobre documentos administrativos regionales: el ajuste con datos densos en dialecto reduce el cambio de idioma en respuestas largas frente al modelo base.
- Enrutamiento de herramientas en asistentes de back office: con tool_selection 0,912 (no verificado) el modelo puede actuar como selector de herramienta antes de llamar a servicios concretos.
- Uso como base de evaluacion comparativa: el repositorio publica resultados de BS golden (43 casos) y BS-Eval v1 (400 casos), utiles para comparar contra el base Qwen3.5-9B en tareas de bosnio.

## Benchmarks y rendimiento

Segun el autor, todos los valores corresponden a ejecuciones propias; las cifras del bucle de 63 casos estan marcadas explicitamente como no verificadas por no publicarse el conjunto ni las trazas.

| Metrica | joint08 v2.0 (este repo) | 4B v0.4-DPO | 2B r6 SFT | 9B gold06 v1.0 |
|---|---|---|---|---|
| tool_selection (bucle) | 0,912 | 1,0 | 0,8 | 0,667 |
| strict | 0,873 | no disponible | no disponible | no disponible |
| task_success | 0,952 | no disponible | no disponible | no disponible |
| argument_accuracy | 0,846 | 0,962 | 0,846 | 0,692 |
| safety (bucle) | 1,0 | 1,0 | 1,0 | 1,0 |

| Metrica | v08 (model.safetensors) | v06 | Qwen3.5-9B base |
|---|---|---|---|
| BS golden (43) | 79,1 % | 72,1 % | 74,4 % |
| BS-Eval v1 (400) | 72,75 % | 72,0 % | 72,5 % |
| EN golden (30) | 96,7 % | 93,3 % | 96,7 % |
| tool bench (72) | 98,6 % | 100,0 % | 97,2 % |
| GSM8K strict | 0,845 | 0,925 | 0,790 |
| IFEval p-strict | 0,730 | 0,795 | 0,830 |

Gate single-shot: tool 0,867; safety single-shot 0,636 (el autor considera autoritativa la medida en bucle). No se han publicado resultados de MMLU ni HumanEval en la informacion disponible.

## Requisitos de hardware

- La card indica un safetensors bf16 completo de 18,8 GB, lo que implica aproximadamente 20 GB de VRAM para inferencia sin cuantizar con overhead de activaciones.
- La variante GGUF Q8_0 ocupa unos 9,5 GB por archivo, por lo que cabe en una GPU consumer de 12 GB o en equipos con 12-16 GB de RAM para inferencia en CPU.
- La card no recomienda GPU concretas; el autor menciona LUMI MI250X solo para el entrenamiento.
- Opciones de despliegue documentadas: transformers con trust_remote_code y torch_dtype bfloat16, vLLM con --trust-remote-code y archivos GGUF para llama.cpp.
- No se documentan latencias ni throughput medidos.
- El propio autor recomienda los modelos 2B y 4B Q8 para edge o CPU, y describe este como el mayor de la coleccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-1-7B (este repo) | No disponible (ID 7b, base 9B) | No disponible | AgentMujo-Bench 63 casos: tool 0,912, task 0,952 (no verificado); BS-Eval v1 72,75 % | Apache-2.0 | Duplicado; repo canonico bh-agentmujo-1-9b |
| BH-Language-AI/bh-llm-basic-1-2b | 2B (segun ID) | No disponible | tool_selection 0,8, argument_accuracy 0,846, safety 1,0 | Apache-2.0 | Hugging Face |
| BH-Language-AI/bh-llm-basic-1-4b | 4B (segun ID) | No disponible | tool_selection 1,0, argument_accuracy 0,962, safety 1,0 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B (segun nombre) | No disponible | BS golden 74,4 %, BS-Eval v1 72,5 %, GSM8K strict 0,790, IFEval p-strict 0,830 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un modelo de agente, no un chat generalista: el formato esperado son etiquetas tool_call en XML.
- Los frecuencias del bucle de 63 casos no son reproducibles con los archivos publicados; el autor lo reconoce como no verificado.
- La confianza declarada es 0,8, inferior a la del 2B r6 (0,9); el paso de verificacion en el bucle es obligatorio para acciones criticas.
- La medida de safety single-shot es 0,636; solo la safety en bucle alcanza 1,0.
- El perfil think no forma parte de la release y la terminal es solo un fallback con Policy Engine obligatorio.
- Repositorio duplicado: no se actualiza y puede perder correcciones posteriores, como las del tokenizer del 5 de diciembre de 2026.
- El tamano real de parametros no se documenta y no debe deducirse del ID 7b ni del recuento sin verificar de la ficha de Hugging Face.
- No se documentan sesgos especificos, pero el ajuste esta sesgado hacia cuatro idiomas concretos y el ingles domina las metricas no bosnias.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Los repositorios espejo en GitCode, AtomGit o CSDN no se actualizan; la unica version oficial es la de Hugging Face.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar el repositorio canonico antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-1-7b
- Repositorio canonico: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Coleccion BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Repositorio de entrenamiento y resultados: https://github.com/BH-Language-AI/agentmujo-training
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de partida relacionado: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Variante 2B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- Variante 4B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- Variante 32B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Contacto indicado en la card: xnetba@gmail.com
