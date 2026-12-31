# AI999X/materials-science-ai999x

## Resumen

`materials-science-ai999x` es un paquete de software publicado en Hugging Face por AI999X que, pese a estar etiquetado como modelo de question-answering, no contiene pesos de una red neuronal: es un motor compilado de calculo de ciencias de materiales con 88 calculos repartidos en 13 temas (estructuras cristalinas y difraccion, defectos y difusion, propiedades mecanicas, diagramas de fases, polimeros, ceramicas y compuestos, propiedades electronicas y termicas). Cada calculo incluye formula, pasos y unidades, y devuelve una razon en texto plano en lugar de un numero cuando falta un dato o esta fuera de rango.

El objetivo del proyecto es resolver ejercicios de la disciplina de forma determinista y sin conexion: el binario se ejecuta en Windows y Linux, con distribuciones para aplicacion de escritorio, linea de comandos (`materials-science`), navegador y paquete de Python 3.10+. La libreria declarada es `materials-science-ai999x` y el repositorio ocupa 0,1 GB, coherente con un paquete de codigo y recursos graficos mas que con un checkpoint.

Su relevancia practica esta en el nicho: frente a un LLM generativo, que puede equivocarse en una conversion de unidades o inventar un valor de constante, este motor produce siempre la misma salida para la misma entrada, lo que lo hace verificable y reproducible en contextos docentes y de ingenieria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal; motor de calculo compilado con interfaz de question-answering (88 calculos en 13 temas). Arquitectura de red no disponible |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no permite inferir tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar; distribucion via `pip` en build compilado para Windows/Linux x86-64 y build Python puro para macOS y ARM) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica. Distribucion como binarios de escritorio y CLI y como paquete de Python; tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

No hay arquitectura de transformer, MoE, SSM ni hibrida que describir: la model card no menciona pesos ni proceso de entrenamiento. Lo que describe es un motor compilado en Rust (tag `rust`) que resuelve 88 calculos de ciencias de materiales enumerando formula, pasos intermedios y unidades, y que emite un mensaje de error explicativo cuando un parametro de entrada falta o cae fuera de rango en vez de devolver un numero. El nombre de libreria `materials-science-ai999x` corresponde a esa implementacion, no a un formato de serializacion de pesos.

No se han publicado datos de entrenamiento (tokens, composicion del corpus, RLHF o DPO) porque el artefacto no se entrena. La unica innovacion tecnica descrita es la portabilidad: el mismo motor compilado se ofrece en cuatro interfaces (escritorio, CLI, navegador y Python) y la model card afirma que la build de Python puro para macOS y ARM produce las mismas respuestas que la compilada en Windows y Linux.

## Capacidades

- Resolucion de 88 calculos de ciencias de materiales agrupados en 13 temas, con formula, desarrollo paso a paso y unidades.
- Cobertura tematica: estructuras cristalinas y difraccion (densidad teorica, angulo de Bragg, parametro de red, vector de Burgers), defectos y difusion (ley de Fick), propiedades mecanicas, diagramas de fases (fases proeutectoides y perlita en acero al carbono), polimeros, ceramicas y compuestos (densidad de ceramica ionica, regla de mezclas), semiconductores (band gap a partir de conductividades intrinsecas a varias temperaturas) y propiedades electronicas y termicas.
- Modo de respuesta explicativo: devuelve la razon del fallo en lenguaje natural cuando un input falta o esta fuera de rango.
- Control de errores en lugar de resultados alucinados: es el nucleo de la propuesta de valor ("zero-hallucination").
- Uso completamente offline, sin llamadas de red.
- Interfaces: aplicacion de escritorio (Windows, Linux), linea de comandos `materials-science`, version web en navegador y API de Python (`pip install materials-science-ai999x`).
- Escenas y graficos generados a partir del resultado calculado en la aplicacion de escritorio (por ejemplo, la densidad teorica de un metal o la concentracion segun la segunda ley de Fick).
- No soporta tool calling, function calling, razonamiento multi-paso sobre texto libre, vision ni audio.

## Casos de uso

- Docencia de grado en ciencia e ingenieria de materiales: el profesorado puede plantear ejercicios en los que el alumno introduzca los datos y obtenga formula, pasos y unidades, con la garantia de que el resultado es reproducible en Windows y Linux.
- Laboratorio de difusion: calculo de perfiles de concentracion en un solido semiinfinito con la segunda ley de Fick; el motor resuelve el calculo con unidades y explica por que falla si falta el coeficiente de difusion o la temperatura esta fuera de rango.
- Caracterizacion por difraccion de rayos X: obtencion del angulo de Bragg de una reflexion y del parametro de red a partir de datos de difraccion, como paso previo a la identificacion de fase.
- Analisis de metales: densidad teorica a partir de la estructura cristalina y la masa atomica, empleada como comprobacion rapida frente a medidas experimentales.
- Diseno de materiales compuestos: aplicacion de la regla de mezclas para estimar modulos elasticos de un compuesto de fibra continua antes de fabricar probetas.
- Aceros al carbono: determinacion de fase proeutectoide y fraccion de perlita a partir del contenido de carbono, util como comprobacion en practicas de metalografia.
- Ceramicas ionicas y semiconductores: calculo de densidad de cristales de estructura ionica y estimacion del band gap a partir de conductividades intrinsecas a distintas temperaturas.
- Automatizacion de hojas de ejercicios: integracion de la CLI `materials-science` o del paquete de Python en un script que genera enunciados resueltos y valida las respuestas de una tanda de problemas sin depender de conexion externa.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| materials science question answering | Golden answers (352 preguntas documentadas, Windows + Linux, Python 3.10-3.14) | accuracy, "identical on every platform" | 1,0 | No |

