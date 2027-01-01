# mradermacher/Fara-1.5-27B-Heretic-Uncensored-GGUF

## Resumen

Fara-1.5-27B-Heretic-Uncensored-GGUF es la distribucion en formato GGUF del modelo FerroLoop/Fara-1.5-27B-Heretic-Uncensored, una variante "abliterada" y sin censura (uncensored/decensored) de un modelo multimodal de 27.000 millones de parametros orientado a computer-use, automatizacion de navegador y agentes web (tags: cua, web-agent, browser-automation, magentic). El modelo original es de tipo vision-language (VLM), es decir, procesa texto e imagenes, y esta pensado para tareas de agente en las que el modelo observa capturas de pantalla y ejecuta acciones.

Esta ficha cubre especificamente la cuantizacion GGUF publicada por mradermacher, que ofrece multiples niveles de cuantizacion estatica (Q2_K hasta Q8_0, IQ4_XS) ademas de los ficheros mmproj necesarios para el soporte multimodal en llama.cpp. Los ficheros GGUF permiten desplegar el modelo en hardware local sin necesidad de GPUs de centro de datos, aunque con las perdidas de calidad asociadas a cada nivel de cuantizacion.

La relevancia de esta publicacion reside en que demuestra la viabilidad de ejecutar un modelo de 27.000 millones de parametros con capacidades de vision y agente web en equipos de consumo o estaciones de trabajo con GPUs de 24 GB o superiores, lo que reduce la barrera de entrada para investigacion y despliegue de agentes de automatizacion. La licencia MIT declarada en la model card del repositorio publicada por el cuantizador facilita el uso comercial, aunque conviene verificar la licencia del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), no se detalla la variante exacta en la informacion disponible |
| Parametros totales | 27.000 millones (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estaticas: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (declarada en el repositorio GGUF) |
| Formato de pesos | GGUF (convertido desde el formato Hugging Face del modelo base, safetensors) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es un vision-language model orientado a computer-use y agentes web. Los tags de la model card apuntan a una arquitectura transformer multimodal (procesamiento de texto e imagenes), con soporte de vision para interpretar capturas de pantalla y elementos de interfaz, y capacidades de generacion de acciones de navegador (browser-automation) y razonamiento de agente (magentic, cua). El termino "vision-language" junto con la presencia de ficheros mmproj en las cuantizaciones confirma que existe un proyector multimodal que se carga de forma separada en llama.cpp.

El modelo es una variante "Heretic Uncensored" generada mediante tecnicas de abliteration y "capability-healing"/"authorization-healing", segun los tags. Esto implica que se ha intervenido sobre las capas de rechazo del modelo base original para eliminar o reducir las restricciones de contenido, y posteriormente se ha aplicado un ajuste tipo LoRA (tag lora) para recuperar capacidades degradadas por el proceso de abliteration. No se dispone en la informacion proporcionada de cifras de tokens de entrenamiento, composicion del dataset ni de si se empleo RLHF o DPO. Ademas, el paquete GGUF es una cuantizacion estatica convertida con convert_type: hf, sin detalle de los metodos de cuantizacion mas alla de la lista de tipos.

## Capacidades

- Generacion de texto conversacional en ingles, incluyendo razonamiento multi-paso orientado a tareas de agente.
- Computer-use y automatizacion de navegador: interpretacion de capturas de pantalla y generacion de acciones sobre interfaces web (clics, entrada de texto, navegacion).
- Soporte multimodal de vision (imprescindible cargar el fichero mmproj junto con el GGUF principal).
- Agentes web y flujos magentic: planificacion de trayectos de accion en entornos de navegador.
- Tool calling / function calling: los tags "endpoints_compatible" y "conversational" sugieren soporte de interfaz conversacional y compatibilidad con endpoints, aunque no se detalla el protocolo de herramientas.
- Capacidades multilingues limitadas al ingles.
- Comportamiento "uncensored": menor rechazo a instrucciones sensibles como resultado del proceso de abliteration, con las implicaciones de seguridad que ello conlleva.

## Casos de uso

- Automatizacion de navegador para tareas repetitivas: el modelo observa capturas de pantalla y genera acciones sobre paginas web, lo que permite rellenar formularios, extraer datos o ejecutar flujos de compra en entornos de pruebas con equipos de 24 GB de VRAM.
- Agente web para investigacion y scraping guiado: puede navegar de forma secuencial por sitios, interpretar interfaces dinamicas y adaptarse a cambios de layout gracias a su capacidad de vision, reduciendo la dependencia de selectores CSS fragiles.
- Testing de interfaz de usuario end-to-end: como agente computer-use puede interactuar con una aplicacion o sitio y verificar visualmente estados, integrándose en pipelines de QA donde un bot necesita "ver" la pantalla.
- Prototipado de agentes en estaciones de trabajo locales: al estar en GGUF, se puede ejecutar con llama.cpp u Ollama en una maquina de desarrollo, permitiendo iterar promptings y politicas de agente sin coste de API.
- Asistencia en tareas de soporte tecnico con capturas: el modelo puede recibir capturas de pantalla de un usuario y guiarlo paso a paso, gracias a su naturaleza vision-language y su ventana de conversacion multi-turno (longitud de contexto no disponible).
- Entornos de investigacion sobre seguridad de modelos: las variantes abliteradas y "uncensored" se emplean habitualmente para estudiar mecanismos de rechazo, sesgo y eficacia de las tecnicas de "capability-healing" aplicadas.
- Automatizacion de escritorio o aplicaciones en entornos controlados (sandbox): al ser un modelo de 27B cuantizado, puede desplegarse en una GPU de 24 GB con Q4_K_M y ejecutar tareas de agente con latencia aceptable para flujos interactivos lentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar cache KV ni proyector): aproximadamente 11,2 GB con Q2_K, 15,7 GB con Q4_K_S, 16,8 GB con Q4_K_M, 19,4 GB con Q5_K_M, 22,2 GB con Q6_K y 28,7 GB con Q8_0. A estos valores hay que anadir el fichero mmproj (0,7 GB en Q8_0 o 1,0 GB en f16) y la cache KV, que depende de la longitud de contexto escogida.
- GPU recomendadas: una RTX 4090 (24 GB) puede ejecutar Q4_K_M o Q5_K_M con contexto moderado; una RTX 3090 (24 GB) o RTX A6000 (48 GB) tambien son aptas. Para Q8_0 o contextos largos se recomienda A100 40/80 GB o H100 80 GB.
- Cabe en GPU de consumo: si, en placas de 24 GB (RTX 3090, 4090) con cuantizaciones Q4/Q5 y contexto limitado; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) cabria solo con cuantizaciones muy agresivas (Q2_K/Q3) o descarga parcial a CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (uso natural de GGUF y mmproj), Ollama y cualquier frontend compatible, asi como servidores basados en llama.cpp como llama-server. vLLM y TGI no consumen GGUF de forma nativa (trabajan con safetensors del modelo base).
- Latencia y throughput: no disponible en la informacion proporcionada. Como referencia general, los modelos de 27B en Q4_K_M sobre una RTX 4090 suelen dar decenas de tokens por segundo, pero no se han publicado cifras especificas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Fara-1.5-27B-Heretic-Uncensored-GGUF (este) | 27B (sin verificar) | no disponible | Vision, computer-use, agente web, uncensored | MIT (repositorio GGUF) | GGUF en Hugging Face | Base: FerroLoop/Fara-1.5-27B-Heretic-Uncensored |
| FerroLoop/Fara-1.5-27B-Heretic-Uncensored | 27B | no disponible | Vision, computer-use, agente web | no disponible | safetensors en Hugging Face | Modelo base del GGUF |
| Cuantizaciones i1-GGUF de mradermacher del mismo modelo | 27B | no disponible | Vision, computer-use | MIT (repositorio GGUF) | GGUF con imatrix | Alternativa con cuantizacion ponderada |
| Otros modelos de computer-use en la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de otros modelos comparables documentados en la informacion proporcionada más allá de las variantes del propio Fara-1.5-27B.

