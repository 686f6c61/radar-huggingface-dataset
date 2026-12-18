# mohitsaijith/Maze

## Resumen

Maze es un agente de ingenieria de software autonomo publicado en Hugging Face por el usuario mohitsaijith bajo licencia Apache 2.0. No es un modelo de lenguaje entrenado desde cero, sino una aplicacion de agente (repositorio con backend FastAPI y frontend HTML/JS) que orquesta modelos vision-lenguaje de NVIDIA NIM, en concreto `nvidia/nemotron-3.5-super-vl-120b-a12b` segun la configuracion de ejemplo de su model card. Su propuesta es ejecutar, verificar y corregir codigo de forma end-to-end en la maquina local del usuario, actuando como un ingeniero senior.

El proyecto se apoya en tres pilares: un bucle de autocorreccion que ejecuta el codigo y solo reporta exito tras verificar el resultado, un sistema de captura visual que renderiza terminales con colores ANSI, mallas 3D (.obj y .stl), SVG, imagenes y paginas HTML, y una capa de investigacion proactiva que lanza busquedas web cuando la peticion depende de informacion volatil (versiones, rankings, noticias). El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica un proyecto muy incipiente.

La relevancia actual radica en que ejemplifica el patron de agentes de codigo con verificacion obligatoria y separacion estricta entre ejecucion de herramientas y respuesta final ("Tools XOR Answer"), un diseno cada vez mas comun para reducir alucinaciones en tareas de ingenieria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio: es una aplicacion de agente (backend FastAPI + frontend HTML/JS) que invoca modelos vision-lenguaje via API compatible con OpenAI (NVIDIA NIM) |
| Parametros totales | No disponible (depende del modelo subyacente; el ejemplo usa `nvidia/nemotron-3.5-super-vl-120b-a12b`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio contiene codigo, no pesos) |

## Arquitectura y entrenamiento

Maze no publica pesos ni detalles de entrenamiento; es un sistema de orquestacion de agentes. La arquitectura descrita en la model card se divide en tres capas: un frontend de un solo archivo HTML, JS y CSS sin dependencias, con renderizador Markdown propio, bloques de herramientas interactivos y streaming en tiempo real; un backend FastAPI que gestiona la ejecucion de herramientas, el sandbox de ficheros y el enrutado hacia el modelo; y un nucleo de agente basado en un system prompt estructurado que impone autonomia, verificacion y formato de salida estricto.

El modelo subyacente por defecto es un vision-lenguaje de NVIDIA NIM (`nvidia/nemotron-3.5-super-vl-120b-a12b`), configurable mediante la variable de entorno `MAZE_MODEL`, y se puede apuntar a cualquier endpoint compatible con OpenAI. No se documentan datos de entrenamiento, numero de tokens, tecnicas de RLHF/DPO ni innovaciones como decodificacion especulativa; toda la "inteligencia" del sistema reside en el prompt de agente, las herramientas disponibles y el bucle de verificacion.

## Capacidades

- Ejecucion autonoma de codigo con politica de cero suposiciones: todo codigo se ejecuta y toda salida se comprueba antes de mostrarse.
- Bucle de autocorreccion: si un test falla o una comprobacion visual detecta un defecto, el agente lo corrige y reverifica; solo reporta exito cuando lo ha demostrado.
- Separacion estricta entre uso de herramientas y respuesta final ("Tools XOR Answer").
- Captura visual avanzada: renderizado de salida de terminal con colores ANSI, barras de progreso y codigos de salida; renderizado software de mallas 3D `.obj` y `.stl` con perspectiva, iluminacion y sombras sin GPU; rasterizacion de SVG e imagenes; renderizado de paginas HTML para verificar layouts.
- Investigacion proactiva: activa herramientas de busqueda y lectura de paginas cuando la peticion implica rankings, versiones, noticias, paquetes o eventos actuales.
- Verificacion cruzada de hechos criticos en multiples fuentes independientes.
- Citas inline obligatorias con enlaces Markdown descriptivos, mostrados como chips interactivos con favicon en la interfaz.
- Suite de herramientas: ejecucion de Python, Node.js y comandos shell en sandbox seguro; gestion de ficheros (crear, modificar, buscar, leer) en el workspace; busqueda web profunda y lectura de paginas.
- Soporte multilingue: no disponible.

## Casos de uso

