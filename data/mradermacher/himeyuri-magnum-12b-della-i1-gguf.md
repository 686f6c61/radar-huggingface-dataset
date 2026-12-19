# mradermacher/Himeyuri-Magnum-12B-DELLA-i1-GGUF

## Resumen

Himeyuri-Magnum-12B-DELLA-i1-GGUF es la version cuantizada en formato GGUF del modelo yamatazen/Himeyuri-Magnum-12B-DELLA, publicada por el usuario mradermacher. Se trata de un modelo de lenguaje de 12.247.782.400 parametros (aproximadamente 12,2 mil millones) obtenido mediante tecnicas de fusion de modelos (mergekit) con amplificacion de magnitud y el metodo DELLA, orientado a conversacion en ingles y japones con formato de prompt ChatML.

La relevancia de esta ficha radica en que el modelo original solo esta disponible en pesos de precision completa (safetensors), mientras que esta variante ofrece cuantizaciones GGUF con imatrix (etiquetadas como i1) que permiten ejecutar el modelo en hardware de consumo, desde 3,1 GB en IQ1_S hasta 10,2 GB en Q6_K. El repositorio ocupa 141,9 GB en total e incluye 26 archivos de cuantizacion distintos, lo que facilita desplegar el modelo en portatiles, estaciones de trabajo con GPU consumer o servidores sin aceleradores de gama alta.

No se dispone de informacion sobre la licencia, la longitud de contexto ni los datos de entrenamiento del modelo base en la informacion proporcionada, por lo que estos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida; no se detalla en la model card) |
| Parametros totales | 12.247.782.400 (aproximadamente 12,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix i1) |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizado con imatrix) |
| Modelo base | yamatazen/Himeyuri-Magnum-12B-DELLA |
| Formato de prompt | ChatML |
| Tamano del repositorio | 141,9 GB |

## Arquitectura y entrenamiento

El modelo base es el resultado de una fusion (merge) realizada con mergekit, combinando tecnicas de amplificacion de magnitud (magnitude amplification) y el metodo DELLA. La model card no detalla la arquitectura interna mas alla de indicar que es compatible con transformers, ni especifica el numero de capas, dimensiones de atencion o tipo de atencion (full, sliding window, GQA). Tampoco se documenta el dataset de entrenamiento, el numero de tokens procesados ni si hubo fases de RLHF, DPO o SFT.

