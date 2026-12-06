# kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8-4bpw

## Resumen

Qwen3.8-Flash-Next-EXL3-INT8-4bpw es una cuantizacion del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario independiente kusuriya-labs. No se trata de un modelo original, sino de una conversion de pesos a un formato propietario denominado EXL3-INT8, una variante del formato trellis EXL3 de ExLlamaV3 en la que el codebook se ha modificado para que cada peso decodificado caiga sobre una rejilla INT8 fija. El resultado son aproximadamente 33.760 millones de parametros almacenados en unos 95 GB de pesos, con el modelo base orientado a tareas de imagen-texto-a-texto (image-text-to-text).

La relevancia de esta publicacion es fundamentalmente tecnica y de nicho: demuestra una ruta de cuantizacion de 4 bits por peso (4.0 bpw) para un modelo multimodal de gran tamano con mezcla de expertos, pensada para ejecutarse sobre GPUs AMD con arquitectura RDNA4 mediante el runtime propio shelf. No es un checkpoint compatible con Transformers, vLLM ni con ExLlamaV3 estandar, lo que limita severamente su adopcion fuera del ecosistema del autor.

El checkpoint incluye la linea del modelo de lenguaje cuantizada a 4.0 bpw, la cabeza LM a 6 bits, la torre de vision y el modulo MTP a 6 y 4 bits respectivamente, y una tabla de embeddings n-gram (PLE) que en esta revision se ha migrado a un repositorio companero separado. La calibracion se realizo con 250 secuencias de 2048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) y modulo MTP; derivada del modelo base Qwen3.8-Flash-Next |
| Parametros totales | 33.763.491.328 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 4.0 bpw (lineas del LM y expertos enrutados); LM head a 6 bits; vision a 6 bits; MTP a 4 bits; embeddings, norms y controles sin cuantizar; embed_tokens en Int8W32 (grupo 32, escalas FP16) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | safetensors con formato EXL3-INT8 (no compatible con Transformers, vLLM ni ExLlamaV3 estandar) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer multimodal con mezcla de expertos que procesa entradas de imagen y texto y genera texto. Esta cuantizacion no reentrena el modelo: aplica el cuantizador EXL3 con el mismo calibrado y asignacion de bits que el formato estandar, pero sustituyendo el codebook por uno que fija los pesos decodificados sobre una rejilla INT8. Tecnicamente, el estado del trellis se multiplica por la constante de 24 bits 0xDCD12D, se suman los cuatro bytes del producto y se obtiene el peso INT8 mediante q = (B - 509) >> 2, con valor real q * 4 * 887 * 2^-17. El multiplicador se almacena en el tensor .mul1 de cada capa lineal con el valor 0x00DCD12D en lugar del 0x83DCD12D estandar, y quantization_config.json declara "codebook": "exl3-int8".

Los pesos decodificados alimentan directamente instrucciones de producto punto iu8 y WMMA, con activaciones INT8 (escala por grupo de 128 y epilogo fp32). La calibracion empleo 250 secuencias de 2048 tokens. El checkpoint incluye un modulo MTP (multi-token prediction) y una tabla de embeddings n-gram basada en PLE; en la revision actual la tabla n-gram antigua se ha eliminado y se sustituye por un repositorio companero con manifiesto y tablas separadas. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional a partir de entradas multimodales (imagen y texto), segun el pipeline image-text-to-text declarado.
- Procesamiento de imagenes combinadas con instrucciones en lenguaje natural.
- Razonamiento multi-turno en formato conversacional.
- Prediccion multi-token mediante el modulo MTP incluido en el checkpoint.
- Uso de una tabla de embeddings n-gram (PLE) para mejorar la modelizacion de secuencias, previa descarga del repositorio companero.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito, vision, audio u otras capacidades especiales: no disponible en la informacion proporcionada (la model card menciona etiquetas think solo de forma indirecta al remitir a la model card del modelo base, sin detallarlas).

## Casos de uso

- Investigacion en cuantizacion extrema: el checkpoint sirve como referencia para estudiar el impacto de una rejilla INT8 fija sobre pesos decodificados en un modelo multimodal de 33.000 millones de parametros, comparando con el checkpoint de 3.05 bpw del mismo autor.
- Despliegue en hardware AMD RDNA4: permite ejecutar un modelo multimodal grande en GPUs consumer o de gama profesional AMD mediante el runtime shelf, con expertos MoE agrupados y reparto entre varias GPU.
- Pruebas de validacion de runtimes: util para verificar la correccion de implementaciones de decodificacion EXL3-INT8, dado que el formato requiere el multiplicador 0xDCD12D y no funciona en ExLlamaV3 estandar.
- Experimentacion con embeddings n-gram: la integracion del manifiesto PLE permite evaluar tecnicas de aumento de contexto basadas en tablas n-gram en un modelo conversacional.
- Entornos con memoria muy limitada: al reducir la huella a unos 95 GB con cuantizacion de 4 bpw, permite alojar el modelo en configuraciones multi-GPU que no admitirian los pesos originales en precision completa.
- Reproduccion de experimentos academicos: la calibracion documentada (250 x 2048 tokens) y la estructura de pesos permiten reproducir y auditar el proceso de cuantizacion.
- Prototipado de asistentes visuales en laboratorio: para tareas de descripcion de imagenes o respuesta a preguntas sobre imagenes en entornos controlados donde el rendimiento no sea critico.

