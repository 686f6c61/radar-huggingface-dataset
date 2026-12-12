# mradermacher/LOrE-RL-27B-GGUF

## Resumen

LOrE-RL-27B-GGUF es la distribucion en formato GGUF del modelo LOrE-RL-27B, un modelo de lenguaje de 27.320.697.856 parametros (aproximadamente 27B) desarrollado por HerrHruby y cuantizado por mradermacher. El modelo esta orientado a tareas de razonamiento y orquestacion, segun las etiquetas de su model card, y fue entrenado mediante aprendizaje por refuerzo (reinforcement learning) sobre los datasets HerrHruby/LOrE-RL-Data y HerrHruby/LOrE-RL-Buffer. La arquitectura subyacente es de tipo transformer, aunque la model card no detalla la configuracion exacta de capas ni el mecanismo de atencion.

La relevancia de esta publicacion radica en dos factores. Primero, ofrece una version cuantizada en multiples niveles (desde Q2_K hasta Q8_0) de un modelo de 27B, lo que permite desplegarlo en hardware mas modesto que el requerido por los pesos completos en safetensors. Segundo, el enfoque de entrenamiento mediante RL y su orientacion declarada a razonamiento y orquestacion lo sitúan en la categoria de modelos especializados en tareas de agente y multi-step reasoning, un area de creciente interes para pipelines de automatizacion.

El repositorio ocupa 192,6 GB e incluye tambien ficheros mmproj (multi-modal supplement) en Q8_0 y f16, lo que sugiere capacidades multimodales, aunque la model card no especifica que modalidades cubre. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atencion no disponibles) |
| Parametros totales | 27.320.697.856 (~27B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo: no se especifica el numero de capas, la dimension del modelo, el tipo de atencion (completa, lineal o hibrida) ni si emplea mezcla de expertos. El dato disponible es que se trata de un modelo de 27B parametros entrenado con tecnicas de aprendizaje por refuerzo, segun el pipeline declarado (`reinforcement-learning`) y las etiquetas `reasoning`, `orchestration` y `reinforcement-learning`. Los datasets de entrenamiento referenciados son HerrHruby/LOrE-RL-Data y HerrHruby/LOrE-RL-Buffer, aunque no se detalla su composicion, numero de tokens ni el proceso de RL empleado (por ejemplo, RLHF, DPO o PPO).

La innovacion tecnica destacable, segun la informacion disponible, es el propio enfoque de entrenamiento con RL orientado a razonamiento y orquestacion. No se documentan mecanismos adicionales como decodificacion especulativa o atencion lineal. La presencia de ficheros mmproj indica soporte multimodal, pero la model card no especifica si se trata de vision, audio u otra modalidad.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational`.
- Razonamiento multi-paso, segun la etiqueta `reasoning` y el entrenamiento con RL.
- Orquestacion de tareas, segun la etiqueta `orchestration`, orientada a coordinar subtareas o agentes.
- Soporte multimodal a traves de los ficheros mmproj (modalidad concreta no especificada).
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta soporte explicito de agentes mas alla de la etiqueta de orquestacion.
- Capacidades multilingues limitadas al ingles declarado.
- No se documenta un modo de razonamiento explicito (thinking mode) ni etiquetas think.

## Casos de uso

- Orquestacion de pipelines de agentes: el modelo puede actuar como coordinador que descompone una tarea en subtareas y las delega, aprovechando su entrenamiento con RL orientado a orquestacion.
- Razonamiento multi-paso en entornos de analisis: adecuado para tareas que requieren cadenas de inferencia encadenadas, como diagnostico de fallos o planificacion.
- Despliegue en hardware de gama media: las cuantizaciones Q4_K_S (16,0 GB) y Q4_K_M (17,1 GB) permiten ejecutar un modelo de 27B en GPUs consumer con 24 GB de VRAM, algo inviable con los pesos completos.
- Prototipado rapido en local: la version Q2_K (11,4 GB) permite probar el modelo en equipos con 12-16 GB de VRAM antes de escalar a cuantizaciones mayores.
- Evaluacion de modelos entrenados con RL: util para investigadores que quieran comparar el comportamiento de un modelo ajustado por refuerzo frente a modelos supervisados del mismo tamano.
- Integracion en aplicaciones conversacionales en ingles: el modelo soporta conversacion multi-turno, aunque la longitud de contexto no esta documentada, por lo que habria que validarla empiricamente.
- Experimentacion con entrada multimodal: los ficheros mmproj permiten probar el modelo con entradas multimodales en entornos que soporten este formato (por ejemplo, llama.cpp con mmproj).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: 11,4 GB de pesos; ~12-14 GB de VRAM en total con overhead.
  - Q3_K_S: 12,4 GB; ~13-15 GB.
  - Q3_K_M: 13,8 GB; ~15-17 GB.
  - Q3_K_L: 15,1 GB; ~16-18 GB.
  - Q4_K_S: 16,0 GB; ~17-19 GB.
  - Q4_K_M: 17,1 GB; ~18-20 GB.
  - Q5_K_S: 19,1 GB; ~20-22 GB.
  - Q5_K_M: 19,8 GB; ~21-23 GB.
  - Q6_K: 22,6 GB; ~23-25 GB.
  - Q8_0: 29,2 GB; ~30-32 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q6_K y Q8_0; RTX 3090 (24 GB) para Q4 y Q5.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con cuantizaciones hasta Q5_K_M; en GPUs de 16 GB con Q3_K_S o Q3_K_M; en GPUs de 12 GB con Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los ficheros mmproj requieren soporte multimodal del runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. La siguiente tabla recoge unicamente los datos disponibles del modelo y deja como "no disponible" los campos que no se pueden verificar.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| LOrE-RL-27B-GGUF | ~27B | no disponible | Apache 2.0 | GGUF | no disponible |
| Alternativa 1 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea limitado.
- La longitud de contexto no esta especificada, lo que impide planificar su uso en tareas que requieran ventanas largas sin validacion previa.
- No hay resultados de benchmarks publicados, por lo que no se puede verificar su calidad frente a modelos de tamano similar.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas de mitigacion.
- Sesgos conocidos: no documentados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo derivado conviene revisar las condiciones del modelo base HerrHruby/LOrE-RL-27B.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_M) degradan la calidad; la propia model card marca Q3_K_M como "lower quality".
- El repositorio ocupa 192,6 GB, por lo que la descarga completa requiere espacio de almacenamiento considerable; conviene descargar solo el fichero de cuantizacion necesario.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LOrE-RL-27B-GGUF
- Modelo base: https://huggingface.co/HerrHruby/LOrE-RL-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/HerrHruby/LOrE-RL-Data
- Dataset de entrenamiento (buffer): https://huggingface.co/datasets/HerrHruby/LOrE-RL-Buffer
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#LOrE-RL-27B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
