# nativ-community/NemoChonk-Nano-95B-A7B-Preview-6bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-6bit es una conversion cuantizada en formato MLX del checkpoint multimodal NemoChonk-Nano-95B-A7B-Preview de Mistral, publicada por nativ-community. El modelo original acepta entrada de texto e imagen (pipeline image-text-to-text) y sigue la nomenclatura A7B, habitual en arquitecturas de mezcla de expertos con aproximadamente 95 000 millones de parametros totales y unos 7 000 millones activos por token, aunque el autor no publica el desglose de parametros en esta ficha. La conversion aplica cuantizacion afin de 6 bits con grupos de 64 a 248 proyecciones del modelo de lenguaje (atencion y feed-forward), mientras que los expertos enrutados conservan el formato MXFP4 original con grupos de 32.

La relevancia de esta version radica en que permite ejecutar en Apple silicon un modelo de 95B-A7B multimodal con un peso total de 57,31 GB para los tensores objetivo, mas 1,88 GB del archivo MTP incluido, gracias a la libreria MLX y a MLX-VLM. Incorpora un drafter de prediccion multi-token (MTP) que habilita decodificacion especulativa automatica, lo que reduce la latencia de generacion en Macs con memoria unificada amplia. Es, por tanto, una opcion practica para desarrolladores que quieran evaluar un modelo Mistral de gran escala con vision en hardware de consumo Apple sin recurrir a GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (nomenclatura A7B del modelo base; detalles de capas no disponibles) |
| Parametros totales | 95B segun el nombre del modelo base; no disponible el desglose verificado |
| Parametros activos | Aproximadamente 7B segun la nomenclatura A7B; no disponible el dato exacto |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits afin con grupos de 64 en 248 proyecciones del modelo de lenguaje; expertos enrutados en MXFP4 con grupos de 32; vision encoder, embeddings, output head, routers y normalizacion en precision nativa |
| Idiomas soportados | No disponibles |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other" en Hugging Face) |
| Formato de pesos | Safetensors para MLX (libreria mlx, pipeline mlx-vlm) |
| Tamano de los tensores | 57,31 GB (tensores objetivo) + 1,88 GB (MTP) |
| Tamano del repositorio | 59,2 GB |
| Pipeline | image-text-to-text |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

