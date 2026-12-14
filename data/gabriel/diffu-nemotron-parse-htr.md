# Gabriel/diffu-nemotron-parse-htr

## Resumen

diffu-nemotron-parse-htr es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) especializado en paginas de registros de archivo suecos. Se trata de un ajuste fino (fine-tune) del modelo NVIDIA Nemotron 3.5 Parse, un modelo de 0,63 mil millones de parametros que procesa una imagen de pagina completa y devuelve su texto en orden de lectura, acompanado de una caja delimitadora (*bounding box*) y una clase para cada bloque detectado. El autor es el usuario Gabriel, responsable del proyecto diffu, y no es un lanzamiento oficial de NVIDIA.

El modelo resuelve un problema concreto: la digitalizacion y transcripcion automatica de documentos historicos manuscritos en sueco, una tarea para la que los OCR genericos rinden mal. Reporta un 4,55 % de tasa de error de caracteres (CER) sobre 974 paginas de volumenes no vistos en entrenamiento y un 5,23 % sobre las paginas de test. Su tamano compacto (0,63 B de parametros, repo de 8,2 GB) permite desplegarlo en una sola GPU, y se distribuye con un modelo borrador para decodificacion especulativa, una exportacion ONNX en float16 (1,4 GB) y paquetes para navegador con WebGPU.

Es relevante ahora porque combina tres piezas practicas para proyectos de patrimonio digital: un modelo base reciente de NVIDIA con soporte nativo en vLLM, un ajuste fino orientado a un dominio muy especifico (archivos historicos suecos) y artefactos de despliegue listos para produccion (Transformers, vLLM, ONNX, WebGPU). La licencia es openmdw-1.1, no una licencia de codigo abierto estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron Parse (transformer multimodal image-text-to-text); detalles internos no disponibles |
| Parametros totales | 630.800.504 (0,63 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (exportacion ONNX); bfloat16 en Transformers; otras no disponibles |
| Idiomas soportados | sueco (sv) |
| Licencia | openmdw-1.1 (etiquetada como "other") |
| Formato de pesos | safetensors (repo principal), ONNX (float16), paquetes WebGPU (onnxruntime-web) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de nvidia/Nemotron-3.5-Parse, un modelo multimodal de tipo image-text-to-text de 0,63 B de parametros. La arquitectura interna del modelo base (composicion exacta de vision encoder y decoder de lenguaje, tipo de atencion, etc.) no se detalla en la informacion disponible. El pipeline declarado es image-text-to-text y la libreria transformers, con codigo personalizado (`custom_code`) que requiere `trust_remote_code=True`.

El entrenamiento se realizo sobre paginas de registros de archivo manuscritos suecos, con el objetivo de leer la pagina completa en orden de lectura y emitir, por cada bloque, una caja delimitadora, una clase y el texto. La model card reporta evaluacion sobre 974 paginas de volumenes no vistos en entrenamiento (4,55 % CER) y sobre el conjunto de test (5,23 % CER). No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Como innovaciones practicas destacan un modelo borrador para decodificacion especulativa (DFlash2, que propone 16 tokens) y un procesador de logits para vLLM que evita la repeticion de n-gramas (no mas de 10 tokens de salida repetidos dos veces en una respuesta).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imagenes de pagina completa en sueco.
- Salida estructurada en Markdown con orden de lectura, caja delimitadora y clase por bloque.
- Procesamiento de una pagina por imagen en RGB (hay que cortar las aperturas de dos paginas por el pliegue).
- Generacion de texto condicionada por un prompt fijo de tarea con etiquetas especiales de prediccion de bbox, clases y texto.
- Decodificacion especulativa mediante el modelo borrador DFlash2 incluido.
- Despliegue en Transformers, vLLM (con soporte nativo de Nemotron 3.5 Parse) y ONNX Runtime, incluido WebGPU en navegador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo esta orientado a una unica tarea de lectura de pagina).
- Capacidades multilingues: limitadas al sueco segun los metadatos.

## Casos de uso