La innovacion tecnica destacable de esta publicacion concreta es la cuantizacion con imatrix (importance matrix) en version i1, generada por mradermacher. Las cuantizaciones i1 emplean una matriz de importancia calculada sobre datos de calibracion para ponderar mejor los tensores durante la cuantizacion, lo que suele mejorar la perplejidad frente a cuantizaciones estaticas del mismo tamano. El repositorio incluye tambien el archivo imatrix.gguf (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones personalizadas.

## Capacidades

- Generacion de texto conversacional en ingles y japones con formato ChatML.
- Razonamiento y respuesta a instrucciones en contextos de chat multi-turno (capacidad inferida por el formato ChatML y la etiqueta "conversational").
- Capacidad de fusion de conocimiento derivada de la tecnica de merge (magnitude amplification + DELLA), orientada a mejorar el rendimiento en tareas de instruccion.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documenta modo de razonamiento extendido (thinking mode), vision, audio ni capacidades multimodales.
- No se documenta soporte de codigo o matematicas de forma explicita; las capacidades concretas no estan verificadas por benchmarks publicados en la informacion disponible.

## Casos de uso

- Chat conversacional en japones e ingles en local: el modelo puede desplegarse con llama.cpp u Ollama en una GPU consumer (por ejemplo, RTX 4090 con cuantizacion Q5_K_M de 8,8 GB) para asistentes personales o prototipos de atencion al cliente bilingues, aprovechando el formato ChatML para mantener el rol de sistema y usuario.
- Prototipado rapido de aplicaciones de IA generativa en equipos sin GPU dedicada: las cuantizaciones IQ2_M (4,5 GB) o Q3_K_M (6,2 GB) permiten ejecutar el modelo en CPU con llama.cpp en portatiles con 8-16 GB de RAM, a costa de una perdida de calidad controlada.
- Evaluacion comparativa de tecnicas de fusion: investigadores interesados en mergekit, magnitude amplification y DELLA pueden usar este GGUF para medir el impacto de la fusion frente al modelo base y a otros merges similares en tareas de chat.
- Generacion de texto en japones para aplicaciones editoriales o de contenido: al ser uno de los pocos modelos de 12B con soporte explicito de japones en el ecosistema GGUF, resulta util para traduccion, resumen o generacion de borradores en ese idioma.
- Despliegue en entornos con restricciones de memoria: la disponibilidad de 26 cuantizaciones desde 3,1 GB hasta 10,2 GB permite seleccionar el compromiso tamano/calidad segun el hardware disponible, algo especialmente util en contenedores o dispositivos edge.
- Experimentacion con cuantizaciones personalizadas: el archivo imatrix.gguf incluido permite a desarrolladores generar sus propias cuantizaciones con la matriz de importancia del modelo, util para ajustar el equilibrio calidad/velocidad en pipelines de inferencia propios.
- Base para fine-tuning ligero o LoRA: al estar disponible en transformers y GGUF, el modelo puede servir como punto de partida para adaptaciones en dominios especificos en japones o ingles, siempre que la licencia del modelo base lo permita (dato no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, aproximada por tamano de archivo): IQ1_S ~3,1 GB; IQ2_M ~4,5 GB; Q3_K_M ~6,2 GB; Q4_K_M ~7,6 GB; Q5_K_M ~8,8 GB; Q6_K ~10,2 GB. A estos valores hay que sumar el overhead de contexto KV cache, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K o Q5_K_M con contexto amplio; RTX 4080/4070 Ti (12-16 GB) para Q4_K_M o Q5_K_S; RTX 3060 (12 GB) para Q4_K_M; GPUs de 8 GB para cuantizaciones IQ3 o Q3.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 8 GB o mas usando cuantizaciones Q3/Q4, y en GPUs de 4-6 GB con cuantizaciones IQ2/IQ1 (calidad reducida).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp y cualquier runtime compatible con GGUF. El modelo tambien es compatible con endpoints (etiqueta endpoints_compatible en el Hub).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Himeyuri-Magnum-12B-DELLA-i1-GGUF | 12,2 B | No disponible | No disponible | GGUF (i1, 26 cuantizaciones) | Merge con DELLA y magnitude amplification; en/ja; ChatML |
| yamatazen/Himeyuri-Magnum-12B-DELLA | 12,2 B | No disponible | No disponible | safetensors | Modelo base sin cuantizar |
| mradermacher/Himeyuri-Magnum-12B-DELLA-GGUF | 12,2 B | No disponible | No disponible | GGUF (estatico) | Version con cuantizaciones estaticas del mismo modelo base |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria (por ejemplo, otros modelos de 12B en japones). La comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base yamatazen/Himeyuri-Magnum-12B-DELLA antes de desplegarlo en produccion.
- Longitud de contexto no documentada: no se conoce la ventana maxima soportada, lo que dificulta planificar aplicaciones con contexto largo.
- Idiomas limitados a ingles y japones: no hay evidencia de soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion: al ser un modelo de 12B fusionado sin benchmarks publicados, la fiabilidad factual no esta verificada; se recomienda validacion humana en tareas criticas.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un merge de modelos base no identificados en la ficha, los sesgos heredados son desconocidos.
- Cuantizaciones de baja precision (IQ1, IQ2, Q2_K) pueden degradar notablemente la calidad; la propia model card advierte "very low quality" en Q2_K_S y "for the desperate" en IQ1_S.
- El modelo es una fusion experimental (mergekit, DELLA, magnitude amplification) sin evaluacion publicada; su comportamiento en produccion es incierto.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling sin validacion previa.
- El repositorio ocupa 141,9 GB; descargar todas las cuantizaciones es innecesario y conviene seleccionar solo el archivo requerido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Himeyuri-Magnum-12B-DELLA-i1-GGUF
- Modelo base: https://huggingface.co/yamatazen/Himeyuri-Magnum-12B-DELLA
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Himeyuri-Magnum-12B-DELLA-GGUF
- Pagina de descarga con vision general: https://hf.tst.eu/model#Himeyuri-Magnum-12B-DELLA-i1-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
