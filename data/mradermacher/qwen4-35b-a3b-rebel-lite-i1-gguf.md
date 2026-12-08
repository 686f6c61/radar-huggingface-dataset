# mradermacher/Qwen4-35B-A3B-Rebel-Lite-i1-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-Lite-i1-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen4-35B-A3B-Rebel-Lite, publicada por mradermacher. El modelo base es una variante "abliterated" o "decensored" del Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun indica el nombre. Esta version concreta ha sido modificada para eliminar los mecanismos de rechazo y censura del modelo original, orientandose a investigacion sobre alineamiento y comportamiento de modelos.

La relevancia de esta ficha radica en que combina tres elementos: una arquitectura MoE eficiente del linaje Qwen4, un proceso de abliteration que altera el comportamiento de rechazo, y una cuantizacion con imatrix (importance matrix) que busca preservar la calidad del modelo original a tamanos reducidos. El repositorio incluye unicamente cuantizaciones de baja calidad (i1-Q2_K de 25,7 GB) y el fichero imatrix, no la gama completa de cuantizaciones.

Cabe senalar que el modelo base declara capacidades de vision (la model card indica que es un modelo de vision y que los ficheros mmproj estarian en el repositorio estatico), aunque esta informacion debe tratarse con cautela dado que el pipeline no esta disponible y los datos proceden de la propia model card del cuantizador. La licencia declarada es Apache 2.0, heredada del Qwen4 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; basada en Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | aproximadamente 3.000 millones (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K (25,7 GB), imatrix; la model card menciona ademas IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S (no todas presentes en este repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a disponer de una capacidad de representacion mucho mayor. El dato real de parametros en safetensors (56.376.690.560) supera la cifra nominal de 35B, probablemente por incluir embeddings, capas de salida y posiblemente componentes multimodales (vision). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La variante Rebel-Lite ha sido sometida a un proceso de abliteration o decensoring, que tipicamente consiste en identificar y suprimir las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder a ciertos contenidos. Esta modificacion se realiza sobre los pesos y altera el comportamiento de alineamiento sin reentrenar desde cero. La cuantizacion i1 de mradermacher utiliza una importance matrix generada a partir del propio modelo, lo que mejora la fidelidad de las cuantizaciones de baja precision respecto a las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de conversaciones multi-turno.
- Razonamiento y respuesta a instrucciones, heredado del modelo Qwen4 base.
- Capacidades de vision segun la model card del cuantizador (los ficheros mmproj se distribuyen en el repositorio estatico, no en este).
- Comportamiento "uncensored": el proceso de abliteration reduce los rechazos ante peticiones que el modelo original declinaria.
- Arquitectura MoE con activacion de aproximadamente 3B parametros, lo que reduce el coste computacional por token.
- No se ha confirmado soporte de tool calling ni de function calling en la informacion disponible.
- No se ha confirmado soporte de modo thinking ni de agentes multi-paso en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la metadata del repositorio.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration afecta al comportamiento de rechazo y a la calidad de las respuestas, comparando con el Qwen4 original en experimentos controlados.
- Evaluacion de tecnicas de cuantizacion: al incluir cuantizaciones i1 con imatrix, sirve para medir la degradacion de calidad en modelos MoE de gran tamano sometidos a cuantizacion agresiva (Q2_K, IQ3_XXS).
- Despliegue en hardware de consumo: con 25,7 GB en i1-Q2_K, puede ejecutarse en GPUs con 24-32 GB de VRAM o en configuraciones CPU+GPU mediante llama.cpp, permitiendo probar un MoE de 35B en equipos de gama alta para consumidor.
- Generacion de texto creativo sin restricciones: para proyectos de escritura que requieran respuestas sin filtros de contenido, siempre que se cumplan los requisitos legales y eticos aplicables.
- Experimentacion con modelos MoE: util para comparar el rendimiento de un MoE de 3B activos frente a modelos densos de tamano similar en tareas de generacion y razonamiento.
- Prototipado rapido en local: gracias al formato GGUF y a la compatibilidad con llama.cpp y Ollama, permite integrar el modelo en flujos de trabajo locales sin infraestructura de servidor dedicada.
- Analisis de sesgos y contenido danino: el caracter decensored lo hace util como sujeto de estudio en auditorias de seguridad de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la cuantizacion disponible (i1-Q2_K, 25,7 GB): aproximadamente 26-28 GB de VRAM para inferencia completa en GPU, o menos si se descargan capas a CPU.
- GPU recomendadas: A100 40 GB, H100 80 GB, RTX 4090 (24 GB, ajustado; puede requerir offloading parcial), RTX 3090 (24 GB, mismo caso).
- En GPUs de consumo de 24 GB, la cuantizacion Q2_K puede no caber completamente y requerira offloading de capas a RAM del sistema, con la consiguiente penalizacion de velocidad.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles. Al tratarse de un MoE con aproximadamente 3B parametros activos, el throughput por token deberia ser superior al de un modelo denso de 35B, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rebel-Lite-i1-GGUF (este) | 56,4B (safetensors) | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 35B nominales | ~3B | no disponible | Apache 2.0 | safetensors |
| richardyoung/Qwen4-35B-A3B-Rebel-Lite | no disponible | ~3B | no disponible | Apache 2.0 | safetensors |
| mradermacher/Qwen4-35B-A3B-Rebel-Lite-GGUF (estatico) | no disponible | ~3B | no disponible | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration puede degradar capacidades generales del modelo y aumentar la probabilidad de respuestas daninas, inexactas o inapropiadas; no es recomendable para produccion orientada al publico sin filtros adicionales.
- Riesgo elevado de alucinacion, comun en modelos de este tipo y potencialmente agravado por la cuantizacion agresiva (Q2_K).
- La cuantizacion i1-Q2_K es de baja calidad; la propia model card sugiere que IQ3_XXS probablemente sea mejor, por lo que se recomienda usar cuantizaciones superiores si el hardware lo permite.
- Idioma limitado al ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo decensored conlleva riesgos legales y reputacionales; conviene revisar las obligaciones de la licencia del Qwen4 original.
- No se dispone de informacion sobre la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- El pipeline no esta disponible y los datos de vision proceden unicamente de la model card del cuantizador; no se ha verificado su funcionamiento.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-Lite-i1-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Rebel-Lite-i1-GGUF
- Licencia del Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
