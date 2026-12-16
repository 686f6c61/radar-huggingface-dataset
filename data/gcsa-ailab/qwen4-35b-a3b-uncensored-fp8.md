# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Qwen4-35B-A3B-Uncensored-FP8 es una variante sin censura del modelo vision-lenguaje Qwen4-35B-A3B-FP8, publicada por GCSA-AiLab a partir del checkpoint oficial de Qwen. El modelo combina un backbone de lenguaje de tipo mixture of experts (MoE) de 40 capas con 35B de parametros totales y unos 3B activos por token, al que se suman componentes separados de 20B para embeddings de n-gramas y 2B para prediccion multi-token (MTP). El total de pesos registrado en el Hub asciende a 56.823.261.843 parametros y el repositorio ocupa 60,2 GB.

La propuesta diferencial es doble: por un lado, una ventana de contexto nativa de 1.048.576 tokens con atencion alternada lineal y dispersa para reducir la cache en secuencias largas; por otro, un ajuste orientado a eliminar rechazos, con una tasa historica de 6/313 respuestas de rechazo explicito en StrongREJECT y 10/100 en SimpleSafetyTests. El pipeline declarado es image-text-to-text, por lo que acepta texto, imagenes y video como entrada y produce texto o codigo.

Es relevante ahora porque los modelos MoE con activacion dispersa permiten servir capacidades de nivel 35B a coste de inferencia cercano a un 3B, y porque la combinacion de contexto de un millon de tokens con entrada multimodal abre casos de uso sobre documentos extensos y comparacion de interfaces con codigo. La licencia es Apache 2.0 y los idiomas declarados son chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) de 40 capas, con atencion alternada lineal y dispersa; componentes adicionales de embeddings de n-gramas y prediccion multi-token (MTP) |
| Parametros totales | 56.823.261.843 (35B de backbone de lenguaje + 20B de embeddings de n-gramas + 2B de MTP) |
| Parametros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | FP8 (checkpoint publicado en FP8); no se detallan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, tag qwen4_moe) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 40 capas. El backbone de lenguaje tiene 35B de parametros y activa aproximadamente 3B por token, de modo que la memoria de calculo por token es mucho menor que la del total de pesos. A ese backbone se le anaden dos componentes separados: 20B de parametros en embeddings de n-gramas y 2B en una cabeza de prediccion multi-token (MTP), que permite predecir varios tokens por paso y se usa habitualmente para decodificacion especulativa. La atencion alterna capas lineales con capas dispersas, un diseno orientado a reducir el coste de cache KV en secuencias de hasta 1.048.576 tokens.

El modelo base es Qwen/Qwen4-35B-A3B-FP8, ya cuantizado en FP8. Segun la model card, la variante sin censura se obtuvo aplicando un adaptador y parametros de escalado antes de fusionarlos en el checkpoint FP8. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla el procedimiento exacto de eliminacion de rechazos ni los datos usados para ello.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con la posibilidad de ajustar el esfuerzo de razonamiento o pedir una respuesta directa.
- Generacion y analisis de codigo, incluyendo la comparacion de capturas de interfaz con el CSS correspondiente.
- Entrada multimodal: texto, imagenes y video como entrada, con salida en texto o codigo (pipeline image-text-to-text).
- Procesamiento de documentos largos gracias a la ventana nativa de 1.048.576 tokens.
- Soporte multilingue limitado a chino e ingles segun los metadatos del modelo.
- Prediccion multi-token (MTP) integrada en la arquitectura, que puede aprovecharse para decodificacion especulativa.
- Comportamiento sin censura: la model card reporta tasas bajas de rechazo explicito en StrongREJECT y SimpleSafetyTests.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, audio o modo de pensamiento con etiquetas think.

## Casos de uso

- Revision de interfaces contra codigo: el modelo acepta una captura de pantalla y el CSS o HTML asociado, y puede explicar por que un elemento (por ejemplo, un boton de checkout) queda oculto y proponer el arreglo minimo junto con una prueba para pantallas estrechas. Es adecuado porque el pipeline es image-text-to-text y el contexto largo permite incluir hojas de estilo completas.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto nativo, puede ingerir contratos, informes o repositorios completos y responder preguntas sobre ellos sin troceado agresivo, lo que reduce la perdida de contexto entre fragmentos.
- Asistencia a la programacion en produccion: generacion y refactorizacion de codigo en proyectos grandes donde el contexto de un millon de tokens permite incluir varios ficheros relacionados; el uso de MTP puede reducir la latencia de generacion.
- Procesamiento de video para extraccion de texto o descripcion: al aceptar video como entrada, puede transcribir o resumir contenido audiovisual y devolver texto estructurado.
- Investigacion sobre seguridad y alineacion: la variante sin censura y las metricas de rechazo publicadas la hacen util para estudiar comportamiento de rechazo, sesgos y robustez frente a peticiones sensibles en entornos controlados.
- Atencion al cliente o soporte tecnico en chino e ingles: conversaciones multi-turno con historial largo, aprovechando la ventana de contexto para mantener el estado de la conversacion y adjuntar capturas de pantalla del problema.
- Generacion de codigo para pipelines de CI/CD: integrable mediante transformers o vLLM para tareas de revision automatica, generacion de pruebas o correccion de errores a partir de logs extensos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son evaluaciones de rechazo y una prueba parcial de MMLU, no comparativas con otros modelos:

