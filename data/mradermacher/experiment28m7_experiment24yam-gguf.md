# mradermacher/Experiment28M7_Experiment24Yam-GGUF

## Resumen

`mradermacher/Experiment28M7_Experiment24Yam-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo base `MaziyarPanahi/Experiment28M7_Experiment24Yam`, un modelo de lenguaje de aproximadamente 7.240 millones de parametros etiquetado como "merge" y orientado a generacion de texto en ingles. El repositorio lo publica mradermacher, un autor conocido por distribuir versiones cuantizadas de modelos abiertos para su uso en llama.cpp y entornos de inferencia local.

El modelo base es un merge de modelos previos creado por MaziyarPanahi, una practica habitual en la comunidad open source para combinar capacidades de distintos checkpoints sin reentrenar desde cero. La ficha del repositorio no documenta la arquitectura interna, el dataset de entrenamiento ni los resultados de evaluacion del modelo base, por lo que la informacion disponible se limita esencialmente a los metadatos del Hub y a las especificaciones de las cuantizaciones ofrecidas.

La relevancia de esta publicacion es practica: ofrece 12 variantes GGUF desde Q2_K (2,8 GB) hasta f16 (14,6 GB), lo que permite ejecutar un modelo de ~7B en hardware muy diverso, desde portatiles con poca VRAM hasta GPUs de consumo, con licencia Apache 2.0. El repositorio acumula 279 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como merge en el Hub) |
| Parametros totales | 7.241.732.096 (~7,24B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio base en Safetensors) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base en la documentacion disponible. La etiqueta `merge` indica que `MaziyarPanahi/Experiment28M7_Experiment24Yam` se genero combinando los pesos de otros modelos, pero el repositorio no especifica que modelos se fusionaron, con que metodo (por ejemplo, SLERP, TIES o DARE) ni con que hiperparametros. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

La contribucion tecnica de este repositorio concreto es la cuantizacion a GGUF realizada por mradermacher. La model card indica que las cuantizaciones se generaron como "static quants" del modelo base y que, en el momento de publicar, no habia cuantizaciones ponderadas por imatrix disponibles. El repositorio ocupa 63,9 GB en total e incluye 12 ficheros GGUF con tamanos desde 2,8 GB (Q2_K) hasta 14,6 GB (f16, 16 bits por peso, que el autor describe como "overkill").

## Capacidades

- Generacion de texto en ingles, tarea principal declarada en los metadatos (`text-generation-inference`).
- Compatible con la libreria `transformers` y con endpoints de inferencia tipo TGI segun las etiquetas del Hub.
- Ejecucion local mediante llama.cpp y derivados al estar en formato GGUF.
- No hay informacion sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues mas alla del ingles declarado.
- No hay informacion sobre modos especiales (thinking, vision, audio) ni sobre capacidades de codigo o matematicas.

## Casos de uso

- Prototipado local de generacion de texto en ingles: la variante Q4_K_M (4,5 GB) permite ejecutar un modelo de ~7B en una GPU de consumo o incluso en CPU, adecuada para pruebas de concepto y experimentacion rapida sin infraestructura cloud.
- Evaluacion de merges comunitarios: investigadores que quieran comparar el comportamiento de merges de la comunidad pueden descargar varias cuantizaciones y medir calidad frente al modelo base en Safetensors.
- Despliegue en entornos con VRAM limitada: las variantes Q2_K (2,8 GB) y Q3_K_S (3,3 GB) hacen viable la inferencia en equipos con 4-6 GB de VRAM, aceptando la perdida de calidad asociada.
- Inferencia en CPU con llama.cpp: el formato GGUF y las cuantizaciones K-quant estan optimizados para ejecucion en CPU con memoria RAM moderada, util en servidores sin GPU.
- Generacion de texto por lotes sin requisitos estrictos de calidad: al ser un modelo de 7B con licencia Apache 2.0, puede usarse en pipelines internos de generacion de borradores o resumenes en ingles donde el coste computacional importa mas que la precision.
- Base para ajuste fino o destilacion experimental: al disponer de pesos en Safetensors en el repositorio base y en GGUF aqui, sirve como punto de partida para experimentos de fine-tuning con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): Q2_K ~2,8 GB; Q3_K_S ~3,3 GB; Q3_K_M ~3,6 GB; Q3_K_L ~3,9 GB; IQ4_XS ~4,0 GB; Q4_K_S ~4,2 GB; Q4_K_M ~4,5 GB; Q5_K_S ~5,1 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB. A estos valores hay que sumar la memoria del contexto KV, no cuantificada en la informacion disponible.
- GPU recomendadas: no hay recomendaciones oficiales. Por tamano, las cuantizaciones Q4 y Q5 encajan en GPUs de consumo de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080); Q8_0 requiere ~8 GB solo de pesos; f16 requiere ~15 GB, propio de RTX 4090 (24 GB) o GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones (Q2_K a Q5_K_M) con GPUs de 6-12 GB de VRAM; Q6_K y Q8_0 necesitan 8 GB o mas solo para pesos.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python. El modelo base en Safetensors puede servirse con transformers y TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus alternativas directas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Experiment28M7_Experiment24Yam-GGUF (este) | ~7,24B | no disponible | Apache 2.0 | GGUF | Merge comunitario, solo ingles, 12 cuantizaciones |
| Mistral-7B-v0.1 | ~7,24B | 32K (segun documentacion publica del modelo) | Apache 2.0 | Safetensors, GGUF | Referencia de la categoria 7B; datos no verificados en esta busqueda |
| Llama-3.1-8B | ~8B | 128K (segun documentacion publica del modelo) | Llama 3.1 Community License | Safetensors, GGUF | Mayor contexto y soporte multilingue; datos no verificados en esta busqueda |

La comparativa con Mistral-7B y Llama-3.1-8B se incluye solo como referencia de categoria; no hay datos en la informacion disponible que permitan afirmar superioridad o inferioridad en calidad.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se conocen arquitectura, contexto, datos de entrenamiento ni evaluaciones del modelo base, lo que impide estimar su calidad con rigor.
- Modelo etiquetado como merge sin trazabilidad: se desconoce que modelos se fusionaron y con que metodo, lo que dificulta evaluar riesgos de sesgo heredados.
- Solo ingles declarado: no hay evidencia de soporte multilingue; el uso en castellano no esta respaldado por la documentacion.
- Riesgo de alucinacion: al no haber benchmarks publicados, no puede acotarse; en modelos de 7B sin evaluacion publicada el riesgo suele ser significativo en tareas factuales.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S, Q3_K_M) degradan la calidad; el propio autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S y Q4_K_M como "fast, recommended".
- No hay cuantizaciones imatrix/ponderadas disponibles en el momento de la publicacion, segun la model card.
- Licencia Apache 2.0: permisiva para uso comercial, pero al ser un merge de modelos de terceros conviene verificar que los modelos originales tambien lo sean, dato no disponible.
- Repositorio con 0 likes y 279 descargas: escasa validacion comunitaria.
- La fecha de actualizacion del repositorio (2026-12-18) es posterior a la fecha de creacion (2025-01-19); no se detalla que cambios se hicieron.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Experiment28M7_Experiment24Yam-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment28M7_Experiment24Yam
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#Experiment28M7_Experiment24Yam-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
