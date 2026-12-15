# mradermacher/Nanbeige4.3-3B-Polish-GGUF

## Resumen

Nanbeige4.3-3B-Polish-GGUF es la version cuantizada en formato GGUF del modelo shefowl/Nanbeige4.3-3B-Polish, un modelo de lenguaje de aproximadamente 3.000 millones de parametros (4.169.800.704 parametros totales segun los metadatos del Hub) derivado de la familia Nanbeige4.3 y adaptado al polaco mediante entrenamiento continuado (continued pretraining). La cuantizacion la realiza mradermacher, un publicador habitual de versiones GGUF de modelos open source, y ofrece doce variantes de cuantizacion que van desde Q2_K (1,9 GB) hasta f16 (8,4 GB).

El modelo base emplea una arquitectura de tipo looped transformer, una variante de transformer en la que ciertos bloques se reutilizan en varias iteraciones, lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. La adaptacion al polaco se apoya en datasets como HuggingFaceFW/fineweb-2, HuggingFaceFW/fineweb-edu, SlayerLab/polish-dynaword y un conjunto de evaluacion de escritura en polaco (shefowl/polish-writing-eval).

Su relevancia practica radica en que ofrece un modelo compacto, con licencia Apache 2.0, orientado a un idioma poco cubierto por los modelos generalistas (polaco, con soporte adicional de ingles) y distribuido en GGUF, lo que facilita su ejecucion en CPU o GPU de consumo mediante llama.cpp, Ollama o herramientas compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (familia Nanbeige4.3) |
| Parametros totales | 4.169.800.704 (segun metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes i1 con imatrix en repo separado) |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base shefowl/Nanbeige4.3-3B-Polish parte de la arquitectura Nanbeige4.3, descrita en las etiquetas como looped transformer. En este tipo de diseno, un conjunto reducido de capas se ejecuta de forma repetida, de modo que el modelo logra una profundidad efectiva mayor con un presupuesto de parametros menor. Los metadatos del Hub indican 4.169.800.704 parametros, ligeramente por encima de los 3.000 millones que sugiere el nombre comercial, lo que puede deberse a embeddings, cabezas de salida u otros componentes.

El entrenamiento de adaptacion al polaco se realizo mediante continued pretraining sobre corpus en polaco e ingles, segun los datasets declarados: HuggingFaceFW/fineweb-2, HuggingFaceFW/fineweb-edu y SlayerLab/polish-dynaword, junto con shefowl/polish-writing-eval como conjunto de evaluacion. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, la existencia de fases de RLHF o DPO, ni de innovaciones especificas de decodificacion (como decodificacion especulativa). La cuantizacion GGUF fue generada con la herramienta de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf).

## Capacidades

- Generacion de texto conversacional en polaco e ingles, con etiqueta "conversational" en los metadatos del Hub.
- Adaptacion linguistica al polaco mediante entrenamiento continuado, orientada a tareas de escritura y generacion en ese idioma.
- Razonamiento y generacion de codigo: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a polaco e ingles segun las etiquetas del modelo.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de texto en polaco para aplicaciones editoriales: el modelo puede redactar borradores, resumenes y articulos en polaco gracias a su adaptacion mediante continued pretraining sobre fineweb-2 y polish-dynaword, lo que lo hace adecuado para flujos de contenido en ese idioma.
- Asistentes conversacionales en polaco: con la etiqueta "conversational" y el formato GGUF, puede desplegarse en un chatbot local o en un servidor pequeno para atencion en polaco, con coste de inferencia reducido por su tamano de ~3B parametros.
- Traduccion y adaptacion ingles-polaco: al declarar soporte para pl y en, puede emplearse en tareas de traduccion o reescritura entre ambos idiomas, aunque la calidad no esta cuantificada en la informacion disponible.
- Evaluacion de escritura en polaco: el dataset shefowl/polish-writing-eval sugiere su uso como modelo de referencia o generador en tareas de evaluacion de calidad de escritura en polaco.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (2,7 GB) y Q3_K_M (2,3 GB) permiten ejecutar el modelo en portatiles o mini-PC con 8 GB de RAM, util para prototipado y demos offline.
- Fine-tuning posterior o investigacion en adaptacion linguistica: al estar bajo licencia Apache 2.0 y en formato transformers (modelo base), puede servir como punto de partida para experimentos de adaptacion a otros idiomas o dominios.
- Integracion en pipelines de generacion de texto mediante llama.cpp u Ollama: el formato GGUF y las cuantizaciones disponibles facilitan su uso en aplicaciones de escritorio o servidores sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~2 GB, Q3_K_M ~2,5 GB, Q4_K_M ~3 GB, Q5_K_M ~3,5 GB, Q6_K ~4 GB, Q8_0 ~5 GB, f16 ~8,5 GB. Estas cifras son aproximadas a partir del tamano de los ficheros GGUF y no incluyen el overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4_K_M o superiores (por ejemplo, RTX 3050, RTX 3060, RTX 4060); para f16 se recomienda una GPU con 10-12 GB o mas (RTX 3080, RTX 4070, A10). En entornos de servidor, A100 o H100 son sobredimensionadas para un modelo de ~3B.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas usando cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers, vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Polish-GGUF | ~4,17B (metadatos) | No disponible | pl, en | Apache 2.0 | GGUF |
| shefowl/Nanbeige4.3-3B-Polish (base) | ~4,17B | No disponible | pl, en | Apache 2.0 | safetensors/transformers |
| Llama 3.2 3B | ~3,2B | 128k (segun documentacion publica) | multilingue | Llama 3.2 Community License | safetensors, GGUF |
| Qwen2.5-3B | ~3,1B | 32k (segun documentacion publica) | multilingue | Apache 2.0 | safetensors, GGUF |

La comparativa con Llama 3.2 3B y Qwen2.5-3B se ofrece como referencia de categoria (modelos de ~3B parametros), pero no se dispone de datos de rendimiento del modelo Nanbeige4.3-3B-Polish en la informacion proporcionada para establecer comparaciones cuantitativas. La principal diferencia es la especializacion en polaco mediante continued pretraining, frente a modelos generalistas multilingues.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado sobre fineweb-2 y fineweb-edu, es previsible que herede sesgos de corpus web, aunque no se documentan explicitamente.
- Riesgo de alucinacion: no cuantificado; como modelo de ~3B parametros, es esperable un riesgo mayor que en modelos de mayor tamano, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: solo se declaran polaco e ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente. La longitud de contexto no esta especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base y los datasets de entrenamiento pueden tener sus propias condiciones que conviene revisar.
- Caveats para produccion: no hay benchmarks publicados, por lo que la calidad real en tareas concretas debe validarse antes de desplegar. Las cuantizaciones Q2_K y Q3_K_M pueden degradar la calidad de forma notable (la propia model card marca Q3_K_M como "lower quality"). El repo ocupa 37,8 GB en total por incluir todas las variantes; conviene descargar solo la cuantizacion necesaria.
- La model card del cuantizador remite a la documentacion de TheBloke para el uso de GGUF; no incluye informacion sobre el entrenamiento ni sobre evaluaciones del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Polish-GGUF
- Modelo base: https://huggingface.co/shefowl/Nanbeige4.3-3B-Polish
- Cuantizaciones con imatrix (i1): https://huggingface.co/mradermacher/Nanbeige4.3-3B-Polish-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Nanbeige4.3-3B-Polish-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset de evaluacion: https://huggingface.co/datasets/shefowl/polish-writing-eval
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset polish-dynaword: https://huggingface.co/datasets/SlayerLab/polish-dynaword
