# mradermacher/atom-Qwen3-4B-Thinking-2507-full-GGUF

## Resumen

atom-Qwen3-4B-Thinking-2507-full es un modelo de lenguaje de 4.022.468.096 parametros (aproximadamente 4B) derivado de la familia Qwen3, concretamente de la variante Thinking 2507, y publicado por el usuario atom-llm. La version aqui descrita es una cuantizacion estatica en formato GGUF realizada por mradermacher, un conocido creador de cuantizaciones para llama.cpp y ecosistemas compatibles. El modelo base incorpora un modo de razonamiento explicito (thinking) orientado a tareas que requieren cadenas de pensamiento largas, como matematicas, logica o generacion de codigo compleja.

El modelo original se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas, y esta etiquetado unicamente para ingles en la model card. Con 4B parametros, esta pensado para ejecutarse en hardware de consumo, especialmente en sus cuantizaciones de 4 y 5 bits, que ocupan entre 2,5 y 3 GB en disco. La relevancia de esta ficha radica en que ofrece una via practica de desplegar un modelo con capacidad de razonamiento en equipos modestos, sin depender de GPUs de datacenter.

La cuantizacion cubre un rango amplio de tipos: desde Q2_K (1,8 GB) hasta f16 (8,2 GB), pasando por IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0. El repositorio tiene un tamano total de 36,4 GB porque incluye todas las variantes. No se dispone de informacion detallada sobre arquitectura interna, datos de entrenamiento ni benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, variante Thinking 2507); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 36,4 GB (todas las cuantizaciones) |
| Modelo base | atom-llm/atom-Qwen3-4B-Thinking-2507-full |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Por el nombre y la familia a la que pertenece, se trata de una variante de Qwen3 de 4B parametros con modo thinking, es decir, un transformer decoder-only con capacidad de generar cadenas de razonamiento antes de la respuesta final. No se especifican en la documentacion el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea alguna innovacion como atencion lineal o decodificacion especulativa.

Tampoco se documentan los datos de entrenamiento: numero de tokens, composicion del corpus, fases de RLHF o DPO, ni el proceso de destilacion o ajuste que dio lugar a la variante Thinking 2507. Esta cuantizacion GGUF es una conversion estatica del modelo base en safetensors, realizada con herramientas del ecosistema llama.cpp; el autor indica que no ha generado cuantizaciones con imatrix (ponderadas) en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento explicito (etiquetas think), orientado a tareas de varios pasos.
- Razonamiento matematico y logico, aprovechando la cadena de pensamiento antes de responder.
- Generacion de codigo y explicacion de codigo, aunque no se detallan benchmarks especificos.
- Conversacion multi-turno (etiqueta conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integracion con APIs de inferencia.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: plausible por el modo thinking, pero no documentado explicitamente.
- Capacidades multilingues: la model card solo declara ingles; no se confirman otros idiomas.
- Vision o audio: no disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de varios pasos generando primero la cadena de pensamiento y luego la respuesta, util en herramientas educativas o de verificacion de calculos.
- Generacion de codigo en local: con cuantizaciones Q4_K_M o Q5_K_M (2,6-3,0 GB), cabe en GPUs de consumo y permite autocompletado o generacion de funciones en entornos de desarrollo sin conexion.
- Asistente de analisis logico: para tareas de deduccion, clasificacion razonada o descomposicion de problemas, el modo thinking ayuda a explicitar el proceso y facilita la auditoria de la respuesta.
- Prototipado de agentes conversacionales: su naturaleza conversacional y su bajo requisito de VRAM permiten montar demos de chatbots multi-turno en un portatil con GPU integrada o dedicada de gama media.
- Educacion y tutoria automatizada: explicacion paso a paso de conceptos tecnicos en ingles, con la ventaja de que el razonamiento intermedio puede mostrarse al estudiante.
- Investigacion en tecnicas de razonamiento: al ser un modelo pequeno con modo thinking, sirve como banco de pruebas para estudiar cadenas de pensamiento, destilacion o evaluacion de alucinaciones sin grandes costes de infraestructura.
- Despliegue en entornos con recursos limitados: mediante llama.cpp u Ollama, con la cuantizacion Q2_K (1,8 GB) puede ejecutarse incluso en CPU, aunque con perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos, y tampoco se aportan datos del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas el contexto. Q4_K_M (2,6 GB) requiere en torno a 3-4 GB de VRAM con contexto moderado; Q8_0 (4,4 GB) requiere unos 5-6 GB; f16 (8,2 GB) requiere unos 9-10 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues de mayor throughput. Cualquier GPU con 6 GB o mas puede ejecutar cuantizaciones Q4/Q5.
- Cabe en GPU de consumo: si, practicamente en todas las GPU dedicadas modernas con 6 GB o mas; las cuantizaciones Q2_K y Q3_K pueden ejecutarse en GPUs de 4 GB o incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que para esos motores conviene usar el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| atom-Qwen3-4B-Thinking-2507-full (esta ficha) | 4,02B | no disponible | Apache 2.0 | GGUF, safetensors | Modo thinking, cuantizaciones de 1,8 a 8,2 GB |
| Qwen3-4B (original) | 4B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo de referencia de la familia |
| Llama 3.2 3B Instruct | 3,2B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar con contexto largo |
| Phi-3.5-mini Instruct | 3,8B | 128K (segun documentacion publica de Microsoft) | MIT | safetensors, GGUF | Enfocado a razonamiento y codigo en modelos pequenos |

Los datos de contexto y rendimiento de los modelos comparados no se han verificado en la informacion proporcionada para esta ficha; se indican solo como referencia de categoria. No se dispone de comparaciones de benchmarks entre estos modelos y el modelo descrito.

## Limitaciones y advertencias

- La model card solo declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea inferior.
- No hay informacion sobre sesgos del modelo base ni sobre evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos de 4B, especialmente en tareas de conocimiento factual; el modo thinking no elimina este riesgo.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente el razonamiento; el autor recomienda Q4_K_S o Q4_K_M como equilibrio rapido y Q6_K para maxima calidad.
- El repositorio ocupa 36,4 GB por incluir todas las variantes; conviene descargar solo el archivo GGUF necesario.
- No se han publicado cuantizaciones con imatrix para este modelo, lo que puede suponer una ligera perdida de calidad frente a cuantizaciones ponderadas.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base original.
- No se dispone de informacion sobre la longitud de contexto efectiva, lo que limita la planificacion de aplicaciones con documentos largos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de su calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/atom-Qwen3-4B-Thinking-2507-full-GGUF
- Modelo base: https://huggingface.co/atom-llm/atom-Qwen3-4B-Thinking-2507-full
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#atom-Qwen3-4B-Thinking-2507-full-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
