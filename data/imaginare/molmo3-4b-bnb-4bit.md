# Imaginare/Molmo3-4B-bnb-4bit

## Resumen

Molmo3-4B-bnb-4bit es una cuantizacion no oficial del modelo multimodal Molmo3-4B desarrollado por el Allen Institute for AI (Ai2). Se trata de un modelo image-text-to-text que acepta imagenes junto con texto y genera respuestas en lenguaje natural, con capacidades declaradas de grounding (localizacion de objetos), segmentacion y estimacion de profundidad 3D. Esta version concreta la publica el usuario Imaginare para resolver un problema practico: Ai2 distribuye el modelo original unicamente en fp32, lo que ocupa aproximadamente 19,5 GB y dificulta su despliegue en hardware de consumo.

La cuantizacion aplica NF4 con doble cuantizacion al decodificador de texto, manteniendo en bf16 la torre de vision, la proyeccion de posicion del adaptador, los embeddings y las normas. El resultado es un repositorio de unos 3,7 GB que reduce el peso a aproximadamente 4,2-4,4 GB. El modelo cuenta con 4.876.182.016 parametros totales segun los safetensors del repo, y hereda la licencia Apache-2.0 del modelo base.

Es relevante ahora porque permite ejecutar un modelo multimodal de 4B con grounding y capacidades 3D en GPUs consumer, algo que la version fp32 original hacia inviable en la mayoria de equipos. La contrapartida es que las metricas de pointing, segmentacion y profundidad no se han reevaluado sobre los pesos cuantizados, por lo que el rendimiento en esas tareas debe validarse por cuenta propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision + decodificador de texto); detalles completos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 4.876.182.016 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 con doble cuantizacion en el decodificador de texto; bf16 en torre de vision, adaptador de posicion, embeddings y normas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors, con codigo custom de transformers (configuration_molmo3.py, modeling_molmo3.py, processing_molmo3.py) |

## Arquitectura y entrenamiento

El modelo base Molmo3-4B es un modelo multimodal de Ai2 que combina una torre de vision (ViT) con un decodificador de texto. La model card de esta cuantizacion describe que `modeling_molmo3.py` lee los dtypes de los pesos para castear las activaciones: la salida de `patch_embedding` se convierte al dtype de sus pesos y la proyeccion se ajusta al dtype de `proj.weight`. Esto explica por que la torre de vision no puede cuantizarse con bitsandbytes: los pesos empaquetados se almacenan como `uint8` y provocarian errores de mixed dtype y desajustes de dispositivo en la ruta de imagen. La solucion aplicada es mantener `model.vit` y `model.subpatch_pos_embed` en bf16 sin modificar el codigo upstream.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card de la cuantizacion indica que el codigo custom, el tokenizer, el processor y la plantilla de chat se copiaron sin cambios desde la release original. Como innovacion tecnica destacable de esta version, la cuantizacion selectiva (texto en NF4, vision en bf16) permite reducir el peso a menos de una cuarta parte sin romper la ruta multimodal.

## Capacidades

- Generacion de texto e imagen-a-texto: responde a preguntas sobre imagenes combinando entrada visual y textual.
- Grounding: localizacion de objetos en la imagen (pointing), segun los tags del modelo base.
- Segmentacion: capacidades de segmentacion declaradas en la model card original.
- Estimacion de profundidad 3D: capacidades 3D declaradas en los tags del modelo.
- Conversacion multiturno: pipeline image-text-to-text con plantilla de chat incluida.
- Idiomas: soporte limitado al ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales: no se documentan modos de thinking, audio ni otras modalidades.

## Casos de uso

