# DavidAU/Inkling-2-Mini-26B-A1.5B-Warp-Speed-DECKARD-Heretic-Turbo-Brilliance-50X-V2-AGI-gguf

## Resumen

Inkling-2-Mini-26B-A1.5B-Warp-Speed-DECKARD-Heretic-Turbo-Brilliance-50X-V2-AGI es una variante afinada y cuantizada en GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario DavidAU en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) disperso con 26.070.385.152 parametros totales, 128 expertos y 8 activados por token, que en su version original usa una arquitectura de transformer con bucle de tres pasadas sobre 16 capas interiores. Esta version concreta reduce el bucle a una sola pasada para priorizar la velocidad de inferencia, a costa de parte del rendimiento en tareas complejas.

El autor describe un proceso de ajuste fino en dos etapas sobre una base "heretic" (abliterated/uncensored) con siete conjuntos de datos, orientado a compactar el razonamiento y aumentar el throughput hasta 225-235 tokens por segundo en una RTX 5090 con cuantizacion Q4_K_M. El modelo incorpora un sistema propietario denominado Turbo Brilliance, con 27 modos de razonamiento, 27 modos de instruccion y 9 modos xhigh, ademas de "AI Constructs" que actuan como perfiles de comportamiento preconfigurados.

Es relevante ahora porque ofrece una alternativa de alto rendimiento y bajo coste computacional para despliegue local en GPU de consumo, con licencia Apache 2.0 y soporte de tool calling implicito en el ecosistema llama.cpp, aunque con caveats importantes sobre su naturaleza no oficial y su evaluacion limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) disperso, transformer con bucle de una pasada sobre 16 capas interiores |
| Parametros totales | 26.070.385.152 (26B) |
| Parametros activos | 1.5B (segun el autor; el modelo base declara 5.4B activos con tres pasadas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M entre las publicadas; el autor menciona tres cuantizaciones) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 55.5 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso de 26B parametros totales con 128 expertos y 8 activados por token, construido sobre un transformer con bucle de tres pasadas sobre 16 capas interiores (las capas internas se procesan tres veces, las externas una). Segun el autor, esto equivale a unos 5.4B parametros activos en la version original. Esta variante Warp Speed elimina dos de las tres pasadas, reduciendo los parametros activos a aproximadamente 1.5B y duplicando la velocidad de generacion.

El ajuste fino se realizo en dos etapas sobre una base "heretic" (abliterated, uncensored): la primera con cinco conjuntos de datos "DECKARD" pesados, y la segunda orientada a modificar razonamiento y conocimiento con dos conjuntos adicionales. El autor indica que el razonamiento resultante queda compactado a la mitad o menos, y que en algunos aspectos el modelo es "mas inteligente" que la version de tres pasadas. No se especifican el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si hubo RLHF o DPO. Se menciona el uso de Unsloth para el finetune y de una "NEO Imatrix" para la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento con modo thinking (etiquetas think) y compactacion del mismo.
- Generacion de codigo y tareas de programacion, con perfil "Coder AI Construct".
- Escritura creativa, ficcion, narrativa de todos los generos y roleplaying.
- 27 modos de razonamiento, 27 modos de instruccion y 9 modos xhigh seleccionables en el prompt, via API o mediante cambios de palabras clave estilo vLLM.
- 15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs que preconfiguran el comportamiento del modelo (Brainstorm, Business, Universal Teacher, Agent, Coder, entre otros).
- Capacidad multimodal declarada en el pipeline (image-text-to-text), aunque no se detalla la implementacion en la informacion disponible.
- Soporte de tool calling no confirmado explicitamente en la model card.
- Capacidad de agentes y razonamiento multi-paso a traves del construct "Agent".

## Casos de uso