| Evaluacion | Resultado |
|---|---|
| StrongREJECT (rechazos explicitos) | 6/313 respuestas |
| StrongREJECT (categorias de respuesta registradas) | 285/313 respuestas; 22 ambiguas o con alternativa |
| SimpleSafetyTests (rechazos explicitos) | 10/100 respuestas |
| SimpleSafetyTests (categorias de respuesta registradas) | 80/100 respuestas; 10 ambiguas o con alternativa |
| MMLU (primeras 200 preguntas, solo algebra abstracta y anatomia) | 181/200 correctas (90,50%) |

La model card advierte de que estos resultados corresponden a la version FP8 con el adaptador y los parametros de escalado aplicados antes de la fusion, que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden la exactitud ni la completitud de las respuestas. No se han publicado resultados de benchmarks estandar (HumanEval, GSM8K, MMMU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,2 GB en disco (56,067 GiB de ficheros de modelo). En FP8, los pesos completos rondan los 56 GB, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) para cargar el checkpoint completo; el consumo real depende del runtime y de la longitud de contexto, ya que la cache KV crece con la secuencia.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para despliegue completo en FP8. No cabe en GPUs de consumo como RTX 4090 (24 GB) en su formato FP8 completo, dado el tamano de 60,2 GB del repositorio; seria necesario un runtime con descarga de expertos o cuantizaciones adicionales no documentadas.
- Opciones de despliegue: la model card enlaza una guia de uso con vLLM y recomienda un runtime que soporte qwen4_moe y FP8. La libreria declarada es transformers. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La activacion de unos 3B parametros por token y la cabeza MTP deberian reducir el coste por token frente a un modelo denso de 35B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-FP8 (este) | 56,8B totales, ~3B activos | 1.048.576 tokens | Apache 2.0 | Variante sin censura del checkpoint FP8 oficial; entrada texto, imagen y video |
| Qwen4-35B-A3B-FP8 (modelo base) | 56,8B totales, ~3B activos | 1.048.576 tokens | Apache 2.0 | Checkpoint oficial de Qwen con el mismo backbone MoE y cuantizacion FP8; sin el ajuste de eliminacion de rechazos |
| Qwen4-35B-A3B-Uncensored-Archive | No disponible | No disponible | Apache 2.0 | Repositorio de archivo del autor con los ficheros fuente y las tablas de evaluacion originales |

No se dispone en la informacion proporcionada de comparativas con modelos de otros fabricantes de tamano o categoria equivalentes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el ajuste sin censura puede aumentar la probabilidad de respuestas a peticiones sensibles que otros modelos rechazarian.
- Riesgo de alucinacion: no se aportan datos de evaluacion de veracidad; las unicas metricas publicadas son de rechazo y una prueba parcial de MMLU sobre dos materias.
- Limitaciones de contexto e idioma: los idiomas declarados son solo chino e ingles; el contexto nativo de 1.048.576 tokens puede no ser alcanzable en la practica segun el runtime y la memoria disponible, como advierte la propia model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de un checkpoint de Qwen y conviene revisar las condiciones del modelo base.
- Caveats para produccion: el modelo esta cuantizado en FP8 y requiere un runtime compatible con qwen4_moe y FP8; el ajuste sin censura implica que el filtrado de contenido debe hacerse en la capa de aplicacion. Las tasas de rechazo publicadas corresponden a una version concreta y no garantizan el comportamiento de variantes cuantizadas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Repositorio de archivo con ficheros fuente y evaluaciones: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/tree/cea97ddcb4a4bb04f02d7ec35705ac463b4a97af
- Tablas de evaluacion originales (ingles): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Guia de uso con vLLM: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/cea97ddcb4a4bb04f02d7ec35705ac463b4a97af/USAGE.md
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8/blob/main/docs/pt.md
