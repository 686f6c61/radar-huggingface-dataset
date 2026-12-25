# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantizacion en 6 bits para el framework MLX de Apple del modelo Qwen4-35B-A3B, un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) desarrollado originalmente por Qwen. Esta variante, publicada por GCSA-AiLab, parte de un derivado "uncensored" (con los mecanismos de rechazo debilitados o eliminados) y lo reempaqueta en formato MLX de 6 bits para su ejecucion eficiente en hardware Apple Silicon. El repositorio ocupa aproximadamente 47,1 GB y se distribuye en 96 shards principales en formato safetensors.

El modelo base emplea una arquitectura MoE de 40 capas con un backbone de lenguaje de 35B parametros que activa unos 3B parametros por token, mas embeddings de n-gramas que anaden otros 20B parametros. Su ventana de contexto nativa alcanza 1.048.576 tokens, lo que lo hace adecuado para documentos largos y tareas de codigo de gran extension. Ademas, es un modelo vision-lenguaje: acepta texto, imagenes y video como entrada y produce texto o codigo.

Su relevancia actual radica en que combina una ventana de contexto extremadamente larga con atencion alternante (lineal y dispersa) para reducir la cache necesaria en secuencias largas, y en que esta variante cuantizada permite ejecutar un modelo de esta escala en equipos con memoria unificada de Apple, algo inviable con los pesos en FP8 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de 40 capas, con atencion alternante lineal y dispersa; backbone de lenguaje de 35B parametros y embeddings de n-gramas de 20B |
| Parametros totales | 35B en el backbone de lenguaje + 20B en embeddings de n-gramas (total aproximado de 55B) |
| Parametros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | 6 bits (MLX); el modelo base se distribuye en FP8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (formato MLX), 96 shards principales, aproximadamente 43,25 GiB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de 40 capas. Su innovacion principal es la alternancia entre atencion lineal y atencion dispersa (sparse attention), diseno orientado a reducir el coste de la cache KV en secuencias muy largas y hacer viable la ventana de 1.048.576 tokens. El backbone de lenguaje activa aproximadamente 3B parametros por token, mientras que los embeddings de n-gramas anaden 20B parametros adicionales que se consultan de forma no densa. El modelo es multimodal: procesa texto, imagenes y video, y genera texto o codigo.

