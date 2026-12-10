# kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8-4bpw

## Resumen

Qwen3.8-Flash-Next-EXL3-INT8-4bpw es una cuantizacion de 4 bits por peso del modelo multimodal Qwen3.8-Flash-Next, publicada por el usuario kusuriya-labs. Se trata de un checkpoint de 33.763.491.328 parametros (unos 33,76 mil millones) orientado a tareas image-text-to-text, es decir, entrada conjunta de imagen y texto con salida de texto. La relevancia de esta publicacion no esta en el modelo base, sino en el formato de cuantizacion: emplea EXL3-INT8, una variante del formato trellis EXL3 de ExLlamaV3 cuyo codebook se ha modificado para que cada peso decodificado caiga sobre una rejilla INT8 fija, lo que permite alimentar directamente instrucciones de producto escalar `iu8` y WMMA con activaciones INT8.

El checkpoint no es cargable por Transformers, vLLM ni por ExLlamaV3 estandar: requiere el runtime propio del autor, shelf, y una tabla PLE externa (Ngram4). El repositorio ocupa 107,8 GB en total, de los cuales una parte sustancial corresponde a la tabla de embeddings n-gram (32,6 GB en el formato antiguo, ya eliminado en la revision actual) y al conjunto de pesos safetensors. La licencia es la Qwen Community License 1.0 del modelo base, y el autor advierte de que el repositorio sera consolidado en otro repositorio y eliminado despues del 31 de diciembre de 2026.

