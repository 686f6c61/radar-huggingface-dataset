# midagedev/Ling-3.3-flash-GGUF

## Resumen

Ling-3.3-flash-GGUF es una requantización de los pesos de inclusionAI/Ling-3.3-flash realizada por midagedev, publicada en formato GGUF y dividida en 12 shards que suman 183,2 GB. El modelo base es un transformer de tipo mixture-of-experts (MoE) de 560.000 millones de parámetros totales, de los que aproximadamente 25.000 millones se activan por token, y está orientado a generación de texto y llamadas a herramientas, con soporte de razonamiento previo a la respuesta (etiquetas `think`) y de decodificación especulativa mediante un modelo borrador llamado dspark.

La motivación de esta ficha es permitir ejecutar un MoE de 560B en una sola tarjeta de 32 GB (el autor lo probó en una RTX 5090 con 256 GB de RAM) manteniendo los expertos en memoria del sistema: los pesos de los expertos de gate y up se cuantizan a IQ2_XXS y los de down a Q3_K, mientras que las matrices de atención latente y la salida se dejan en Q8_0, el tronco en Q4_K y el router, el indexer y las normas en F32. El contexto por defecto es de 262.144 posiciones con caché de atención en 4 bits.

Es relevante ahora porque muestra el estado actual de la cuantización extrema para modelos de este tamaño (dos bits en los expertos) y porque depende de un runtime específico, bloomery 0.4.17 o superior: llama.cpp `main` no abre este archivo, y solo una fork (XylolabsInc/llama.cpp en el commit `360f8500`) lo hace. El autor no reporta ninguna medición de calidad frente a los pesos FP8 originales, así que es un artefacto experimental más que un modelo de producción listo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE), con capas de atención latente y estado continuo en el resto de capas |
| Parametros totales | 564.013.730.368 (metadatos del Hub); 560B según la model card |
| Parametros activos | ~25B por token |
| Longitud de contexto | 262.144 posiciones por defecto (bloomery); caché de atención en 4 bits; a partir de 8.192 posiciones la caché ocupa espacio reservado a los expertos en la GPU |
| Tipos de cuantizacion | Mixed-precision: experts gate/up IQ2_XXS, experts down Q3_K, salida y matrices de atención latente Q8_0, resto del tronco Q4_K, router/indexer/normas F32; borrador dspark en Q4_K_M |
| Idiomas soportados | en, zh |
| Licencia | mit (pesos de inclusionAI; aquí requantizados y convertidos a GGUF) |
| Formato de pesos | GGUF en 12 shards (`Ling-3.3-flash-IQ2_XXS-Q3_K-0000N-of-00012.gguf`) + borrador `dspark-Ling-3.3-flash-Q4_K_M.gguf` |
| Modelo base | inclusionAI/Ling-3.3-flash (FP8 original, escala por bloque 128x128) |
| Tamaño del repo | 187,1 GB (183,2 GB de shards + 3,89 GB de borrador) |
| Runtime compatible | bloomery >= 0.4.17; fork XylolabsInc/llama.cpp en `360f8500` |
| Matriz de importancia | ~270.000 tokens de texto en el formato de chat del propio modelo |

## Arquitectura y entrenamiento

El modelo base de inclusionAI es un mixture-of-experts con 560B de parámetros totales y unos 25B activos por token. La model card de esta cuantización menciona "capas de atención" con "matrices de atención latente", además de router, indexer y normas, y describe un "estado continuo" en las capas que no son de atención, lo que apunta a un diseño híbrido con mecanismos de atención eficiente y estado recurrente; la ficha no detalla cuántas capas hay de cada tipo. Los pesos originales se almacenan en FP8 con una escala cada bloque de 128x128, y esta distribución es una requantización de esos pesos, no un reentrenamiento: la matriz de importancia se construyó con aproximadamente 270.000 tokens de texto en el formato de chat del modelo.

No hay información sobre datos de entrenamiento (número de tokens, composición del corpus, mezcla multilingüe), ni sobre fases de ajuste (SFT, RLHF, DPO) o razonamiento. Tampoco se documenta ningún experimento de comparación de calidad entre los pesos originales y esta cuantización. Lo que sí se documenta es el mecanismo de inferencia: el modelo razona antes de responder salvo que se desactive (`chat_template_kwargs` con `{"enable_thinking": false}` o `reasoning_effort: none`) y admite decodificación especulativa con el borrador dspark convertido a GGUF desde `inclusionAI/Ling-3.3-flash-dspark` en la revisión `5f452e19…`; el archivo de la rama `main` (25-12-2026) tiene páginas de ceros y bloomery rechaza explícitamente un borrador construido a partir de él.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento previo a la respuesta (etiquetas `think`) activado por defecto y desactivable por petición.
- Llamadas a herramientas (tool calling): entrada de texto, salida de texto y de llamadas a herramientas.
- Uso conversacional multiturno, con contexto configurable de hasta 262.144 posiciones en bloomery.
- Decodificación especulativa mediante el modelo borrador dspark (desactivada automáticamente con `--parallel 2` o más).
- Atención con caché en 4 bits y estado continuo en las capas no atencionales para limitar el coste de memoria a contextos largos.
- Gestión de espacio de GPU para los expertos: la caché crece a partir de 8.192 posiciones a costa de los expertos y se libera al abrir una conversación nueva.
- No soportado en bloomery 0.4.17: entrada de imágenes o vídeo (la torre de visión no se lee) y el nodo Spark.

## Casos de uso