El modelo base es un modelo multimodal de Mistral que procesa texto e imagenes, etiquetado en Hugging Face con la familia mistral5 y el pipeline image-text-to-text. La nomenclatura 95B-A7B indica una arquitectura de mezcla de expertos con unos 95 000 millones de parametros totales y aproximadamente 7 000 millones activos por token, si bien la model card de esta conversion no detalla el numero de capas, cabezas de atencion, expertos por capa ni la longitud de contexto. Tampoco se publican en la informacion disponible los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica mas destacable de esta conversion es la preservacion selectiva de precision: solo se cuantizan a 6 bits las 248 proyecciones del modelo de lenguaje, mientras que los expertos enrutados (que concentran la mayor parte de los pesos) mantienen su MXFP4 original y el encoder de vision, los embeddings, la output head, los routers y las capas de normalizacion quedan en su precision nativa. Ademas, se incluye el archivo mtp-native.safetensors con el drafter de prediccion multi-token original de Mistral, que permite decodificacion especulativa automatica con MLX-VLM en Apple silicon sin codigo adicional, y puede desactivarse con la opcion --no-mtp para volver a decodificacion autorregresiva estandar.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo de razonamiento configurable (parametro --reasoning-effort, por ejemplo "low"), segun el ejemplo de la model card.
- Comprension de imagenes: el pipeline image-text-to-text y el encoder de vision preservado en precision nativa permiten responder preguntas visuales pasando una imagen con --image.
- Generacion de codigo y matematicas: no hay benchmarks publicados en la informacion disponible, pero el ejemplo de la model card plantea una consulta aritmetica ("What is 2 + 2?").
- Decodificacion especulativa mediante el drafter MTP incluido, que acelera la generacion en Apple silicon.
- Capacidades multilingues: no disponibles (idiomas no listados).
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Evaluacion local de un modelo multimodal de gran escala en Mac: gracias a la cuantizacion 6-bit y a MLX, un equipo Apple con memoria unificada suficiente puede cargar los 57,31 GB de tensores y probar tareas de texto e imagen sin GPU de centro de datos, usando el comando de MLX-VLM documentado.
- Preguntas y respuestas sobre imagenes en escritorio: el pipeline image-text-to-text con encoder de vision en precision nativa permite pasar una imagen con --image y obtener descripciones o respuestas visuales, adecuado para prototipos de asistencia visual local.
- Generacion de texto con razonamiento controlado: el parametro --reasoning-effort permite ajustar el esfuerzo de razonamiento (por ejemplo "low" con --max-tokens 160) para equilibrar calidad y latencia en tareas de preguntas cortas o clasificacion.
- Aceleracion de inferencia con decodificacion especulativa: el drafter MTP incluido en mtp-native.safetensors se activa automaticamente con la revision de MLX-VLM indicada, reduciendo la latencia en generacion autoregresiva sobre Apple silicon; util en aplicaciones interactivas donde importa el tiempo por token.
- Integracion en pipelines de investigacion con MLX: al estar en formato safetensors para MLX y con la libreria mlx-vlm, se puede usar en scripts de evaluacion y comparacion de cuantizaciones junto a la coleccion de formatos publicada por nativ-community.
- Despliegue de un asistente multimodal en entornos sin conexion: al ejecutarse localmente en Apple silicon, encaja en escenarios con requisitos de privacidad donde no se quiere enviar imagenes ni texto a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los tensores objetivo ocupan 57,31 GB y el archivo MTP anade 1,88 GB; la memoria en tiempo de ejecucion depende ademas de la longitud de contexto y de la configuracion de cache, segun la model card. En la practica se necesita un Mac con memoria unificada claramente superior a 60 GB.
- GPU recomendadas: el formato es MLX, disenado para Apple silicon; no se documentan GPU NVIDIA ni AMD en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada amplia (por ejemplo configuraciones de 64 GB o mas, aunque la model card no fija un minimo oficial); no hay datos para GPUs de consumo NVIDIA/AMD.
- Opciones de despliegue: MLX-VLM en la revision ff87dd13 del fork de Neywa-Labs (instalacion via pip desde git), con generacion mediante python -m mlx_vlm generate; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles; la model card solo indica que el MTP incluido acelera la decodificacion y que puede desactivarse con --no-mtp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-6bit (esta ficha) | 95B totales / ~7B activos (nomenclatura) | No disponible | MLX safetensors, 6-bit afin + MXFP4 | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 50 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos (nomenclatura) | No disponible | Pesos originales de Mistral | Mistral 5 Ecosystem Open-Weight License | Hugging Face (modelo base) |
| Otros formatos de cuantizacion de nativ-community para Mistral 5 | No disponible | No disponible | Coleccion de formatos de cuantizacion | Mistral 5 Ecosystem Open-Weight License | Hugging Face (coleccion enlazada) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la coleccion de cuantizaciones del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card remite a la del modelo base de Mistral para detalles y limitaciones.
- Riesgo de alucinacion: no se documenta en la informacion disponible; como modelo generativo de gran escala, debe tratarse con las precauciones habituales en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan publicados en esta ficha.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License es una licencia "other" con terminos propios; es necesario revisar LICENSE.md antes de cualquier uso comercial.
- La cuantizacion 6-bit afin se aplica solo a 248 proyecciones del modelo de lenguaje; los expertos enrutados mantienen MXFP4, por lo que el ahorro de tamano es menor de lo que sugiere el nombre del repositorio.
- El recuento de parametros de Hugging Face no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM; los datos fiables son los 57,31 GB de tensores y 1,88 GB de MTP indicados en la model card.
- El despliegue esta orientado a Apple silicon con MLX-VLM; no hay soporte documentado para otros runtimes.
- El MTP automatico requiere la revision concreta ff87dd13 de MLX-VLM; en versiones antiguas hay que pasar --draft-model manualmente.
- El modelo tiene muy pocas descargas (50) y ningun like en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/NemoChonk-Nano-95B-A7B-Preview-6bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revision del modelo base usada para la conversion: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Coleccion de formatos de cuantizacion de nativ-community: https://huggingface.co/collections/nativ-community/mistral-5-6b299961ca8bd1ae2182cdea
- MLX-VLM (fork de Neywa-Labs, revision ff87dd13): https://github.com/Neywa-Labs/mlx-vlm/tree/ff87dd133c86ba61475517a3ef0fd2fa4a0efe54
- Sitio de Nativ: https://runnativ.ai/
