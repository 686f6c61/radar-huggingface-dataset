# hletrd/Muse-Glimmer-1.5-30B-Uncensored-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-NVFP4 es una cuantizacion en NVFP4 (formato de 4 bits nativo de NVIDIA, generada con ModelOpt) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario hletrd en Hugging Face. El modelo base es un modelo de imagen-a-texto con arquitectura `muse_glimmer`, pensado para tareas conversacionales multimodales; esta variante anade una capa de "abliteration" (eliminacion de direcciones de rechazo en los pesos) y se distribuye como modelo "uncensored".

La relevancia practica de esta ficha es doble: por un lado, ofrece una version de 4 bits de un modelo de 30.000 millones de parametros para despliegue en GPUs con soporte de FP4 (Blackwell y posteriores), reduciendo el repo a 21,5 GB; por otro, la etiqueta "uncensored" y el proceso de abliteration implican caveats importantes de seguridad y cumplimiento que conviene evaluar antes de usarlo en produccion. El acceso al repositorio esta restringido (gated): requiere aceptar las condiciones en Hugging Face.

La informacion disponible en la ficha de Hugging Face es escasa: no se publican idiomas soportados, datos de entrenamiento ni resultados de benchmarks. Todo lo que no figura explicitamente en los metadatos se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` (transformer multimodal, segun el tag de arquitectura de transformers) |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4, cuantizacion de 4 bits generada con NVIDIA ModelOpt); el tag tambien incluye "8-bit", sin detalle de que parte del modelo se almacena en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos del repo: tamano de 21,5 GB, pipeline `image-text-to-text`, 494 descargas y 1 like en el momento de la consulta, creado el 21 de diciembre de 2026 y actualizado el 30 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo es una cuantizacion del base `meta-models/Muse-Glimmer-1.5-30B`, identificado en los tags como arquitectura `muse_glimmer` y tarea `image-text-to-text`, lo que indica un modelo multimodal que acepta imagenes y texto como entrada y genera texto. La cuantizacion a NVFP4 se ha realizado con ModelOpt (tag `modelopt`) y esta disenada para ejecutarse en GPUs con unidades tensor de FP4, como la familia Blackwell de NVIDIA. La variante incorpora ademas el tag `abliterated`, es decir, se han aplicado tecnicas de abliteration para reducir la probabilidad de respuestas de rechazo, y se etiqueta como `uncensored`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas del modelo base. La ficha referencia dos articulos en arXiv (2504.13181 y 2609.19969) que probablemente documentan el modelo o el metodo de cuantizacion, pero su contenido no se ha podido verificar en la informacion proporcionada. Tampoco se detalla que componentes (vision encoder, capas de atencion, MLP) se cuantizan a FP4 y cuales permanecen en mayor precision.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Comprension de imagenes: el pipeline declarado es `image-text-to-text`, por lo que acepta imagenes junto a texto y produce respuestas de texto.
- Razonamiento multimodal basico sobre la imagen proporcionada (descripcion, respuesta a preguntas visuales), segun la tarea declarada; no hay benchmarks que lo confirmen.
- Estilo de respuesta sin rechazos por contenido, debido a la abliteration y a la etiqueta "uncensored" (ver limitaciones).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no figuran en los metadatos).
- Modo "thinking" o razonamiento explicito: no disponible.
- Entrada y salida de audio: no disponible.

## Casos de uso

- Asistentes de descripcion de imagenes en aplicaciones de accesibilidad: el modelo recibe una imagen y genera texto alternativo descriptivo; su tamano de 30B en FP4 (~21,5 GB) permite desplegarlo en una sola GPU con soporte FP4 y mantener latencia baja para una cola de peticiones moderada.
- Moderacion y anotacion previa de contenido visual en flujos internos: puede describir y clasificar imagenes en pipelines de revision humana, si bien el caracter "uncensored" lo hace inadecuado para moderacion automatica sin una capa de politicas propia.
- Investigacion sobre abliteration y seguridad de modelos: esta variante sirve como objeto de estudio para comparar el comportamiento de rechazo del modelo base frente a la version abliterada, midiendo tasas de respuesta ante prompts sensibles.
- Prototipado de aplicaciones conversacionales con imagenes: un asistente que mantiene una conversacion multi-turno sobre una o varias imagenes, por ejemplo en soporte tecnico donde el usuario envia capturas de pantalla.
- Generacion de descripciones para catalogos y activos digitales: procesamiento por lotes de imagenes para producir metadatos textuales (titulos, descripciones) en sistemas de gestion de medios.
- Evaluacion de cuantizacion NVFP4: comparar la calidad de esta version de 4 bits frente al modelo base de 30B en tareas de comprension visual para decidir si la perdida de precision es aceptable en un despliegue concreto.
- Experimentos academicos de vision-lenguaje en entornos con memoria limitada: al ocupar 21,5 GB en disco, el modelo permite trabajar con un VLM de 30B en una sola GPU de 24-48 GB con soporte FP4, algo imposible con los pesos en FP16 (~60 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~21,5 GB solo para pesos en NVFP4; con cache KV y overhead de ejecucion, se recomienda reservar al menos 24-32 GB para contexto moderado (estimacion propia, no verificada; el contexto real no esta disponible).
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 50-series) o posteriores, por el soporte nativo de NVFP4; en GPUs sin FP4 nativo la ejecucion de pesos NVFP4 puede requerir de-cuantizacion, con mayor uso de memoria y menor rendimiento.
- Cabe en GPU de consumo: solo en modelos con soporte FP4 (por ejemplo, RTX 50-series con 32 GB o mas, como RTX 5090); en RTX 4090 (24 GB) es ajustado y depende de la implementacion y del contexto.
- Opciones de despliegue: transformers (libreria declarada) con kernels de ModelOpt/TensorRT-LLM para FP4; vLLM, llama.cpp, Ollama y TGI no estan confirmados para NVFP4 en esta ficha. El tag `endpoints_compatible` sugiere compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-NVFP4 (hletrd) | 30B | no disponible | NVFP4 (4 bits) | apache-2.0 | gated, 494 descargas |
| Muse-Glimmer-1.5-30B (meta-models, base) | 30B | no disponible | FP16/BF16 (presumible) | no disponible | referencia; el base model figura en los tags |
| Otras variantes de Muse-Glimmer | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos de rendimiento comparativos ni de detalles del modelo base mas alla de su nombre. No se identifican alternativas equivalentes (mismo tamano, multimodal y cuantizacion NVFP4) en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de seguridad: el modelo esta "abliterated" y etiquetado como "uncensored"; puede generar contenido sensible que el modelo base rechazaria. No es adecuado para aplicaciones orientadas al publico sin filtros de salida adicionales.
- Alucinacion: como cualquier VLM, puede describir objetos o texto inexistentes en la imagen; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- Contexto e idiomas: no se publican la longitud de contexto ni los idiomas soportados, lo que impide garantizar un comportamiento multilingue o conversaciones largas.
- Calidad de cuantizacion: no hay datos que comparen la calidad de esta version NVFP4 con el modelo base; la abliteration y la cuantizacion a 4 bits pueden degradar capacidades de razonamiento o precision en detalles visuales.
- Restricciones de licencia: la licencia declarada es apache-2.0, pero el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones; conviene revisar los terminos del modelo base de meta-models antes de uso comercial.
- Hardware: NVFP4 exige GPUs con soporte FP4 para un rendimiento razonable; en hardware anterior el despliegue puede no ser viable o funcionar con degradacion.
- Mantenimiento: la publicacion es de un tercero (hletrd) sobre un modelo ajeno; no hay garantias de actualizaciones, soporte ni de que la cuantizacion se haya validado exhaustivamente.
- No hay informacion sobre tool calling ni comportamiento de agente, por lo que no debe asumirse ninguno de ellos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (referenciado en los tags)
- Articulo arXiv 2504.13181: https://arxiv.org/abs/2504.13181
- Articulo arXiv 2609.19969: https://arxiv.org/abs/2609.19969
