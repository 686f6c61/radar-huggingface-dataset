# Lucasgitguy-co/Ultimate-OCR-4-OpenVINO

## Resumen

Ultimate-OCR-4-OpenVINO es la version en formato OpenVINO IR del modelo Ultimate-OCR-4, un modelo multimodal de tipo image-text-to-text especializado en OCR de texto impreso y manuscrito. Lo desarrolla el usuario Lucasgitguy-co y se distribuye bajo licencia Apache 2.0. El modelo base esta construido sobre la familia Qwen3.5, segun las etiquetas del repositorio, y este repo contiene los pesos exportados con optimum-intel y comprimidos con NNCF para ejecutarse en CPUs, GPUs y NPUs de Intel, asi como en CPUs de Apple silicon.

El problema que resuelve es el reconocimiento de texto en imagenes con un enfoque generativo: en lugar de un pipeline clasico de deteccion de lineas y reconocimiento, el modelo recibe la imagen y un prompt de texto y genera directamente la transcripcion. La relevancia practica esta en el despliegue en hardware sin GPU dedicada: la version int8 ocupa 1.096 MiB y reproduce practicamente el rendimiento del modelo BF16 original (2,99 % de CER en 200 lineas IAM frente a 2,98 %), mientras que la int4 baja a 868 MiB con un coste moderado en escritura a mano.

