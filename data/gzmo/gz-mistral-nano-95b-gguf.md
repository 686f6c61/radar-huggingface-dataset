# gzmo/GZ-Mistral-Nano-95B-GGUF

## Resumen

GZ-Mistral-Nano-95B-GGUF es una cuantizacion GGUF en formato IQ2_XXS de un modelo MoE de 95.192 millones de parametros totales con 7.000 millones activos, derivado de la arquitectura Mistral 5 MoE y publicado por el usuario gzmo como parte de su pila "GZ-Series Sovereign Edge Stack". El checkpoint incluido es una linea base pre-finetune verificada por SHA-256, obtenida de AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF, que a su vez desciende de mistralai/NemoChonk-Nano-95B-A7B-Preview. La version esta marcada como "uncensored", es decir, sin los filtros de rechazo tipicos de los modelos alineados.

Su relevancia tecnica reside en la combinacion de compresion extrema y arquitectura de atencion ligera: con matrices compartidas en Q8_0 y expertos enrutados en IQ2_XXS, el modelo ocupa 28,95 GB (26,96 GiB) y, segun el autor, cabe completo con 128K de contexto en dos GPU de 16 GiB (por ejemplo, dos RTX 5070 Ti con 32,6 GiB de VRAM total), con unos 5,6 GiB de margen. Esto lo convierte en una opcion para despliegues de borde con hardware de consumo y para evaluar modelos MoE de gran tamano en entornos con VRAM limitada.

La ficha se publico el 29 de diciembre de 2026 y, en el momento de la consulta, no registraba descargas ni "likes". El repositorio contiene un unico archivo GGUF y su serie tiene un roadmap anunciado de checkpoints post-entrenados propios (denominados OPD) que se iran anadiendo al mismo repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5 MoE), con atencion de query multiple (MQA): 1 cabeza KV y 8 de 72 capas de atencion global |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 131.072 tokens (128K), con cache KV q8_0 |
| Tipos de cuantizacion | IQ2_XXS (expertos enrutados) con matrices compartidas en Q8_0; cache KV en q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | other (licencia generica, no especificada en la model card) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 28,95 GB (26,96 GiB) en un unico archivo GGUF |
| Libreria | gguf (llama.cpp) |
| Pipeline | text-generation |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview; AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts derivada de Mistral 5 MoE: 95,2B de parametros totales con 7B activos por token. La model card destaca dos decisiones de diseno orientadas a reducir el coste de memoria: el uso de atencion de query multiple con una sola cabeza KV y una atencion global limitada a 8 de las 72 capas. El resultado es una cache KV extremadamente pequena que, cuantizada en q8_0, permite mantener 131.072 tokens de contexto residentes en GPU segun el autor.

