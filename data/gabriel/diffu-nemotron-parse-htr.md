# Gabriel/diffu-nemotron-parse-htr

## Resumen

diffu-nemotron-parse-htr es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en ingles) especializado en paginas completas de registros de archivo suecos. Se trata de un fine-tune del modelo NVIDIA Nemotron 3.5 Parse, desarrollado por el autor independiente Gabriel como parte del proyecto diffu, y no constituye una version oficial de NVIDIA. El modelo recibe como entrada la imagen de una pagina completa en RGB y devuelve el texto de la pagina en orden de lectura, acompanado de un cuadro delimitador (bounding box) y una clase para cada bloque detectado.

Con 630,8 millones de parametros totales (0,63 B), el modelo se posiciona en la gama ligera, lo que facilita su despliegue tanto en Transformers como en vLLM. Su relevancia actual radica en que aborda una tarea concreta y dificil —la transcripcion de documentos historicos manuscritos en sueco— con una tasa de error de caracter (CER) del 4,55 % sobre 974 paginas de volumenes no vistos en entrenamiento y del 5,23 % sobre las paginas de test, cifras competitivas para una tarea de esta naturaleza.

El modelo se distribuye con un modelo borrador (draft model) para decodificacion especulativa bajo el nombre DFlash2, asi como una exportacion a ONNX en float16 de 1,4 GB que obtiene un 5,20 % en las mismas paginas de test. La licencia es openmdw-1.1 y el unico idioma declarado es el sueco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text basado en Nemotron 3.5 Parse) |
| Parametros totales | 630.800.504 (0,63 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (exportacion ONNX); bfloat16 en Transformers; no se detallan otras |
| Idiomas soportados | sueco (sv) |
| Licencia | openmdw-1.1 (etiquetada como "other") |
| Formato de pesos | safetensors, ONNX (float16, 1,4 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. El modelo es un fine-tune de NVIDIA Nemotron 3.5 Parse, un modelo multimodal de tipo image-text-to-text con 0,63 B de parametros, y se ejecuta mediante `trust_remote_code`, lo que implica que incorpora codigo personalizado en el repositorio. El pipeline declarado es image-text-to-text y la libreria es Transformers.

En cuanto al entrenamiento, la model card indica que el modelo fue ajustado para leer paginas de registros de archivo manuscritos suecos y que se evaluo sobre 974 paginas de volumenes no vistos durante el entrenamiento, con un CER del 4,55 %, y sobre un conjunto de test con un CER del 5,23 %. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Como innovacion tecnica destacable, el modelo incluye un modelo borrador DFlash2 que propone 16 tokens por paso y que el modelo principal verifica en una sola pasada, acelerando la decodificacion mediante decodificacion especulativa.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre paginas completas de documentos de archivo.
- Reconocimiento optico de caracteres (OCR) combinado con HTR en el mismo pipeline.
- Salida estructurada en Markdown con bounding boxes y clases por bloque, en orden de lectura.
- Procesamiento de una pagina por imagen en formato RGB (es necesario cortar las aperturas de dos paginas por el pliegue).
- Generacion de texto condicionada por una prompt fija de tarea (`<predict_bbox><predict_classes><output_markdown><predict_text_in_pic>`).
- Soporte de decodificacion especulativa mediante el modelo borrador DFlash2 incluido en el repositorio.
- Ejecucion tanto en Transformers como en vLLM (con soporte nativo de Nemotron 3.5 Parse en versiones concretas de vLLM).
- Capacidad multilingue limitada al sueco segun la model card.
- No se documentan capacidades de tool calling, function calling, agentes ni modos de razonamiento extendido.

## Casos de uso

- Digitalizacion de archivos historicos suecos: el modelo transcribe paginas completas de registros manuscritos y devuelve el texto en orden de lectura con bounding boxes, lo que permite generar transcripciones alineadas espacialmente con la imagen original para su publicacion en portales de archivo.
- Extraccion estructurada de inventarios y listas: gracias a la salida Markdown con clases por bloque y al procesador `no_repeat_ngram` que evita bucles en listas con puntos guia (`. . . . .`), el modelo es adecuado para inventories y registros con estructura repetitiva.
- Procesamiento por lotes en servidor: con vLLM y el modelo borrador DFlash2, se pueden servir muchas paginas de forma concurrente a traves de una API compatible con OpenAI, lo que encaja en pipelines de digitalizacion masiva.
- Investigacion genealogica y demografica: la transcripcion de registros parroquiales y censos suecos manuscritos facilita la busqueda y el analisis de datos historicos de poblacion.
- Despliegue en entornos con recursos limitados: con 0,63 B de parametros y una exportacion ONNX de 1,4 GB en float16, el modelo puede ejecutarse en infraestructura modesta frente a modelos multimodales de mayor tamano.
- Integracion en flujos de curaduria documental: la salida con bounding boxes y clases permite a un revisor humano validar y corregir la transcripcion bloque a bloque sobre la imagen original.
- Preservacion digital y acceso abierto: la transcripcion automatica reduce el coste de hacer accesibles colecciones manuscritas que de otro modo requeririan transcripcion manual.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (Transformers, `no_repeat_ngram_size=10`) | 5,23 % | paginas de test |
| CER (Transformers) | 4,55 % | 974 paginas de volumenes no vistos |
| CER (ONNX float16) | 5,20 % | mismas paginas de test |
| CER (vLLM, procesador `no_repeat_ngram`, penalty 1.0) | 5,31 % | 195 paginas de test |
| CER (vLLM, `repetition_detection` integrado, penalty 1.1) | 7,10 % | 195 paginas de test |
| CER (vLLM con borrador DFlash2) | 5,32 % | 195 paginas de test |
| Paginas cortadas (procesador `no_repeat_ngram`) | 0 | 195 paginas de test |
| Paginas cortadas (`repetition_detection` integrado) | 4 | 195 paginas de test |
| Respuesta mas larga | 1.182 tokens | 200 paginas de test |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,63 B de parametros en bfloat16 el peso del modelo ronda 1,3 GB, y la exportacion ONNX en float16 ocupa 1,4 GB, por lo que el modelo es ligero en memoria.
- GPU recomendadas: no se especifican modelos concretos; el ejemplo de la model card usa `cuda` con `dtype=torch.bfloat16`.
- Cabe en GPU de consumo: si, dado el tamano del modelo (0,63 B) y la exportacion ONNX de 1,4 GB, aunque la model card no lo confirma explicitamente.
- Opciones de despliegue: Transformers (con `trust_remote_code=True`), vLLM (se requiere una build con soporte nativo de Nemotron 3.5 Parse; se usaron `0.33.0rc1.dev234` y NVIDIA valido `0.32.1rc1.dev505`; la version estable 0.26.0 no lo soporta) y ONNX Runtime para la exportacion ONNX.
- Latencia y throughput: no se proporcionan cifras absolutas; la model card indica que el procesador de logits anade aproximadamente 0,02 ms por paso y que no tiene coste medible en velocidad. El modelo borrador DFlash2 propone 16 tokens por paso para acelerar la decodificacion.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico modelo de referencia mencionado es el modelo base NVIDIA Nemotron 3.5 Parse, del que este es un fine-tune, pero no se ofrecen sus metricas para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffu-nemotron-parse-htr | 0,63 B | no disponible | 5,23 % (test) | openmdw-1.1 | Hugging Face |
| NVIDIA Nemotron 3.5 Parse | 0,63 B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo solo esta declarado para sueco; no se garantiza su funcionamiento en otros idiomas.
- Procesa una sola pagina por imagen: es necesario cortar las aperturas de dos paginas por el pliegue antes de la inferencia.
- Riesgo de repeticion en listas largas: sin `no_repeat_ngram_size=10` en Transformers o sin el procesador `no_repeat_ngram` en vLLM, el modelo puede quedar atrapado en secuencias repetidas (por ejemplo, puntos guia) y perder el resto de la pagina.
- El detector `repetition_detection` integrado de vLLM puede truncar la respuesta en listas con puntos guia, aumentando el CER al 7,10 % y cortando paginas; se recomienda el procesador incluido.
- Una respuesta con `finish_reason == "length"` indica una pagina incompleta que debe releerse o descartarse.
- El procesador de logits esta escrito para Model Runner V2 de vLLM y solo se ha probado en `0.33.0rc1.dev234`; otras versiones pueden no ser compatibles.
- La version estable de vLLM 0.26.0 no soporta el modelo; se requiere una build con soporte nativo de Nemotron 3.5 Parse.
- No es una version oficial de NVIDIA y no cuenta con el respaldo del fabricante.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas; al ser un modelo de transcripcion, los errores se manifiestan como caracteres mal reconocidos.
- La licencia openmdw-1.1 esta etiquetada como "other"; conviene revisar el archivo LICENSE del repositorio antes de un uso comercial.
- No se dispone de informacion sobre la longitud de contexto ni sobre el comportamiento con documentos de otros idiomas o caligrafias distintas de las suecas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr
- Modelo base NVIDIA Nemotron 3.5 Parse: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Proyecto diffu: https://github.com/Borg93/diffu2
- Modelo borrador DFlash2: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr/tree/main/dflash2 (referenciado como `dflash2/README.md`)
- Exportacion ONNX: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr/tree/main/onnx (referenciado como `onnx/README.md`)