- Digitalizacion masiva de archivos historicos suecos: el modelo lee paginas completas de registros manuscritos y devuelve texto estructurado con cajas y clases, lo que permite indexar y buscar en colecciones digitalizadas sin transcripcion manual.
- Extraccion de metadatos de registros parroquiales o censales: al devolver bloques clasificados, se pueden aislar campos como nombres, fechas o localidades para poblar bases de datos genealogicas.
- Servicio de consulta en linea para investigadores: desplegado con vLLM y una API compatible con OpenAI, permite enviar imagenes de paginas y recibir transcripciones, con un rendimiento de aproximadamente 3,3 a 3,5 paginas por segundo en una sola GPU.
- Procesamiento por lotes en pipelines de patrimonio digital: la exportacion ONNX en float16 (1,4 GB) y el modelo borrador permiten integrar la lectura en flujos automatizados de ingestion de imagenes.
- Herramienta en navegador para consulta puntual: los paquetes WebGPU (onnxruntime-web, 1,44 GB con el modelo borrador) permiten transcribir una pagina localmente sin enviar la imagen a un servidor, util para archivos con restricciones de privacidad.
- Control de calidad de transcripciones existentes: comparar la salida del modelo con transcripciones humanas y usar el CER reportado (en torno al 5 %) para priorizar revisiones manuales.
- Prototipado rapido de aplicaciones de humanidades digitales: el tamano de 0,63 B y el soporte en Transformers permiten ejecutar el modelo en una GPU consumer para experimentos academicos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| CER en 974 paginas de volumenes no vistos | 4,55 % |
| CER en paginas de test | 5,23 % |
| CER ONNX float16 en paginas de test | 5,20 % |
| CER vLLM con procesador de logits (195 paginas de test) | 5,31 % |
| CER vLLM con deteccion de repeticion integrada y penalizacion 1,1 | 7,10 % |
| CER vLLM con borrador DFlash2 (195 paginas de test) | 5,32 % |
| CER Transformers con `no_repeat_ngram_size=10` (195 paginas de test) | 5,23 % |
| Paginas cortadas con procesador de logits | 0 de 195 |
| Paginas cortadas con deteccion integrada | 4 de 195 |
| Respuesta mas larga en 200 paginas de test | 1.182 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son especificas de la tarea HTR.

## Requisitos de hardware

- VRAM estimada: con 0,63 B de parametros, la inferencia en bfloat16 requiere del orden de 1,3 GB solo para pesos; con el procesador de imagenes y el modelo borrador, una GPU de 8-16 GB es suficiente. La cifra exacta no esta publicada.
- GPU recomendadas: cualquier GPU con soporte de bfloat16; el modelo base ha sido validado por NVIDIA en entornos con vLLM, y el fine-tune se ha probado en una sola GPU (modelo no especificado).
- GPU consumer: si, cabe en tarjetas consumer modernas (por ejemplo, RTX 4090 y similares) gracias a su tamano reducido.
- Despliegue: Transformers (`trust_remote_code=True`), vLLM (build con soporte nativo de Nemotron 3.5 Parse; se usaron `0.33.0rc1.dev234` y `0.32.1rc1.dev505`; la version estable 0.26.0 no lo soporta), ONNX Runtime (float16) y onnxruntime-web con WebGPU.
- Rendimiento: aproximadamente 3,3 a 3,5 paginas por segundo en vLLM con procesamiento de una pagina a la vez; el procesador de logits anade unos 0,02 ms por paso sin coste medible. La decodificacion especulativa con DFlash2 propone 16 tokens por paso; no se detalla la ganancia de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffu-nemotron-parse-htr | 0,63 B | no disponible | HTR sueco con salida estructurada | openmdw-1.1 | Hugging Face, ONNX, WebGPU |
| nvidia/Nemotron-3.5-Parse (modelo base) | 0,63 B | no disponible | Parseo de documentos (generico) | no disponible en la informacion | Hugging Face |
| OCR genericos (Tesseract, etc.) | no aplica | no aplica | OCR de texto impreso | variable | amplia |

La informacion disponible no incluye resultados comparativos con otros modelos HTR, por lo que no se puede establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para sueco y documentos de archivo manuscritos; su rendimiento en otros idiomas o en texto impreso no esta documentado.
- La licencia openmdw-1.1 no es una licencia de codigo abierto estandar; conviene revisar el archivo LICENSE antes de un uso comercial.
- No es un lanzamiento oficial de NVIDIA; es un fine-tune de un tercero sobre el modelo base, sin el respaldo del fabricante.
- Requiere cortar las aperturas de dos paginas por el pliegue y enviar una pagina por imagen en RGB; las imagenes mal preparadas pueden degradar el resultado.
- Riesgo de repeticion en listas largas o con puntos guia; se mitiga con `no_repeat_ngram_size=10` en Transformers o con el procesador de logits en vLLM. Sin esa proteccion, una pagina puede entrar en bucle hasta el limite de tokens.
- Una respuesta con `finish_reason == "length"` indica pagina incompleta y debe releerse o descartarse.
- El CER en torno al 5 % implica errores de transcripcion que requieren revision humana en contextos con exigencia de exactitud.
- El modelo base puede presentar sesgos derivados de los datos de entrenamiento; no se documentan sesgos especificos en la informacion disponible.
- La version estable de vLLM (0.26.0) no soporta el modelo; es necesario un build con soporte nativo de Nemotron 3.5 Parse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Proyecto diffu: https://github.com/Borg93/diffu2
- Modelo borrador DFlash2: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr/tree/main/dflash2
- Exportacion ONNX: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr/tree/main/onnx
- Paquetes WebGPU: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr/tree/main/onnx/web
