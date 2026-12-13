# bearheelz/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x

## Resumen

Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario bearheelz en Hugging Face. Se trata de una variante "uncensored" y "abliterated" (es decir, con las capas de rechazo eliminadas o atenuadas) que incorpora el sistema denominado Turbo Brilliance 2.0 200x, un conjunto de instrucciones y modos de razonamiento empaquetados en el prompt. El modelo base es un Mixture of Experts (MoE) de la familia Qwen4 con 56.823.261.843 parametros totales reales segun los pesos en safetensors, aunque el nombre comercial indica "35B-A3B" (35B totales, 3B activos por token).

El ajuste se realizo con Unsloth sobre cinco datasets propios del autor ("Heavy Deckard"), descritos como un tune ligero que afecta al razonamiento, la salida y el "caracter" del modelo. La model card menciona una ventana de contexto maxima de 1 millon de tokens, capacidades multimodales (pipeline image-text-to-text) y soporte para 16 idiomas. El modelo se distribuye en BF16 completo (aproximadamente 114 GB, incluyendo 41 GB de ngram en BF16) y esta pensado para cuantizarse en formatos GGUF para su uso en LM Studio, Ollama, Unsloth y otras aplicaciones.

La relevancia de esta ficha es limitada y conviene ser transparente: se trata de un modelo de nicho, con cero descargas y un solo "like" en el momento de la consulta, publicado por un autor individual y no por el equipo oficial de Qwen. La informacion tecnica disponible es escasa y proviene casi exclusivamente de la model card, por lo que muchos datos se marcan como "no disponible". No se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (segun safetensors); nombre comercial "35B" |
| Parametros activos | 3B (segun el sufijo "A3B" del nombre); no confirmado en la model card |
| Longitud de contexto | 1.000.000 tokens (maximo declarado en la model card) |
| Tipos de cuantizacion | GGUF (Q4_K_M, Q6, Q8, IQ4_XS mencionados); BF16 completo |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF para cuantizacion |
| Modalidad | image-text-to-text (multimodal, segun pipeline_tag) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts en el que, segun la nomenclatura, hay 35B parametros totales y 3B activos por token. Los pesos reales en safetensors suman 56.823.261.843 parametros, cifra que no coincide con el nombre comercial y que conviene tratar con cautela; podria deberse a parametros adicionales del ajuste o a la contabilizacion de modulos auxiliares. La model card no detalla la composicion de expertos, el numero de capas ni la dimension oculta.

El entrenamiento consistio en un ajuste fino ligero con Unsloth sobre cinco datasets propios del autor ("Heavy Deckard"), descritos como "hand crafted" y entrenados en hardware local (Linux sobre Windows). No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El autor indica que el tune afecta al razonamiento, la salida y el "caracter", y que Turbo Brilliance 2.0 "extiende" el modelo y "desbloquea" parte de su potencia original. El sistema Turbo Brilliance consiste en modos de razonamiento (instruct, low, high, xhigh) y "AI Constructs" (agentes especializados como Brainstorm, Universal Teacher, Agent, Coder) que se activan mediante etiquetas en el prompt y anaden entre 6.000 y 8.000 tokens de instrucciones. No se documentan innovaciones arquitectonicas propias; el valor anadido es el empaquetado de instrucciones y la eliminacion de rechazos.

## Capacidades

- Generacion de texto y razonamiento en multiples modos (instruct, low, high, xhigh) activables mediante etiquetas en el prompt.
- Capacidad multimodal image-text-to-text segun el pipeline declarado, aunque la model card no detalla el soporte de vision.
- Generacion de codigo, con un "Coder AI Construct" especifico.
- Escritura creativa, ficcion, roleplaying y generacion de historias en "todos los generos" segun los tags.
- Soporte de tool calling / function calling, con recomendacion de temperatura 0.6-0.7 y cuantizaciones minimas Q6/Q8.
- Soporte de agentes y razonamiento multi-paso mediante los "AI Constructs" (Agent, AGI Constructs, Super AI Constructs).
- Capacidades multilingues en 16 idiomas.
- Modo "uncensored" y "abliterated": se eliminan o atenuan las capas de rechazo del modelo base.
- Sistema de ayuda interactiva: escribir "help" en un chat nuevo despliega los modos y la informacion de uso.

## Casos de uso

