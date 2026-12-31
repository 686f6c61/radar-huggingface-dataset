# mradermacher/Ajax-9B-i1-GGUF

## Resumen

Ajax-9B-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo Ajax-9B, un modelo de 9.197 millones de parametros orientado a agentes y uso de herramientas (tool-use), desarrollado originalmente por pewdsiepie y cuantizado por mradermacher. El repositorio ofrece cuantizaciones con calibracion imatrix (familia i1), disenadas para reducir el tamano en disco y la memoria necesaria manteniendo la calidad lo mas cerca posible del modelo original en punto flotante.

La relevancia de esta publicacion reside en que permite ejecutar un modelo de casi 9B parametros en hardware de consumo mediante llama.cpp o derivados (Ollama, LM Studio), con opciones desde 3,1 GB en IQ1_S hasta 7,7 GB en Q6_K. El modelo base esta etiquetado como modelo de vision, aunque los ficheros mmproj, si existen, se distribuyen en el repositorio estatico separado (Ajax-9B-GGUF).

La informacion disponible es limitada: procede de los metadatos y la model card del repositorio de cuantizacion, sin datos de arquitectura interna, longitud de contexto ni evaluaciones de rendimiento publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de tipo transformer; arquitectura interna no especificada) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); modelo base en formato Hugging Face transformers |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base pewdsiepie/Ajax-9B: no se especifica si emplea atencion completa, atencion lineal, atencion deslizante ni detalles de capas, cabezas o dimensiones del espacio latente. Tampoco se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o instruction tuning.

La unica informacion tecnica procede del proceso de cuantizacion: las cuantizaciones son de tipo i1 (imatrix) con output_tensor_quantised activado y convert_type hf, generadas a partir del modelo en formato Hugging Face. La model card mentions que el modelo base es un modelo de vision, por lo que los ficheros mmproj, si existen, residen en el repositorio estatico mradermacher/Ajax-9B-GGUF. Las cuantizaciones IQ emplean calibracion imatrix, que segun el autor suele ofrecer mejor calidad que cuantizaciones no-IQ de tamano similar.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational en los metadatos).
- Soporte de agentes y uso de herramientas (etiquetas agent y tool-use en los metadatos), lo que implica capacidad de function calling y razonamiento de varios pasos.
- Capacidades de vision en el modelo base segun la model card; los ficheros mmproj, si existen, no estan en este repositorio.
- Idiomas: ingles como unico idioma declarado.
- No se documentan capacidades explicitas de razonamiento matematico, generacion de codigo ni modo de pensamiento.

## Casos de uso

- Agentes de automatizacion con tool calling: integrado en un orquestador via llama.cpp o Ollama, el modelo puede decidir que funcion invocar y encadenar llamadas para tareas como consultas a APIs o gestion de ficheros, aprovechando su etiquetado como agent y tool-use.
- Asistentes conversacionales locales en ingles: despliegue en una workstation con GPU de consumo usando Q4_K_M (5,9 GB), adecuado para chat multi-turno sin depender de la nube.
- Prototipado de pipelines de agentes en entornos con RAM/VRAM limitada: las variantes IQ2 e IQ3 permiten pruebas rapidas en portatiles con 8-16 GB de RAM antes de escalar a cuantizaciones mayores.
- Evaluacion comparativa de cuantizaciones: el fichero imatrix y las 24 variantes permiten medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base, algo util para decidir el punto de equilibrio en produccion.
- Inferencia en CPU mediante llama.cpp: al ser GGUF, el modelo puede ejecutarse sin GPU en servidores con CPU y memoria suficiente, por ejemplo para procesamiento por lotes de tareas de agentes en ingles.
- Integracion en aplicaciones de escritorio (LM Studio, Ollama, Jan): distribucion del modelo dentro de una aplicacion local que consuma GGUF y exponga una API compatible con OpenAI (el repo esta marcado como endpoints_compatible).
- Flujos de vision si se combina con los mmproj del repositorio estatico: descripcion de imagenes o extraccion de informacion en aplicaciones locales, aunque esta capacidad no esta confirmada en este repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM segun cuantizacion: aproximadamente 3,1 GB (IQ1_S) a 7,7 GB (Q6_K) de peso en disco; para inferencia completa hay que sumar el contexto KV cache, que depende de la ventana del modelo (no disponible).
- Cuantizaciones recomendadas por el autor: i1-Q4_K_M (5,9 GB, rapida y recomendada), i1-Q4_K_S (5,6 GB, tamano/velocidad/calidad optimos) y i1-Q6_K (7,7 GB, calidad practicamente igual a Q6_K estatico).
- Cabe en GPU de consumo: si, con cuantizaciones Q4 o inferiores en GPUs de 8-12 GB (RTX 3060 Ti, RTX 4060, RTX 4070) siempre que la ventana de contexto sea moderada; Q6_K requiere 12 GB o mas para dejar margen al cache KV.
- GPUs de datacenter (A100, H100) no son necesarias; el modelo esta pensado para hardware de gama media.
- opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime que consuma GGUF; el repositorio esta marcado como endpoints_compatible, por lo que puede exponerse como endpoint tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ajax-9B-i1-GGUF (este) | 9.197 millones | No disponible | No disponible | Apache-2.0 | GGUF cuantizado (i1) y base pewdsiepie/Ajax-9B |
| Ajax-9B-GGUF (static quants) | 9.197 millones | No disponible | No disponible | Apache-2.0 | GGUF estatico, incluye mmproj si existen |
| Modelos comparables de ~9B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada, por lo que no es posible ofrecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado; al ser un modelo entrenado predominantemente en ingles, es esperable sesgo linguistico y cultural hacia el ingles.
- Riesgo de alucinacion: no evaluado; no hay benchmarks que permitan estimar la tasa de alucinacion.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto es desconocida, lo que dificulta dimensionar el cache KV en produccion.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion, pero conviene revisar las condiciones del modelo base pewdsiepie/Ajax-9B, que es el origen de este cuantizado.
- Caveats de cuantizacion: los cuantizados muy agresivos (IQ1, IQ2, Q2_K_S, Q3_K_S) tienen perdidas de calidad notables; el autor los califica como "for the desperate", "very low quality" o "lower quality". Para produccion se recomienda Q4_K_M o superior.
- Capacidad de vision no verificable en este repositorio: los mmproj, si existen, estan en el repositorio estatico separado.
- Sin evaluaciones de rendimiento publicadas: no se puede comparar objetivamente con otros modelos de ~9B.
- Repositorio recien creado (0 descargas, 1 like en la fecha de consulta): puede tener poca validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ajax-9B-i1-GGUF
- Modelo base: https://huggingface.co/pewdsiepie/Ajax-9B
- Repositorio estatico (mmproj y quants estaticos): https://huggingface.co/mradermacher/Ajax-9B-GGUF
- Lista de descargas del modelo: https://hf.tst.eu/model#Ajax-9B-i1-GGUF
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa de mradermacher: https://www.nethype.de/
