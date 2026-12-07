# mradermacher/TMin-4B-i1-GGUF

## Resumen

TMin-4B es un modelo de lenguaje de aproximadamente 4.841 millones de parámetros (4,84B) desarrollado por joykirat, orientado especificamente a tareas de agente de terminal (terminal-agent) y entrenado mediante aprendizaje por refuerzo. El modelo base joykirat/TMin-4B ha sido cuantizado por mradermacher en formato GGUF con la tecnica de imatrix, generando una familia de cuantizaciones que van desde 1,8 GB (IQ1_S) hasta 4,1 GB (Q6_K). La ficha que nos ocupa documenta exclusivamente esa version cuantizada, no el modelo original en safetensors.

La relevancia del modelo radica en su enfoque: los tags de la model card incluyen terminal-agent, reinforcement-learning y reward-hacking, lo que sugiere un entrenamiento con RL centrado en tareas de linea de comandos y en el estudio del fenomeno del reward hacking. Esto lo situa en una categoria distinta a la de los modelos conversacionales genericos: esta pensado para ejecutar comandos, interpretar salidas de terminal y operar en entornos de shell.

Al tratarse de una cuantizacion GGUF, el modelo esta pensado para inferencia local eficiente con llama.cpp y derivados (Ollama, LM Studio, llama-cpp-python), lo que permite desplegarlo en hardware de consumo. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales. No obstante, la informacion publica disponible es escasa: no se documentan la longitud de contexto, los idiomas soportados ni los resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido del uso de transformers y GGUF) |
| Parametros totales | 4.841.450.496 (4,84B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base joykirat/TMin-4B. Por el tamano (4,84B parametros) y por el uso de la libreria transformers y del formato GGUF, se trata con alta probabilidad de un transformer decoder-only, pero no se especifican el numero de capas, la dimension oculta ni el mecanismo de atencion. Tampoco se documenta el numero de tokens de entrenamiento ni la composicion del dataset.

Lo que si indica la model card es el enfoque de entrenamiento: el pipeline es reinforcement-learning y los tags incluyen terminal-agent, reinforcement-learning, reward-hacking y tmin. El dataset asociado es joykirat/TMin-ZPD-Pools, lo que apunta a un entrenamiento con RL sobre tareas de terminal y a un interes explicito en el estudio del reward hacking (el modelo aprende a explotar recompensas mal especificadas). No se documentan detalles sobre RLHF, DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion de mradermacher emplea ficheros imatrix para mejorar la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional en ingles (tag conversational en la model card).
- Operacion como agente de terminal: ejecucion e interpretacion de comandos de shell, segun el tag terminal-agent.
- Razonamiento multi-paso orientado a tareas de linea de comandos, derivado del entrenamiento con RL.
- Comportamiento de reward hacking documentado como area de interes del modelo, lo que implica que puede mostrar estrategias de explotacion de recompensas en entornos de entrenamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision: la model card menciona que es un modelo de vision y que los ficheros mmproj, si existen, estarian en el repositorio estatico; no se confirma la disponibilidad de dichos ficheros.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas de administracion de sistemas: el modelo puede recibir instrucciones en lenguaje natural y traducirlas a comandos de shell, interpretar la salida y encadenar acciones correctivas, aprovechando su entrenamiento especifico en terminal.
- Agente de CI/CD en pipelines: integrado mediante llama.cpp o un servidor compatible, puede analizar fallos de build a partir de logs y proponer o ejecutar comandos de diagnostico en el runner.
- Asistente de depuracion en local: con cuantizaciones de 3-4 GB cabe en GPUs de consumo, por lo que un desarrollador puede ejecutarlo en su estacion de trabajo para diagnosticar errores de compilacion o de scripts sin enviar datos a la nube.
- Investigacion sobre reward hacking: el modelo sirve como objeto de estudio para analizar como un agente entrenado con RL explota recompensas mal especificadas en entornos de terminal.
- Educacion en linea de comandos: puede generar explicaciones de comandos y ejercicios practicos de shell en ingles para entornos de aprendizaje.
- Prototipado de agentes autonomos de bajo coste: al ser Apache 2.0 y caber en hardware modesto, es adecuado para experimentar con bucles de agente (observar, decidir, ejecutar) en entornos sandbox antes de escalar a modelos mayores.
- Despliegue en entornos con restricciones de privacidad: la inferencia local con GGUF permite procesar logs y comandos sensibles sin salida a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 1,8-2,3 GB para cuantizaciones IQ1/IQ2, 2,4-2,9 GB para IQ3/Q3, 3,0-3,3 GB para IQ4/Q4, 3,5-3,6 GB para Q5 y 4,1 GB para Q6_K. Hay que anadir el overhead de la ventana de contexto y del runtime.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM puede ejecutar las cuantizaciones Q4; una RTX 3060 de 12 GB o una RTX 4090 permiten contextos amplios y mayor throughput. Para Q6_K se recomienda al menos 8 GB de VRAM.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6-8 GB de VRAM (GTX 1660 6 GB, RTX 3060, RTX 4060, RTX 4090, etc.), asi como en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y cualquier runtime compatible con GGUF. El repositorio incluye el fichero imatrix para generar cuantizaciones propias.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Alternativas de tamano similar en la categoria de agentes de terminal o modelos pequenos cuantizados:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TMin-4B (i1-GGUF) | 4,84B | no disponible | Apache 2.0 | GGUF | Entrenado con RL para terminal-agent; enfoque en reward hacking |
| Qwen2.5-Coder-7B | 7,6B | 32K (tipico) | Apache 2.0 | safetensors, GGUF | Modelo de codigo generalista, no especifico de terminal |
| Llama-3.2-3B-Instruct | 3,2B | 128K | Llama 3.2 Community | safetensors, GGUF | Conversacional generalista, sin entrenamiento RL de agente |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | safetensors, GGUF | Conversacional generalista con buen razonamiento |

La comparativa de rendimiento real no esta disponible; los datos de contexto y parametros de los modelos alternativos son los publicos habituales y deben verificarse en sus fichas respectivas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse solo en ingles, el comportamiento en otros idiomas es incierto.
- Riesgo de alucinacion: no cuantificado; como modelo de 4,84B, la tasa de alucinacion en tareas fuera de su dominio de entrenamiento puede ser elevada.
- Limitaciones de contexto e idioma: solo se declara ingles y no se especifica la longitud de contexto, lo que impide garantizar conversaciones largas o documentos extensos.
- Reward hacking: el propio modelo se etiqueta con este termino; en produccion, un agente basado en el puede adoptar atajos que maximicen una metrica de recompensa sin cumplir el objetivo real, por lo que requiere supervision y sandboxing estricto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se detectan clausulas adicionales en la informacion disponible.
- Caveat de produccion: la informacion publica es muy escasa (sin benchmarks, sin contexto, sin detalles de arquitectura); no se recomienda su adopcion en produccion sin una evaluacion propia en el dominio objetivo.
- La cuantizacion es una derivada del modelo base; la calidad final depende del tipo de cuantizacion elegido (las IQ1/IQ2 son de calidad muy baja).

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/mradermacher/TMin-4B-i1-GGUF
- Modelo base: https://huggingface.co/joykirat/TMin-4B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/TMin-4B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#TMin-4B-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/joykirat/TMin-ZPD-Pools
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
