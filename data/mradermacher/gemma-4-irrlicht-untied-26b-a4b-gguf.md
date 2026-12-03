# mradermacher/Gemma-4-Irrlicht-Untied-26B-A4B-GGUF

## Resumen

Gemma-4-Irrlicht-Untied-26B-A4B-GGUF es una cuantizacion estatica en formato GGUF del modelo Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B, un merge de la familia Gemma 4 orientado a roleplay, escritura creativa y conversacion con baja tasa de rechazos. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos de la comunidad, y ofrece un abanico de once cuantizaciones que van desde Q2_K (10,9 GB) hasta Q8_0 (27,7 GB).

El modelo base es un Mixture of Experts (MoE) de 25.971.339.550 parametros totales (etiquetado como 26B-A4B, lo que sugiere aproximadamente 4 mil millones de parametros activos por token, aunque el dato exacto no se detalla en la informacion disponible). Incorpora una innovacion destacable: el lm_head no esta atado (untied) a los embeddings de entrada, lo que permite un ajuste fino independiente de la cabeza de salida, una tecnica que en modelos de roleplay busca mejorar la coherencia estilistica y la fidelidad al personaje.

Su relevancia actual radica en que ofrece una alternativa de licencia Apache 2.0 para casos de uso creativos y conversacionales donde otros modelos de la misma familia aplican restricciones. La cuantizacion GGUF facilita el despliegue en hardware de consumo mediante llama.cpp y Ollama, aunque el tamano del repositorio (187,7 GB) refleja que se distribuyen todos los formatos en un unico espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Gemma 4 |
| Parametros totales | 25.971.339.550 (aproximadamente 26B) |
| Parametros activos | aproximadamente 4B (segun la nomenclatura A4B; valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en repositorio i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamano del repositorio | 187,7 GB |
| Etiquetas de contenido | not-for-all-audiences, nsfw, low-refusal |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de la familia Gemma 4, con 25.971.339.550 parametros totales. El sufijo A4B indica que se activan aproximadamente 4 mil millones de parametros por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano. El modelo base incluye una modificacion estructural clave: el lm_head esta desacoplado (untied) de la matriz de embeddings de entrada, y se ha realizado un ajuste fino especifico de esa cabeza de salida (lm_head-tuning). Esta tecnica permite especializar la distribucion de probabilidad sobre el vocabulario sin alterar el resto de los pesos, algo que en modelos de roleplay suele traducirse en un estilo mas consistente y menos rechazos.

El modelo base es a su vez un merge, es decir, una combinacion de pesos de modelos derivados de Gemma 4 orientados a conversacion y narrativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card no documenta el proceso de alineamiento ni datos de evaluacion. La cuantizacion realizada por mradermacher es de tipo estatico (quantize_version 2), con salida de tensores cuantizados y conversion desde formato Hugging Face, sin incluir el proyector multimodal (skip_mmproj activado), lo que sugiere que las capacidades de vision del modelo base no se conservan en estas versiones GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis en mantener personajes y estilo narrativo a lo largo de la conversacion.
- Escritura creativa: narrativa, storytelling, dialogos y ficcion, incluyendo contenido para adultos (etiquetas nsfw y low-refusal).
- Roleplay de personajes (character-rp), con baja tasa de rechazo ante peticiones creativas o sensibles.
- Conversacion general en ingles; el modelo declara unicamente el idioma ingles.
- Capacidades de razonamiento, codigo y matematicas: no documentadas en la informacion disponible para este merge concreto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales: el modelo base podria incluirlas, pero las cuantizaciones omiten el proyector multimodal, por lo que no estan disponibles en estos ficheros GGUF.

## Casos de uso

- Roleplay de personajes en aplicaciones de entretenimiento: el ajuste del lm_head y el merge orientado a character-rp permiten mantener voces de personaje consistentes en sesiones largas, desplegando la cuantizacion Q4_K_M (17,3 GB) en una GPU de 24 GB.
- Escritura creativa asistida: generacion de relatos, dialogos y tramas con un modelo de licencia Apache 2.0, lo que facilita su integracion en productos comerciales de escritura sin las restricciones de uso de la licencia Gemma original.
- Chatbot de acompanamiento conversacional: la baja tasa de rechazo y la orientacion conversacional lo hacen adecuado para asistentes de ocio o compania, siempre con moderacion de contenido en produccion.
- Generacion de ficcion interactiva y juegos de texto: el modelo puede sostener narrativas ramificadas y responder a las acciones del jugador en tiempo real, con latencia reducida gracias a la activacion de solo aproximadamente 4B parametros por token.
- Prototipado local en hardware de consumo: las cuantizaciones Q4_K_S (16,0 GB) y Q3_K_M (13,7 GB) permiten ejecutar el modelo en GPUs de 16 GB o 24 GB mediante llama.cpp u Ollama para pruebas de concepto.
- Investigacion sobre tecnicas de untied lm_head: el modelo sirve como caso de estudio para analizar como el desacoplamiento y ajuste de la cabeza de salida afecta al estilo y a la tasa de rechazo en modelos conversacionales.
- Fine-tuning posterior sobre dominios creativos: al estar en Apache 2.0 y disponible en GGUF, se puede partir de las versiones de mayor precision (Q8_0 o Q6_K) para adaptaciones adicionales, aunque para entrenamiento conviene usar el modelo base en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas, y el modelo base tampoco aporta datos de evaluacion en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 11 GB mas overhead de contexto; Q4_K_M aproximadamente 17,3 GB; Q6_K aproximadamente 23,3 GB; Q8_0 aproximadamente 27,7 GB. A estas cifras hay que sumar el espacio para la cache KV, que crece con la longitud de contexto.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) resulta suficiente; para Q8_0 conviene una A100 40 GB, L40S o H100. Las cuantizaciones Q3_K_M y Q2_K pueden caber en GPUs de 12-16 GB con contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o 24 GB con cuantizaciones Q3_K_M, IQ4_XS, Q4_K_S o Q4_K_M. En tarjetas de 12 GB solo con Q2_K y contextos cortos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para mayor throughput en servidor, conviene usar el modelo base en safetensors con vLLM o TGI, ya que las cuantizaciones GGUF estan pensadas para inferencia en CPU/GPU con llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un MoE con aproximadamente 4B parametros activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-Irrlicht-Untied-26B-A4B-GGUF | 26B totales, aprox. 4B activos | no disponible | Apache 2.0 | GGUF | Roleplay y escritura creativa, lm_head untied |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B (base) | 26B totales, aprox. 4B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar, permite fine-tuning |
| Gemma 4 base (familia) | variable | no disponible | Licencia Gemma | safetensors, GGUF | Modelo generalista con restricciones de uso comercial |
| Modelos densos de 24-27B para roleplay | 24-27B | no disponible | variable | GGUF | Mayor coste de inferencia al no ser MoE |

