# Charvalton/mildly-useful-jarvis-router

## Resumen

Mildly Useful Jarvis Router es una receta de Ollama que empaqueta un prompt de enrutamiento de intenciones sobre los pesos originales de Qwen2.5-1.5B-Instruct, sin checkpoint afinado propio. Lo publica Charvalton como componente del proyecto Windows Jarvis de Carl Kho, un asistente de voz local para Windows. El modelo recibe una lista numerada de acciones disponibles y una frase dictada por el usuario, y devuelve un unico numero que identifica la accion coincidente, o `0` si no hay coincidencia clara.

Su relevancia es practica: demuestra como resolver el enrutamiento de comandos de voz con un modelo de 1.500 millones de parametros ejecutado completamente en local via Ollama, sin depender de APIs en la nube. La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct (transformer denso), con una ventana de contexto amplia para el uso previsto. El diseno prioriza la aprobacion humana: las coincidencias familiares se resuelven de forma directa y las sugerencias del modelo se muestran para confirmacion antes de que Windows ejecute la accion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (aproximado, segun modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (las cuantizaciones disponibles dependen de Ollama para qwen2.5:1.5b) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | No incluye pesos propios: la receta usa los pesos de Qwen2.5-1.5B-Instruct descargados por Ollama; se distribuye un Modelfile y un prompt de enrutamiento |

## Arquitectura y entrenamiento

No hay entrenamiento adicional ni checkpoint afinado: la model card indica explicitamente que el repositorio contiene unicamente el prompt del router y el Modelfile, y que Ollama utiliza los pesos originales de Qwen2.5-1.5B-Instruct. Por tanto, la arquitectura, los datos de entrenamiento y el proceso de alineacion son los del modelo base de Qwen, no los de esta receta.

La innovacion de la receta es de diseno de sistema, no de arquitectura: convierte un modelo instructivo generalista en un clasificador de intenciones restringido a un espacio de salida de numeros enteros, con `0` como clase de rechazo. El Modelfile permite cambiar el modelo base, y la aplicacion anfitriona permite editar las frases habladas y sus acciones en `commands.toml`.

## Capacidades

- Enrutamiento de intenciones: dada una lista numerada de acciones y una frase, devuelve el indice de la accion mas probable o `0` si no hay coincidencia clara.
- Clasificacion con rechazo explicito: la clase `0` actua como umbral de "sin coincidencia", evitando ejecutar acciones erroneas.
- Integracion con comandos de voz: pensado para frases dictadas por el usuario en un asistente de escritorio.
- Ejecucion local: funciona sobre Ollama sin conexion a servicios externos.
- Sugerencias con aprobacion humana: las coincidencias del modelo se presentan como sugerencia antes de que Windows reciba la accion.
- Capacidades generales heredadas del modelo base (generacion de texto, instrucciones, multilingue) disponibles pero no aprovechadas por la receta.
- No se documenta soporte de tool calling, agentes multi-paso ni modos de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Asistente de voz de escritorio en Windows: el router recibe la transcripcion y la lista de acciones configuradas en `commands.toml`, y devuelve el indice de la accion a sugerir; el usuario confirma antes de ejecutar. Es adecuado porque el espacio de salida es minimo y el modelo cabe en equipos modestos.
- Automatizacion de lanzamiento de aplicaciones: frases como "abre el editor de texto" se mapean a acciones como "open notepad" mediante el indice devuelto, con `0` cuando la frase es ambigua.
- Enrutamiento de comandos en entornos sin conectividad: al ejecutarse sobre Ollama, el router funciona en maquinas aisladas o con requisitos de privacidad, sin enviar audio ni texto a terceros.
- Prototipado rapido de interfaces de voz: el Modelfile y el prompt permiten sustituir el modelo base o reescribir las acciones sin reentrenar, lo que acelera la iteracion sobre el conjunto de comandos.
- Filtro previo en pipelines de automatizacion domestica: el router descarta frases que no corresponden a ninguna accion conocida gracias a la salida `0`, reduciendo falsos positivos antes de invocar scripts.
- Base para clasificadores de intenciones de dominio cerrado: el patron de lista numerada mas indice de salida es reutilizable para menus de atencion al cliente o seleccion de herramientas en agentes, con un modelo de 1.500 millones de parametros ejecutable en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un modelo de 1.500 millones de parametros, la huella depende de la cuantizacion que aplique Ollama sobre `qwen2.5:1.5b`.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; el despliegue previsto es via Ollama, que puede ejecutar el modelo en CPU o GPU segun el hardware.
- Opciones de despliegue: Ollama es el unico metodo documentado (`ollama pull qwen2.5:1.5b`, `ollama create mildly-useful-jarvis-router -f Modelfile`, `ollama run mildly-useful-jarvis-router`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mildly Useful Jarvis Router | 1.500 millones (base Qwen2.5-1.5B-Instruct) | no disponible | Receta de enrutamiento de intenciones sobre Ollama | MIT | Hugging Face y GitHub |
| Qwen2.5-1.5B-Instruct (modelo base) | 1.500 millones | no disponible en la informacion proporcionada | Modelo instructivo generalista | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas de enrutamiento de intenciones | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros routers comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo afinado: el comportamiento depende por completo del prompt de enrutamiento y de los pesos de Qwen2.5-1.5B-Instruct; cambios en el prompt o en el modelo base alteran los resultados.
- Riesgo de seleccion erronea de accion: el modelo puede devolver un indice incorrecto ante frases ambiguas; el diseno mitiga esto con la confirmacion del usuario, que no debe eliminarse en produccion.
- La salida esperada es un numero; no hay garantia documentada de que el modelo respete siempre el formato ante entradas mal formadas o listas muy largas.
- Sin datos publicados de evaluacion: no hay benchmarks que respalden la precision del enrutamiento.
- Idiomas soportados no documentados en la informacion proporcionada; el comportamiento con frases en castellano no esta verificado.
- Dependencia de Ollama y del proyecto anfitrion (Windows Jarvis): la receta esta pensada para ese ecosistema y su configuracion (`commands.toml`, seccion `[model]`).
- Licencia MIT declarada en el repositorio, pero los pesos subyacentes se rigen por la licencia de Qwen2.5-1.5B-Instruct, que debe verificarse antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario no demostrados.

## Enlaces

- Hugging Face: https://huggingface.co/Charvalton/mildly-useful-jarvis-router
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Codigo fuente y guia rapida para Windows: https://github.com/lowattnspan/mildly-useful-jarvis
- Demo de vista previa de comandos: https://huggingface.co/spaces/Charvalton/mildly-useful-jarvis
