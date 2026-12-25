# gixio/NemoChonk-Flash-422B-A24B-EXL3-4bpw-Pruned-GiXiO

## Resumen

NemoChonk-Flash-422B-A24B-EXL3-4bpw-Pruned-GiXiO es una conversion comunitaria, realizada por el usuario gixio, del modelo Mistral NemoChonk Flash Preview (mistralai/NemoChonk-Flash-422B-A24B-Preview), un modelo de arquitectura Mixture-of-Experts con 422.000 millones de parametros totales, 24.000 millones activos y soporte de vision, razonamiento y prediccion multi-token (MTP). La conversion adapta los pesos originales a EXL3 a 4 bits por peso con libro de codigos MCG para su ejecucion en TensorFold, e incorpora una poda del 16,31 % de las unidades ocultas de los expertos enrutados.

El modelo esta pensado como una variante de despliegue de 193,6 GB de repositorio (180,29 GiB en 63 shards SafeTensors) que reduce el peso de la variante original mediante cuantizacion sin calibracion y poda de dimensiones nuladas. Su relevancia inmediata es de nicho: las pruebas publicadas por el autor se limitan a una instalacion de dos DGX Spark con dos ranks y peticiones cortas de verificacion, y no se ha evaluado la calidad de extremo a extremo ni publicado benchmarks.

No hay informacion sobre datos de entrenamiento, idiomas soportados ni resultados comparativos en la documentacion disponible; los datos numericos citados provienen unicamente de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base Mistral NemoChonk Flash Preview), con vision encoder y prediccion multi-token (MTP) |
| Parametros totales | 422.000 millones nominales (repositorio de 180,29 GiB en EXL3 4 bits; se han eliminado 22.148.692 de 135.790.592 unidades ocultas de expertos, un 16,31 %) |
| Parametros activos | 24.000 millones nominales (A24B) |
| Longitud de contexto | 524.288 tokens por peticion (incluida la respuesta), segun la configuracion de referencia de TensorFold (`--context 524288`) |
| Tipos de cuantizacion | EXL3 a 4 bits por peso con libro de codigos MCG; 63 shards SafeTensors; 334 proyecciones densas cuantizadas y 1.322 tensores (incluido el vision encoder) conservados byte a byte |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (con aviso de atribucion: 2026 - Mistral; el ID de HF figura como `other`) |
| Formato de pesos | SafeTensors (EXL3), 63 shards, 180,29 GiB; tokenizador Mistral Tekken original; index de pesos, tokenizador y ficheros de parametros incluidos junto a los shards |
| Expertos enrutados | 512 expertos en cada uno de 37 grupos, incluido MTP |
| Repositorio | 193,6 GB |
| Fecha de creacion | 2026-12-24 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview: un transformer Mixture-of-Experts con 422.000 millones de parametros totales y 24.000 millones activos, 512 expertos enrutados por grupo distribuidos en 37 grupos (incluido el modulo de prediccion multi-token), un encoder de vision para entradas de imagen y soporte de razonamiento mediante etiquetas think. La conversion no altera la topologia: mantiene todos los expertos enrutados y aplica una poda de unidades ocultas que elimina solo aquellas con pesos de salida completamente a cero (signed zero), rellenando las dimensiones restantes hasta multiplos de 128.

El proceso de conversion decodifica los pesos enrutados originales en MXFP4 y los recuantiza a EXL3 (4 bits por peso, libro de codigos MCG), ademas de cuantizar 334 proyecciones densas; los otros 1.322 tensores, incluido el vision encoder, se preservan byte a byte. El encoder de vision utiliza directamente los pesos oficiales de Mistral. La conversion no emplea corpus de calibracion y, segun el autor, la recuantizacion es con perdida: en una prueba sintetica con un experto por grupo, la similitud coseno media de salida respecto al original fue de 0,99363, una comprobacion numerica limitada a capas muestreadas. Para los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no hay informacion en la documentacion disponible.