- Desarrollo de aplicaciones web locales: el agente genera el codigo, levanta el servidor, renderiza la pagina HTML resultante y verifica visualmente el layout antes de entregar el resultado, lo que permite iterar sobre interfaces sin revision manual intermedia.
- Depuracion de scripts de terminal: gracias al renderizado de salida ANSI, barras de progreso y codigos de salida, Maze puede diagnosticar fallos en herramientas CLI y corregirlos en bucle hasta que el codigo de salida sea cero.
- Generacion y validacion de graficos 3D: el renderizado software de `.obj` y `.stl` permite comprobar geometria, iluminacion y sombras de mallas generadas sin necesidad de GPU, util en pipelines de diseno o prototipado.
- Automatizacion de tareas de investigacion tecnica: ante consultas sobre versiones de paquetes, comparativas o noticias, el agente lanza busquedas, lee documentacion y entrega respuestas con citas inline verificables, reduciendo el riesgo de basarse en datos de entrenamiento obsoletos.
- Refactorizacion y gestion de ficheros en un workspace: las herramientas de crear, modificar, buscar y leer ficheros permiten al agente aplicar cambios multi-archivo y ejecutar tests tras cada modificacion.
- Asistencia en CI/CD local: el patron de ejecutar comandos shell en sandbox y verificar resultados encaja en pipelines que necesitan comprobar builds o tests antes de abrir un pull request.
- Prototipado de scripts de analisis de datos: el agente puede ejecutar Python, abrir graficos generados y verificar visualmente que las figuras son correctas antes de reportar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en local para el modelo subyacente, ya que Maze invoca NVIDIA NIM mediante API; el requisito es una clave de API o un endpoint compatible con OpenAI.
- GPU recomendadas: no se especifican; el renderizado 3D de mallas es por software y no requiere GPU.
- Cabe en GPU consumer: no disponible para el modelo subyacente; la aplicacion en si es ligera (FastAPI + frontend estatico).
- Opciones de despliegue: servidor local con `python -m uvicorn maze.server:app --port 8765` y acceso via `http://127.0.0.1:8765`; backend FastAPI; cualquier endpoint compatible con OpenAI como proveedor de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Proyecto | Tipo | Modelo subyacente | Licencia | Disponibilidad |
|---|---|---|---|---|
| Maze | Agente de codigo autonomo con verificacion visual | NVIDIA NIM VLM (configurable) | Apache 2.0 | Repositorio en Hugging Face, 0 descargas |
| OpenHands | Agente de codigo autonomo | Multiples LLM | MIT | Proyecto consolidado con comunidad amplia |
| Aider | Asistente de edicion de codigo en terminal | Multiples LLM | Apache 2.0 | Proyecto consolidado |
| SWE-agent | Agente para resolucion de issues | Multiples LLM | MIT | Proyecto de investigacion con comunidad |

La comparativa se basa en la categoria (agentes de codigo) y no en pesos o benchmarks, ya que Maze no publica metricas propias. Frente a alternativas consolidadas, Maze destaca por su renderizado visual de terminales y mallas 3D y por la politica de verificacion obligatoria, pero carece de comunidad, documentacion de rendimiento y pruebas publicas.

## Limitaciones y advertencias

- El proyecto tiene 0 descargas y 2 likes: es un repositorio muy incipiente, sin evidencia publica de uso en produccion ni de estabilidad.
- No se publican benchmarks, evaluaciones ni comparativas de rendimiento; no hay forma de verificar las afirmaciones de la model card sobre calidad o fiabilidad.
- Depende de una API externa (NVIDIA NIM o endpoint compatible con OpenAI): requiere clave de API, conexion a red y asume costes y latencia del proveedor.
- El modelo subyacente por defecto (`nvidia/nemotron-3.5-super-vl-120b-a12b`) es un VLM de gran tamano; no se documentan requisitos de contexto, idiomas ni cuantizaciones.
- La ejecucion de comandos shell y la gestion de ficheros en sandbox implican riesgos de seguridad si el sandbox no esta correctamente aislado; la model card no detalla el mecanismo de aislamiento.
- Riesgo de alucinacion: aunque el diseno exige verificacion, la eficacia real del bucle de autocorreccion no esta cuantificada.
- Licencia Apache 2.0 permisiva para uso comercial, pero el uso del modelo subyacente via NVIDIA NIM queda sujeto a los terminos del proveedor.
- No se documentan sesgos conocidos ni limitaciones de idioma; no disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mohitsaijith/Maze
- Modelo subyacente de ejemplo (NVIDIA NIM): `nvidia/nemotron-3.5-super-vl-120b-a12b` (referenciado en la model card, sin enlace directo proporcionado)
