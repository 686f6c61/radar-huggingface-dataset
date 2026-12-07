# kusuriya-labs/Qwen3.8-27B-EXL3-INT8-3.05bpw

## Resumen

Qwen3.8-27B-EXL3-INT8-3.05bpw es una cuantizacion del modelo multimodal Qwen3.8-27B, publicada por el usuario kusuriya-labs. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer multimodal de tipo image-text-to-text, y esta version concreta aplica el esquema de cuantizacion EXL3-INT8 del runtime shelf, orientado a GPUs AMD con ROCm. El objetivo es reducir el peso del decodificador del modelo de lenguaje a unos 3,05 bits por peso, manteniendo la cabeza LM y la torre de vision a 6 bits y el modulo MTP a 4 bits.

La relevancia de esta publicacion es fundamentalmente practica: permite ejecutar un modelo multimodal de gran tamano en una unica GPU de consumo o de gama profesional con 16-32 GiB de VRAM, usando un runtime especializado (shelf) en lugar de Transformers o vLLM. No se trata de pesos estandar: el codebook mul24 de EXL3 y la rejilla INT8 fija hacen que las herramientas convencionales no puedan decodificar correctamente estos tensores.

El repositorio ocupa 20,9 GB y contiene unos 6.849.910.144 parametros en safetensors. La model card reporta mediciones de calidad (KLD frente a BF16), velocidad de prefill y decode, y asignacion de memoria para distintas longitudes de contexto en una Radeon AI PRO R9700 de 32 GiB. No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.8-27B, con torre de vision y modulo MTP; cuantizacion EXL3-INT8 con codebook mul24 |
| Parametros totales | 6.849.910.144 (segun safetensors del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 131.072 tokens medidos en asignacion de memoria con KV octave:c5v5; no se especifica el maximo nativo del modelo base |
| Tipos de cuantizacion | EXL3-INT8 a 3,05 bpw en el decodificador LM; 6 bits en LM head y torre de vision; 4 bits en MTP; embeddings, norms y controles recurrentes sin cuantizar |
| Idiomas soportados | no disponible (la model card solo menciona pruebas con prompts en japones e ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (index + configuracion + tokenizer + preprocessor); no compatible con Transformers ni vLLM estandar |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal que procesa texto e imagenes (pipeline image-text-to-text), con una torre de vision separada y un modulo MTP (multi-token prediction) para decodificacion especulativa. Esta publicacion no entrena el modelo, sino que lo cuantiza: el decodificador del lenguaje se comprime a 3,05 bits por peso mediante EXL3-INT8, una variante del esquema trellis EXL3 en la que los pesos decodificados caen en una rejilla INT8 fija identificada por el marcador mul24 (`0x00DCD12D` en el campo `.mul1` de cada capa lineal). La calibracion se realizo con 250 filas de 2.048 tokens.

La innovacion tecnica clave es el formato EXL3-INT8 en si: no es una cuantizacion GPTQ/AWQ convencional y no puede reproducirse modificando metadatos de un checkpoint EXL3 estandar. El `config.json` conserva la etiqueta heredada `codebook: mul1`, mientras que `quantization_config.json` identifica el formato como `exl3-int8`. El runtime necesario es shelf, que implementa la decodificacion correcta del codebook y soporta KV cache en BF16 o en formato comprimido octave:c5v5. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, segun el pipeline declarado (conversational).
- Procesamiento de imagenes y texto combinados (image-text-to-text), aunque la model card advierte que el comportamiento de la torre de vision no se evaluo en esta cuantizacion.
- Generacion de codigo: las pruebas de decode especulativo se hicieron sobre tareas de edicion de codigo en ingles y japones.
- Razonamiento multi-step y uso como agente: el modulo MTP y el soporte de decodificacion especulativa con un drafter EXL3-INT8 de 4 bpw estan presentes en el repo, aunque su comportamiento no se valido en esta ficha.
- Capacidades multilingues: se verifico coherencia en japones e ingles con 64 tokens generados en cada caso; el resto de idiomas no esta documentado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU AMD de consumo: con KV octave:c5v5 y una arena de 14,5 GiB, el modelo cabe en una GPU de 16 GiB para contextos de hasta 65.536 tokens, lo que permite ejecutar un multimodal de gran tamano en estaciones de trabajo con ROCm sin GPUs de datacenter.
- Asistente de codigo en estacion de trabajo: las pruebas de decode especulativo alcanzaron 104,66 tok/s en tareas de edicion de codigo con entradas de 2k, 8k y 16k tokens, adecuado para autocompletado e iteracion rapida en IDE.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede extraer y razonar sobre capturas, diagramas o formularios escaneados, aunque la calidad de vision en esta cuantizacion no esta medida y requiere validacion previa.
- Analisis de repositorios y contexto largo: con 65.536 tokens de contexto en 16 GiB (o 131.072 en 32 GiB con arena de 20 GiB), sirve para resumir y responder preguntas sobre bases de codigo o documentacion extensa.
- Servicio de inferencia de baja concurrencia en una sola GPU: el prefill medido de 2.350,8 tok/s y el decode de 35,18 tok/s sin especulacion permiten atender cargas ligeras de un solo usuario o pocos usuarios concurrentes con latencia aceptable.
- Experimentacion e investigacion en cuantizacion: el repo incluye mediciones reproducibles de KLD, top-1 agreement y asignacion de memoria, util para estudiar el compromiso calidad/memoria de EXL3-INT8 a 3,05 bpw frente a 4 bpw.
- Prototipado de pipelines multimodales en ROCm: permite validar flujos de imagen-texto en hardware AMD antes de escalar a versiones de mayor precision o a GPUs de datacenter.

## Benchmarks y rendimiento

Calidad frente a referencia BF16 (8 casos, 2.632 posiciones, KL en nats, temperatura 1):

| Modelo | KLD medio | Top-1 agreement |
|---|---:|---:|
| Este modelo 3,05 bpw, ejecucion 1 | 0,059129 | 91,3374% |
| Este modelo 3,05 bpw, ejecucion 2 | 0,059129 | 91,3374% |
| EXL3-INT8 4 bpw (medicion previa) | 0,020745 | 94,8708% |

Velocidad en una Radeon AI PRO R9700 (32 GiB, ROCm 10.2), una peticion, sin decodificacion especulativa:

| Carga | Mediana | Rango |
|---|---:|---:|
| Prefill, 2.048 tokens | 1.147,38 tok/s | 1.144,89-1.148,73 |
| Decode, contexto 2.048, 128 tokens | 29,09 tok/s | 29,07-29,11 |
| Prefill ordinario, 2.048 tokens (medicion posterior) | 2.350,8 tok/s | no disponible |
| Decode ordinario, contexto 2.048 (medicion posterior) | 35,18 tok/s | no disponible |
| Decode con drafter EXL3-INT8 4 bpw DFlash2 | 104,66 tok/s (media de 6 tareas) | no disponible |

Asignacion de memoria (una peticion, cache de prefijo desactivada, page size 16):

| Tipo de KV | Longitud maxima | Arena | Pico de GPU | Cabe en 16 GiB |
|---|---:|---:|---:|---|
| BF16 | 8.192 | 14,5 GiB | 14,82 GiB | si |
| BF16 | 32.768 | 18 GiB | 18,32 GiB | no |
| octave:c5v5 | 65.536 | 14,5 GiB | 14,82 GiB | si |
| octave:c5v5 | 131.072 | 20 GiB | 20,32 GiB | no |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 14,82 GiB de pico con KV octave:c5v5 y arena de 14,5 GiB para contextos de hasta 65.536 tokens; unos 20,32 GiB para 131.072 tokens; con KV BF16, 18,32 GiB para 32.768 tokens y 24,32 GiB para 65.536.
- GPU probada: Radeon AI PRO R9700 (32 GiB, gfx1201) con ROCm 10.2.
- Cabe en GPU de consumo de 16 GiB con KV octave:c5v5 hasta 65.536 tokens, segun el criterio de screening de la model card (pico aproximado de 15 GiB o menos); no se probo en una RX 9070 XT de 16 GiB.
- Despliegue: exclusivamente mediante el runtime shelf (repositorio publico en GitHub); no es compatible con Transformers, vLLM, llama.cpp ni Ollama en su forma actual.
- Decodificacion especulativa: soportada con un drafter EXL3-INT8 de 4 bpw (DFlash2), que eleva el decode de 35,18 a 104,66 tok/s en las pruebas.
- Throughput y latencia: ver tabla de benchmarks; son observaciones de un unico sistema, no garantias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD vs BF16) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (3,05 bpw) | 6.849.910.144 | hasta 131.072 (medido) | 0,059129 | apache-2.0 | Hugging Face, runtime shelf |
| EXL3-INT8 4 bpw del mismo base | no disponible | no disponible | 0,020745 | apache-2.0 (presumible) | Hugging Face |
| Qwen3.8-27B base (BF16) | no disponible | no disponible | referencia | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No son pesos estandar de Transformers ni de vLLM; el ExLlamaV3 original no decodifica correctamente el codebook alterado. Solo shelf los ejecuta de forma fiable.
- La calidad medida es inferior a la variante de 4 bpw del mismo esquema (KLD 0,059 frente a 0,021; top-1 91,34% frente a 94,87%), por lo que hay una perdida tangible de fidelidad respecto al BF16.
- La concordancia top-1 por caso cae al 82,17% en los casos de prosa en ingles y japones, de modo que el agregado no representa igual de bien todos los prompts.
- Las mediciones de calidad incluyen diferencias de runtime y de precision de KV (referencia llama.cpp con KV FP16 frente a shelf con KV BF16), no solo el efecto de la cuantizacion.
- El comportamiento de la torre de vision y del modulo MTP no se evaluo; no hay garantia de calidad multimodal en esta cuantizacion.
- Las mediciones de memoria son de asignacion para la longitud maxima configurada, no de generacion sobre un contexto largo completamente poblado; los exitos con arenas grandes no establecen el minimo real ni el maximo de contexto en una GPU de 16 GiB.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben evaluarse antes de uso en produccion.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del runtime shelf.
- Los resultados de velocidad son observaciones de un unico sistema con ROCm 10.2 y no constituyen garantias de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.8-27B-EXL3-INT8-3.05bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime shelf (GitHub): https://github.com/kusuriya-labs/shelf
- Informe de calidad de prefill EXL3-INT8: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/perf/exl3-int8-prefill-quality.md
- Informe de benchmark en R9700: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/perf/engine-compare-qwen38-27b-r9700.en.md
