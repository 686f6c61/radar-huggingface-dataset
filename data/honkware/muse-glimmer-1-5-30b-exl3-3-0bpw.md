# Honkware/Muse-Glimmer-1.5-30B-exl3-3.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-3.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Honkware. El modelo base es un transformer denso de 30.000 millones de parametros y 52 capas con capacidad de vision (pipeline image-text-to-text), y esta version lo comprime a 3,0 bits por peso (bpw) para reducir el peso de los pesos a unos 12,8 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B con entrada de imagen en hardware de consumo de gama alta, algo inviable con los pesos originales en bf16 (que rondarian los 60 GB). La cuantizacion mantiene la torre de vision a 6 bits y el resto de la red a 3,0 bpw con codebook `mul1`, lo que busca un equilibrio entre huella de memoria y fidelidad numerica.

El repositorio se publico el 18 de diciembre de 2026, no registra descargas ni likes, y la model card no incluye datos de entrenamiento, benchmarks ni idiomas soportados del modelo base. Toda la informacion tecnica disponible proviene de la configuracion de cuantizacion y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas (segun la model card del quant) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,0 bpw; cabeceras a 6 bits; torre de vision a 6 bits; codebook `mul1` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | EXL3 (ExLlamaV3), libreria `exllamav3` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parametros con 52 capas y soporte multimodal de imagen a texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruccion tuning, ya que la model card del repositorio cuantizado no las detalla.

La cuantizacion se realizo con BlockQuant sobre el modelo base, usando 128 filas de calibracion y 2048 columnas de calibracion con una mezcla de datos de exllamav3 (c4, code, multilingual, technical, tiny, wiki). El formato EXL3 emplea un codebook `mul1` y modo paralelo habilitado. La torre de vision se mantiene a 6 bits para preservar la calidad de la codificacion visual, mientras que las capas del lenguaje se comprimen a 3,0 bpw. El repositorio declara `inference: false`, por lo que no se ofrece una demo de inferencia alojada.

## Capacidades

- Generacion de texto y razonamiento a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y extraccion de informacion de capturas o documentos, segun el etiquetado `vision` del repositorio.
- Generacion de codigo y matematicas: no confirmado en la informacion disponible; depende de las capacidades del modelo base, no documentadas aqui.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas del modelo base no estan documentados en esta ficha.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos escaneados y capturas: el modelo recibe imagen y texto y puede extraer campos, resumir facturas o interpretar formularios. Es adecuado porque el pipeline image-text-to-text permite combinar OCR implicito con generacion de texto en una sola pasada.
- Asistencia visual en escritorio: integrado via TabbyAPI como servidor compatible con OpenAI, un cliente local puede enviar imagenes de pantalla y recibir explicaciones o pasos de resolucion de problemas.
- Moderacion y etiquetado de contenido visual: clasificacion y descripcion de imagenes en lotes usando el API Python de ExLlamaV3, aprovechando que el modelo cabe en una GPU de consumo.
- Prototipado de agentes multimodales: al exponer una API compatible con OpenAI mediante TabbyAPI, se puede conectar a frameworks de agentes que esperan ese contrato, con la ventaja de que el modelo se ejecuta en local.
- Educacion y accesibilidad: generar descripciones alternativas de imagenes o explicar diagramas tecnicos a usuarios con discapacidad visual, en un despliegue sin dependencia de la nube.
- Investigacion academica con presupuesto limitado: evaluar un modelo de 30B multimodal en una unica RTX 4090 o A6000 sin necesidad de infraestructura de centro de datos, gracias a los 12,8 GB de pesos.
- Generacion aumentada por recuperacion con imagenes: combinar el modelo con un indice vectorial para responder preguntas sobre capturas de pantalla archivadas, usando la ventana de contexto del modelo base (no documentada en esta ficha).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,8 GB solo para los pesos; con cache KV y overhead de ExLlamaV3, se recomienda al menos 16 GB de VRAM para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 Super (16 GB, justo), A6000 (48 GB) y A100/H100 para mayor margen de contexto.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas, siempre que se limite la longitud de contexto y el tamano de lote.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui con el loader ExLlamaV3 y la API Python directa de ExLlamaV3. No es compatible con llama.cpp, Ollama ni vLLM, ya que el formato EXL3 es especifico de ExLlamaV3.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-3.0bpw | 30B denso | no disponible | EXL3 3,0 bpw | Apache 2.0 | Hugging Face (Honkware) |
| Muse-Glimmer-1.5-30B (base) | 30B denso | no disponible | safetensors (bf16/fp16) | Apache 2.0 | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B EXL3 4,0 bpw | 30B denso | no disponible | EXL3 4,0 bpw (~16 GB) | Apache 2.0 | Hugging Face (Honkware, en cola) |
| Muse-Glimmer-1.5-30B EXL3 6,0 bpw | 30B denso | no disponible | EXL3 6,0 bpw (~24 GB) | Apache 2.0 | Hugging Face (Honkware, en cola) |

Las alternativas de otros autores en el mismo tamano y tarea no estan documentadas en la informacion disponible; la comparativa se limita a las variantes del mismo modelo base y de la misma coleccion de cuantizaciones.

## Limitaciones y advertencias

- La cuantizacion a 3,0 bpw introduce perdida de calidad respecto al modelo base en bf16; el impacto exacto no esta medido en la informacion disponible.
- La torre de vision se mantiene a 6 bits, pero el resto de la red a 3,0 bpw puede degradar tareas que requieren precision numerica, como calculo o generacion de codigo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluacion publicada en esta ficha.
- Sesgos conocidos: no disponible; dependen del dataset de entrenamiento del modelo base, no documentado aqui.
- Idiomas soportados: no disponible; no se puede garantizar calidad en castellano ni en otros idiomas.
- Longitud de contexto: no disponible; el uso de contextos largos con 3,0 bpw puede aumentar el consumo de VRAM por la cache KV.
- Restricciones de licencia: Apache 2.0, heredada del modelo base; la cuantizacion no anade restricciones, pero se recomienda revisar la documentacion de seguridad y terminos del repositorio upstream.
- Compatibilidad: exclusiva de ExLlamaV3; no se puede cargar en llama.cpp, Ollama, vLLM ni TGI.
- El repositorio tiene 0 descargas y 0 likes y se creo el 18 de diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- El campo `inference: false` indica que no se ofrece endpoint de inferencia alojado en Hugging Face.

## Enlaces

- Repositorio del quant: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