- Generacion de ficcion y roleplaying: el modelo incorpora modos creativos y "AI Constructs" de escritura que permiten mantener personajes y estilos a lo largo de conversaciones largas, aprovechando la ventana de contexto extendida.
- Asistencia a la escritura creativa: con los modos instruct y high reasoning se pueden generar borradores de relatos, guiones o dialogos en distintos generos, ajustando el tono mediante las etiquetas de modo.
- Prototipado de agentes conversacionales: el soporte de tool calling y los constructos de agente permiten construir asistentes que invocan funciones externas, aunque requieren cuantizaciones Q6/Q8 para funcionar de forma fiable.
- Generacion de codigo asistida: el "Coder AI Construct" y el modo instruct permiten autocompletar y explicar codigo, integrable en editores o pipelines, con la cautela de que no hay benchmarks publicados.
- Traduccion y atencion multilingue: los 16 idiomas declarados permiten usarlo en tareas de traduccion o atencion al cliente en varios idiomas, aunque la calidad por idioma no esta documentada.
- Experimentacion en investigacion sobre alineacion y censura: al ser un modelo "abliterated", resulta util para estudiar el comportamiento de modelos sin capas de rechazo y comparar con el modelo base.
- Despliegue local en estaciones de trabajo: con cuantizacion Q4_K_M y 100K de contexto ocupa unos 23,3 GB de VRAM (con 14 GB de ngram en SSD o RAM), lo que permite ejecutarlo en GPUs de consumo alto o en equipos con suficiente memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar, ni comparaciones numericas con el modelo base. El unico dato de rendimiento es el consumo de memoria indicado para la cuantizacion Q4_K_M con 100K de contexto (23,3 GB de VRAM, con 14 GB de ngram en SSD o RAM).

## Requisitos de hardware

- VRAM estimada: Q4_K_M con 100K de contexto requiere aproximadamente 23,3 GB de VRAM, con 14 GB adicionales de ngram cargados en SSD o RAM. El BF16 completo ocupa unos 114 GB (incluyendo 41 GB de ngram en BF16).
- GPU recomendadas: para BF16 se necesitan GPUs de datacenter con 80 GB o mas (A100 80GB, H100). Para Q4_K_M, una RTX 4090 (24 GB) queda al limite y probablemente requiera descargar el ngram a RAM o SSD; una RTX 3090/4090 con 24 GB o GPUs de 32-48 GB son mas adecuadas.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M o inferiores con contexto reducido; para contexto completo de 1M tokens no es viable en hardware de consumo.
- Opciones de despliegue: LM Studio, Ollama, Unsloth, llama.cpp (via GGUF), transformers (BF16). La model card menciona compatibilidad con "endpoints_compatible".
- Latencia y throughput: no disponibles. El autor advierte que el constructo "(Agent) 007" puede reducir la velocidad por su tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x | 56,8B totales (3B activos, segun nombre) | 1M tokens | Apache 2.0 | Hugging Face, 0 descargas | Finetune no oficial, uncensored, multimodal |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales (3B activos) | no disponible en la informacion | Apache 2.0 (heredada) | Hugging Face oficial | Modelo base sin ajuste; referencia de comparacion |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas. La unica comparacion posible es con el modelo base Qwen/Qwen4-35B-A3B, del que este es un finetune.

## Limitaciones y advertencias

- Modelo no oficial: es un finetune de un autor individual (bearheelz), no publicado por el equipo de Qwen; no hay garantias de calidad ni de mantenimiento.
- "Uncensored" y "abliterated": la eliminacion de capas de rechazo implica que el modelo puede generar contenido inapropiado, ofensivo o danino; no es apto para produccion sin filtros externos.
- Riesgo de alucinacion: no hay benchmarks ni evaluaciones publicadas que permitan estimar su fiabilidad; el ajuste ligero y los modos con miles de tokens de instrucciones pueden aumentar la deriva.
- Contexto: aunque se declara 1M de tokens, el rendimiento real a contextos muy largos no esta verificado y el consumo de memoria crece de forma significativa.
- Idiomas: se declaran 16 idiomas, pero no hay evaluacion de calidad por idioma; el castellano esta incluido pero sin datos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datasets del autor pueden imponer condiciones adicionales no detalladas.
- Tool calling: el autor recomienda cuantizaciones Q6/Q8 como minimo, lo que limita su uso en hardware modesto y puede degradar la fiabilidad de las llamadas a funciones.
- Datos inconsistentes: el nombre comercial ("35B") no coincide con los parametros reales en safetensors (56,8B); conviene verificar antes de dimensionar el hardware.
- Sin resultados de benchmarks: no se puede comparar objetivamente con alternativas ni garantizar su rendimiento en tareas concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bearheelz/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion de Turbo Brilliance V2.0 200x (GGUF): https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF
- Ejemplo de Turbo Brilliance en otro modelo: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-V2.0-50x-NEO-GGUF
- Guia de modos y uso avanzado: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Coleccion Turbo Brilliance AI Constructs: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Perfil del autor del sistema Turbo Brilliance: https://huggingface.co/DavidAU