- Inspeccion visual asistida en local: desplegar el modelo en una GPU consumer para responder preguntas sobre imagenes sin enviar datos a servicios externos, gracias a los aproximadamente 4,2-4,4 GB de peso cuantizado.
- Anotacion y localizacion de objetos: usar las capacidades de pointing para generar bounding boxes o puntos de interes en imagenes de catalogos, con validacion manual posterior dado que las metricas de grounding no se han reevaluado.
- Analisis de profundidad en prototipos de robotica o vision 3D: emplear las capacidades 3D declaradas para estimaciones preliminares de profundidad en entornos controlados, verificando la calidad sobre los pesos cuantizados.
- Procesamiento de documentos escaneados: extraer informacion de facturas o formularios convirtiendo cada pagina en imagen y consultando al modelo en ingles, con contexto multiturno para refinar respuestas.
- Moderacion y descripcion de contenido visual: generar descripciones automaticas de imagenes en pipelines de catalogacion, aprovechando el bajo coste de despliegue de la version 4-bit.
- Investigacion y evaluacion de cuantizaciones: usar este repo como referencia para estudiar el impacto de NF4 en tareas multimodales, comparando sus salidas con las del modelo fp32 original.
- Asistencia accesible en estaciones de trabajo con una sola GPU: ejecutar el modelo en CUDA o CPU con `device_map` para demos interactivas, dado que la model card confirma funcionamiento en ambos entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas de pointing, segmentacion y profundidad del modelo original no se reevaluaron sobre los pesos cuantizados. La unica verificacion documentada es funcional: un forward de texto con logits de forma `[1, N, 152064]` finitos y un forward de imagen mas texto a traves de la torre de vision, ambos obligatorios antes de publicar.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,2-4,4 GB de pesos; con overhead de activaciones y cache, se recomienda un minimo de 8 GB de VRAM para inferencia comoda.
- GPU recomendadas: cualquier GPU CUDA con 8 GB o mas; para mayor throughput, A100 o H100. En consumer, RTX 3060 de 12 GB, RTX 4070, RTX 4080 y RTX 4090 son suficientes.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 8 GB o mas.
- CPU: soportado segun la model card, aunque con latencia mayor.
- Intel XPU: no soportado con bitsandbytes 0.50.2 en el momento de la construccion; se recomienda fp32 o una build bf16 para GPUs Intel.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText` con `trust_remote_code=True`), accelerate para `device_map`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada; el formato es safetensors con codigo custom, por lo que llama.cpp y Ollama no son aplicables directamente.
- Dependencias: `transformers >= 5.2`, `torch >= 2.10`, `bitsandbytes >= 0.50`, `accelerate`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Imaginare/Molmo3-4B-bnb-4bit | 4,88 B | no disponible | NF4 texto + bf16 vision | Apache-2.0 | Hugging Face, transformers |
| allenai/Molmo3-4B (base) | 4,88 B | no disponible | fp32 (~19,5 GB) | Apache-2.0 | Hugging Face, transformers |
| Alternativas multimodales de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con el modelo base: misma arquitectura y licencia, pero la version cuantizada reduce el peso de 19,5 GB a 4,2-4,4 GB a cambio de no haber reevaluado las metricas de tareas especificas. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta publicada por Ai2; el autor es Imaginare y no hay garantia de equivalencia con el modelo original.
- Metricas no reevaluadas: pointing, segmentacion y profundidad no se han medido sobre los pesos cuantizados; el rendimiento puede degradarse respecto a fp32.
- Solo ingles: el modelo esta etiquetado unicamente con `en`; no se garantiza calidad en castellano ni otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo, puede producir descripciones o localizaciones incorrectas de objetos; requiere validacion en produccion.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada, pero el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Licencia: Apache-2.0 permite uso comercial, pero se aplican las Responsible Use Guidelines de Ai2.
- Compatibilidad: requiere versiones muy recientes de transformers (>= 5.2), torch (>= 2.10) y bitsandbytes (>= 0.50); no funciona en Intel XPU con bitsandbytes 0.50.2.
- Codigo custom: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar `modeling_molmo3.py` antes de usarlo en entornos sensibles.
- Contexto maximo: no documentado, lo que limita la planificacion de cargas con entradas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Imaginare/Molmo3-4B-bnb-4bit
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- Paper de Molmo3: https://allenai.org/papers/molmo3
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