La comparativa con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada; solo se pueden establecer comparaciones estructurales con el modelo base y con la familia Gemma 4.

## Limitaciones y advertencias

- Modelo unicamente en ingles: no se declara soporte de castellano ni de otros idiomas, por lo que su uso en espanol producira resultados de calidad inferior.
- Contenido para adultos: las etiquetas nsfw, low-refusal y not-for-all-adversaries indican que el modelo puede generar contenido explicito o sensible; requiere moderacion y filtros en cualquier despliegue publico.
- Riesgo de alucinacion: al ser un merge orientado a creatividad y no a precision factual, es probable que invente datos en tareas de conocimiento; no es adecuado para aplicaciones que exijan exactitud factual sin verificacion.
- Sin datos de entrenamiento ni alineamiento: no se documenta el dataset, el proceso de RLHF/DPO ni evaluaciones de seguridad, lo que dificulta estimar sesgos y comportamientos indeseados.
- Sin benchmarks: la ausencia de metricas impide comparar su rendimiento real con alternativas y obliga a evaluarlo empiricamente antes de usarlo en produccion.
- Capacidades multimodales no conservadas: las cuantizaciones omiten el proyector multimodal, por lo que no procesan imagenes aunque el modelo base pudiera hacerlo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es un merge de Gemma 4 y conviene verificar que los terminos de la licencia Gemma original no impongan restricciones adicionales sobre los pesos derivados.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas sin pruebas previas.
- Cuantizaciones de baja precision: Q2_K y Q3_K_S degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-Irrlicht-Untied-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Gemma-4-Irrlicht-Untied-26B-A4B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Gemma-4-Irrlicht-Untied-26B-A4B-GGUF
- Preguntas frecuentes y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del autor: https://www.nethype.de/