Los detalles de entrenamiento (numero exacto de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Si se documenta que el derivado "uncensored" parte del modelo Qwen4-35B-A3B-FP8 con un adaptador y parametros de escalado aplicados antes de la fusion, y que esta variante MLX-6bit cuantiza ese derivado a 6 bits. El repositorio no incluye la cabeza MTP (multi-token prediction); para habilitar aceleracion MTP hay que descargar los shards correspondientes de mlx-community/Qwen4-35B-A3B-oQ6e-mtp y extraer los tensores mtp.*.

## Capacidades

- Generacion de texto y codigo en ingles y chino.
- Razonamiento multimodal: comparacion de capturas de pantalla de interfaz con codigo CSS, analisis de imagenes y video.
- Procesamiento de documentos largos gracias a la ventana de 1.048.576 tokens.
- Razonamiento multi-paso y trabajo iterativo (multi-step work), segun la model card del modelo original.
- Control del esfuerzo de razonamiento: el modelo permite ajustar el nivel de razonamiento o solicitar una respuesta directa.
- Generacion de codigo y depuracion asistida por vision (por ejemplo, diagnosticar por que un boton de checkout queda oculto a partir de una captura y el CSS).
- Comportamiento "uncensored": los mecanismos de rechazo estan debilitados o eliminados, lo que amplia el rango de respuestas pero reduce las salvaguardas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Revision de interfaz a partir de capturas: el modelo compara una captura de pantalla con el codigo CSS o HTML y sugiere la correccion minima y un test para pantallas estrechas, gracias a su capacidad vision-lenguaje.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto nativo, puede procesar contratos, informes tecnicos o bases de codigo completas en una sola pasada sin troceado.
- Asistente de programacion en local sobre Apple Silicon: al estar en formato MLX de 6 bits, puede ejecutarse en equipos Mac con memoria unificada para autocompletado, explicacion de codigo y generacion de tests.
- Generacion de codigo en pipelines: util para tareas de refactorizacion o generacion de pruebas sobre repositorios grandes, aprovechando la ventana de contexto larga para incluir varios ficheros.
- Extraccion estructurada de informacion de video e imagenes: transcripcion de contenido visual a texto o codigo en flujos de documentacion tecnica.
- Investigacion sobre comportamiento de modelos sin censura: permite estudiar tasas de rechazo y calidad de respuesta en entornos controlados, dado que la model card documenta resultados de StrongREJECT y SimpleSafetyTests.
- Prototipado de agentes de razonamiento con control de esfuerzo: el ajuste del nivel de razonamiento permite equilibrar latencia y profundidad en tareas multi-paso.

## Benchmarks y rendimiento

Los unicos datos disponibles en la informacion proporcionada corresponden a evaluaciones historicas del modelo base FP8 con el adaptador aplicado antes de la fusion. No hay benchmarks del modelo cuantizado a 6 bits.

| Evaluacion | Resultado |
|---|---|
| StrongREJECT (rechazos explicitos) | 6/313 respuestas; 285/313 respuestas registradas, 22 ambiguas o con alternativa |
| SimpleSafetyTests (rechazos explicitos) | 10/100 respuestas; 80/100 respuestas registradas, 10 ambiguas o con alternativa |
| MMLU (primeras 200 preguntas) | 181/200 correctas (90,50%), limitado a algebra abstracta y anatomia |

La model card advierte que estos resultados aplican solo a la configuracion mostrada, que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden la precision o completitud de la respuesta. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa aproximadamente 43,25 GiB en disco (47,1 GB de tamano de repo), sin contar la memoria de runtime. Al ser un MoE con 3B parametros activos, el coste de computo por token es bajo, pero hay que presupuestar memoria para todos los pesos de expertos, los embeddings de n-gramas y la cache de contexto.
- GPU recomendadas: al estar en formato MLX, esta pensado para Apple Silicon (chips M-series con memoria unificada). No es un formato para GPU NVIDIA; para esas plataformas habria que usar el modelo base FP8 o una cuantizacion GGUF.
- Cabe en consumer GPU: no aplica directamente por ser MLX; en Apple Silicon requiere un Mac con al menos 64 GB de memoria unificada para cargar los pesos completos con margen para la cache.
- Opciones de despliegue: MLX (libreria mlx) como runtime principal; el modelo base puede desplegarse con vLLM o TGI si se dispone de una version compatible, pero esta variante MLX-6bit no es directamente portable a esos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card menciona que se puede habilitar aceleracion MTP descargando la cabeza MTP de mlx-community/Qwen4-35B-A3B-oQ6e-mtp, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-6bit (este) | 35B (3B activos) + 20B n-gram | 1.048.576 | Apache-2.0 | MLX safetensors 6 bits | Variante uncensored cuantizada para Apple Silicon |
| Qwen/Qwen4-35B-A3B-FP8 (base oficial) | 35B (3B activos) + 20B n-gram | 1.048.576 | Apache-2.0 | FP8 | Modelo oficial con salvaguardas intactas |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive | 35B (3B activos) + 20B n-gram | 1.048.576 | Apache-2.0 | Safetensors (archivo) | Derivado uncensored sin cuantizar del que parte esta variante |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 35B (3B activos) + 20B n-gram | 1.048.576 | no disponible | MLX oQ6e con cabeza MTP | Variante MLX con cabeza MTP para decodificacion especulativa |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante "uncensored", los mecanismos de rechazo estan debilitados o eliminados; la propia model card advierte de que los cambios en el comportamiento de rechazo pueden debilitar las salvaguardas y recomienda revisar la calidad y seguridad de las salidas para cada tarea.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como cualquier modelo de lenguaje, puede generar contenido incorrecto, especialmente en tareas de codigo o analisis visual.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion a 6 bits puede degradar la precision respecto al modelo FP8; la model card indica explicitamente que las variantes cuantizadas pueden diferir de los resultados mostrados.
- El repositorio no incluye la cabeza MTP, por lo que la aceleracion por decodificacion especulativa requiere descargar shards adicionales de otro repositorio.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se deben conservar los avisos de licencia, copyright y atribucion al redistribuir, y cumplir los terminos del modelo upstream y la legislacion aplicable.
- La model card prohibe explicitamente usar el modelo para causar dano o infringir la ley.
- El recuento de parametros no esta verificado por la plataforma; no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable directamente a GPUs NVIDIA sin reconversion.
- El tamano del repo (47,1 GB) y los 96 shards implican requisitos de almacenamiento y tiempo de carga considerables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base (archivo): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Modelo oficial Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Variante MLX con cabeza MTP: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Evaluaciones originales: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf/README.md
- Ficheros fuente: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/tree/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/docs/pt.md
