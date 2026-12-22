# Bhima68/Qwen3.5-9B-Abliterated-Thai-Imatrix-GGUF

## Resumen

Bhima68/Qwen3.5-9B-Abliterated-Thai-Imatrix-GGUF es una serie de cuantizaciones en formato GGUF del modelo HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive, publicado por el usuario Bhima68 en Hugging Face. El objetivo declarado es preservar la calidad de escritura creativa en tailandes tras la cuantizacion, para lo cual se ha generado una matriz de importancia (imatrix) a partir de un corpus de texto tailandes de 421 fragmentos con contexto de 512 tokens.

El modelo base pertenece a la familia Qwen3.5, con 9.000 millones de parametros, y ha sido modificado ("abliterado" y "uncensored") para eliminar restricciones de contenido. La ficha se centra en la distribucion de archivos cuantizados en cinco variantes que van de IQ4_XS (4,63 BPW, ~5,19 GB) a Q6_K (6,57 BPW, ~7,35 GB), pensadas para ejecutarse en equipos domesticos con 16 GB de RAM o mas.

La relevancia de esta publicacion es acotada: se trata de un derivado de terceros, sin datos de benchmarks, sin pipeline declarado y con cero descargas en el momento de la consulta. Su interes principal radica en la tecnica de cuantizacion con imatrix especifica para tailandes y en la recomendacion empirica del autor de usar IQ4_NL por encima de Q6_K para escritura creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles de atencion no disponibles |
| Parametros totales | 9B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | No especificada por el autor; en las pruebas se recomienda 4096-8192 tokens |
| Tipos de cuantizacion | IQ4_XS (4,63 BPW), IQ4_NL (4,83 BPW), Q4_K_M (5,02 BPW), Q5_K_M (5,77 BPW), Q6_K (6,57 BPW) |
| Idiomas soportados | Tailandes (declarado en la model card); resto no disponible |
| Licencia | Apache 2.0 (segun el frontmatter de la model card) |
| Formato de pesos | GGUF (con imatrix generada sobre corpus tailandes) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base: no hay informacion sobre tipo de atencion, capas, dimension de embeddings, ni sobre el proceso de entrenamiento (tokens, composicion del dataset, RLHF o DPO). Lo unico indicado es que el modelo deriva de HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive, que a su vez procede de la familia Qwen3.5 de 9B.

La innovacion tecnica documentada es la cuantizacion con imatrix. El autor genero una matriz de importancia a partir de un corpus de texto tailandes de 421 fragmentos con contexto de 512 tokens, y la aplico al proceso de cuantizacion para que la perdida de precision afecte menos a los pesos relevantes para la generacion en tailandes. Segun el autor, las cuantizaciones de la familia IQ (Importance-aware Quantization) aprovechan mejor esta imatrix, hasta el punto de que IQ4_NL produce, en sus pruebas, mejor escritura creativa que Q6_K. No se aportan metricas objetivas que respalden esta afirmacion.

## Capacidades