Los datos anteriores proceden del `model-index` de la model card y estan declarados por el autor. No hay cifras de MMLU, HumanEval, GSM8K ni de comparativa externa en la informacion disponible. La cifra de 1,0 corresponde a un conjunto de respuestas de referencia cerrado y generado por el propio autor, no a una evaluacion independiente.

## Requisitos de hardware

- No requiere GPU ni VRAM: no es un modelo con pesos neuronales. El modelo declara `inference: false` en su model card.
- Funciona en CPU en Windows y Linux (x86-64) mediante la distribucion compilada y en macOS y ARM mediante la build de Python puro.
- Dependencias: aplicacion de escritorio y CLI para Windows y Linux; Python 3.10 o superior (probado sobre Python 3.10-3.14 en Windows y Linux) para la via `pip`.
- Opciones de despliegue: la aplicacion de escritorio, la CLI `materials-science`, la version web en navegador y la libreria de Python. No esta planteado para vLLM, llama.cpp, Ollama ni TGI, porque no existen pesos que servir.
- Latencia y throughput: no disponibles. El repo ocupa 0,1 GB y los calculos son aritmeticos secuenciales, pero no se publica ninguna medicion.
- No cabe en consumer GPU "por VRAM" por la misma razon: no consume VRAM salvo la que use una aplicacion grafica para dibujar las escenas y graficos.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| materials-science-ai999x | Motor compilado de calculo | No disponible | no disponible | 88 calculos deterministicos en 13 temas | Apache 2.0 |
| LLMs generalistas de razonamiento cientifico | Red neural generativa | Variable segun modelo | Variable segun modelo | Resolucion de problemas por generacion de texto | Segun modelo |
| Librerias de calculo de ingenieria (por ejemplo, scripts de Python) | Codigo fuente | No aplica | No aplica | Formulas implementadas manualmente por el usuario | Segun proyecto |

La comparacion cuantitativa frente a LLMs de ciencias de materiales no esta disponible en la informacion proporcionada. La diferencia estructural es que este artefacto solo puede responder sobre los 88 calculos que implementa: fuera de ese dominio no hay generacion de texto.

## Limitaciones y advertencias

- No es un modelo de lenguaje: ante una pregunta fuera de los 88 calculos o formulada en lenguaje libre, no hay garantia de respuesta. La etiqueta `question-answering` describe la interfaz, no una capacidad generativa.
- La evaluacion de accuracy 1,0 se apoya en un conjunto de 352 "respuestas de referencia" del propio autor, marcado como no verificado y sobre un tipo de dataset propio (`ai999x-evaluation`): no equivale a una evaluacion externa ni a generalizacion a enunciados nuevos.
- Idioma unico: ingles. No hay soporte de castellano ni de otro idioma, por lo que la documentacion de formulas y los mensajes de error estan en ingles.
- Sin soporte de tool calling, agentes, vision ni multimodalidad: las integraciones se limitan a llamar a la CLI o a la API de Python.
- La distribucion compilada se limita a Windows y Linux x86-64; en macOS y ARM la model card remite a una build de Python puro de la que no se detallan diferencias de rendimiento.
- Al ser Apache 2.0, se permite uso comercial, pero el proyecto no publica garantias de validez fisica de las formulas para casos fuera de rango distinto de la comprobacion de parametros mencionada.
- El recuento de parametros del repositorio esta marcado como no verificado y las etiquetas de Hugging Face pueden inducir a error al comparar el artefacto con verdaderos modelos generativos.
- Riesgo de alucinacion bajo en el sentido estadistico (no genera texto libre), pero un error de implementacion en una formula afectaria a todas las respuestas del calculo correspondiente y no hay evaluacion independiente que lo descarte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI999X/materials-science-ai999x
- Pagina del proyecto y demo en navegador: https://www.ai999x.com/models/materials-science-ai999x/
- Aplicacion de escritorio Windows: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-materials-science-1.6.8-windows-x86_64.zip
- Aplicacion de escritorio Linux: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-materials-science-1.6.8-linux-x86_64.tar.gz
- CLI Windows: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-windows-x86_64.zip
- CLI Linux: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-linux-x86_64.tar.gz
- Video de demostracion (MP4): https://www.ai999x.com/?ax_shot=materials-science-ai999x/clip.mp4
- Repositorio de escritorio: https://github.com/AI999X/ai999x-desktop