Es un artefacto muy especializado, dirigido a quienes ya operan el stack de kusuriya-labs sobre GPUs AMD (RDNA4, V620) con ROCm, y no una distribucion generalista del modelo. Para evaluar el modelo base en si, conviene acudir a la model card original de Qwen, preservada en el repositorio como `SOURCE_MODEL_CARD.md`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos (MoE) en las capas lineales, segun la model card del checkpoint cuantizado |
| Parametros totales | 33.763.491.328 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 4.0 bpw (lineales del modelo de lenguaje, incluidos todos los expertos enrutados); EXL3-INT8 6 bit (LM head y vision); EXL3-INT8 4 bit (MTP); embeddings `Int8W32` (grupo 32, escalas FP16); embeddings, normas, controles de hiperconexion y recurrentes sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`) |
| Formato de pesos | safetensors con cuantizacion EXL3-INT8 (no compatible con Transformers, vLLM ni ExLlamaV3 estandar); requiere runtime shelf |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, de Qwen, un modelo multimodal con lineales de mezcla de expertos (la model card del checkpoint cuantizado menciona explicitamente "all routed experts") y con un modulo de vision y otro de MTP (multi-token prediction). El checkpoint incorpora ademas una tabla de embeddings n-gram (PLE, n-gram embedding) que en la version actual se distribuye como repositorio aparte, `Qwen3.8-Flash-Next-PLE-Ngram4`, con un `ngram_manifest.json` y ficheros `table_*.safetensors`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica del checkpoint es el esquema de cuantizacion EXL3-INT8. Se parte del formato trellis EXL3 de ExLlamaV3, pero se cambia el codebook de modo que el estado del trellis se multiplica por la constante de 24 bits `0xDCD12D` (una instruccion `v_mul_u32_u24`), se suman los cuatro bytes del producto y se obtiene `q = (B - 509) >> 2` como peso INT8, con valor real `q * 4 * 887 * 2^-17`. El multiplicador se guarda en el tensor `.mul1` de cada capa lineal (valor `0x00DCD12D` en lugar del `0x83DCD12D` estandar) y `quantization_config.json` declara `"codebook": "exl3-int8"`. No es convertible desde un checkpoint EXL3 estandar: el codebook forma parte de la cuantizacion, y el modelo se cuantizo directamente con el, usando el mismo cuantizador, calibracion y asignacion de bits que el formato estandar, con un conjunto de calibracion de 250 secuencias de 2048 tokens. Las activaciones tambien son INT8, con escala por grupo de 128 y epilogo FP32 con el `svh` original.

## Capacidades

- Generacion de texto y conversacion multimodal: pipeline declarado image-text-to-text, con entrada de imagen y texto y salida de texto.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3.8-Flash-Next; no se detallan en la informacion disponible.
- Prediccion multi-token (MTP): el checkpoint incluye un modulo MTP cuantizado a 4 bits, lo que sugiere soporte de decodificacion especulativa en el runtime.
- Embeddings n-gram (PLE): el modelo usa una tabla de embeddings n-gram externa para mejorar la prediccion de tokens frecuentes o de contexto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no lista idiomas.

## Casos de uso

- Despliegue multimodal en hardware AMD: el checkpoint esta pensado para ejecutarse con el runtime shelf sobre GPUs AMD RDNA4 (por ejemplo, Radeon Pro V620), con soporte de expertos MoE agrupados en EXL3-INT8. Es adecuado para equipos que ya trabajan con ROCm y quieren servir un modelo de 33,76 mil millones de parametros en 4 bits.
- Servicio de descripcion de imagenes y respuesta visual: al ser un modelo image-text-to-text, puede emplearse para generar descripciones, responder preguntas sobre imagenes o extraer informacion de documentos escaneados, siempre que se disponga del stack de inferencia compatible.
- Experimentacion con cuantizacion INT8 trellis: util como referencia para investigadores que estudian formatos de cuantizacion alternativos a GPTQ, AWQ o EXL3 estandar, y que quieran comparar la calidad de un esquema INT8 de 4 bpw frente al trellis convencional.
- Investigacion sobre embeddings n-gram en produccion: el uso de una tabla PLE externa con manifiesto permite estudiar el impacto de los n-gram embeddings en la calidad de generacion con un runtime que los soporta.
- Evaluacion comparativa de checkpoints cuantizados: sirve para medir la degradacion de calidad de un modelo multimodal de 33,76 mil millones de parametros al pasar a 4 bpw, comparando con el checkpoint de 3,05 bpw del mismo autor.
- Prototipado en entornos con VRAM limitada: el formato de 4 bpw reduce el peso de los lineales del modelo de lenguaje, lo que permite plantear despliegues en configuraciones multi-GPU con reparto por capas, aunque el autor indica que esta variante de 4 bpw excedio la VRAM de su configuracion de dos V620.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la ejecucion de prueba de este checkpoint de 4 bpw excedio la VRAM disponible en la configuracion original de dos V620 con reparto por capas y la tabla n-gram en RAM del host, por lo que la ejecucion termino antes de poder medir calidad o velocidad. Para mediciones sobre el checkpoint menor, el autor remite a la model card de 3,05 bpw.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 107,8 GB, con pesos safetensors de aproximadamente 66,9 GB tras la conversion de `embed_tokens` a `Int8W32` y una tabla n-gram de 32,6 GB en el formato antiguo (ahora distribuida aparte). El autor senala que esta variante de 4 bpw excedio la VRAM de una configuracion de dos Radeon Pro V620 con reparto por capas y la tabla n-gram en RAM del host.
- GPUs recomendadas: el soporte documentado es para AMD RDNA4 (Radeon Pro V620 en las pruebas del autor) con ROCm; el autor menciona una compilacion parcheada de ExLlamaV3 con el multiplicador `0xDCD12D` para esas pruebas. No hay informacion sobre GPUs NVIDIA.
- GPU de consumo: no disponible; no se documenta soporte en GPUs consumer.
- Opciones de despliegue: exclusivamente el runtime shelf de kusuriya-labs (soporte de expertos MoE EXL3-INT8 agrupados en RDNA4, fusionado en el PR #14), con la guia multi-GPU del repositorio para la colocacion de expertos y los layouts paralelos soportados. No es compatible con Transformers, vLLM, TGI, llama.cpp, Ollama ni ExLlamaV3 estandar.
- Latencia y throughput: no disponible; el autor no pudo completar las mediciones de velocidad en esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-EXL3-INT8-4bpw (este) | 33,76 mil millones | no disponible | EXL3-INT8 4,0 bpw | Qwen Community 1.0 | shelf (AMD RDNA4) |
| Qwen3.8-Flash-Next-EXL3-INT8-3.05bpw (mismo autor) | no disponible (mismo base) | no disponible | EXL3-INT8 3,05 bpw | Qwen Community 1.0 | shelf (AMD RDNA4) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | sin cuantizar | Qwen Community 1.0 | Transformers y ecosistema estandar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la unica referencia es que el checkpoint de 3,05 bpw si pudo medirse, mientras que el de 4 bpw no.

## Limitaciones y advertencias

- Compatibilidad muy restringida: el checkpoint no carga en Transformers, vLLM ni ExLlamaV3 estandar; si se intenta con ExLlamaV3 upstream, los pesos se decodifican con el multiplicador estandar y la salida es basura.
- Dependencia de un runtime de un unico mantenedor: shelf es un proyecto de kusuriya-labs, con soporte documentado solo para AMD RDNA4 y ROCm; no hay soporte NVIDIA documentado.
- Dependencia de artefactos externos: requiere descargar la tabla PLE Ngram4 (`ngram_manifest.json` y `table_*.safetensors`) y colocarla en el directorio del modelo; el manifiesto tiene prioridad sobre la tabla n-gram EXL3 incluida, que shelf no puede leer.
- Repositorio en migracion: el contenido se ha consolidado en `kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8` (revision `4bpw`) y este repositorio sera eliminado despues del 31 de diciembre de 2026.
- Sin mediciones de calidad ni velocidad para esta variante: el autor no pudo completar la evaluacion por falta de VRAM, por lo que no hay evidencia publicada sobre la degradacion introducida por el esquema INT8 de 4 bpw.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base, cuya model card original esta en `SOURCE_MODEL_CARD.md`.
- Licencia: Qwen Community License 1.0, con posibles restricciones de uso comercial; conviene revisar el fichero `LICENSE` antes de un despliegue en produccion.
- Idiomas y contexto: no disponibles; no se puede confirmar el soporte multilingue ni la ventana de contexto efectiva de esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8-4bpw
- Repositorio consolidado (revision `4bpw`): https://huggingface.co/kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8/tree/4bpw
- Checkpoint de 3,05 bpw: https://huggingface.co/kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8-3.05bpw
- Tabla PLE Ngram4: https://huggingface.co/kusuriya-labs/Qwen3.8-Flash-Next-PLE-Ngram4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- Commit de validacion de la tabla: https://github.com/kusuriya-labs/shelf/commit/1fb31fd963cc4c71210aa0c9c461679af150be71
- PR de soporte de expertos EXL3-INT8 en RDNA4: https://github.com/kusuriya-labs/shelf/pull/14
- Guia multi-GPU: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/user/multi-gpu.md
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
