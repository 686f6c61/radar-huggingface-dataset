# bonsaiai/plamo-embedding-1b

## Resumen

plamo-embedding-1b es un modelo de embeddings de frases desarrollado originalmente por Preferred Networks (PFN) para japones, con una dimensionalidad de salida de 2048 y orientado a tareas de busqueda semantica, clustering y clasificacion. Esta ficha concreta, publicada por bonsaiai, no es el modelo original en formato transformers ni ONNX, sino una conversion cuantizada del mismo para ejecutarse en unidades de procesamiento neuronal (NPU) de tres plataformas: AMD Ryzen AI (XDNA2), Apple Neural Engine (Core AI) y Qualcomm Hexagon (QNN v73 y v81).

El repositorio contiene exclusivamente los artefactos que necesita el runtime bonsaiai para ejecutar el modelo directamente sobre la NPU sin conversion previa: exportaciones IRON para AMD, exportaciones Core AI para Apple y paquetes de contexto precompilados para Hexagon, ademas de las tablas de embeddings y el tokenizer en la carpeta `any`. El modelo base es `pfnet/plamo-embedding-1b` en el commit `51507f82e5884f7a9f2306038cfd4104b56748de`.

Su relevancia actual radica en que permite ejecutar un modelo de embeddings de 1B parametros en hardware de consumo con NPU integrada (portatiles Copilot+ con Snapdragon X, equipos con Ryzen AI, Macs con chip de la serie M), reduciendo el consumo energetico y liberando la GPU para otras tareas. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para embeddings de frases (modelo base pfnet/plamo-embedding-1b); exportado a IRON (AMD), Core AI (Apple) y QNN (Qualcomm) |
| Parametros totales | 1B (segun el nombre del modelo base; no se detalla en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion propietaria del formato bonsaiai; se menciona LUT de 8 bits (`lut8`) en la exportacion Core AI; no se detallan esquemas adicionales |
| Idiomas soportados | Japones (modelo original de PFN); no se detalla la cobertura multilingue en la informacion disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos bonsaiai: `amd-npu2` (IRON), `coreai` (Core AI), `qnn-v73`/`qnn-v81` (contextos Hexagon), `tables.safetensors` (tablas de embeddings) |

## Arquitectura y entrenamiento

El modelo subyacente es `pfnet/plamo-embedding-1b`, un encoder transformer de aproximadamente 1000 millones de parametros disenado para producir embeddings de frases de 2048 dimensiones. La model card de este repositorio no describe el proceso de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO u objetivos contrastivos); esa informacion corresponde a la model card de PFN y no se incluye aqui.

La innovacion tecnica de esta publicacion es la conversion y el empaquetado para NPUs. Para AMD se usa una exportacion IRON; para Apple, una exportacion Core AI con tablas de consulta de 8 bits (`embed-r1-lut8-s128-s1024`), compilada en el dispositivo la primera vez o precompilada por chip (`coreai-h13g` a `coreai-h17g`); para Qualcomm, contextos precompilados por el driver del HTP (`qnn-v73` para Snapdragon X, `qnn-v81` para Snapdragon X2) que evitan descargar el checkpoint y compilar en el dispositivo. La carpeta `any` contiene las tablas de embeddings y el tokenizer compartidos por todas las plataformas.

## Capacidades

- Generacion de embeddings de frases de 2048 dimensiones para busqueda semantica, clustering y clasificacion.
- Similitud semantica y recuperacion de documentos (retrieval) en japones.
- Ejecucion sobre NPU sin GPU dedicada, con bajo consumo energetico.
- Despliegue en AMD Ryzen AI (XDNA2: Strix Point y posteriores), Apple Neural Engine (macOS 27 o superior) y Qualcomm Hexagon (Snapdragon X y X2 con Windows on Arm).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo de embeddings, no generativo).
- Capacidades multilingues: no detalladas; el modelo original esta orientado al japones.
- Capacidades especiales: ninguna adicional documentada (no hay modo thinking, vision ni audio).

## Casos de uso

