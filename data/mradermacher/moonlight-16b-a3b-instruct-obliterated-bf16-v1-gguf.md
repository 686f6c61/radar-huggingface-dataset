# mradermacher/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-GGUF

## Resumen

Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-GGUF es una cuantizacion estatica en formato GGUF del modelo Moonlight-16B-A3B-Instruct tras un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones). El modelo base original, Moonlight-16B-A3B-Instruct, lo desarrollo Moonshot AI y emplea una arquitectura de mezcla de expertos (MoE) con 15.960.110.208 parametros totales, de los cuales solo una fraccion se activa por token (A3B indica aproximadamente 3 mil millones de parametros activos). Este repositorio lo publica mradermacher, un cuantizador conocido de la comunidad, y ofrece 11 variantes GGUF desde Q2_K hasta Q8_0.

La relevancia de esta ficha radica en que combina dos caracteristicas poco habituales: por un lado, la eficiencia de un MoE con pocos parametros activos, que reduce el coste computacional por token frente a un modelo denso de 16B; por otro, la modificacion "abliterated", que elimina los mecanismos de rechazo del modelo instruct original, lo que cambia radicalmente su comportamiento en materia de seguridad y alineamiento. El resultado es un modelo conversacional en ingles, sin datos publicados de benchmarks en la informacion disponible, y con una licencia heredada del modelo original de Moonshot AI.