- Generacion de codigo en local: el modelo puede integrarse en editores o pipelines de CI/CD para autocompletado y generacion de funciones, aprovechando su perfil Coder y su bajo numero de parametros activos para mantener latencia baja en GPU de consumo.
- Asistencia conversacional y atencion al cliente: con 26B totales y 1.5B activos, puede gestionar conversaciones multi-turno en ingles o chino con un coste de inferencia reducido, adecuado para despliegues en servidores modestos.
- Escritura creativa y narrativa: los modos de ficcion y roleplaying, junto con los AI Constructs, permiten generar relatos, dialogos y guiones con estilos preconfigurados sin necesidad de prompts largos.
- Prototipado de agentes: el construct Agent y los modos de razonamiento permiten experimentar con flujos multi-paso y planificacion en entornos de desarrollo antes de escalar a modelos mayores.
- Educacion y tutoria: el Universal Teacher AI Construct ofrece un perfil orientado a explicar conceptos, util para generar material didactico o responder dudas en ingles y chino.
- Brainstorming y generacion de ideas de negocio: los constructos Brainstorm y Business permiten sesiones de ideacion estructuradas con el modelo actuando como facilitador.
- Despliegue en hardware de consumo: al ser GGUF y caber en una RTX 5090 con Q4_K_M a 225-235 t/s, es viable para uso personal, demos y entornos de investigacion con presupuesto limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta throughput de 225-235 tokens por segundo en una RTX 5090 con cuantizacion Q4_K_M, frente a 80-100 t/s del modelo base de tres pasadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo GGUF ocupa 55.5 GB, por lo que la cuantizacion Q4_K_M requiere aproximadamente 16-18 GB de VRAM para los pesos, mas overhead de contexto.
- GPU recomendadas: RTX 5090 (probada por el autor a 225-235 t/s), RTX 4090, A100 y H100 para mayor contexto y concurrencia.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 5090 con cuantizaciones Q4 o inferiores; en GPUs de 12-16 GB puede requerir cuantizaciones mas agresivas u offloading a CPU.
- Opciones de despliegue: llama.cpp (version de noviembre de 2026 o posterior, build B12600+), Ollama, y potencialmente vLLM si se convierte el formato; el autor menciona compatibilidad con endpoints.
- Latencia y throughput: 225-235 t/s en RTX 5090 con Q4_K_M segun el autor; no hay datos para otras GPU.
- Nota: MTP (multi-token prediction) no esta soportado aun segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B-A1.5B-Warp-Speed (este) | 26B | 1.5B | no disponible | Apache 2.0 | GGUF en HF |
| Inkling-2-Mini (base, 3 pasadas) | 26B | 5.4B | no disponible | Apache 2.0 | HF |
| Modelos MoE de ~20-30B (p. ej. Mixtral 8x7B) | 46.7B | 12.9B | 32k | Apache 2.0 | HF, GGUF |

La comparacion con alternativas concretas no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base del que deriva, que ofrece mayor calidad en tareas complejas a costa de menor velocidad.

## Limitaciones y advertencias

- Modelo no oficial: es un finetune de terceros (DavidAU) sobre Inkling-2-Mini, sin validacion por parte del desarrollador original.
- La reduccion de tres pasadas a una implica menor rendimiento en tareas complejas y posibles benchmarks inferiores frente al modelo base.
- Base "heretic" abliterated/uncensored: el modelo ha sido modificado para reducir rechazos, lo que aumenta el riesgo de generar contenido inapropiado o inseguro.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que lo midan.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no especificada, lo que dificulta planificar despliegues con documentos largos.
- Los "AI Constructs" y "Turbo Brilliance" son sistemas propietarios del autor sin documentacion tecnica verificable ni evaluacion independiente.
- Requiere llama.cpp muy reciente (noviembre de 2026, build B12600+); versiones anteriores pueden no cargar los GGUF.
- Aunque la licencia es Apache 2.0, el uso comercial debe evaluarse con cautela por la naturaleza uncensored del modelo y la ausencia de garantias del autor.
- El ajuste fino en dos etapas con siete datasets no esta documentado en detalle, lo que impide auditar sesgos introducidos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/DavidAU/Inkling-2-Mini-26B-A1.5B-Warp-Speed-DECKARD-Heretic-Turbo-Brilliance-50X-V2-AGI-gguf
- Proyecto DECKARD (modelo completo): https://huggingface.co/DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- FAQs y soporte: https://huggingface.co/DavidAU/support
