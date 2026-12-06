# midagedev/Amazon-Ergo-GGUF

## Resumen
Amazon Ergo es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Amazon-FMR, con 1,105 billones de parametros totales (1.105.550.933.760). Esta ficha describe la cuantizacion no oficial publicada por midagedev bajo el identificador `midagedev/Amazon-Ergo-GGUF`, generada con la herramienta bloomery y disenada para ejecutarse en una unica estacion de trabajo con una GPU de 32 GB, unos 256 GB de RAM y una unidad NVMe para los expertos que no caben en memoria.

El problema que resuelve esta publicacion es el de hacer viable la inferencia de un modelo de mas de un billon de parametros en hardware de gama alta pero no de centro de datos, mediante una receta de cuantizacion mixta que mantiene las capas de atencion, el bloque denso, los expertos compartidos y el embedding en Q8_0, mientras comprime los stacks de expertos enrutados a Q3_K, IQ2_XXS e IQ1_S. El repositorio ocupa 336,04 GB repartidos en 13 shards.

Es relevante porque demuestra una estrategia de cuantizacion por capas guiada por una matriz de importancia y con verificacion de calidad mediante divergencia KL frente al original en MXFP4, ademas de documentar el rendimiento real de un motor que pagina expertos entre VRAM, RAM y disco. La licencia es la propia de Amazon (amazon-ergo-open-weight-license), no una licencia permisiva estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, segun los tags del repositorio |
| Parametros totales | 1.105.550.933.760 (1,105 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | 98.304 tokens (contexto por defecto del servidor bloomery, segun la model card) |
| Tipos de cuantizacion | Mixta: Q3_K, IQ2_XXS, IQ1_S en expertos enrutados; Q8_0 en atencion, bloque denso, expertos compartidos, cabeza y embedding; F32 en normas y tensores pequenos |
| Idiomas soportados | no disponible (la model card menciona evaluaciones en ingles, coreano y codigo) |
| Licencia | amazon-ergo-open-weight-license (incluye Acceptable Use Policy) |
| Formato de pesos | GGUF (13 shards, 336.043.776.352 bytes) |

## Arquitectura y entrenamiento
La informacion disponible confirma que el modelo base Amazon-FMR/Ergo es un MoE, con 16.128 expertos enrutados repartidos por capas y una cabeza de atencion mas un bloque denso con expertos compartidos. La model card de la cuantizacion no detalla el numero de capas total, el numero de expertos activos por token ni la composicion del dataset de entrenamiento original, por lo que esos datos figuran como no disponibles.

La innovacion tecnica documentada se refiere al proceso de cuantizacion, no al entrenamiento. `bloomery-quantize` leyo el GGUF original en MXFP4 y escribio los stacks IQ en la GPU y los stacks Q3_K en el host, en 36 minutos sobre una RTX 5090 y un Threadripper PRO de 32 nucleos. Se uso una matriz de importancia (`imatrix.gguf`, 6 fragmentos de 2.048 tokens) recogida por el motor de bloomery sobre los propios pasos de decodificacion de Ergo. Un verificador independiente releyo las cabeceras de cada shard y comprobo 2.001 bloques de cada uno de diez stacks, sin encontrar escalas no finitas ni escalas cero inexplicables. No se documenta RLHF, DPO ni datos de entrenamiento del modelo base.

## Capacidades
- Generacion de texto conversacional en varios idiomas, con evaluacion documentada en ingles y coreano.
- Generacion de codigo, con la mejor fidelidad de la receta de cuantizacion en la prueba de codigo (KL media 0,10 y concordancia top-1 de 33/34).
- Razonamiento autoregresivo con contexto largo, hasta 98.304 tokens en la configuracion por defecto del servidor bloomery.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Modo de pensamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia de un modelo de mas de un billon de parametros en una estacion de trabajo unica: la receta mixta y el motor bloomery permiten ejecutar Ergo con una GPU de 32 GB, 251 GiB de RAM y NVMe, colocando 474 de los 16.128 expertos enrutados en la tarjeta y paginando el resto.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse en local y mantener una KL media de 0,10 frente al original en la prueba de codigo, es adecuado para asistencia de programacion sin enviar datos a la nube.
- Procesamiento de documentos largos: con contexto de hasta 98.304 tokens, puede abordar resumenes y extraccion de informacion sobre textos extensos, aunque a mayor contexto menos expertos caben en la tarjeta y el rendimiento cae.
- Experimentacion en investigacion sobre cuantizacion: el repositorio incluye la regla de cuantizacion (`ergo-mixed.rules`) y la matriz de importancia, lo que permite reproducir y comparar recetas alternativas.
- Evaluacion comparativa de motores de inferencia: la model card publica latencias y throughput medidos con bloomery, utiles como referencia para comparar con otras implementaciones.
- Despliegue de servicio conversacional interno: el modelo se ha probado con el servidor bloomery (`bloomery-serve`), lo que permite montar un endpoint compatible en una maquina dedicada.
- Analisis multilingue con matices: util para ingles y coreano, con la advertencia de que el coreano presenta mayor deriva (KL media 0,85) por la mitad IQ1_S de las capas 31 a 63.

## Benchmarks y rendimiento
La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Si publica una evaluacion de calidad de la cuantizacion mediante divergencia KL frente al original en MXFP4, forzando al profesor sobre las 32 fichas de respuesta del original, una prompt por idioma:

| Prompt | KL media | KL mediana | Concordancia top-1 |
|---|---|---|---|
| Ingles (59 ids de prompt) | 0,30 | 0,006 | 30 / 34 |
| Coreano (65 ids de prompt) | 0,85 | 0,29 | 28 / 34 |
| Codigo (62 ids de prompt) | 0,10 | 0,000 | 33 / 34 |

El autor advierte que son tres prompts, no un benchmark.

Rendimiento medido en una RTX 5090 (32 GB), Threadripper PRO 5975WX (32 nucleos, AVX2), 8 x DDR4-3600 (251 GiB) y NVMe, con decodificacion greedy y 128 tokens generados:

| Prompt | Procesamiento de prompt | Generacion |
|---|---|---|
| 512 tokens | 29,9 / 29,4 tok/s | 6,66 / 6,30 tok/s |
| 4.096 tokens (ids sinteticos) | 32,7 tok/s | 7,03 tok/s |
| 4.096 tokens (texto en ingles) | 26,0 tok/s | 7,15 tok/s |

La generacion esta limitada por el ancho de banda de RAM: cada token lee unos 9,5 GB de expertos desde memoria.

## Requisitos de hardware
- VRAM: 32 GB en GPU para el plan de colocacion documentado; a contexto 2.048 se colocan 474 expertos en la tarjeta, y a contexto 98.304 solo 4.
- RAM: 251 GiB en la maquina de referencia, con 243,0 GB de expertos en RAM y 61,0 GB leidos desde NVMe a traves de la cache de paginas.
- Almacenamiento: unidad NVMe para los shards (336,04 GB de pesos) y para la paginacion de expertos.
- GPU recomendadas: RTX 5090 (32 GB) es la unica configuracion medida. No hay datos para A100, H100 u otras tarjetas.
- GPU de consumo: si cabe en una GPU de consumo de 32 GB, pero solo con el resto de expertos en RAM y disco; no cabe integramente en VRAM.
- Opciones de despliegue: bloomery 0.4.4 o posterior (`bloomery-serve`). La model card indica que el archivo solo se ha probado con bloomery; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 6,30 a 7,15 tok/s de generacion y 26,0 a 32,7 tok/s de procesamiento de prompt en la configuracion medida.

## Comparativa con modelos similares
No se dispone de datos de otros modelos comparables en la informacion proporcionada. La unica referencia directa es el original en MXFP4 (`ggml-org/Ergo-GGUF`), frente al cual se midio la divergencia KL, pero no se detallan sus especificaciones de despliegue ni su rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| midagedev/Amazon-Ergo-GGUF | 1,105 billones | 98.304 | amazon-ergo-open-weight-license | GGUF mixto | Cuantizacion no oficial, solo probada con bloomery |
| Amazon-FMR/Ergo | no disponible | no disponible | amazon-ergo-open-weight-license | safetensors / MXFP4 | Modelo base original |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Es una cuantizacion no oficial: no es un lanzamiento de Amazon, y la licencia aplicable es la de Amazon, incluida su Acceptable Use Policy.
- La licencia amazon-ergo-open-weight-license no es una licencia permisiva estandar; hay que revisar `LICENSE.md` antes de cualquier uso comercial.
- Solo se ha probado con bloomery 0.4.4 o posterior; no hay garantias de funcionamiento con otros motores de inferencia.
- La receta de 1,8 bpw (269,6 GB, con IQ2_XXS en lugar de la banda Q3_K) se probo y se descarto porque el modelo repetia su prompt de sistema en lugar de responder.
- El coreano presenta una deriva mayor que el ingles y el codigo (KL media 0,85 frente a 0,30 y 0,10), atribuida sobre todo a la mitad IQ1_S de las capas 31 a 63.
- La evaluacion de calidad se basa en tres prompts, no en un benchmark; no hay datos de MMLU, HumanEval ni GSM8K.
- El rendimiento depende fuertemente del ancho de banda de RAM y del almacenamiento NVMe; cada token lee unos 9,5 GB de expertos.
- A contexto largo el numero de expertos que caben en la GPU se reduce drasticamente (de 474 a 4), lo que afecta a la latencia.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados oficialmente ni parametros activos del MoE.
- El proceso de cuantizacion se realizo con asistencia de IA (Claude) bajo revision del mantenedor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/midagedev/Amazon-Ergo-GGUF
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Original en MXFP4: https://huggingface.co/ggml-org/Ergo-GGUF
- Herramienta bloomery: https://github.com/midagedev/bloomery
- Reglas de cuantizacion: https://github.com/midagedev/bloomery/blob/main/tools/quant-rules/ergo-mixed.rules