## Benchmarks y rendimiento

El autor indica que este checkpoint de 4 bpw excedio la VRAM disponible en la prueba original con dos V620 en modo layer-split con la tabla n-gram en RAM del host, y que la ejecucion termino antes de poder medir calidad o velocidad. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa aproximadamente 95 GB en disco; con la tabla n-gram en RAM del host, el autor reporta que no cabe en dos AMD Radeon Pro V620 (2 x 32 GB), por lo que se requiere un pool de VRAM superior a 64 GB o el uso de memoria del host para la tabla.
- GPU recomendadas: AMD RDNA4 (la unica arquitectura con soporte confirmado para expertos MoE EXL3-INT8 agrupados en shelf). Las pruebas originales se hicieron con V620 (RDNA2) usando una build parcheada de ROCm de ExLlamaV3.
- Compatibilidad con GPU consumer: no confirmada; el soporte se limita a RDNA4 con el runtime shelf y no hay datos sobre modelos concretos de consumo.
- Opciones de despliegue: exclusivamente el runtime kusuriya-labs/shelf (commit main 255e8dfc o posterior), con la guia multi-GPU para el reparto de expertos. No es compatible con vLLM, llama.cpp, Ollama, TGI ni ExLlamaV3 estandar.
- Latencia y throughput: no disponibles; el autor no pudo completar la medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-EXL3-INT8-4bpw (este) | 33.760 M | no disponible | EXL3-INT8 4.0 bpw | Qwen Community 1.0 | shelf (AMD RDNA4) |
| Qwen3.8-Flash-Next-EXL3-INT8-3.05bpw | no disponible | no disponible | EXL3-INT8 3.05 bpw | Qwen Community 1.0 | shelf (AMD RDNA4) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | sin cuantizar | Qwen Community 1.0 | ecosistema estandar |

Los datos de parametros y contexto del checkpoint de 3.05 bpw y del modelo base no se detallan en la informacion proporcionada. El checkpoint de 3.05 bpw es la alternativa directa del mismo autor, con menor huella y con mediciones de calidad y velocidad disponibles segun la model card.

## Limitaciones y advertencias

- El modelo no es cargable por Transformers, vLLM ni ExLlamaV3 estandar; hacerlo con ExLlamaV3 produce pesos corruptos porque se decodifican con el multiplicador equivocado.
- Requiere el runtime shelf y, para este checkpoint, la tabla PLE del repositorio companero Qwen3.8-Flash-Next-PLE-Ngram4; sin el manifiesto y las tablas, shelf no puede leer la tabla n-gram incluida.
- El soporte de hardware esta limitado a AMD RDNA4; no hay soporte documentado para NVIDIA ni para otras arquitecturas AMD.
- No se han publicado mediciones de calidad ni de velocidad para este checkpoint de 4 bpw, por lo que se desconoce la degradacion frente al modelo base.
- La licencia Qwen Community License 1.0 impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue en produccion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base, cuya model card no se ha incluido en detalle.
- Idiomas soportados no declarados; no se puede garantizar un comportamiento multilingue concreto.
- El checkpoint depende de una version concreta del runtime (commit 255e8dfc o posterior) y de la estructura exacta de archivos (config.json, quantization_config.json, indice de safetensors y tokenizer), que deben mantenerse juntos.
- La tabla n-gram antigua de 32.6 GB se ha eliminado del repositorio; descargar versiones anteriores puede provocar incompatibilidades con shelf.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint de 3.05 bpw del mismo autor: https://huggingface.co/kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8-3.05bpw
- Tabla PLE companera: https://huggingface.co/kusuriya-labs/Qwen3.8-Flash-Next-PLE-Ngram4
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- Commit del runtime que valida la tabla: https://github.com/kusuriya-labs/shelf/commit/1fb31fd963cc4c71210aa0c9c461679af150be71
- Pull request de soporte MoE EXL3-INT8 en RDNA4: https://github.com/kusuriya-labs/shelf/pull/14
- Guia multi-GPU de shelf: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/user/multi-gpu.md
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
