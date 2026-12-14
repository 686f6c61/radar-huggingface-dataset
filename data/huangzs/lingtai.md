# huangzs/lingtai

## Resumen

LingTai es un agente de IA de larga duracion orientado a investigacion y desarrollo, presentado por su autor como un "Digital Scientist" auto-evolutivo. No se trata de un modelo de lenguaje con pesos publicados, sino de un sistema de agentes que se apoya en un modelo subyacente (no especificado en la informacion disponible) y anade una capa de estado persistente en disco bajo el directorio `.lingtai/`. El proyecto lo desarrolla el colectivo Lingtai-AI y se distribuye principalmente como instalador y aplicacion de terminal, no como checkpoint de pesos.

La propuesta central es que el agente mantenga una pregunta de investigacion o un repositorio de codigo durante semanas, acumulando conocimiento, habilidades reutilizables, un "caracter" operativo propio y avatares especialistas persistentes. Cuando la ventana de contexto se llena, el sistema ejecuta un mecanismo llamado "molt" (凝蜕) que destila lo esencial y reinicia la ventana, de modo que el trabajo previo se convierte en estado recuperable en la siguiente sesion.

Es relevante ahora porque ejemplifica una tendencia distinta a la de los modelos monoliticos: agentes con memoria durable, sistema de ficheros nativo y redes multiagente locales. Sin embargo, la ficha del repositorio de Hugging Face no aporta especificaciones tecnicas del modelo subyacente, por lo que muchos parametros quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sistema de agentes sobre un modelo subyacente no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el sistema gestiona el desbordamiento mediante "molt") |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la documentacion esta en ingles, chino y chino clasico) |
| Licencia | no disponible (el badge del README apunta a un fichero LICENSE del repositorio de GitHub) |
| Formato de pesos | no disponible (no se publican pesos; el estado del agente son ficheros locales) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo de lenguaje subyacente ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si describe la model card es la arquitectura del sistema de agentes: cada agente tiene un hogar bajo `.lingtai/` con correo, memoria, conocimiento, habilidades, logs y heartbeats almacenados como ficheros y directorios locales inspeccionables con herramientas estandar. El estado durable se organiza en cuatro formas: conocimiento (biblioteca privada de hallazgos), habilidades (procedimientos reutilizables invocables y compartibles), caracter (estilo operativo, experiencia y objetivos en evolucion) y avatares (agentes especialistas persistentes registrados en un ledger append-only).

La innovacion tecnica destacable es el ciclo de "molt": cuando el contexto se llena, el agente guarda lo relevante y reinicia la ventana, de forma que la experiencia se acumula entre sesiones en lugar de perderse. Ademas, el sistema soporta redes multiagente locales con avatares persistentes y "daemons" ligeros para trabajo paralelo temporal, y trata los efectos secundarios externos (envio de correo, apertura de issues) como acciones reales sujetas a autorizacion del usuario. No se detalla si hay decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Razonamiento de larga duracion sobre una pregunta de investigacion o un repositorio de codigo, con memoria y objetivos que sobreviven a reinicios y al cierre de la terminal.
- Uso de herramientas con enfoque en evidencia: shell, E/S de ficheros, busqueda web, vision y "manos" de agente de codificacion.
- Ejecucion de experimentos y verificacion de afirmaciones contra evidencia, con registro durable de hallazgos.
- Destilacion de experiencia en habilidades reutilizables y una biblioteca de conocimiento privada.
- Generacion de avatares especialistas persistentes para subproblemas profundos y daemons para trabajo paralelo temporal.
- Canales de interaccion multiples: escritorio, TUI y canales externos como Telegram, Feishu, WeChat, WhatsApp y correo electronico.
- Portal que muestra la red de agentes y el historial de trabajo.
- Recuperacion e inspeccion del estado completo mediante herramientas estandar, editor o incluso otro agente de codificacion.
- Soporte multilingue de la interfaz y documentacion (ingles, chino, chino clasico); idiomas del modelo subyacente no disponibles.

## Casos de uso

