# levan20022/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-GGUF es una cuantizacion GGUF en formato IQ2_XXS del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario levan20022 a partir del trabajo de cuantizacion y edicion de AtomicChat. El modelo base es un transformer de aproximadamente 748.500 millones de parametros (748,49 B segun los metadatos del Hub), lo que lo situa en la categoria de modelos frontera de gran escala. Esta variante concreta incorpora una edicion de tipo "abliteration" orientada a eliminar la direccion de rechazo (refusal direction), de modo que el modelo responde sin las negativas tipicas del modelo original.

La ficha corresponde a la build IQ2_XXS, una de las seis variantes GGUF publicadas en el repositorio de AtomicChat, que ocupa 248,99 GB repartidos en siete shards y emplea una tabla Engram cuantizada en IQ4_NL. La cuantizacion a ~2 bits por parametro reduce drasticamente el espacio necesario frente a los pesos originales, pero sigue exigiendo hardware de servidor o configuraciones multi-GPU para su ejecucion. El modelo esta publicado bajo licencia MIT, igual que el modelo base, y se distribuye exclusivamente en formato GGUF para su uso con llama.cpp o Atomic Chat.

El interes de esta ficha radica en documentar una variante no oficial (comunidad, no DeepSeek) de un modelo de escala frontera, con edicion de pesos verificada mediante checksums, pero con pruebas de generacion muy limitadas: solo se ha validado la build IQ2_XXS en un A100 80 GB con offload a CPU, y el propio autor reporta respuestas en ingles ante un prompt en ruso y repeticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base DeepSeek-V4.1-Flash-1214; detalles de atencion y MoE no disponibles) |
| Parametros totales | 748.494.643.824 (~748,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | IQ2_XXS (esta build); el repositorio incluye tambien IQ1_M, IQ2_XS, IQ2_XS-Engram-Q2_K, IQ2_XXS-Engram-Q3_K y Q2_K-Fast |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards, 248,99 GB para IQ2_XXS) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1214 en la informacion proporcionada: no se especifican el tipo de atencion, la configuracion MoE, el numero de capas ni la longitud de contexto nativa. Los metadatos de la edicion de AtomicChat mencionan 40 bloques, 40 tensores `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`, lo que confirma una arquitectura con bloques repetidos y componentes denominados "engram" (tablas de memoria o embeddings extendidos) y "shexp" (expertos compartidos), coherente con un diseno MoE, aunque el numero exacto de expertos y parametros activos no se indica.

El proceso de edicion consiste en fusionar un adaptador de rango uno (LoRA) de 122 pares de tensores sobre los pesos GSQ-RCO de AtomicChat con escala 2.0. Se aplicaron 82 de los 122 pares en los 40 bloques: 40 `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`. La fusion se realizo en aritmetica FP32 y las filas editadas se reconvirtieron a Q5_K; los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales. Los shards 1-3 son identicos a los del modelo base y los shards 4-7 contienen las ediciones. No hay informacion sobre datos de entrenamiento, tokens vistos, RLHF, DPO ni innovaciones tecnicas del modelo base.

## Capacidades

- Generacion de texto conversacional en formato chat (etiqueta `conversational`, `text-generation`).
- Razonamiento y respuesta a preguntas generales: la unica prueba publicada verifica que identifica correctamente Paris como respuesta a una pregunta factual.
- Capacidad multimodal declarada en la model card ("Run DeepSeek V4.1 Flash 1214 locally with text and images"), mediante un proyector de vision opcional que no esta incluido en el tamano de los shards.
- Decodificacion especulativa mediante un modelo borrador opcional DSpark, tambien excluido del tamano de los shards.
- Comportamiento "uncensored": la edicion de direccion de rechazo busca eliminar las negativas del modelo original; no se documenta su alcance exacto ni su efecto sobre la calidad.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la unica prueba reportada muestra una respuesta en ingles ante un prompt en ruso, lo que sugiere un comportamiento multilingue deficiente o inestable en esta cuantizacion.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre edicion de pesos y abliteration: el repositorio documenta el merge tensor a tensor con checksums SHA-256, lo que permite reproducir y auditar la edicion de la direccion de rechazo sobre un modelo de 748 B; es adecuado como caso de estudio de tecnicas de edicion de modelos grandes.
- Evaluacion de cuantizacion extrema (~2 bits): la build IQ2_XXS permite medir la degradacion de calidad de un modelo frontera comprimido a ~249 GB frente a los pesos originales, util para investigacion en metodos de cuantizacion (imatrix, tablas Engram en IQ4_NL).
- Despliegue local en servidor con llama.cpp: el ejemplo oficial (`llama-server -m ... -ngl 99 --jinja -c 8192`) permite servir el modelo en un nodo con GPU de 80 GB y offload a CPU, adecuado para entornos con un unico A100/H100 y RAM abundante.
- Generacion de texto sin filtros para analisis de contenido sensible: la variante uncensored esta pensada para tareas donde las negativas del modelo base resultan un obstaculo (investigacion de seguridad, red teaming, analisis de textos conflictivos), aunque no hay evaluaciones publicadas que respalden su calidad.
- Prototipado de pipelines conversacionales con contexto de 8K: el ejemplo de ejecucion fija `-c 8192`, por lo que es adecuado para chat multi-turno de longitud moderada en un entorno controlado.
- Integracion via API gestionada: la model card enlaza una API de aimlapi para la variante uncensored, util cuando no se dispone de hardware propio para los 249 GB de pesos.
- Comparacion de builds de cuantizacion: el repositorio ofrece seis builds con distintos esquemas (IQ1_M, IQ2_XS, Q2_K-Fast, etc.) y tablas Engram variables, lo que permite elegir el equilibrio entre tamano (222,88 GB a 303,70 GB) y fidelidad para experimentos comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada es cualitativa: en la build IQ2_XXS, ejecutada con Atomic Engine atomic-v0.1.66-r7 sobre un A100 80 GB con offload a CPU, el modelo identifico Paris correctamente pero respondio en ingles a un prompt inicial en ruso y se repitio. Las otras cinco builds no tienen prueba de generacion en esta revision.

