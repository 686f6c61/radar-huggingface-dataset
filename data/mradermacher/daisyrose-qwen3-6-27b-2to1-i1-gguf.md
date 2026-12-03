# mradermacher/DaisyRose-Qwen3.6-27B-2to1-i1-GGUF

## Resumen

DaisyRose-Qwen3.6-27B-2to1-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del merge DaisyRose-Qwen3.6-27B-2to1, publicado por el usuario aptp. Se trata de un modelo de lenguaje de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) construido mediante mergekit, una herramienta de fusion de pesos, y etiquetado por el autor con los descriptores "agentic", "reasoning" y "qwen3.8", lo que sugiere que combina componentes de la familia Qwen orientados a tareas de agente y razonamiento.

El repositorio que nos ocupa no contiene los pesos originales en precision completa, sino versiones cuantizadas con la tecnica imatrix (importance matrix) de llama.cpp, que permite obtener una calidad superior por bit en comparacion con las cuantizaciones estaticas. Se ofrecen 14 variantes que van desde i1-Q2_K (11,3 GB) hasta i1-Q6_K (22,5 GB), ademas del fichero imatrix para generar cuantizaciones propias. La model card menciona que el modelo es de vision y que los ficheros mmproj, si existen, se alojan en el repositorio estatico hermano.

La relevancia practica de esta ficha radica en que permite ejecutar un modelo de 27B en hardware de consumo mediante cuantizaciones de 4 bits (17,1 GB para i1-Q4_K_M), manteniendo un equilibrio razonable entre tamano y calidad. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen, detalles exactos no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix i1: Q2_K, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo es el resultado de un merge de pesos realizado con mergekit, segun las etiquetas de la model card. No se especifica la receta de fusion exacta (por ejemplo, si es SLERP, TIES, DARE o model stock), ni los modelos de origen que se combinaron, ni la proporcion de mezcla. El tag "qwen3.8" apunta a una base de la familia Qwen, y los tags "agentic" y "reasoning" indican que el merge esta orientado a mejorar el uso de herramientas y el razonamiento multi-paso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo fases de RLHF o DPO, ni sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modos de pensamiento explicitos). La model card del repositorio de cuantizacion se limita a describir el proceso de cuantizacion imatrix y a enlazar el modelo base; toda la informacion de entrenamiento y arquitectura detallada corresponderia al repositorio original de aptp, que no se ha proporcionado. La mencion de que se trata de un modelo de vision sugiere la presencia de un proyector multimodal, pero no se confirma su naturaleza ni sus dimensiones.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag "conversational".
- Razonamiento multi-paso y tareas de agente, segun los tags "agentic" y "reasoning".
- Posible soporte de vision (la model card indica "This is a vision model"), con ficheros mmproj en el repositorio estatico; no se confirma la arquitectura del encoder visual.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue en infraestructuras de inferencia estandar.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque el tag "agentic" lo hace plausible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Modo de pensamiento explicito (etiquetas think): no confirmado en la informacion disponible.

## Casos de uso

- Asistentes de codigo en local: con la cuantizacion i1-Q4_K_M (17,1 GB) el modelo cabe en una GPU de 24 GB y puede integrarse en editores o CLI para autocompletado y explicacion de codigo, manteniendo los datos en la maquina del desarrollador.
- Razonamiento sobre documentos largos en ingles: aunque no se confirma la ventana de contexto, un modelo de 27B con cuantizacion de 4 bits permite procesar contratos o informes tecnicos en una estacion de trabajo con una sola GPU.
- Pipelines de agentes con tool calling: el tag "agentic" sugiere que el merge fue optimizado para invocar herramientas; puede usarse como cerebro de un agente que consulte APIs o bases de datos mediante function calling.
- Prototipado de chatbots en ingles: la licencia Apache 2.0 y el formato GGUF permiten desplegar un asistente conversacional con Ollama o llama.cpp sin coste de licencia y sin enviar datos a terceros.
- Evaluacion de merges comunitarios: investigadores que estudien tecnicas de model merging pueden usar estas cuantizaciones para comparar el comportamiento del merge frente a sus modelos de origen con un coste de hardware reducido.
- Inferencia en estaciones con CPU y GPU hibridas: las variantes Q2_K y Q3 permiten ejecutar el modelo en equipos con 12-16 GB de VRAM o incluso en CPU con llama.cpp, aunque con perdida de calidad notable.
- Analisis de imagenes (si se confirma el soporte de vision): con los ficheros mmproj del repositorio estatico, el modelo podria emplearse para descripcion de imagenes o extraccion de informacion de capturas, siempre en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el espacio para el contexto KV. Orientativo: i1-Q2_K ~11,3 GB; i1-Q3_K_M ~13,8 GB; i1-Q4_K_M ~17,1 GB; i1-Q5_K_M ~19,7 GB; i1-Q6_K ~22,5 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M y Q5_K_M con contexto moderado; A100 40/80 GB o H100 para precision alta y contextos largos; RTX 4080 (16 GB) solo para Q2_K/Q3 con contexto reducido.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con cuantizaciones de 4-5 bits; en tarjetas de 16 GB con cuantizaciones de 2-3 bits o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; tambien vLLM o TGI si se convierte a un formato compatible, aunque el repositorio esta pensado para llama.cpp.
- Latencia y throughput: no disponibles; dependeran de la GPU, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DaisyRose-Qwen3.6-27B-2to1-i1-GGUF | 27,3B | no disponible | Apache 2.0 | GGUF (i1) | Merge comunitario con cuantizaciones imatrix |
| Modelos Qwen de ~27-32B | ~27-32B | variable | variable (Apache 2.0 en algunas variantes) | safetensors, GGUF | Base probable del merge; referencia de calidad |
| Merges comunitarios de 27-34B | 27-34B | variable | variable | safetensors, GGUF | Alternativas de la misma categoria de fusion |

No se dispone de datos de rendimiento comparativo para establecer una comparativa cuantitativa fiable; la tabla anterior es orientativa y se limita a parametros y licencia.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Al ser un merge de pesos sin model card detallada, se desconocen los sesgos y la composicion de los datos de entrenamiento originales.
- Riesgo de alucinacion inherente a los modelos de lenguaje de esta escala; no se han publicado evaluaciones de fidelidad.
- Las cuantizaciones de 2-3 bits (Q2_K, IQ3_XXS, Q3_K_S) degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- La model card indica que es un modelo de vision, pero los ficheros mmproj no estan en este repositorio; hay que descargarlos del repositorio estatico y verificar su compatibilidad.
- No se confirma el soporte de tool calling ni de modo de pensamiento explicito; conviene validarlo empiricamente antes de usarlo en agentes en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el merge puede heredar obligaciones de los modelos de origen; se recomienda revisar las licencias de la cadena de derivacion.
- El repositorio ocupa 220,5 GB en total; descargar solo la cuantizacion necesaria para evitar consumo innecesario de disco y ancho de banda.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/DaisyRose-Qwen3.6-27B-2to1-i1-GGUF
- Modelo base: https://huggingface.co/aptp/DaisyRose-Qwen3.6-27B-2to1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/DaisyRose-Qwen3.6-27B-2to1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#DaisyRose-Qwen3.6-27B-2to1-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