## Capacidades

- Generacion de texto y soporte de entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento por defecto en modo thinking, activable con `--thinking` en la configuracion de servicio.
- Prediccion multi-token (MTP) verificada en el despliegue de referencia.
- Generacion concurrente (dos slots comparten una cache de prompt de 3 GiB).
- Gestion de contexto muy largo: hasta 524.288 tokens por peticion, incluida la respuesta.
- Segun la model card, el despliegue de referencia permite gestionar peticiones con texto e imagen y MTP; no se detallan capacidades adicionales de codigo, matematicas ni tool calling en la informacion disponible.

## Casos de uso

- Revision de documentos tecnicos largos con imagenes: el modelo puede procesar peticiones de hasta 524.288 tokens, lo que permite analizar manuales, informes o articulos extensos con figuras en una sola peticion, aunque requiere indicar el limite de contexto y una cache de prompt adecuada.
- Analisis de documentacion con capturas de pantalla: al aceptar entrada de imagen y texto, encaja en flujos de soporte interno que combinan texto extenso con capturas de interfaces o diagramas.
- Servicio de razonamiento conversacional con thinking por defecto: el modo thinking activo de forma predeterminada es adecuado para tareas que benefician una fase explicita de razonamiento antes de la respuesta, aunque el autor solo ha verificado peticiones cortas.
- Despliegue en infraestructura de dos nodos DGX Spark: el caso de uso validado por el autor es un servicio con dos ranks (`--tp 2 --parallel 2`), dos slots concurrentes y cache de prompt compartida de 3 GiB; sirve como referencia para laboratorios que quieran evaluar el modelo en ese hardware concreto.
- Generacion acelerada mediante MTP: en entornos donde el coste de decodificacion domina, la prediccion multi-token permite reducir pasos de generacion; en el despliegue de referencia se verifico en peticiones cortas.
- Evaluacion comparativa de cuantizacion en investigacion: el repositorio incluye GiXiO.json con hashes de origen y comprobaciones numericas, y SHA256SUMS, por lo que es un artefacto util para estudiar el efecto de EXL3 y de la poda sobre modelos MoE de gran tamano.
- Flujos documentales con recuperacion aumentada (RAG): la combinacion de contexto de 524.288 tokens y cache de prompt permite cargar contexto repetido entre peticiones, siempre que el presupuesto de memoria del despliegue lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de calidad es una similitud coseno media de 0,99363 frente al original en una prueba sintetica con un experto por grupo, que no constituye una evaluacion de extremo a extremo. Tampoco hay datos de latencia ni de throughput publicados; la model card indica que las pruebas de humo se realizaron con peticiones cortas en dos DGX Spark con dos ranks, dos slots concurrentes y una cache de prompt de 3 GiB compartida.

## Requisitos de hardware

