# JaayTee/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantizacion GGUF en formato de siete shards de una variante "uncensored" del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario JaayTee a partir de los pesos GSQ-RCO de AtomicChat. El proceso de edicion consiste en fusionar un adaptador LoRA de rango uno (abliteracion por direccion de rechazo) sobre el modelo base, de modo que se eliminan parcialmente las respuestas de rechazo del modelo original. El resultado se distribuye en seis builds con distintos niveles de cuantizacion (IQ2_XXS, IQ2_XS, IQ1_M, Q2_K-Fast y variantes con tabla Engram en Q2_K o Q3_K).

El modelo resuelve un problema concreto: ejecutar localmente un modelo de gran tamano con comportamiento menos restrictivo que el original, manteniendo la mayor parte de la capacidad del modelo base. Su relevancia practica radica en que permite desplegar en hardware limitado (una A100 80 GB con offload de CPU, segun la propia model card) un modelo cuyo repo completo ocupa 902,1 GB. La arquitectura, el numero de parametros, la longitud de contexto y los idiomas no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada del base DeepSeek-V4.1-Flash-1214; no se detalla en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, Q2_K-Fast, IQ2_XXS-Engram-Q3_K, IQ2_XS-Engram-Q2_K (tablas Engram en IQ4_NL, Q2_K y Q3_K) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (siete shards por build) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base DeepSeek-V4.1-Flash-1214 (tipo de transformer, atencion, numero de capas o dimensiones). La model card de esta variante solo describe el proceso de cuantizacion y edicion: los pesos GSQ-RCO de AtomicChat se editaron fusionando un adaptador LoRA de rango uno a escala 2.0, aplicando 82 de los 122 pares de tensores del adaptador en los 40 bloques del modelo. Esos 82 pares cubren 40 proyecciones `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`. La fusion se realizo en aritmetica FP32 y las filas editadas se reconvirtieron a Q5_K; los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales.

Los shards 1 a 3 son identicos a los del modelo base y los shards 4 a 7 contienen las ediciones. La cuantizacion emplea tablas Engram (una tabla de embeddings adicional) con distintos niveles segun el build. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. Tampoco se documenta el entrenamiento del adaptador de abliteracion mas alla de su naturaleza de rango uno y su aplicacion sobre proyecciones de atencion y de la FFN.

## Capacidades

- Generacion de texto en un pipeline `text-generation` con llama.cpp o Atomic Chat.
- Comportamiento "uncensored": la edicion por direccion de rechazo reduce los rechazos del modelo base, aunque no los elimina necesariamente.
- Posible soporte multimodal: la model card menciona un "vision projector" opcional y la guia de Atomic Chat habla de ejecutar el modelo "con texto e imagenes". No se detallan las capacidades de vision.
- Posible decodificacion especulativa: se menciona un "DSpark draft model" opcional, no incluido en los tamanos de descarga.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso y modo thinking: no disponible.
- Capacidades multilingues: no disponibles. La unica prueba de generacion reportada (con IQ2_XXS) indica que el modelo respondio en ingles a un prompt inicial en ruso, lo que sugiere un comportamiento multilingue deficiente o no verificado.

## Casos de uso

- Ejecucion local en servidor con GPU de 80 GB: cargar uno de los builds IQ2 con llama-server en una A100 80 GB usando offload de CPU, como hizo AtomicChat en su prueba. Es el escenario validado por el autor.
- Experimentacion con tecnicas de abliteracion: comparar el comportamiento del modelo editado frente al base DeepSeek-V4.1-Flash-1214 para estudiar el efecto de la direccion de rechazo en proyecciones de atencion y FFN.
- Investigacion sobre cuantizacion extrema: los builds IQ1_M e IQ2_XXS permiten estudiar la degradacion de calidad en modelos grandes cuantizados a 1-2 bits con tablas Engram.
- Despliegue en entornos sin censura corporativa: casos donde se necesita un asistente local con menos rechazos, por ejemplo generacion creativa o analisis de contenido sensible, asumiendo el riesgo de respuestas inapropiadas.
- Integracion con Atomic Chat: uso como backend local en la aplicacion Atomic Chat, que segun la model card es la via recomendada para ejecutarlo.
- Evaluacion de pipelines de inferencia: probar llama.cpp con `--jinja` y contexto de 8192 tokens para validar compatibilidad de shards, checksums SHA-256 y carga de tablas Engram IQ4_NL frente a Q2_K/Q3_K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica prueba reportada es cualitativa: con el build IQ2_XXS y Atomic Engine atomic-v0.1.66-r7 (Linux CUDA 13, Maya DS4 1.2.16, una A100 80 GB con offload de CPU), el modelo identifico correctamente Paris pero respondio en ingles a un prompt inicial en ruso y se repitio. Los otros cinco builds no tienen prueba de generacion en esta revision.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. Los tamanos de descarga de los builds van de 222,88 GB (IQ2_XXS-Engram-Q3_K) a 303,70 GB (Q2_K-Fast), excluyendo el vision projector y el draft model opcionales. Con offload de CPU, AtomicChat ejecuto IQ2_XXS en una A100 80 GB.
- GPU recomendadas: A100 80 GB (unica configuracion reportada, con offload de CPU). Para los builds de 222-303 GB sin offload se requeriria un conjunto de GPUs de varios cientos de GB de VRAM, no documentado.
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090 tiene 24 GB).
- Opciones de despliegue: llama.cpp (`llama-server -m <shard-00001> -ngl 99 --jinja -c 8192`), Atomic Chat y Atomic Engine atomic-v0.1.66-r7 con Maya DS4 1.2.16. Maya DS4 en esa version solo soporta tablas Engram IQ4_NL; para los builds con tabla Q2_K o Q3_K hay que usar llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO (este) | No disponible | No disponible | MIT | GGUF, 6 builds, 7 shards | Edicion LoRA rango uno, 222-304 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | No disponible en esta ficha | Modelo base | Sin edicion de rechazo |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | No disponible | No disponible | No disponible en esta ficha | GGUF | Version sin editar; la model card sugiere usarla para una descarga menor |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | No disponible | No disponible | No disponible en esta ficha | GGUF | Version anterior de la serie uncensored |

No hay datos de parametros, contexto ni rendimiento para ninguno de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion "uncensored" reduce los rechazos pero no garantiza ausencia de contenido inapropiado; en produccion requiere filtros externos y revision de politicas.
- La unica prueba de generacion reportada muestra dos fallos claros: cambio de idioma no solicitado (ruso a ingles) y repeticion. La calidad del build IQ2_XXS esta por tanto poco validada.
- Los otros cinco builds no tienen prueba de generacion en esta revision; los resultados publicados anteriormente aplican solo a pesos anteriores.
- Los builds con tabla Engram Q2_K o Q3_K no funcionan con Maya DS4 en la version indicada; hay que usar llama.cpp.
- El repositorio ocupa 902,1 GB y cada build requiere descargar siete shards; el almacenamiento y el ancho de banda son un cuello de botella real.
- La model card advierte de no cargar el LoRA independiente de nuevo: la edicion ya esta integrada en los seis builds.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- La licencia MIT se hereda del modelo base; conviene verificar las condiciones del modelo base DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- El autor de esta ficha (JaayTee) no es el creador de los pesos GSQ-RCO (AtomicChat); el repo tiene 0 descargas y 0 likes, sin validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JaayTee/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos GSQ-RCO de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Version anterior: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Guia de ejecucion de Atomic Chat: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Atomic Engine (release atomic-v0.1.66-r7): https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- API uncensored de AIMLAPI: https://aimlapi.com/uncensored-ai-api
