# mradermacher/Neural-v1.1-24B-GGUF

## Resumen

Neural-v1.1-24B-GGUF es la version cuantizada en formato GGUF del modelo NeuR0mancR/Neural-v1.1-24B, publicada por mradermacher (nethype GmbH). Se trata de un modelo de lenguaje de solo texto orientado a generacion creativa y roleplay, afinado mediante LoRA y DPO sobre un modelo base de la familia Mistral, con soporte para ingles y frances.

La relevancia de esta publicacion reside en que ofrece cuantizaciones estaticas listas para usar con llama.cpp y derivados (Ollama, LM Studio, etc.), lo que permite desplegar un modelo de 24.000 millones de parametros en hardware de consumo o en servidores con VRAM limitada. El repositorio ocupa 101,1 GB e incluye multiples niveles de cuantizacion, desde Q2_K hasta Q8_0.

El modelo no dispone de metricas de descargas ni likes en el momento de la consulta, y la model card del cuantizador no aporta detalles sobre arquitectura interna, longitud de contexto ni datos de entrenamiento, por lo que esos apartados se documentan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral, segun tags); detalles internos no disponibles |
| Parametros totales | 24B (segun nombre del modelo; dato no verificado en la info disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16 |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas por mradermacher); el modelo base en safetensors se encuentra en NeuR0mancR/Neural-v1.1-24B |

## Arquitectura y entrenamiento

Los tags de la model card indican que el modelo pertenece a la familia Mistral y que ha sido afinado con LoRA y DPO (Direct Preference Optimization). La model card del cuantizador no especifica la arquitectura exacta (atencion estandar o GQA, dimension de capas, etc.), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo una fase de RLHF adicional. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

Se trata de un modelo de solo texto, sin componente multimodal, y la informacion disponible apunta a un proceso de ajuste orientado a generacion creativa y roleplay, probablemente mediante pares de preferencias en DPO tras el entrenamiento LoRA. No hay mas datos verificables sobre el preentrenamiento o los datos utilizados.

## Capacidades

- Generacion de texto conversacional y creativo (tags: creative, conversational).
- Roleplay multirrol y mantenimiento de personajes, segun los tags del modelo.
- Afinado con DPO para alinear respuestas con preferencias humanas.
- Soporte multilingue limitado a ingles y frances.
- Modelo de solo texto (sin vision, audio ni otras modalidades).
- Soporte de tool calling o function calling: no disponible en la informacion.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Roleplay y ficcion interactiva: el modelo esta afinado especificamente para roleplay (tag explicito), por lo que puede mantener conversaciones de personaje consistentes en ingles y frances; su tamano de 24B permite respuestas con mayor coherencia estilistica que modelos de 7B.
- Escritura creativa asistida: generacion de relatos, dialogos y borradores narrativos en ingles y frances, aprovechando el ajuste DPO orientado a calidad creativa.
- Chatbots conversacionales tematicos: despliegue en local via llama.cpp u Ollama para asistentes de nicho con personalidad definida, sin envio de datos a terceros.
- Prototipado de aplicaciones conversacionales en frances: al ser uno de los dos idiomas soportados, sirve para validar productos destinados al mercado francofono con un modelo de 24B cuantizado a Q4_K_S (13,6 GB) en una GPU de consumo de gama alta.
- Investigacion sobre alineacion y DPO: el modelo puede usarse como caso de estudio de ajuste via LoRA + DPO, comparando su comportamiento con el modelo base en tareas de preferencia.
- Inferencia en entornos con VRAM limitada: las cuantizaciones Q2_K (9,0 GB) y Q3_K_S (10,5 GB) permiten ejecutar un modelo de 24B en GPUs de 12-16 GB, algo inviable con pesos en fp16.
- Fine-tuning adicional sobre el modelo base: aunque este repo es GGUF (no apto para entrenamiento directo), el modelo base NeuR0mancR/Neural-v1.1-24B puede servir de punto de partida para nuevos ajustes LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye datos de MMLU, HumanEval, GSM8K ni de evaluaciones de roleplay o creatividad.

## Requisitos de hardware

- VRAM estimada para inferencia (segun el tamano de los ficheros GGUF): Q2_K ~9,0 GB; Q3_K_S ~10,5 GB; Q4_K_S ~13,6 GB; Q6_K ~19,4 GB; Q8_0 ~25,2 GB. A estas cifras hay que sumar la memoria de la ventana de contexto y los buffers de llama.cpp (habitualmente 1-3 GB adicionales segun el contexto).
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) con Q4_K_S, Q6_K o Q8_0; en GPUs de 12-16 GB caben Q2_K y Q3_K_S, con perdida de calidad.
- GPU profesionales: A100 40/80 GB, H100 y similares pueden ejecutar Q8_0 o fp16 con contexto largo; una A100 40 GB es suficiente para Q6_K y Q8_0 con margen.
- Despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF. vLLM y TGI no estan confirmados para este repo en la informacion disponible (aunque el tag endpoints_compatible sugiere compatibilidad con endpoints).
- Latencia y throughput estimados: no disponibles; la model card no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Neural-v1.1-24B-GGUF (este) | 24B (no verificado) | no disponible | apache-2.0 | GGUF | Cuantizaciones estaticas, solo en/fr |
| Mistral Small 24B (familia Mistral) | 24B | no disponible en esta ficha | Apache 2.0 (segun familia) | safetensors/GGUF | Referencia de la misma familia de tamano; no confirmado como base exacto |
| NeuR0mancR/Neural-v1.1-24B | 24B (no verificado) | no disponible | apache-2.0 | safetensors | Modelo base sin cuantizar; permite fine-tuning |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y frances; no hay evidencia de capacidades en castellano.
- No se documentan resultados de benchmarks, por lo que la calidad real en tareas generales (razonamiento, codigo, matematicas) es desconocida.
- Modelo de solo texto: no procesa imagenes, audio ni video.
- Riesgo de alucinacion inherente a modelos de lenguaje sin datos de evaluacion publicados; no hay informacion sobre sesgos.
- El modelo esta orientado a roleplay y creatividad; su uso para tareas tecnicas o de alta precision deberia validarse antes de produccion.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero el cuantizador no detalla si el modelo base tiene restricciones adicionales mas alla de su propia licencia (el base tambien figura como apache-2.0).
- Los parametros totales (24B) provienen del nombre del repositorio y no han sido verificados en la informacion disponible; no deben usarse para estimar tamano de pesos o VRAM sin comprobar los ficheros.
- El repositorio tiene 101,1 GB; descargar solo la cuantizacion necesaria para evitar consumo innecesario de almacenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Neural-v1.1-24B-GGUF
- Modelo base: https://huggingface.co/NeuR0mancR/Neural-v1.1-24B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Neural-v1.1-24B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador (nethype GmbH): https://www.nethype.de/
