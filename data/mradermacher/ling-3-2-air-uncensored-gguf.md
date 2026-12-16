# mradermacher/Ling-3.2-air-Uncensored-GGUF

## Resumen

Ling-3.2-air-Uncensored-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo hletrd/Ling-3.2-air-Uncensored, publicada por el usuario mradermacher. El modelo base es una variante "abliterated" y "uncensored" de la familia Ling-3.2 (arquitectura MoE, segun las etiquetas del repositorio) con 127.486.405.600 parametros totales, orientada a generacion de texto conversacional en ingles. La cuantizacion la realiza mradermacher, un publicador habitual de quants GGUF en Hugging Face.

El interes de esta ficha radica en que ofrece el modelo en multiples niveles de compresion (desde Q2_K de 46,6 GB hasta Q8_0 de 135,7 GB), lo que permite desplegarlo en hardware muy distinto segun el presupuesto de VRAM. Al tratarse de una variante abliterated, se han eliminado o reducido los mecanismos de rechazo del modelo original, lo que lo hace adecuado para investigacion sobre alineacion y para casos de uso donde se requiere baja censura, pero con los riesgos asociados que se detallan mas abajo.

La informacion disponible es limitada: no se publican datos de contexto, benchmarks, datos de entrenamiento ni composicion del dataset en la model card. Esta ficha refleja unicamente lo que consta en los metadatos y el README del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun etiquetas del repositorio); detalles internos no disponibles |
| Parametros totales | 127.486.405.600 (127,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; quants ponderados/imatrix en repositorio separado; f16; mmproj Q8_0 y f16 para multimodal |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien safetensors en el modelo base, segun libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es de tipo Mixture of Experts (MoE), segun las etiquetas del repositorio (`moe`), con 127.486.405.600 parametros totales. No se dispone de informacion sobre el numero de expertos, los parametros activos por token, la longitud de contexto nativa ni la dimension de las capas. El modelo base es hletrd/Ling-3.2-air-Uncensored, una variante "abliterated" y "uncensored" de la familia Ling-3.2; el termino abliterated hace referencia a tecnicas de edicion de pesos que eliminan direcciones de activacion asociadas a rechazos, aunque no se documenta el metodo concreto empleado.

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card se limita a listar los ficheros de cuantizacion y referencias de uso generico de GGUF.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible, pero esperable en un modelo de 127,5 mil millones de parametros de tipo MoE.
- Soporte multimodal: el repositorio incluye ficheros `mmproj` (Q8_0 y f16), lo que indica capacidad de procesamiento de imagenes junto con texto, aunque no se detalla el tipo de vision.
- Compatibilidad con `endpoints_compatible`, `vllm` y `sglang` (etiquetas del repositorio), lo que sugiere soporte para despliegue en servidores de inferencia.
- Modo "uncensored"/abliterated: ausencia o reduccion de mecanismos de rechazo, orientado a investigacion y casos de uso sin filtros.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; no se documentan otros idiomas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin los mecanismos de rechazo del modelo original, util para analizar sesgos, jailbreaks y eficacia de tecnicas de abliteration en un MoE de 127,5 mil millones de parametros.
- Generacion creativa sin restricciones editoriales: escritura de ficcion, guiones o contenido narrativo donde el modelo original rechazaria ciertos temas, aprovechando su ventana conversacional y su naturaleza uncensored.
- Despliegue en servidores de inferencia con vLLM o SGLang: las etiquetas del repositorio indican compatibilidad con estos motores, lo que facilita integrar el modelo en pipelines de produccion con batched inference y gestion de peticiones concurrentes.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion (de Q2_K a Q8_0) y quants imatrix en un repo separado, lo que permite medir el impacto de la compresion en perplejidad y calidad de generacion sobre un mismo modelo base.
- Prototipado local en estaciones de trabajo con GPU consumer: las cuantizaciones Q4_K_S (72,5 GB) y Q4_K_M (77,1 GB) son las recomendadas por el autor ("fast, recommended") y permiten ejecutar el modelo en configuraciones de VRAM alta o con offloading a RAM.
- Analisis de contenido multimodal: los ficheros mmproj Q8_0 y f16 permiten combinar el modelo con un proyector de vision para tareas de descripcion de imagenes o pregunta-respuesta visual, aunque la model card no detalla el rendimiento en esta modalidad.
- Fine-tuning o destilacion sobre modelo base: al estar disponible el modelo base en safetensors (hletrd/Ling-3.2-air-Uncensored) y las cuantizaciones GGUF, se puede usar el primero para ajuste y el segundo para inferencia ligera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~46,6 GB; Q3_K_S ~55,2 GB; Q3_K_M ~60,9 GB; Q3_K_L ~66,1 GB; IQ4_XS ~68,6 GB; Q4_K_S ~72,5 GB; Q4_K_M ~77,1 GB; Q5_K_S ~88,0 GB; Q5_K_M ~90,6 GB; Q6_K ~104,9 GB; Q8_0 ~135,7 GB. A esto hay que sumar el overhead de KV cache y activaciones, no cuantificado en la informacion disponible.
- GPU recomendadas: no se especifican en la model card. Por tamano, las cuantizaciones Q4_K_S y Q4_K_M (72,5-77,1 GB) requieren GPUs de 80 GB o superiores (A100 80GB, H100 80GB) o configuraciones multi-GPU. Las cuantizaciones Q2_K y Q3_K_S (46,6-55,2 GB) podrian caber en GPUs de 48 GB o en configuraciones con offloading.
- GPU consumer: ninguna cuantizacion cabe en una RTX 4090 (24 GB) sin offloading masivo a RAM o disco. Las cuantizaciones mas pequenas (Q2_K, 46,6 GB) podrian ejecutarse con offloading parcial en sistemas con 64 GB o mas de RAM.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, vLLM y SGLang (etiquetas del repositorio), y transformers para el modelo base en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a aspectos estructurales:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-Uncensored-GGUF (este) | 127,5 mil millones (MoE) | no disponible | MIT | GGUF | Variante uncensored/abliterated, solo ingles |
| hletrd/Ling-3.2-air-Uncensored (base) | 127,5 mil millones (MoE) | no disponible | MIT | safetensors | Modelo base sin cuantizar |
| Ling-3.2 original | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se identifican en la informacion disponible otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una variante abliterated/uncensored, el modelo puede producir contenido sesgado, ofensivo o inapropiado que el modelo original rechazaria; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: no se han publicado benchmarks de fidelidad ni evaluaciones de alucinacion; el riesgo es desconocido y debe asumirse presente en un modelo de este tamano sin datos de evaluacion.
- Limitaciones de contexto e idioma: solo se declara ingles; no se documenta la longitud de contexto nativa, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base es una modificacion abliterated de un modelo original cuya licencia y terminos no se detallan en la informacion disponible; conviene verificar los terminos del modelo original Ling-3.2 antes de uso comercial.
- Caveats para produccion: el modelo no incluye salvaguardas de contenido; en despliegues publicos sera necesario anadir filtros externos. La ausencia de benchmarks impide garantizar calidad en tareas concretas. El tamano de 127,5 mil millones de parametros exige hardware de gama alta (80 GB o multi-GPU) incluso en cuantizaciones Q4.
- Los quants Q2_K y Q3_K_M tienen calidad reducida segun el propio autor (Q3_K_M marcado como "lower quality"); para produccion se recomiendan Q4_K_S o superiores.
- Los ficheros Q6_K y Q8_0 estan divididos en tres partes (part1of3, part2of3, part3of3) y requieren concatenacion previa al uso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ling-3.2-air-Uncensored-GGUF
- Modelo base: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/Ling-3.2-air-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Ling-3.2-air-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