- Chat de razonamiento autohospedado: el modelo permite conversaciones con etiquetas `think` activas para tareas que requieren planificación antes de responder, hasta 262.144 posiciones de contexto en bloomery, sin salir de la máquina local.
- Asistente de código con tool calling: al emitir llamadas a herramientas, puede conectarse a herramientas de edición o ejecución en un pipeline de desarrollo, aunque la cuantización a ~2 bits en los expertos exige validar la calidad en el propio código antes de automatizar merges.
- Atención al cliente bilingüe en inglés y chino: el modelo soporta esos dos idiomas y mantiene contexto largo, lo que sirve para conversaciones de soporte con historial extenso y memoria de conversación por sesión.
- Procesamiento de documentos largos en chino o inglés: con 262.144 posiciones y caché en 4 bits, se pueden resumir o extraer información de documentos largos sin trocear agresivamente.
- Servidor de desarrollo con GPU de 32 GB: es un caso de uso de investigación más que de producción; sirve para probar el patrón de ejecución con expertos en RAM del sistema antes de invertir en hardware mayor.
- Evaluación de cuantizaciones extremas: comparar las respuestas de esta build IQ2_XXS/Q3_K frente a los pesos FP8 de inclusionAI permite medir el impacto real de los ~2 bits por peso en tareas propias; el autor advierte explícitamente de que esa medición no está hecha.
- Orquestación de agentes con pasos múltiples: el modelo combina razonamiento y tool calling sobre una ventana amplia, útil para prototipos de agentes locales en entornos con una sola tarjeta NVIDIA de 32 GB y RAM abundante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no ha medido la calidad frente a los pesos originales y no ofrece cifras de velocidad; las mediciones de rendimiento se publican, según la model card, junto con la versión 0.4.17 de bloomery.

## Requisitos de hardware

- VRAM: tarjeta NVIDIA de 32 GB como mínimo según el autor (probado en una RTX 5090); el resto de expertos vive en la memoria del sistema.
- Memoria del sistema: 256 GB de RAM en la configuración probada; el autor indica que no lo ha ejecutado en máquinas más pequeñas.
- Almacenamiento: SSD recomendado para los 12 shards (183,2 GB) y el borrador (3,89 GB); el repo ocupa 187,1 GB.
- No cabe en GPU de consumo de 16 GB o 24 GB: la casa exige 32 GB de VRAM más el conjunto de expertos en RAM del sistema.
- Despliegue: bloomery 0.4.17 o superior (`bloomery-serve --model ling-3.3-flash`) o la fork XylolabsInc/llama.cpp en `360f8500`. llama.cpp `main` no abre el archivo. Tras la primera descarga se puede servir una carpeta local con `bloomery-serve --model ling33 -m Ling-3.3-flash/Ling-3.3-flash-IQ2_XXS-Q3_K-00001-of-00012.gguf`.
- El borrador dspark debe estar en la misma carpeta que el primer shard para que se use automáticamente; `--draft-model PATH` permite señalar otra ruta y `BLOOMERY_DRAFT=off` desactiva la decodificación especulativa.
- Latencia y throughput: no disponibles (no se publican cifras en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|---|
| midagedev/Ling-3.3-flash-GGUF | 560B (564.013.730.368 según metadatos) | ~25B | 262.144 | GGUF mixto IQ2_XXS/Q3_K/Q4_K/Q8_0/F32 | MIT | bloomery >= 0.4.17, fork de llama.cpp |
| inclusionAI/Ling-3.3-flash | 560B | ~25B | no disponible | FP8 (escala por bloque 128x128) | MIT | no disponible |
| inclusionAI/Ling-3.3-flash-dspark | no disponible | no disponible | no disponible | no disponible (borrador) | no disponible | bloomery (conversión a GGUF Q4_K_M, 3,89 GB) |
| midagedev/Ling-3.3-flash-GGUF (draft Q4_K_M) | no disponible | no disponible | no disponible | GGUF Q4_K_M | MIT | bloomery |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Calidad no medida: el autor no ha comparado esta cuantización con los pesos FP8 originales y advierte de que responderá peor; recomienda probarla en el propio caso de uso antes de confiar en ella.
- Compresión agresiva: los pesos de los expertos de gate y up están en IQ2_XXS, en torno a dos bits por peso, lo que previsiblemente afecta a precisión en tareas exigentes.
- Dependencia de runtime: no funciona con llama.cpp `main`; requiere bloomery 0.4.17 o superior, o la fork XylolabsInc/llama.cpp en `360f8500`. Versiones anteriores de bloomery no abren directamente el archivo.
- Requisitos severos: 32 GB de VRAM más sistema de memoria con los expertos; el autor solo lo probó con 256 GB de RAM y una RTX 5090.
- Borrador inestable: el archivo de `inclusionAI/Ling-3.3-flash-dspark` en `main` (25-12-2026) contiene páginas de ceros y bloomery rechaza explícitamente un borrador derivado de él; hay que usar la revisión `5f452e19…`.
- Multilingüismo restringido a inglés y chino; no hay soporte documentado de castellano.
- Sin visión: la torre de visión no se lee en bloomery 0.4.17; no hay entrada de imágenes ni vídeo.
- Con `--parallel 2` o superior se desactiva el borrador dspark.
- Contexto largo con coste de memoria: a partir de 8.192 posiciones la caché consume el espacio reservado a los expertos en la GPU; solo se recupera al iniciar una conversación nueva.
- Licencia: los pesos son de inclusionAI con licencia MIT según su model card; los cambios aquí son la cuantización a GGUF y la conversión del borrador. Aun así, conviene verificar la model card del modelo base para condiciones de uso comercial y atribución.
- Sesgos: no hay información proporcionada sobre sesgos del modelo base ni de la cuantización.

## Enlaces

- Repo GGUF: https://huggingface.co/midagedev/Ling-3.3-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Modelo borrador: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Runtime bloomery: https://github.com/midagedev/bloomery
- Fork de llama.cpp compatible: https://github.com/XylolabsInc/llama.cpp