- Busqueda semantica en corpus japoneses: el modelo genera embeddings de 2048 dimensiones que permiten indexar y recuperar documentos por similitud semantica en lugar de coincidencia lexica, adecuado para bases documentales en japones.
- Clustering de documentos y tickets de soporte: agrupacion no supervisada de textos por tematica usando los embeddings como caracteristicas de entrada a algoritmos como k-means o HDBSCAN, ejecutable en portatiles con NPU.
- Clasificacion de texto mediante embeddings: entrenamiento de clasificadores ligeros (regresion logistica, SVM) sobre los vectores generados, util para moderacion o categorizacion de contenido en japones.
- Deduplicacion y deteccion de near-duplicates: comparacion de similitud coseno entre embeddings para eliminar contenido repetido en pipelines de datos, con la ventaja de ejecutarse en la NPU sin ocupar la GPU.
- RAG (retrieval-augmented generation) en local: uso como recuperador en sistemas de preguntas y respuestas sobre documentacion japonesa, desplegado en equipos Copilot+ o Macs sin GPU dedicada.
- Procesamiento por lotes en el borde (edge): generacion de embeddings en dispositivos con NPU integrada para aplicaciones de privacidad (los datos no salen del equipo), como indexacion de correo o notas personales.
- Filtrado previo en pipelines de datos a gran escala: uso del modelo en portatiles o mini-PCs con Ryzen AI para preprocesar y enriquecer datos antes de enviarlos a clusters de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (el modelo se ejecuta en NPU, no en GPU).
- Memoria del sistema requerida: 8 GB minimos de maquina; consumo en ejecucion de 1,4 GB (Apple) o 2,1 GB (AMD y Qualcomm).
- Descarga segun plataforma: 2,14 GB (AMD XDNA2), 1,17 GB (Apple Core AI), 2,14 GB (Qualcomm Hexagon v73 y v81).
- Hardware compatible: AMD Ryzen AI (XDNA2, Strix Point y posteriores); Apple Neural Engine en cualquier Mac con Core AI (macOS 27 o superior); Qualcomm Hexagon NPU (Snapdragon X con qnn-v73, Snapdragon X2 con qnn-v81) en Windows on Arm.
- GPU dedicada: no necesaria; el modelo no esta pensado para ejecutarse en GPU.
- Opciones de despliegue: exclusivamente el runtime bonsaiai (`bonsaiai-chat -m plamo-embedding-1b`). No es compatible con transformers, llama.cpp ni ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion en NPU | Formato |
|---|---|---|---|---|---|
| bonsaiai/plamo-embedding-1b (esta ficha) | 1B | no disponible | Apache 2.0 | Si (AMD XDNA2, Apple ANE, Qualcomm Hexagon) | Artefactos bonsaiai |
| pfnet/plamo-embedding-1b (modelo base) | 1B | no disponible | Apache 2.0 | No (requiere GPU/CPU) | safetensors (transformers) |
| Otros modelos de embeddings de 1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni de otros modelos de embeddings comparables ejecutables en NPU.

## Limitaciones y advertencias

- El modelo solo funciona con el runtime bonsaiai; no es compatible con transformers, llama.cpp ni ONNX, lo que limita su portabilidad y su integracion en stacks existentes.
- La model card no documenta sesgos conocidos, riesgo de alucinacion (no aplica al ser un modelo de embeddings) ni limitaciones de contexto; esa informacion debe consultarse en la model card de PFN.
- El modelo original esta orientado al japones; la cobertura de otros idiomas no esta detallada y su rendimiento fuera del japones es incierto.
- La licencia Apache 2.0 permite uso comercial, pero cualquier uso derivado debe cumplir los terminos del modelo base de PFN.
- La ejecucion en Windows con AMD es experimental: la model card indica que solo se ha verificado en Linux y que Windows via XRT no esta comprobado.
- La version para Apple requiere macOS 27 o superior, lo que excluye versiones anteriores del sistema.
- El repositorio tiene un numero muy bajo de descargas (54) y cero likes, lo que sugiere poca validacion por parte de la comunidad.
- No se ofrecen garantias de latencia ni throughput en las plataformas soportadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/plamo-embedding-1b
- Modelo base: https://huggingface.co/pfnet/plamo-embedding-1b
- Licencia del modelo base: https://huggingface.co/pfnet/plamo-embedding-1b/blob/main/LICENSE.txt
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
