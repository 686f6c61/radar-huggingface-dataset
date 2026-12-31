# mradermacher/GLM-4.7-Flash-Uncensored-GGUF

## Resumen

GLM-4.7-Flash-Uncensored-GGUF es la distribucion en formato GGUF de los pesos cuantizados del modelo GLM-4.7-Flash-Uncensored, un derivado de la familia GLM-4 (arquitectura GLM-4 MoE) al que se le ha aplicado una tecnica de "abliteration" para reducir el comportamiento de rechazo. La cuantizacion la publica mradermacher, mientras que el modelo base es obra del usuario hletrd.

El modelo parte de los pesos completos de hletrd/GLM-4.7-Flash-Uncensored, con 31.221.488.576 parametros segun los metadatos del Hub, y ofrece un catalogo de cuantizaciones estaticas que van desde Q2_K (11,6 GB) hasta Q8_0 (33,3 GB). Es relevante para desarrolladores que quieran ejecutar localmente en llama.cpp o vLLM un modelo de gran tamano con comportamiento conversacional sin filtros de seguridad integrados, aceptando bajo su propia responsabilidad el riesgo que implica la ausencia de alineamiento de seguridad.

El repositorio cuenta con 7.040 descargas y 2 likes en el momento de la consulta, con licencia MIT y fecha de creacion en diciembre de 2025. La model card aclara explicitamente que se trata de un modelo sin filtro de seguridad y que el usuario debe anadir el suyo si construye un producto sobre el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-4 MoE (mixture of experts), transformers (tags: glm4, glm4-moe) |
| Parametros totales | 31.221.488.576 (pesos completos, dato del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes weighted/imatrix (i1) en repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizacion); pesos completos en safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como miembro de la familia GLM-4 MoE, lo que implica una arquitectura Transformer con capas de mezcla de expertos (mixture of experts). Los metadatos del Hub reportan 31.221.488.576 parametros totales y un tamano de repositorio de 212,4 GB, coherente con la presencia de todas las cuantizaciones GGUF listadas en la model card. No se indica el numero de parametros activos por token, la profundidad de la red, el numero de expertos ni la dimension de la ventana de contexto.

El modelo base procede de hletrd/GLM-4.7-Flash-Uncensored y ha sufrido un proceso de abliteration (reduccion del comportamiento de rechazo) que las etiquetas del modelo describen como uncensored. La model card no documenta la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF, DPO o fine-tuning de instrucciones. Los archivos se generaron como cuantizaciones estaticas del modelo base, con una variante adicional de cuantizaciones ponderadas/imatrix publicada por el mismo autor en un repositorio separado.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline etiquetado como conversational).
- Descripcion de uso compatible con vLLM y transformers (tags: vllm, endpoints_compatible).
- Cuantizaciones GGUF listas para inferencia local con llama.cpp y derivados.
- Comportamiento de rechazo reducido (uncensored / abliterated), orientado a tareas creativas o de investigacion con menos restricciones.
- Capacidades de razonamiento, codigo y matematicas: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: unicamente ingles declarado.
- Vision, audio o thinking mode: no disponibles.

## Casos de uso

- Generacion creativa sin filtros: el modelo permite explorar relatos, guiones o contenido tematico que otros modelos rechazan, algo util para escritores e investigadores de lenguaje que necesitan estudiar estos fenomenos sin restricciones del modelo.
- Experimentos de investigacion sobre seguridad y alineamiento: el modelo sirve como referencia para medir como se comporta un sistema tras aplicar tecnicas de abliteration y comparar contra versiones estandar de GLM-4.
- Generacion de contenido editorial sensible: redaccion de ficcion o articulos sobre temas controvertidos donde otros modelos aplican rechazos innecesarios, siempre con revision humana posterior.
- Benchmarking de cuantizaciones: las once variantes GGUF ofrecen un excelente banco de pruebas para comparar calidad-perdida frente al modelo completo en tareas de generacion abierta.
- Desarrollo de prototipos conversacionales locales: con Q4_K_M (19,0 GB) se puede montar un chatbot local en una estacion con una GPU de 24 GB y contexto reducido, sin enviar datos a la nube.
- Evaluacion de seguridad de filtros propios: el modelo sin filtro permite probar sistemas de moderacion externos, ya que cualquier salida peligrosa proviene del propio modelo y no de un rechazo artificial.
- Simulacion de personajes y dialogo abierto: util en videojuegos o prototipos de agentes conversacionales donde un modelo censurado podria rechazar dialogos con tematica adulta dentro de un marco etico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (MMLU, HumanEval, GSM8K, etc.) ni comparaciones contra modelos similares; el repositorio se limita a listar las cuantizaciones y sus tamanos.

## Requisitos de hardware

- VRAM estimada para inferencia: segun la cuantizacion elegida, entre ~11,6 GB (Q2_K) y ~33,3 GB (Q8_0); Q4_K_M ronda los 19 GB y Q5_K_M los 22,3 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para cuantizaciones altas (Q6_K, Q8_0); 24 GB (RTX 4090, RTX 3090) para Q4_K_M con contexto contenido; 16 GB (RTX 4080, RTX 4070 Ti Super) para Q3_K_L o IQ4_XS.
- ¿Cabe en consumer GPU? Si, con cuantizaciones Q2_K–Q4_K_M en tarjetas de 12–24 GB. Q8_0 queda fuera de la mayoria de tarjetas consumer.
- Opciones de despliegue: llama.cpp (o interfaz Ollama/LM Studio para GGUF), vLLM con soporte GGUF, y transformers para pesos completos; la model card menciona compatibilidad con vllm y endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored-GGUF (este) | 31,2 B totales | no disponible | MIT | GGUF, varias cuantizaciones |
| hletrd/GLM-4.7-Flash-Uncensored (base) | 31,2 B totales | no disponible | MIT | safetensors, transformers |
| GLM-4-Flash oficial | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de filtro de seguridad: el propio autor advierte que el comportamiento de rechazo se ha reducido, de modo que el modelo puede producir contenido ofensivo, incorrecto o inseguro y no tiene filtro integrado.
- Riesgo de alucinacion: sin filtro de seguridad y sin datos de alineamiento adicional, la probabilidad de respuestas inventadas o peligrosas aumenta; requiere moderacion externa.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero la model card exige tener al menos 18 anos y aceptar terminos de uso (uso legal, sin contenido sexual con menores, responsabilidad del usuario sobre lo generado).
- Sesgos conocidos: no se documentan sesgos concretos, pero el modelo solo declara ingles como idioma, lo que reduce su calidad en otros idiomas.
- Contexto: no se ha publicado longitud de contexto, por lo que no pueden garantizarse sesiones largas o conversaciones multi-turno extensas.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S) tienen perdida de calidad notable, como indica el propio autor.
- Repositorio con acceso controlado (extra_gated): descargar requiere iniciar sesion en Hugging Face y aceptar los terminos.
- Tareas de produccion: no se han publicado benchmarks ni evaluaciones de seguridad, por lo que no es recomendable desplegarlo sin una capa propia de moderacion y validacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/GLM-4.7-Flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/GLM-4.7-Flash-Uncensored-i1-GGUF
- Pagina de vista general y lista de descargas: https://hf.tst.eu/model#GLM-4.7-Flash-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ de cuantizaciones y peticiones: https://huggingface.co/mradermacher/model_requests