El proceso de cuantizacion emplea IQ2_XXS para los expertos enrutados, con cuantizacion por importancia (imatrix, segun las etiquetas del repositorio) y matrices compartidas en Q8_0. El checkpoint es una linea base pre-finetune con hash SHA-256 verificado frente a la fuente AtomicChat; no consta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO en la informacion disponible. El autor anuncia futuros checkpoints post-entrenados de la serie GZ que se anadiran al mismo repositorio.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos de un solo turno o multi-turno dentro de la ventana de 128K.
- Razonamiento y delegacion interna a expertos (7B activos de 95B totales) por token.
- Compatibilidad con llama.cpp y con la API compatible con endpoints (`endpoints_compatible` en las etiquetas).
- Soporte de plantillas de chat Jinja mediante la opcion `--jinja` de llama-server.
- Modo "uncensored": sin filtros de rechazo, pensado para usos donde no se aplican politicas de moderacion.
- Capacidades multilingues limitadas al ingles; no se declaran otros idiomas.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Despliegue en hardware de borde con dos GPU de 16 GiB: el autor proporciona un comando de llama-server que reparte el modelo entre dos CUDA con `-ts 1,1`, `-ngl 999` y `token_embd` en CPU, permitiendo servir el modelo con 128K de contexto sin salir de la VRAM disponible.
- Evaluacion de arquitecturas MoE de gran tamano en entornos academicos o de laboratorio: con 95B de parametros en 26,96 GiB, investigadores pueden estudiar el comportamiento de modelos MoE de escala 100B sin acceso a nodos de 80 GB, comparando resultados con versiones de mayor precision.
- Generacion de texto creativo sin moderacion: el caracter "uncensored" lo hace util para proyectos de ficcion o escritura asistida donde se necesita salida sin rechazos, integrar el servidor llama-server en la aplicacion cliente.
- Procesamiento de documentos largos en local: los 128K de contexto permiten cargar articulos extensos o transcripciones completas y hacer preguntas sobre ellos manteniendo el modelo en GPU.
- Fine-tuning y post-entrenamiento posteriores: el checkpoint se entrega como linea base pre-finetune verificada, sirviendo de punto de partida reproducible para experimentos propios de ajuste.
- Estudio de tecnicas de cuantizacion extrema: como referencia practica para medir la degradacion de calidad de IQ2_XXS frente a cuantizaciones superiores sobre una arquitectura MoE concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 26,96 GiB para el modelo en IQ2_XXS con matrices compartidas en Q8_0; el autor indica unos 5,6 GiB de margen sobre 32,6 GiB totales al usar dos GPU de 16 GiB y cache KV q8_0 para 128K de contexto.
- GPU recomendadas por el autor: dos RTX 5070 Ti (16 GiB cada una) con reparto por capas (`-sm layer -ts 1,1`) y `-ot token_embd.weight=CPU`.
- Consumer GPU: no cabe en una unica GPU de consumo de 16 o 24 GiB; si cabe en configuraciones multi-GPU de 32 GiB totales o en una A100/H100 de 40-80 GB (no verificado por el autor).
- Despliegue: llama.cpp y llama-server (unica via documentada); no se mencionan vLLM, Ollama ni TGI.
- Ajustes recomendados: `-c 131072 -b 2048 -ub 512 -ctk q8_0 -ctv q8_0 --flash-attn on -np 1 --temp 0.7 --top-p 0.95`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GZ-Mistral-Nano-95B (este) | 95,2B totales / 7B activos | 128K | GGUF IQ2_XXS | other | Hub, 28,95 GB |
| AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF | 95,2B totales / 7B activos | no disponible | GGUF | other | Hub |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 7B activos | no disponible | no disponible | no disponible | Hub |

No se dispone de datos de rendimiento comparativo (benchmarks) para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo solo en ingles, su uso en castellano u otros idiomas degradara la calidad.
- Riesgo de alucinacion inherente a modelos pre-finetune: el checkpoint es una linea base sin post-entrenamiento, por lo que no debe asumirse una alineacion conversacional como la de un modelo instruct.
- La cuantizacion IQ2_XXS es extremadamente agresiva y puede inducir perdida de calidad respecto al modelo en precision original; no se publican evaluaciones que cuantifiquen esta perdida.
- Licencia "other" generica: no se aclaran las condiciones para uso comercial ni las restricciones derivadas del modelo base Mistral; es necesario consultar las licencias de los modelos ascendentes antes de un uso en produccion.
- El caracter "uncensored" implica ausencia de filtros de seguridad: no es adecuado para aplicaciones donde se requiera moderacion automatica de contenido.
- Repositorio recien creado con cero descargas y cero "likes": no hay evidencia comunitaria de estabilidad ni de calidad de generacion.
- El autor indica que el checkpoint es un baseline pre-finetune y que los checkpoints finales de la serie GZ estan pendientes; la version actual puede no representar el rendimiento objetivo del proyecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gzmo/GZ-Mistral-Nano-95B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizacion base uncensored: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF
- GZMO Lab: https://www.gzmo.at