- Peso en disco: 180,29 GiB en 63 shards SafeTensors (repositorio de 193,6 GB); es imprescindible descargar el repositorio completo y conservar el indice de pesos, el tokenizador y los ficheros de parametros junto a los shards.
- VRAM o memoria unificada estimada para inferencia: el checkpoint ocupa 180,29 GiB, por lo que el despliegue de referencia usa dos DGX Spark con una copia completa del checkpoint en cada maquina y una configuracion TensorFold de dos ranks (`--tp 2 --parallel 2`); no se publican cifras de memoria adicional para cache KV, activaciones ni vision.
- Hardware recomendado: no disponible fuera del entorno probado; la model card solo documenta dos DGX Spark con TensorFold y soporte CUDA para NemoChonk, EXL3 podado y vision.
- GPU de consumo: no disponible; el tamano del checkpoint excede la memoria de cualquier GPU de consumo y no se documenta ninguna configuracion con offload.
- Opciones de despliegue: exclusivamente una build de TensorFold con soporte CUDA para NemoChonk, EXL3 podado y vision; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. El repositorio no esta en formato GGUF.
- Verificacion de integridad: `sha256sum -c SHA256SUMS` tras la descarga.
- Latencia y throughput: no disponibles; solo se indica que el contexto es un limite por peticion y que las pruebas de humo no llenaron ambos contextos.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Estado de validacion |
|---|---|---|---|---|---|
| gixio/NemoChonk-Flash-422B-A24B-EXL3-4bpw-Pruned-GiXiO | 422B / 24B (poda del 16,31 % de unidades ocultas de expertos) | 524.288 tokens (configuracion de referencia) | EXL3 4 bits, MCG; 180,29 GiB | mistral-5-ecosystem-open-weight | Pruebas de humo cortas en 2x DGX Spark; sin benchmarks |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base) | 422B / 24B | no disponible | pesos originales en MXFP4 segun la model card | mistral-5-ecosystem-open-weight | Modelo oficial de referencia para la conversion |
| Otras variantes cuantizadas de NemoChonk Flash | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de benchmarks que permitan una comparacion de rendimiento entre estas filas. La diferencia verificable entre la variante GiXiO y el modelo base es la cuantizacion a EXL3 4 bits, la poda de dimensiones nulas y el formato de distribucion en 63 shards SafeTensors con checksums.

## Limitaciones y advertencias

- La recuantizacion es con perdida y se realizo sin corpus de calibracion; las comprobaciones numericas se limitan a capas muestreadas de una prueba sintetica y no se ha evaluado la calidad de extremo a extremo.
- La poda del 16,31 % de unidades ocultas de expertos puede afectar a capacidades no verificadas; las pruebas de humo solo cubrieron peticiones cortas.
- El modelo solo se ha verificado en dos DGX Spark con TensorFold en configuracion de dos ranks, con dos slots concurrentes y cache de prompt compartida de 3 GiB; no hay verificacion de concurrencia alta ni de llenado completo de los dos contextos de 524.288 tokens.
- La longitud de contexto de la fila tecnica (524.288) corresponde a un parametro de configuracion de servicio por peticion; no se confirma el maximo arquitectonico soportado por el modelo base.
- El despliegue depende de una build concreta de TensorFold con soporte CUDA para NemoChonk, EXL3 podado y vision; otros runtimes no estan soportados segun la informacion disponible.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la ficha y fue creado el 2026-12-24, por lo que no existe validacion independiente de la comunidad.
- La licencia queda etiquetada como `other` en Hugging Face con identificador mistral-5-ecosystem-open-weight; hay que revisar los terminos completos (incluida la atribucion a 2026 - Mistral) antes de cualquier uso comercial o redistribucion.
- Riesgo de alucinacion, sesgos conocidos y soporte multilingue: no disponible. No se documenta ninguna evaluacion de seguridad, sesgo ni comportamiento por idioma.
- El fichero LICENSE.md original se incluye en el repositorio; no se anaden condiciones adicionales segun la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gixio/NemoChonk-Flash-422B-A24B-EXL3-4bpw-Pruned-GiXiO
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Revision concreta del modelo base citada en la model card: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/5941d164b2d55751022d52304750b9878eafac29
- Fichero de conversion y comprobaciones numericas: https://huggingface.co/gixio/NemoChonk-Flash-422B-A24B-EXL3-4bpw-Pruned-GiXiO/blob/main/GiXiO.json
- Checksums de la release: https://huggingface.co/gixio/NemoChonk-Flash-422B-A24B-EXL3-4bpw-Pruned-GiXiO/blob/main/SHA256SUMS
- Licencia incluida en el repositorio: https://huggingface.co/gixio/NemoChonk-Flash-422B-A24B-EXL3-4bpw-Pruned-GiXiO/blob/main/LICENSE.md
- Otros enlaces (papers, blogs, demos, repos de TensorFold): no disponibles en la informacion proporcionada.