- Generacion de texto en tailandes, orientada a escritura creativa (novela, relatos, escenas de apertura).
- Generacion de texto en otros idiomas: no confirmada en la model card; el modelo base Qwen3.5 es multilingue, pero esta ficha solo declara tailandes.
- Modelo "uncensored" y "abliterated": el autor indica que se han eliminado restricciones de contenido, lo que implica menor rechazo a peticiones sensibles.
- Soporte de modo de razonamiento: la model card menciona desactivar "Thinking/Reasoning" en LM Studio y usa `--reasoning-budget 0` en llama.cpp, lo que indica que el modelo base incorpora etiquetas think; no se detalla su funcionamiento.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Escritura creativa en tailandes en equipos domesticos: con IQ4_NL (~5,41 GB) el modelo cabe en un equipo con 16 GB de RAM y CPU, permitiendo generar escenas, dialogos y borradores de novela en tailandes sin GPU dedicada. Es el caso de uso principal declarado por el autor.
- Prototipado de narrativa interactiva: la ventana de contexto recomendada de 4096-8192 tokens permite mantener el hilo de una historia con personajes y estilo consistentes en sesiones de generacion por turnos.
- Generacion de contenido sin filtros editoriales: al tratarse de una variante uncensored, puede emplearse en proyectos de ficcion con tematicas adultas o sensibles donde los modelos alineados rechazan peticiones.
- Evaluacion de tecnicas de cuantizacion: la serie de cinco archivos con distintos BPW permite comparar empiricamente el efecto de la imatrix tailandesa frente a cuantizaciones estandar en una misma tarea.
- Despliegue en entornos con recursos limitados: las variantes IQ4_XS (~5,19 GB) y IQ4_NL (~5,41 GB) son adecuadas para portatiles o servidores sin GPU, usando llama.cpp o LM Studio con offload a CPU.
- Base para fine-tuning o adaptacion posterior en tailandes: al estar en GGUF no es directamente entrenable, pero puede servir como referencia de calidad para comparar adaptaciones LoRA aplicadas sobre el modelo base en formato safetensors.
- Integracion en pipelines de generacion de texto por lotes en CPU: llama.cpp con `-ngl 0 -t 8` permite procesar peticiones en paralelo con hilos de CPU, util para tareas de generacion masiva sin requisitos de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta una valoracion cualitativa segun la cual IQ4_NL escribe mejor que Q6_K en sus pruebas, sin datos numericos ni metodologia reproducible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre ~5,19 GB (IQ4_XS) y ~7,35 GB (Q6_K) solo para los pesos; hay que sumar el espacio de la cache KV, que depende del contexto. Con contexto de 4096-8192 tokens y 9B de parametros, la cache KV anade del orden de cientos de MB a 1-2 GB segun configuracion.
- GPU recomendadas: no se especifican en la model card. Por tamano, cualquier GPU con 8 GB o mas de VRAM puede alojar las variantes IQ4 con contexto moderado; con 12-16 GB se pueden usar Q5_K_M y Q6_K con contexto amplio.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) para las cuantizaciones IQ4; las variantes mayores requieren 12 GB o mas.
- Opciones de despliegue: llama.cpp (comando de ejemplo incluido en la model card con `llama-cli`), LM Studio (`lms import`). No se mencionan vLLM, Ollama ni TGI, aunque el formato GGUF es compatible con Ollama.
- Latencia y throughput: no disponibles. El autor solo indica que sus pruebas se hicieron en una maquina solo-CPU con 16 GB de RAM, con `-ngl 0 -t 8 -c 4096`, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bhima68/Qwen3.5-9B-Abliterated-Thai-Imatrix-GGUF | 9B | No especificado (uso recomendado 4096-8192) | Sin benchmarks; IQ4_NL valorado como mejor que Q6_K por el autor | Apache 2.0 | GGUF, 5 variantes |
| HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 9B | No disponible | No disponible | No disponible | Modelo base del que deriva esta ficha |
| Qwen3.5-9B (original) | 9B | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos suficientes para comparar con alternativas de terceros (por ejemplo, otras cuantizaciones de Qwen3.5 o modelos tailandeses como Typhoon). La comparativa se limita al linaje directo del modelo.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay MMLU, HumanEval, GSM8K ni evaluaciones en tailandes que permitan verificar las afirmaciones de calidad del autor.
- La recomendacion de IQ4_NL sobre Q6_K se basa en pruebas subjetivas del autor, sin metodologia ni metricas publicadas.
- Modelo uncensored y abliterated: puede generar contenido sensible, ofensivo o inapropiado sin rechazo; requiere moderacion propia en produccion.
- La imatrix se genero con solo 421 fragmentos y contexto de 512 tokens, un corpus pequeno; su efecto en contextos largos o dominios especializados no esta verificado.
- El idioma declarado es unicamente tailandes; el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse respecto al modelo base.
- La licencia Apache 2.0 figura en el frontmatter, pero el modelo base es un derivado uncensored de terceros; conviene verificar la licencia del modelo original Qwen3.5 y de HauhauCS antes de uso comercial.
- El campo de licencia de la ficha de Hugging Face aparece como "no disponible", lo que contradice el frontmatter de la model card.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- Riesgo de alucinacion: no cuantificado; como en cualquier modelo de 9B, es esperable en tareas factuales y de razonamiento complejo.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Bhima68/Qwen3.5-9B-Abliterated-Thai-Imatrix-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