El repositorio ocupa 114,9 GB e incluye tanto los pesos en BF16 (via el modelo base) como las cuantizaciones GGUF. Las descargas superan las 2.800, lo que indica cierto interes de la comunidad, aunque el modelo no ha recibido "likes". Es importante subrayar que esta ficha describe una cuantizacion, no el modelo original: las capacidades tecnicas (contexto, entrenamiento, benchmarks) deben atribuirse al Moonlight-16B-A3B-Instruct de Moonshot AI, mientras que los aspectos practicos de despliegue corresponden a los ficheros GGUF de mradermacher.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun nomenclatura A3B del modelo base |
| Parametros totales | 15.960.110.208 (aproximadamente 16B) |
| Parametros activos | aproximadamente 3B (indicado por "A3B" en el nombre; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en repositorio i1 separado |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | other (enlazada a la licencia de MoonshotAI/Moonlight-16B-A3B-Instruct) |
| Formato de pesos | GGUF (cuantizaciones); BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo base Moonlight-16B-A3B-Instruct, desarrollado por Moonshot AI, emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 16 mil millones de parametros totales y alrededor de 3 mil millones activos por token, segun la convencion de nomenclatura "A3B". Esta configuracion busca ofrecer la capacidad de un modelo grande con el coste de inferencia de uno mucho mas pequeno. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La modificacion "OBLITERATED" consiste en un proceso de abliteration aplicado sobre el modelo instruct: se identifican y eliminan las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder ante ciertos contenidos. Esta tecnica altera el comportamiento alineado del modelo original y es la razon por la que el repositorio lleva las etiquetas "obliteratus" y "abliterated". El repositorio de mradermacher no entrena el modelo, sino que convierte y cuantiza los pesos BF16 del modelo abliterated a formato GGUF mediante herramientas de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1).

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento y respuesta a instrucciones, heredado del modelo instruct de Moonshot AI.
- Capacidad de mezcla de expertos con activacion dispersa (aproximadamente 3B parametros activos por token), lo que reduce el coste de inferencia.
- Comportamiento sin rechazo (abliterated): el modelo no aplica los filtros de seguridad del instruct original, lo que permite respuestas a peticiones que el modelo base rechazaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles ("en"); no hay evidencia de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration modifica las respuestas del modelo original en dominios sensibles, comparando el comportamiento del instruct base frente a la version obliterated en un entorno controlado.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (9,8 GB) y Q4_K_M (10,6 GB) caben en GPUs con 12-16 GB de VRAM, lo que permite ejecutar un MoE de 16B en equipos de gama alta para tareas de generacion de texto en local.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde el modelo base rechazaria la peticion; el caracter abliterated elimina esas negativas, aunque exige supervision humana.
- Prototipado rapido de asistentes conversacionales en ingles: gracias a su ventana de contexto (no confirmada) y a su naturaleza instruct, sirve para construir demos de chatbot con llama.cpp u Ollama sin depender de APIs externas.
- Experimentacion con cuantizacion extrema: las variantes Q2_K (6,7 GB) y Q3_K_S (7,7 GB) permiten estudiar la degradacion de calidad de un MoE bajo cuantizacion agresiva, comparando perplejidad y coherencia frente a Q8_0.
- Analisis de sesgos y contenido: al carecer de rechazo, el modelo es util para generar conjuntos de datos de prueba que expongan respuestas problematicas y evaluar filtros posteriores en un pipeline de moderacion.
- Inferencia en entornos con memoria limitada: el repositorio incluye variantes desde 6,7 GB hasta 17,1 GB, lo que permite elegir el equilibrio entre calidad y recursos segun la GPU disponible (por ejemplo, Q8_0 en una RTX 4090 de 24 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones numericas; solo referencia un grafico externo de perplejidad de tipos de cuantizacion (ikawrakow) y un analisis de Artefact2 sobre calidad de cuantizaciones, sin cifras concretas para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 6,7 GB; Q3_K_S 7,7 GB; Q3_K_M 8,4 GB; Q3_K_L 8,7 GB; IQ4_XS 8,9 GB; Q4_K_S 9,8 GB; Q4_K_M 10,6 GB; Q5_K_S 11,4 GB; Q5_K_M 12,1 GB; Q6_K 14,4 GB; Q8_0 17,1 GB (mas overhead de contexto y cache KV).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 y Q6_K con contexto amplio; RTX 4080/4070 Ti (16 GB) para Q4_K_M y Q5_K_M; GPUs de 12 GB para Q4_K_S con contexto moderado; A100/H100 para despliegue en servidor con mayor concurrencia.
- Cabe en GPU de consumo: si, desde Q2_K (6,7 GB) hasta Q8_0 (17,1 GB) en funcion de la VRAM disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El repositorio incluye la etiqueta "endpoints_compatible". Para BF16 se puede usar transformers con el modelo base.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Al ser un MoE con aproximadamente 3B parametros activos, se espera un throughput superior al de un denso de 16B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Moonlight-16B-A3B-Instruct-OBLITERATED (este) | ~16B | ~3B | no disponible | other (Moonshot) | GGUF, BF16 | MoE abliterated, solo ingles |
| Moonlight-16B-A3B-Instruct (original) | ~16B | ~3B | no disponible | other (Moonshot) | safetensors | Version alineada, con rechazo |
| Mixtral 8x7B Instruct | ~47B | ~13B | 32k (segun version) | Apache 2.0 | safetensors, GGUF | MoE mas grande, licencia permisiva |
| Qwen1.5-MoE-A2.7B | ~14B | ~2,7B | 32k (segun version) | Apache 2.0 | safetensors, GGUF | MoE comparable en activos, multilingue |

La comparativa se limita a modelos de la misma categoria (MoE de tamano medio). No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que no se pueden establecer diferencias de calidad objetivas. La principal diferencia de este repositorio frente al Moonlight original es la abliteration y el formato GGUF; frente a Mixtral y Qwen-MoE, la licencia "other" es menos permisiva que Apache 2.0 y el soporte linguistico se limita al ingles.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo instruct: puede generar contenido danino, ilegal o eticamente problematico sin filtros, lo que exige moderacion externa en cualquier despliegue publico.
- Riesgo de alucinacion: no hay datos publicados sobre la tasa de alucinacion; al ser un modelo instruct de 16B, es esperable que invente hechos en dominios especializados.
- Limitacion idiomatica: solo se declara ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no disponible: no se puede confirmar la ventana maxima soportada, lo que dificulta planificar casos de uso con documentos largos.
- Licencia "other": enlaza a la licencia del modelo original de Moonshot AI; es imprescindible revisar sus terminos antes de uso comercial, ya que puede imponer restricciones adicionales.
- La cuantizacion introduce perdida de calidad: las variantes Q2_K y Q3_K_S degradan la coherencia; para produccion se recomienda Q5_K_M o superior.
- El repositorio no incluye datos de entrenamiento ni de evaluacion propios; toda la informacion tecnica del modelo base debe verificarse en la fuente original de Moonshot AI.
- Etiquetas think: la model card no menciona ninguna, por lo que no se confirma soporte de modo de razonamiento explicito.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-GGUF
- Modelo base (abliterated BF16): https://huggingface.co/OBLITERATUS/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1
- Modelo original de Moonshot AI: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct
- Licencia del modelo original: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct/blob/main/LICENSE
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-i1-GGUF
- Pagina de resumen de descargas: https://hf.tst.eu/model#Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