## Requisitos de hardware

- VRAM estimada: los pesos IQ2_XXS ocupan 248,99 GB; con overhead de contexto (8K) y buffers de ejecucion, se necesitan aproximadamente 250-260 GB de memoria total entre VRAM y RAM.
- GPU recomendadas: el autor valido con una A100 80 GB con offload a CPU y librerias de compatibilidad CUDA 13; configuraciones realistas son 4x A100 80 GB, 4x H100 80 GB, 2x H200 141 GB o un nodo con GPU de 80 GB y ~200 GB de RAM para offload.
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090 24 GB, RTX 5090 32 GB) ni en configuraciones de 2-4 GPUs consumer; el modelo requiere infraestructura de servidor.
- Opciones de despliegue: llama.cpp (recomendado por el autor; `llama-server` con `-ngl 99 --jinja`), Atomic Chat / Atomic Engine (atomic-v0.1.66-r7 soporta tablas Engram IQ4_NL), y API gestionada via aimlapi. Las builds con tablas Engram Q2_K o Q3_K (IQ2_XS-Engram-Q2_K e IQ2_XXS-Engram-Q3_K) requieren llama.cpp, porque Maya DS4 en esa version solo soporta IQ4_NL.
- Latencia y throughput: no disponibles. El offload a CPU en un solo A100 implica rendimiento muy limitado; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 Uncensored GSQ-RCO IQ2_XXS (esta ficha) | ~748,5 B | no disponible | MIT | GGUF, 248,99 GB | Edicion uncensored, 7 shards, tabla Engram IQ4_NL |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | ~748,5 B (base) | no disponible | MIT | GGUF | Version sin edicion uncensored del mismo modelo base |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | MIT | GGUF | Version anterior (1017) de la variante uncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | ~748,5 B | no disponible | MIT | safetensors (presumible) | Modelo base oficial de DeepSeek, sin cuantizar ni editar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion uncensored elimina la direccion de rechazo, por lo que el modelo puede generar contenido que el modelo base rechazaria; no hay evaluaciones de seguridad ni de calidad tras la edicion.
- La unica prueba de generacion publicada muestra dos fallos claros: respuesta en ingles a un prompt en ruso y repeticiones. Las otras cinco builds no tienen prueba de generacion.
- La cuantizacion IQ2_XXS (~2 bits por parametro) implica una perdida de calidad significativa frente a los pesos originales; no se han medido benchmarks que cuantifiquen esa degradacion.
- El modelo requiere ~249 GB solo para los pesos, mas el proyector de vision y el modelo borrador DSpark opcionales; no es viable en hardware de consumo.
- La model card advierte de no cargar el LoRA independiente sobre estas builds, porque la edicion ya esta fusionada y volver a aplicarlo alteraria tambien los expertos enrutados.
- Las builds con tablas Engram Q2_K o Q3_K no funcionan con Maya DS4 en la version indicada; hay que usar llama.cpp.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual (levan20022) que replica el trabajo de AtomicChat; no es una publicacion oficial de DeepSeek.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto nativa del modelo base.
- La licencia MIT del modelo base se hereda, pero el uso comercial de una variante uncensored puede conllevar riesgos legales y de reputacion segun la jurisdiccion y el caso de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/levan20022/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-GGUF
- Repositorio de referencia de AtomicChat (GSQ-RCO): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Version anterior (1017) uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Atomic Engine (releases): https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- API gestionada: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
