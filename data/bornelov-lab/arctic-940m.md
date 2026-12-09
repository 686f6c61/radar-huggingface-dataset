# Bornelov-lab/ARCTIC-940M

## Resumen

ARCTIC-940M es un modelo de lenguaje de codones para secuencias codificantes (CDS) eucariotas, desarrollado por el grupo Bornelov-lab. A diferencia de los modelos de lenguaje convencionales, opera sobre un vocabulario de 64 codones (mas tokens especiales como `SSS` para marcar sitios de splicing), lo que permite modelar directamente el uso de codones y la estructura de las secuencias codificantes sin traduccion intermedia a aminoacidos. Se entrena mediante prediccion enmascarada de codones sobre aproximadamente 34 millones de CDS de RefSeq.

El modelo emplea una arquitectura ModernBERT (encoder transformer) con 34 capas, tamano oculto de 1.536, feed-forward de 3.936 y 24 cabezas de atencion, sumando 940 millones de parametros. Acepta entradas de hasta 2.046 codones, lo que cubre la practica totalidad de las CDS eucariotas tipicas. Su relevancia actual reside en que ofrece representaciones contextualizadas especificas para genomica de codones, una capa de modelado que los modelos de proteinas o de ADN de proposito general no capturan de forma nativa.

La licencia Apache 2.0 y el formato safetensors facilitan su integracion en pipelines de investigacion. El proyecto incluye codigo de inferencia y notebooks de ejemplo en un repositorio GitHub publico, aunque el paper asociado esta aun en preparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 940.099.654 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 2.046 codones |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias genomicas, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura: 34 capas, hidden size 1.536, feed-forward 3.936, 24 cabezas de atencion. Vocabulario de 64 codones mas los tokens `SSS`, `[PAD]`, `[UNK]`, `[CLS]`, `[SEP]` y `[MASK]`. Tamano del repositorio: 3,8 GB.

## Arquitectura y entrenamiento

ARCTIC-940M se basa en el encoder ModernBERT (paper arXiv:2412.13663), una evolucion del transformer encoder que incorpora mejoras de eficiencia como atencion con rotaciones posicionales y capas optimizadas para contextos largos. El modelo procesa secuencias de codones en lugar de tokens de texto: cada triplete de nucleotidos se mapea a uno de los 64 codones del vocabulario, y los sitios de splicing se marcan con el token `SSS`. La salida es una representacion contextualizada por codon, agregable en un vector por secuencia para tareas posteriores.

El preentrenamiento se realizo mediante prediccion enmascarada de codones (masked codon modeling, analogo al masked language modeling) sobre aproximadamente 34 millones de CDS de RefSeq. La model card no detalla la composicion exacta del dataset, el numero total de tokens procesados ni si se aplicaron fases de ajuste fino supervisado o preferencias (RLHF/DPO). Tampoco se especifican innovaciones adicionales como decodificacion especulativa; el modelo esta orientado a generacion de embeddings y probing, no a generacion autoregresiva.

## Capacidades

- Generacion de embeddings contextualizados por secuencia CDS, un vector por secuencia, a partir de ficheros CSV o FASTA.
- Modelado del uso de codones en eucariotas, incluyendo patrones de sesgo de codones.
- Representacion explicita de sitios de splicing mediante el token `SSS`.
- Soporte de tareas de probing: clasificacion, regresion y prediccion sobre representaciones internas.
- Procesamiento de secuencias de hasta 2.046 codones, suficiente para la mayoria de CDS eucariotas.
- Inferencia en CPU o GPU (parametro `device` configurable en la API de carga).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un encoder, no un modelo generativo de instrucciones.
- No dispone de capacidades multilingues en el sentido de lenguaje natural; su "lenguaje" es la secuencia de codones.

## Casos de uso

- Prediccion de expresion proteica a partir de CDS: usar los embeddings por secuencia como features en un modelo supervisado que estime niveles de expresion, aprovechando que el sesgo de codones influye en la traduccion.
- Analisis de optimizacion de codones para produccion recombinante: comparar variantes sinonimas de una misma proteina y seleccionar las que el modelo situa en regiones del espacio latente asociadas a alta eficiencia traduccional.
- Deteccion de sitios de splicing y caracterizacion de fronteras exon-intron: el token `SSS` permite al modelo aprender contexto alrededor de las uniones, util para validar anotaciones o priorizar variantes cerca de sitios de splicing.
- Clasificacion funcional de CDS: entrenar cabezas de clasificacion sobre los embeddings para predecir familias genicas, localizacion subcelular o categorias funcionales.
- Estudio de sesgo de codones entre especies: generar embeddings de CDS de distintos organismos eucariotas y analizar agrupamientos que reflejen diferencias en uso de codones y presion selectiva.
- Priorizacion de variantes sinonimas: evaluar como cambia el embedding de una CDS al introducir mutaciones sinonimas y detectar las que alteran la representacion contextual, candidatas a tener efecto funcional.
- Filtrado y control de calidad de anotaciones genomicas: detectar CDS anomalas o mal anotadas comparando su representacion con la distribucion de secuencias de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el paper esta en preparacion y no incluye tablas comparativas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,8 GB solo para pesos, mas memoria de activaciones segun el tamano de lote y la longitud de secuencia.
- En fp16/bf16: alrededor de 1,9 GB para pesos, holgadamente dentro de GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para lotes pequenos; RTX 3060, RTX 4090, A100 o H100 para mayor throughput. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 8 GB o mas.
- Opciones de despliegue: el repositorio oficial proporciona scripts de inferencia (`inference/embed.py`) y utilidades de carga (`arctic.utils.load_model_and_tokenizer`). No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI; al ser un encoder, el despliegue tipico es via PyTorch/Transformers o el codigo propio del proyecto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de una comparativa publicada con otros modelos de lenguaje de codones o de ADN en la informacion proporcionada. La model card no menciona alternativas directas ni resultados frente a modelos como DNABERT, Nucleotide Transformer o modelos de proteinas. Comparativa: no disponible.

## Limitaciones y advertencias

- Modelo especializado en CDS eucariotas; no debe esperarse un comportamiento correcto sobre secuencias no codificantes, procariotas o regiones intergenicas sin validacion previa.
- No es un modelo generativo de instrucciones ni soporta chat, tool calling o razonamiento multi-paso; su uso previsto es la extraccion de representaciones y el probing.
- La composicion exacta del dataset de entrenamiento (34 millones de CDS de RefSeq) no se detalla, lo que limita el analisis de posibles sesgos taxonomicos hacia organismos sobrerrepresentados en RefSeq.
- Riesgo de sobreajuste a las anotaciones de RefSeq: CDS mal anotadas o variantes raras pueden representarse de forma poco fiable.
- El paper esta en preparacion; no hay evaluacion por pares ni benchmarks publicos que permitan calibrar su rendimiento frente a alternativas.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de documentacion sobre limitaciones aconseja validacion exhaustiva antes de uso en produccion.
- No se documentan tipos de cuantizacion soportados; la cuantizacion a 8 o 4 bits requeriria conversion manual y validacion.
- El token `SSS` debe insertarse correctamente para marcar sitios de splicing; un formateo incorrecto de la entrada degradara las representaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bornelov-lab/ARCTIC-940M
- Repositorio GitHub (codigo, documentacion y notebooks): https://github.com/Bornelov-lab/ARCTIC
- Notebooks de ejemplo: https://github.com/Bornelov-lab/ARCTIC/tree/main/examples
- Paper de la arquitectura ModernBERT: https://arxiv.org/abs/2412.13663
