# mradermacher/gemma-4-E2B-pro-40L-i1-GGUF

## Resumen

`mradermacher/gemma-4-E2B-pro-40L-i1-GGUF` es una coleccion de cuantizaciones GGUF de tipo imatrix generadas por mradermacher a partir del modelo base `Firworks/gemma-4-E2B-pro-40L`, un ajuste fino (pro-tune) de la familia Gemma 4. El modelo original esta etiquetado como vision-language y razonador, e incorpora innovaciones tecnicas declaradas en sus tags: expansion por bloques (block-expansion), atencion con cero sobrecoste de KV (zero-kv-overhead) y regularizacion por bucles (loop-regularized). El repositorio pesa 83,3 GB e incluye 25 variantes de cuantizacion que van desde 2,7 GB (IQ1_S) hasta 4,5 GB (Q6_K), lo que permite desplegarlo en hardware muy modesto.

El modelo base cuenta con 5.290.916.392 parametros totales segun los safetensors publicados, aunque el nombre "E2B" sugiere una configuracion con aproximadamente 2 mil millones de parametros activos (posible arquitectura MoE o de expansion por bloques, sin confirmar en la informacion disponible). Esta orientado a tareas de razonamiento y conversacion, y su licencia es la Gemma License de Google, con las restricciones de uso comercial que ello implica.

Este repositorio es relevante porque ofrece el modelo en formato GGUF cuantizado con imatrix, listo para llama.cpp, Ollama y otros motores compatibles, con opciones que caben en GPUs de consumo e incluso en CPU. Es la via practica para evaluar el modelo en local sin necesidad de infraestructura de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4, con block-expansion y zero-kv-overhead (segun tags del autor); detalles exactos no disponibles |
| Parametros totales | 5.290.916.392 |
| Parametros activos | no disponible (el sufijo "E2B" sugiere ~2B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | en (segun model card) |
| Licencia | gemma (Gemma License) |
| Formato de pesos | GGUF (imatrix/i1); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de los tags del autor: `gemma4`, `block-expansion`, `pro-tune`, `zero-kv-overhead` y `loop-regularized`. Estos terminos apuntan a una variante de Gemma 4 con expansion por bloques (posiblemente un esquema tipo MoE o de capas expandidas), una atencion optimizada para eliminar el sobrecoste de la cache KV y una regularizacion basada en bucles durante el entrenamiento. El modelo base es un "pro-tune" de Firworks, es decir, un ajuste fino sobre Gemma 4 con datos y objetivos propios del autor, orientado a razonamiento.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco hay informacion sobre innovaciones adicionales como decodificacion especulativa. El repositorio de mradermacher solo documenta el proceso de cuantizacion: cuantizaciones ponderadas con imatrix (i1), generadas con llama.cpp, y remite al repositorio estatico para los ficheros mmproj del componente de vision.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento explicito, con soporte de etiquetas think segun el tag `reasoning`.
- Capacidades de vision: el autor indica explicitamente que es un modelo de vision y que los ficheros mmproj estan en el repositorio estatico.
- Idiomas: unicamente ingles declarado en la model card.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque el tag `reasoning` sugiere capacidad de cadena de pensamiento.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructuras tipo TGI o servidores compatibles con la API de Hugging Face.

## Casos de uso

- Razonamiento asistido en local: desplegar la variante i1-Q4_K_M (4,0 GB) en un portatil con GPU de 8 GB para tareas de analisis y resolucion de problemas con cadena de pensamiento, aprovechando el modo de razonamiento del modelo.
- Prototipado de asistentes conversacionales en ingles: usar la cuantizacion Q4_K_S (3,9 GB) con llama.cpp u Ollama para iterar rapidamente sobre prompts y flujos multi-turno sin coste de API.
- Analisis de imagenes en el borde: combinando el modelo con los ficheros mmproj del repositorio estatico, se puede ejecutar inferencia vision-lenguaje en estaciones de trabajo con una sola GPU de consumo.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 25 variantes, lo que permite medir el impacto de la cuantizacion en calidad y velocidad para un caso de uso concreto antes de fijar una version en produccion.
- Educacion e investigacion: servir el modelo con llama.cpp en un servidor modesto para experimentos de razonamiento y vision sin depender de servicios en la nube.
- Despliegue en CPU: las variantes IQ2/IQ3 (2,7-3,8 GB) permiten ejecutar el modelo en equipos sin GPU, util para demos y entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (incluyendo overhead de contexto): IQ1_S ~2,7 GB; IQ2_M ~3,0 GB; IQ3_M ~3,6 GB; Q4_K_M ~4,0 GB; Q5_K_M ~4,2 GB; Q6_K ~4,5 GB. Anadir aproximadamente 1-2 GB adicionales para la cache KV y el contexto segun la longitud de secuencia.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) para las variantes Q4/Q5; A100/H100 no son necesarias para este tamano, pero permiten mayor throughput y contexto.
- Cabe en GPU de consumo: si, practicamente todas las variantes caben en GPUs de 8 GB o menos; las variantes IQ1/IQ2 caben incluso en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-E2B-pro-40L (este, cuantizado) | 5,29B totales | no disponible | gemma | GGUF i1 | Vision + razonamiento, solo ingles |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B (MoE, ~3B activos) | no disponible | no disponible | GGUF | Alternativa MoE de mayor tamano, sin censura |
| mradermacher/Qwen3.8-9B-Distill-uncensored-heretic | 9B | no disponible | no disponible | GGUF | Alternativa de 9B orientada a destilacion |

La comparativa se limita a los modelos encontrados en la busqueda web; no se dispone de datos de rendimiento para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Solo ingles declarado: no hay soporte multilingue confirmado, lo que limita su uso en castellano.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la Gemma License de Google, que incluyen restricciones de uso aceptable; revisar antes de desplegar en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; el modo de razonamiento no elimina este riesgo y puede aumentar la verbosidad.
- Cuantizaciones agresivas: las variantes IQ1/IQ2 degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Vision: los ficheros mmproj no estan en este repositorio, sino en el estatico; hay que descargarlos aparte para usar el modelo con imagenes.
- Sin datos de benchmarks: no es posible verificar el rendimiento real frente a la competencia con la informacion disponible.
- Sesgos: no documentados en la model card; se recomienda evaluacion propia antes de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-E2B-pro-40L-i1-GGUF
- Modelo base: https://huggingface.co/Firworks/gemma-4-E2B-pro-40L
- Repositorio estatico (incluye mmproj): https://huggingface.co/mradermacher/gemma-4-E2B-pro-40L-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-E2B-pro-40L-i1-GGUF
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- GitHub del autor: https://github.com/mradermacher
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