## Limitaciones y advertencias

- Riesgo elevado de alucinacion y de comportamiento no seguro: el modelo es una variante "uncensored" y "abliterated", es decir, se ha intervenido deliberadamente para eliminar o debilitar los mecanismos de rechazo. En produccion puede generar contenido inapropiado, instrucciones peligrosas o aceptar peticiones que un modelo alineado rechazaria. Requiere filtros y politicas de moderacion externas.
- Solo ingles: el modelo no declara soporte de castellano ni otros idiomas; el uso en español supondra un rendimiento degradado y probable mezcla de idiomas.
- La cuantizacion introduce perdida de calidad: los formatos de cuantizacion Q2_K, Q3_* y similares reducen la fidelidad del modelo, especialmente en tareas de agente en las que errores pequenos en la interpretacion de una captura pueden propagarse a acciones erroneas. Se recomienda Q4_K_M o superior para tareas de computer-use.
- Longitud de contexto no disponible: no se ha publicado la ventana de contexto del modelo, lo que dificulta dimensionar la memoria para trayectos de agente largos.
- El recuento de 27B parametros no esta verificado en la informacion proporcionada; puede diferir del real.
- Licencia MIT declarada en el repositorio GGUF por el cuantizador, pero no se ha confirmado la licencia del modelo base original FerroLoop/Fara-1.5-27B-Heretic-Uncensored; conviene verificar los terminos de uso comercial del modelo base antes de produccion.
- Compatibilidad multimodal limitada: en llama.cpp es necesario cargar el fichero mmproj correcto junto con el GGUF; sin el, el modelo no procesa imagenes.
- No apto para entornos regulados o de atencion al cliente sin supervision: la ausencia de alineacion de seguridad y la posibilidad de acciones de navegador automaticas exigen sandbox y supervision humana.

## Enlaces

- GGUF en Hugging Face: https://huggingface.co/mradermacher/Fara-1.5-27B-Heretic-Uncensored-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Fara-1.5-27B-Heretic-Uncensored-GGUF
- Cuantizaciones ponderadas (imatrix): https://huggingface.co/mradermacher/Fara-1.5-27B-Heretic-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/FerroLoop/Fara-1.5-27B-Heretic-Uncensored
- Peticiones de modelos al cuantizador: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF de TheBloke (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comentario sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
