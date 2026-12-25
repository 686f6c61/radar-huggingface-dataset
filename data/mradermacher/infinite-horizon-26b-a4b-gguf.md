# mradermacher/Infinite-Horizon-26B-A4B-GGUF

## Resumen

Infinite-Horizon-26B-A4B-GGUF es una coleccion de cuantizaciones GGUF estaticas del modelo Sorihon/Infinite-Horizon-26B-A4B, publicadas por mradermacher. No se trata de un modelo original, sino de una redistribucion cuantizada en formatos de la familia K-quant (Q2_K hasta Q8_0) pensada para ejecucion local con llama.cpp y derivados, ampliando el acceso al modelo base en hardware sin GPU de gran VRAM.

El modelo base tiene aproximadamente 25.971.339.550 parametros segun los metadatos del Hub y esta etiquetado con las etiquetas mergekit y merge, lo que indica que su origen es una fusion de pesos. La nomenclatura A4B sugiere una arquitectura de mezcla de expertos con unos 4.000 millones de parametros activos, aunque esta cifra no se confirma en la documentacion disponible. El modelo se declara unicamente para ingles.

Su relevancia practica radica en que permite desplegar un modelo de aproximadamente 26.000 millones de parametros en equipos de consumo mediante cuantizacion de 2 a 8 bits, con repositorios de entre 10,9 y 27,7 GB por fichero. La ficha del repositorio no incluye informacion sobre la licencia, el contexto maximo ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de un merge (etiquetas mergekit, merge); arquitectura interna no detallada |
| Parametros totales | 25.971.339.550 |
| Parametros activos | Inferido por nomenclatura A4B: aproximadamente 4.000 millones (no confirmado en la documentacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS y x-f16, segun las etiquetas de la model card |
| Idiomas soportados | Ingles |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato transformes |

## Arquitectura y entrenamiento

El repositorio contiene unicamente cuantizaciones estaticas del modelo base Sorihon/Infinite-Horizon-26B-A4B, generadas con un proceso de cuantizacion version 2 y `output_tensor_quantised: 1`. Las etiquetas indican que el modelo base es una fusion construida con mergekit, pero no se documenta la receta de fusion, los modelos de origen ni el esquema de mezcla de expertos. Tampoco se especifica si el modelo base incorpora atencion lineal, decodificacion especulativa u otra innovacion tecnica.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos ni sobre etapas de alineacion como RLHF o DPO. El campo `skip_mmproj: 1` sugiere que la cuantizacion ha omitido el proyector multimodal, si lo hubiera; el repositorio no incluye pesos de vision. El proceso de cuantizacion es estatico: el autor indica que no ha generado cuantizaciones ponderadas ni con imatrix, por lo que no hay variantes IQ de la familia K salvo IQ4_XS listada en las etiquetas.

## Capacidades

- Generacion de texto en ingles, condicionada por la naturaleza del modelo base y por la ausencia de documentacion detallada.
- Razonamiento y generacion de codigo: no confirmados en la model card, pero esperables en un modelo de este tamano y categoria.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multipaso: no disponible.
- Capacidades multilingues: unicamente ingles declarado.
- Modo de razonamiento explicito, vision o audio: no disponible.
- Ejecucion local en CPU y GPU mediante llama.cpp, Ollama y otros backends compatibles con GGUF.

## Casos de uso

- Despliegue local en estaciones de trabajo: con las cuantizaciones Q4_K_M (17,3 GB) o Q4_K_S (16,0 GB) el modelo puede ejecutarse en una GPU de consumo de 24 GB de VRAM, como una RTX 4090, cubriendo la mayor parte del peso en memoria.
- Servicio de generacion de texto en ingles en entornos con GPU limitada: las variantes Q3_K_S (12,6 GB) y Q3_K_M (13,7 GB) permiten encajar el modelo en tarjetas de 16 GB con cuantizacion agresiva.
- Integracion en aplicaciones de escritorio o servidores sin GPU: las cuantizaciones Q2_K (10,9 GB) y Q3_K permiten ejecucion en CPU con llama.cpp, asumiendo la perdida de calidad propia de 2 y 3 bits.
- Experimentacion con modelos fusionados: util para investigadores que quieran evaluar en local el resultado de un merge sin necesidad de servir el modelo base en precision completa.
- Prototipado de asistentes conversacionales en ingles: el formato GGUF permite levantar endpoints compatibles con la API de OpenAI mediante servidores locales, lo que facilita pruebas de integracion.
- Evaluacion comparativa de cuantizaciones: el repositorio oferta un abanico de once variantes que permite medir la degradacion por nivel de cuantizacion en una misma tarea.
- Inferencia en entornos air-gapped: al distribuirse como ficheros GGUF autocontenidos, el modelo puede trasladarse a redes aisladas sin dependencias de descarga en tiempo de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del repositorio cuantizado ni los metadatos del Hub incluyen metricas de MMLU, HumanEval, GSM8K u otras evaluaciones, ni del modelo base citado.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion: Q2_K en torno a 11 GB, Q3_K_S 12,6 GB, Q3_K_M 13,7 GB, Q4_K_S 16,0 GB, Q4_K_M 17,3 GB y Q8_0 27,7 GB de fichero, a los que se suma la cache KV que depende del contexto configurado.
- GPU recomendadas: para Q4_K_M o Q4_K_S, tarjetas de 24 GB como RTX 4090, RTX 3090, L4, A10G o A40; para Q8_0 conviene una GPU de 32 GB o mas, como A100 de 40 GB, L40S o H100.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB con Q4_K_M o Q4_K_S y contexto moderado; en tarjetas de 16 GB con cuantizaciones Q3_K; en tarjetas de 12 GB solo con Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python y otros servidores compatibles con GGUF; vLLM o TGI no estan soportados directamente para GGUF, aunque se podria servir el modelo base en formato transformes.
- Latencia y throughput estimados: no disponibles; no se publica hardware de referencia ni cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Infinite-Horizon-26B-A4B-GGUF | 25.971.339.550 totales (activos no confirmados) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (mradermacher) |
| Sorihon/Infinite-Horizon-26B-A4B | 25.971.339.550 | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (modelo base en formato transformes) |
| Alternativas comparables | No disponibles | No disponibles | No disponibles | No disponibles | No disponibles |

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria y tamano, por lo que no se puede ofrecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no es posible determinar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base Sorihon/Infinite-Horizon-26B-A4B antes de desplegarlo en produccion.
- Sesgos conocidos: no documentados. Al ser un merge no se describe la composicion de los modelos fusionados ni los datos de su entrenamiento.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni estudios de fiabilidad.
- Cobertura de idiomas: solo se declara ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Cualizacion estatica sin imatrix: el autor no ha generado cuantizaciones ponderadas ni con imatrix, lo que puede degradar el rendimiento en niveles bajos (Q2_K, Q3_K_S) mas que en cuantizaciones guiadas por importancia.
- Sin proyector multimodal: `skip_mmproj: 1` en la model card indica que no se han cuantizado pesos de vision; el modelo no debe asumirse con capacidades multimodales.
- Contexto desconocido: al no documentarse la longitud de contexto, los planes de despliegue basados en ventanas largas requieren validacion empirica.
- Repositorio recien publicado: sin descargas ni likes en el momento de la consulta y sin informacion de validacion de calidad por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Infinite-Horizon-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Infinite-Horizon-26B-A4B
- Ficheros GGUF: https://huggingface.co/mradermacher/Infinite-Horizon-26B-A4B-GGUF/tree/main
- Pagina de acceso rapido con listado de cuantizaciones: https://hf.tst.eu/model#Infinite-Horizon-26B-A4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
