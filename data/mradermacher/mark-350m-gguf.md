# mradermacher/Mark-350M-GGUF

## Resumen

Mark-350M-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo base gszauer/Mark-350M, publicada por el usuario mradermacher. El modelo original es un transformer pequeno de 352.379.904 parametros (aproximadamente 350M) orientado a tareas de asistencia especializada: generacion de notas, formato Markdown y uso de herramientas (tool-use). La cuantizacion la realiza mradermacher, un conocido publicador de versiones GGUF de modelos open source, y el resultado se distribuye bajo licencia Apache 2.0.

Este repositorio no aporta un modelo nuevo, sino variantes comprimidas del modelo base pensadas para inferencia local eficiente. Al tratarse de un modelo de 350M de parametros, las cuantizaciones ocupan entre 0,3 y 0,8 GB, lo que permite ejecutarlo en practicamente cualquier hardware, incluidos dispositivos con poca memoria o CPU. Es relevante para desarrolladores que quieran integrar un asistente ligero de notas y Markdown en entornos con recursos limitados o en el borde (edge).

La informacion disponible sobre el modelo base es escasa: la model card del repositorio GGUF solo indica que se trata de cuantizaciones estaticas de gszauer/Mark-350M, sin detallar arquitectura interna, datos de entrenamiento ni resultados de evaluacion. Por tanto, esta ficha se centra en lo verificable: parametros, cuantizaciones disponibles, licencia e idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle interno no disponible) |
| Parametros totales | 352.379.904 (~350M) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base gszauer/Mark-350M es un transformer de aproximadamente 352 millones de parametros. La informacion disponible no especifica el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea alguna innovacion como atencion lineal o decodificacion especulativa. Tampoco se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Las etiquetas de la model card (notes, markdown, tool-use, assistant) sugieren que el modelo fue afinado para generar notas estructuradas, producir Markdown y ejecutar llamadas a herramientas en un contexto de asistente. No obstante, no se aportan detalles sobre el proceso de fine-tuning ni sobre el dataset utilizado. Las cuantizaciones de mradermacher son estaticas (no ponderadas ni con imatrix), generadas con el conversor estandar de GGUF a partir de los pesos en formato Hugging Face.

## Capacidades

- Generacion de texto en ingles orientada a la redaccion de notas y documentacion.
- Produccion de contenido en formato Markdown.
- Soporte declarado de tool-use / function calling segun las etiquetas del modelo.
- Comportamiento de asistente conversacional (etiqueta assistant).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se dispone de informacion sobre vision, audio, modo thinking ni razonamiento multi-paso explicito.

## Casos de uso

- Generacion automatica de notas de reunion: el modelo puede transformar transcripciones o apuntes desordenados en notas estructuradas en Markdown, aprovechando su afinado especifico para la tarea y su bajo coste de inferencia.
- Documentacion tecnica ligera: util para generar fragmentos de README, comentarios o changelogs en Markdown dentro de pipelines de documentacion, con un consumo de memoria inferior a 1 GB.
- Asistente de tool calling en el borde: su tamano reducido permite integrarlo en aplicaciones de escritorio o moviles que necesiten invocar funciones externas (APIs, busquedas) sin depender de la nube.
- Preprocesado de texto en entornos con recursos limitados: puede resumir o reformatear texto en servidores sin GPU, ejecutandose en CPU gracias a las cuantizaciones Q4_K_S o Q4_K_M.
- Prototipado rapido de asistentes: sirve como modelo de prueba para validar flujos de agente y formato de herramientas antes de migrar a modelos mayores.
- Filtrado y clasificacion de notas: puede etiquetar o reescribir notas entrantes en un sistema de gestion del conocimiento, con latencia muy baja al caber en cualquier GPU consumer.
- Educacion y experimentacion: adecuado para aprender a desplegar modelos GGUF con llama.cpp u Ollama sin requerir hardware dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 0,3 GB (Q2_K) y 0,8 GB (f16); las variantes Q4 recomendadas rondan 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede cargarse con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera una latencia muy baja en hardware consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mark-350M (este) | ~350M | no disponible | Apache 2.0 | GGUF y safetensors |
| Qwen2.5-0.5B | ~500M | 32K (segun version) | Apache 2.0 | GGUF, safetensors |
| SmolLM2-360M | ~360M | 8K (segun version) | Apache 2.0 | GGUF, safetensors |
| TinyLlama-1.1B | ~1.1B | 2K | Apache 2.0 | GGUF, safetensors |

La comparativa se basa en el tamano y la categoria (modelos pequenos para inferencia local); no se dispone de datos de rendimiento de Mark-350M para una comparacion cuantitativa. Qwen2.5-0.5B y SmolLM2-360M son alternativas mas documentadas y con contexto conocido, mientras que Mark-350M destaca por su especializacion declarada en notas, Markdown y tool-use.

## Limitaciones y advertencias

- Informacion muy escasa: no se detallan arquitectura interna, contexto, datos de entrenamiento ni evaluaciones, lo que dificulta valorar su calidad real.
- Solo soporta ingles; no se ha verificado su comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas de razonamiento o conocimiento factual.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- No hay cuantizaciones ponderadas ni imatrix disponibles segun la model card.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar la licencia y las condiciones del modelo base gszauer/Mark-350M antes de desplegarlo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mark-350M-GGUF
- Modelo base: https://huggingface.co/gszauer/Mark-350M
- Pagina de descargas del publicador: https://hf.tst.eu/model#Mark-350M-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