- Investigacion cientifica de larga duracion: el agente mantiene una pregunta durante semanas, lee literatura con busqueda web, inspecciona datasets y codigo del repositorio, ejecuta experimentos y verifica cada afirmacion contra evidencia. Es adecuado porque su estado durable evita empezar de cero en cada sesion.
- Depuracion de codigo con evidencia: se le puede encomendar reproducir un bug en un repositorio, parchearlo y registrar por que se aplico el cambio. La memoria persistente permite retomar el hilo dias despues y conservar el razonamiento.
- Automatizacion de tareas de ingenieria en local: al ser filesystem-native, el agente puede operar sobre el proyecto real con shell y E/S de ficheros, integrarse en flujos de trabajo existentes y dejar rastro auditable en `.lingtai/`.
- Asistencia a equipos distribuidos via canales de mensajeria: el mismo cientifico atiende por Telegram, WhatsApp, correo o Feishu, enviando briefs con artefactos generados, lo que facilita seguimiento asincrono.
- Gestion de subproblemas complejos mediante avatares: para calibraciones, analisis especializados o modulos concretos, el agente principal delega en especialistas persistentes y consolida sus resultados en su biblioteca de conocimiento.
- Formacion y transferencia de conocimiento interno: las habilidades y el conocimiento acumulados son ficheros inspeccionables que pueden revisarse, ensenarse y compartirse con otros agentes o personas, sirviendo como memoria organizativa.
- Investigacion reproducible y auditoria: el ledger append-only de avatares y los registros de hallazgos permiten reconstruir que se hizo, con que herramientas y sobre que evidencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no especificarse el modelo subyacente ni sus pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la distribucion oficial es mediante instalador (`curl -fsSL https://lingtai.ai/install.sh | bash`) y TUI; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: requiere un directorio de proyecto con espacio para el estado durable bajo `.lingtai/` (correo, memoria, conocimiento, habilidades, logs y heartbeats), cuyo tamano no se especifica.

## Comparativa con modelos similares

| Sistema | Tipo | Parametros | Contexto | Memoria durable | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LingTai | Agente de investigacion de larga duracion | no disponible | no disponible (molt al llenarse) | Si, en ficheros locales | no disponible | Instalador y TUI |
| Agentes de codificacion de terminal (genericos) | Agente de codificacion | depende del modelo | depende del modelo | Limitada o nula entre sesiones | varia | Amplia |
| Ventanas de chat con memoria | Asistente conversacional | depende del modelo | depende del modelo | Solo transcripcion alojada | varia | Amplia |

La comparativa es cualitativa porque no se publican parametros ni contexto del modelo subyacente de LingTai. Frente a agentes de codificacion que "se cierran con la terminal", la diferencia declarada es la persistencia del estado y la capacidad de auto-evolucion mediante conocimiento, habilidades, caracter y avatares.

## Limitaciones y advertencias

- No se publican pesos, parametros, contexto ni datos de entrenamiento del modelo subyacente, lo que impide evaluar su calidad de forma independiente.
- La licencia no esta disponible en la ficha de Hugging Face; antes de uso comercial debe consultarse el fichero LICENSE del repositorio de GitHub.
- El estado durable vive en ficheros locales bajo `.lingtai/`: requiere disciplina de backup y control de versiones, y puede contener informacion sensible del proyecto.
- Los efectos secundarios externos (correo, issues, mensajeria) son acciones reales; el sistema declara respetar la autorizacion del usuario, pero conviene revisar los permisos concedidos.
- Riesgo de alucinacion inherente al modelo subyacente; el diseno mitiga con verificacion contra evidencia, pero no lo elimina.
- El mecanismo "molt" descarta parte del contexto al llenarse la ventana; la seleccion de lo esencial puede perder matices relevantes.
- Idiomas del modelo subyacente no disponibles; la documentacion solo cubre ingles, chino y chino clasico.
- Proyecto con 0 descargas y 0 likes en Hugging Face en el momento de la consulta: madurez y soporte comunitario no verificables.
- No se documentan benchmarks, latencias ni requisitos de hardware, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/huangzs/lingtai
- Sitio web: https://lingtai.ai
- Tutorial: https://lingtai.ai/en/tutorial/
- Releases: https://lingtai.ai/releases/
- Repositorio principal (GitHub): https://github.com/Lingtai-AI/lingtai
- Kernel: https://github.com/Lingtai-AI/lingtai-kernel
- Discord: https://discord.gg/pfc7z2TRq