El repo incluye dos variantes cuantizadas (int4 e int8) y utilidades de preprocesado en el propio repositorio (`mirage_ocr`). El contexto, el numero de parametros y la composicion exacta del entrenamiento no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text basada en Qwen3.5 (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (asimetrica, group size 128, data-free) e int8; original en BF16 |
| Idiomas soportados | ingles (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (carpetas `int4/` e `int8/`), exportado con optimum-intel; tambien existen GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base deriva de la familia Qwen3.5 y que se exporta con la tarea `image-text-to-text` de optimum-intel. El checkpoint original declara una capa de multi-token prediction, pero los pesos entrenados no la contienen (Transformers nunca la carga); para evitar exportar esa cabeza con pesos aleatorios, la exportacion se hizo con una copia de la configuracion con `mtp_num_hidden_layers: 0`, sin modificar el resto de pesos ni ajustes.

La compresion se realiza con NNCF: la variante int8 cuantiza los pesos a 8 bits y la int4 aplica cuantizacion asimetrica data-free con group size 128. Los datasets referenciados en la model card son Teklia/IAM-line (lineas manuscritas en ingles), radhakrishnadeshpande/gnhk-pagelevel (paginas de escritura a mano) y nielsr/funsd (formularios escaneados). No se especifican el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realizo en CPU con decodificacion greedy sobre 200 lineas IAM y 200 campos FUNSD (subconjunto con semilla del conjunto de 1.000 lineas del modelo original).

## Capacidades

- Reconocimiento optico de caracteres generativo sobre imagenes: transcribe texto impreso y manuscrito a partir de una imagen y un prompt.
- Procesamiento de lineas manuscritas y de campos estructurados de formularios (FUNSD).
- Generacion de texto condicionada a imagen (pipeline `image-text-to-text`) con decodificacion greedy o muestreada.
- Multiples tareas a traves de prompts predefinidos incluidos en el repositorio (`PROMPTS`, `prepare_image`, `raw_prompt` en `mirage_ocr`).
- Ejecucion en CPU, GPU y NPU de Intel y en CPU de Apple silicon mediante OpenVINO Runtime.
- Soporte de tool calling, agentes, razonamiento multi-paso o vision general: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de notas manuscritas: a partir de una fotografia de una linea o pagina, se genera la transcripcion en ingles con un CER del 2,99 % en IAM-line (int8), adecuado para archivado personal o academico en equipos sin GPU.
- Extraccion de campos de formularios escaneados: los prompts de procesado permiten obtener los valores de los campos FUNSD con un CER del 3,31 % en la variante int8, util en digitalizacion documental de pequenos volumenes.
- Despliegue en portatiles y equipos de sobremesa con CPU Intel: la variante int8 (1.096 MiB) iguala al modelo BF16 original, de modo que se puede integrar un OCR de calidad en aplicaciones locales sin servicio en la nube.
- Procesado en dispositivos con NPU Intel: al estar exportado como OpenVINO IR, puede delegarse la inferencia a la NPU integrada para liberar CPU en aplicaciones de captura de documentos en tiempo real.
- Pipelines de OCR en lote sobre CPU: con decodificacion greedy y 160 tokens nuevos como maximo en el ejemplo, se puede procesar un conjunto de lineas o imagenes de forma determinista y reproductible.
- Prototipado rapido de aplicaciones OCR: el ejemplo de la model card con `OVModelForVisualCausalLM` y `AutoProcessor` permite integrar el modelo en scripts Python con pocas lineas.
- Uso en Apple silicon via CPU: la model card indica compatibilidad con CPUs de Apple silicon, lo que habilita OCR local en Mac sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluados en CPU con decodificacion greedy):

| Variante | Tamano | Compresion | CER, 200 lineas IAM test | CER, 200 campos FUNSD |
|---|---:|---|---:|---:|
| `int4/` | 868 MiB | pesos int4, data-free (asimetrica, group size 128) | 3,31 % | 3,42 % |
| `int8/` | 1.096 MiB | pesos int8 | 2,99 % | 3,31 % |
| Original BF16 (referencia) | no disponible | sin cuantizar | 2,98 % | 3,49 % |

Notas del autor: int8 iguala practicamente al original; int4 comete aproximadamente un 11 % mas de errores en escritura a mano (274 frente a 247 errores de caracter) y ninguno mas en campos impresos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explicita; el tamano de los artefactos es 868 MiB (int4) y 1.096 MiB (int8) en disco, por lo que la memoria de trabajo sera del orden de 1-2 GB segun el backend y la longitud de secuencia.
- GPUs recomendadas: no se indican modelos concretos; la model card menciona CPUs, GPUs y NPUs de Intel y CPUs de Apple silicon.
- Compatibilidad con GPU de consumo: no disponible; el modelo esta pensado para OpenVINO, no para CUDA.
- Opciones de despliegue: OpenVINO Runtime via `optimum.intel` (`OVModelForVisualCausalLM`) con subcarpetas `int4` o `int8`; existen variantes GGUF (`Ultimate-OCR-4-GGUF`) y MLX (`Ultimate-OCR-4-MLX`) en repos separados para otros backends.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR | Licencia | Formato |
|---|---|---|---|---|---|
| Ultimate-OCR-4-OpenVINO (int8) | no disponible | no disponible | CER 2,99 % IAM / 3,31 % FUNSD | Apache 2.0 | OpenVINO IR |
| Ultimate-OCR-4 (BF16 original) | no disponible | no disponible | CER 2,98 % IAM / 3,49 % FUNSD | Apache 2.0 | pesos Transformers |
| Ultimate-OCR-4-GGUF | no disponible | no disponible | no disponible | Apache 2.0 | GGUF |
| Ultimate-OCR-4-MLX | no disponible | no disponible | no disponible | Apache 2.0 | MLX |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo esta etiquetado solo para ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- La cuantizacion int4 degrada la escritura a mano (un 11 % mas de errores de caracter frente al original); para manuscritos conviene preferir int8.
- El checkpoint original declara una capa de multi-token prediction que no existe en los pesos entrenados; la exportacion elimina esa cabeza con `mtp_num_hidden_layers: 0`, por lo que no debe esperarse aceleracion por MTP.
- Riesgo de alucinacion en OCR generativo: al generar texto libremente, puede producir transcripciones plausibles pero incorrectas; no se documentan mecanismos de confianza o rechazo.
- El preprocesado y los prompts requieren utilidades especificas del repositorio (`mirage_ocr`), no incluidas en el paquete estandar de Transformers.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar las condiciones de los datasets de entrenamiento (IAM-line, gnhk-pagelevel, FUNSD) si se requiere trazabilidad de datos.
- No se documentan sesgos especificos, limites de longitud de contexto ni comportamiento con imagenes de baja calidad o resolucion.
- Repositorio con pocas descargas (31) y sin likes en el momento de la consulta; el mantenimiento y soporte dependen de un unico autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-OpenVINO
- Modelo original: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Version GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-GGUF
- Version MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-MLX
- Version Autocorrect: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ultimate-ocr-v4
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset Teklia/IAM-line: https://huggingface.co/datasets/Teklia/IAM-line
- Dataset gnhk-pagelevel: https://huggingface.co/datasets/radhakrishnadeshpande/gnhk-pagelevel
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd
