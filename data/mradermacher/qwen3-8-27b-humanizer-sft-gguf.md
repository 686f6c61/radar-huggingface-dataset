# mradermacher/Qwen3.8-27B-humanizer-sft-GGUF

## Resumen

Qwen3.8-27B-humanizer-sft-GGUF es la distribucion en formato GGUF del modelo Aizk/Qwen3.8-27B-humanizer-sft, un ajuste fino (SFT) sobre una base Qwen3.8 de 27.320.697.856 parametros totales. El modelo esta especializado en escritura con estilo humano para Twitter, entrenado sobre el dataset poseljacob/tweet-human-vs-ai-v5, cuyo objetivo es que el texto generado no sea identificable como producido por una IA. Lo publica el cuantizador mradermacher, conocido por generar versiones GGUF estaticas de modelos populares para su uso en llama.cpp y derivados.

La relevancia de esta ficha esta en que el artefacto publicado no es el modelo original, sino un conjunto de cuantizaciones estaticas (Q2_K a Q8_0, mas IQ4_XS y los suplementos multimodales mmproj) que permiten ejecutar un modelo de 27B en hardware de consumo. El repo ocupa 192,3 GB e incluye 13 variantes de pesos, con foco declarado en la generacion de texto conversacional en ingles con un registro de escritura informal propio de redes sociales.

La licencia es Apache 2.0 y el pipeline no esta declarado. El autor del modelo base no documenta en la informacion disponible la arquitectura interna, el contexto maximo ni los datos de entrenamiento mas alla del dataset citado, por lo que varios apartados tecnicos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (base Qwen3.8, transformer presumiblemente, no confirmado en la informacion) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-f16, mmproj-Q8_0 (estaticas); variantes i1 (imatrix/weighted) en repo separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); pesos originales en el repo base Aizk/Qwen3.8-27B-humanizer-sft |

## Arquitectura y entrenamiento

El modelo base es Aizk/Qwen3.8-27B-humanizer-sft, un ajuste fino supervisado (SFT) sobre una base Qwen3.8 de 27B. El dataset de entrenamiento declarado es poseljacob/tweet-human-vs-ai-v5, orientado a la tarea de humanizacion de texto: distinguir y reproducir escritura humana frente a escritura generada por IA en el dominio de Twitter. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset, ni si hubo fases de RLHF o DPO posteriores al SFT.

El artefacto publicado por mradermacher es una conversion a GGUF con cuantizacion estatica (quantize_version 2, convert_type hf, output_tensor_quantised 1). Incluye suplementos multimodales mmproj en f16 y Q8_0, lo que sugiere que el modelo base podria tener capacidad de vision, aunque la model card no lo confirma ni detalla la torre visual. Las cuantizaciones ponderadas con imatrix se publican en un repositorio aparte (sufijo i1). No se declaran innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con registro informal y estilo de escritura humana, orientado a publicaciones de Twitter.
- Humanizacion de texto: reformulacion de contenido generado por IA para reducir marcadores estilisticos artificiales.
- Conversacion multi-turno (tag conversational en el repo).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que permite servir el modelo mediante APIs compatibles con OpenAI.
- Posible soporte multimodal por la presencia de ficheros mmproj, aunque no confirmado en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Generacion de contenido para redes sociales: el modelo produce textos con registro de Twitter entrenado especificamente sobre pares humano/IA, adecuado para borradores de tuits y respuestas con tono natural.
- Humanizacion de borradores generados por otros modelos: se puede usar como segunda pasada para reescribir texto de IA y reducir la deteccion automatica, dado el dataset de contraste humano vs IA.
- Atencion al cliente en redes sociales: conversaciones multi-turno en ingles con tono informal, desplegable sobre llama.cpp con cuantizacion Q4_K_M en una sola GPU de consumo.
- Prototipado de agentes conversacionales: el tag endpoints_compatible permite montar un servidor local compatible con la API de OpenAI y probar flujos sin coste de API.
- Investigacion sobre deteccion de texto IA: el modelo sirve como generador de referencia para construir y evaluar clasificadores humano vs IA.
- Despliegue en local para privacidad: al ser GGUF y Apache 2.0, se puede ejecutar en estaciones de trabajo sin enviar datos a terceros, util para equipos que manejan contenido sensible.
- Experimentacion con cuantizaciones: el repo ofrece 11 niveles de cuantizacion mas mmproj, util para medir el impacto de la cuantizacion en calidad para tareas de escritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~11,3 GB; Q3_K_S ~12,4 GB; Q3_K_M ~13,8 GB; Q3_K_L ~15,0 GB; IQ4_XS ~15,8 GB; Q4_K_S ~15,9 GB; Q4_K_M ~17,1 GB; Q5_K_S ~19,1 GB; Q5_K_M ~19,7 GB; Q6_K ~22,5 GB; Q8_0 ~29,1 GB. Los mmproj anaden 0,7 GB (Q8_0) o 1,0 GB (f16).
- GPU recomendadas: para Q4_K_M y superiores, RTX 4090 (24 GB) o A100/H100; para Q2_K a Q3_K_L, GPUs de 16 GB como RTX 4080 o A4000, o reparto CPU/GPU.
- Cabe en GPU de consumo: si, en RTX 4090 con Q4_K_M, Q5_K_M y Q6_K; en GPUs de 16 GB con Q3_K_L o inferiores; Q8_0 requiere 32 GB o reparto con CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con endpoints; los ficheros GGUF no se sirven directamente con vLLM ni TGI salvo conversion previa a safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-humanizer-sft-GGUF | 27,3B | no disponible | Escritura estilo humano en Twitter, ingles | Apache 2.0 | GGUF |
| Qwen3.8-27B (base, sin ajuste) | ~27B | no disponible | Proposito general | no disponible en esta informacion | safetensors |
| Modelos de humanizacion de texto especializados | no disponible | no disponible | Deteccion/reescritura humano vs IA | variable | variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros y licencia; no se han identificado alternativas publicas con el mismo ajuste especifico.

## Limitaciones y advertencias

- El modelo esta ajustado para un dominio muy concreto (tuits en ingles); su calidad fuera de ese registro no esta documentada.
- Solo declara soporte de ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Riesgo de alucinacion no cuantificado; al ser un SFT sobre una base general, persiste el riesgo habitual de modelos de este tamano.
- No se documentan sesgos conocidos, pero el entrenamiento sobre datos de Twitter puede heredar sesgos de ese corpus.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento pueden tener condiciones adicionales no reflejadas en la model card; conviene verificar el repo original antes de produccion.
- El uso para evadir deteccion de contenido IA puede tener implicaciones eticas y legales segun el contexto; no se recomienda para desinformacion.
- La ausencia de documentacion sobre contexto maximo impide planificar cargas de contexto largo.
- El repo de 192,3 GB requiere espacio en disco considerable si se descargan todas las cuantizaciones; para uso real basta con una o dos variantes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.8-27B-humanizer-sft-GGUF
- Modelo base: https://huggingface.co/Aizk/Qwen3.8-27B-humanizer-sft
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Qwen3.8-27B-humanizer-sft-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.8-27B-humanizer-sft-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
