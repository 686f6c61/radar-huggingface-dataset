# mradermacher/Solar-Awakening-26B-A4B-GGUF

## Resumen

Solar-Awakening-26B-A4B-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo Solar-Awakening-26B-A4B, publicado por el usuario mradermacher. El modelo original, alojado en el repositorio Sorihon/Solar-Awakening-26B-A4B, es un merge construido con mergekit (segun las etiquetas del repositorio) y cuenta con 25.971.339.550 parametros totales segun los pesos en safetensors. La nomenclatura "A4B" sugiere una arquitectura de mezcla de expertos con aproximadamente 4 mil millones de parametros activos, aunque este dato no esta confirmado en la informacion disponible.

El aporte de esta ficha es practico: mradermacher ofrece el modelo en once variantes de cuantizacion que van desde Q2_K (10,9 GB) hasta Q8_0 (27,7 GB), lo que permite ejecutar un modelo de casi 26 mil millones de parametros en hardware de consumo. El repositorio tiene 976 descargas y el tamano total del repo es de 187,7 GB, incluyendo todas las variantes.

La relevancia actual radica en la posibilidad de desplegar localmente un modelo de gran tamano con cuantizaciones de calidad razonable (Q4_K_M, Q5_K_M, Q6_K) sin necesidad de GPUs de datacenter. No obstante, la informacion publicada por el autor de la cuantizacion es minima: no se detallan capacidades, contexto, licencia ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como merge de mergekit; la nomenclatura A4B sugiere MoE, sin confirmar) |
| Parametros totales | 25.971.339.550 |
| Parametros activos | No disponible (la nomenclatura "A4B" sugiere ~4B, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

Tabla de cuantizaciones disponibles con tamano en disco:

| Tipo | Tamano (GB) | Nota del autor |
|---|---|---|
| Q2_K | 10,9 | - |
| Q3_K_S | 12,6 | - |
| Q3_K_M | 13,7 | Calidad inferior |
| Q3_K_L | 14,2 | - |
| IQ4_XS | 14,6 | - |
| Q4_K_S | 16,0 | Rapido, recomendado |
| Q4_K_M | 17,3 | Rapido, recomendado |
| Q5_K_S | 18,6 | - |
| Q5_K_M | 19,7 | - |
| Q6_K | 23,3 | Muy buena calidad |
| Q8_0 | 27,7 | Rapido, mejor calidad |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo original. Las etiquetas del repositorio indican que se trata de un merge construido con mergekit, lo que implica que combina los pesos de dos o mas modelos mediante alguna tecnica de fusion (no especificada). El nombre "Solar-Awakening-26B-A4B" sugiere un modelo de mezcla de expertos con 26 mil millones de parametros totales y 4 mil millones activos, pero esta interpretacion no esta confirmada por la documentacion disponible.

Tampoco se detallan los datos de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si hubo fases de RLHF, DPO o ajuste fino adicional. El modelo base es Sorihon/Solar-Awakening-26B-A4B, y este repositorio unicamente contiene las cuantizaciones GGUF generadas por mradermacher. Se menciona la existencia de cuantizaciones ponderadas/imatrix en el repositorio mradermacher/Solar-Awakening-26B-A4B-i1-GGUF, que suelen ofrecer mejor relacion calidad-tamano que las estaticas.

## Capacidades

- Generacion de texto en ingles, segun el campo `language` de la model card.
- Al ser un merge de modelos, presumiblemente hereda las capacidades de sus componentes, pero no se especifican cuales son.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del ingles.
- No se documenta vision, audio ni modo de razonamiento extendido.
- Compatible con endpoints (etiqueta `endpoints_compatible`), lo que sugiere despliegue via infraestructura de Hugging Face.

## Casos de uso

- Inferencia local en hardware de consumo: las cuantizaciones Q4_K_M (17,3 GB) y Q5_K_M (19,7 GB) permiten ejecutar el modelo en GPUs con 24 GB de VRAM como la RTX 4090, o en configuraciones con CPU y RAM suficiente mediante llama.cpp.
- Experimentacion con merges de modelos: investigadores que quieran evaluar el comportamiento de un merge de 26B sin disponer de la VRAM necesaria para los pesos completos en FP16 (que requeririan unos 52 GB).
- Prototipado rapido de aplicaciones de texto en ingles: al ser un modelo de proposito general sin capacidades especiales documentadas, sirve para tareas genericas de generacion y resumen.
- Despliegue en entornos con restricciones de memoria: la variante Q2_K (10,9 GB) permite probar el modelo en GPUs de 12 GB, aunque con perdida de calidad notable.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once variantes, lo que facilita estudios sobre el impacto de la cuantizacion en la calidad de salida.
- Uso educativo: para entender el flujo de trabajo de mergekit y la publicacion de cuantizaciones GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas un margen para el contexto y el KV cache. Para Q4_K_M (17,3 GB) se recomiendan 20-22 GB de VRAM; para Q8_0 (27,7 GB) se necesitan mas de 30 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q8_0; GPUs de 12 GB solo para Q2_K o Q3_K_S con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 y Q5; en GPUs de 16 GB con Q3_K_M o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. Para el modelo base en safetensors, vLLM o TGI si la arquitectura es compatible.
- Latencia y throughput: no disponibles. Dependeran del hardware y de si se usa offloading a CPU.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre modelos comparables de la misma categoria (merge de 26B con ~4B activos) ni de datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card no especifica licencia, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible consultar el repositorio del modelo base (Sorihon/Solar-Awakening-26B-A4B) antes de usarlo en produccion.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Al ser un merge sin documentacion de entrenamiento, se desconocen los sesgos heredados de los modelos componentes.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de evaluacion publicada.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la coherencia y la calidad de las respuestas.
- No hay garantia de que el modelo soporte tool calling o formatos de chat especificos; habria que probarlo.
- El repositorio tiene 0 likes y 976 descargas, lo que sugiere poca validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-11-26) es futura respecto a la mayoria de referencias, lo que puede indicar un error en los metadatos o un modelo muy reciente.

## Enlaces

- Repositorio Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/Solar-Awakening-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Solar-Awakening-26B-A4B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Solar-Awakening-26B-A4B-i1-GGUF
- Pagina de descripcion del modelo de mradermacher: https://hf.tst.eu/model#Solar-Awakening-26B-A4B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
