# jnjnkj/conway

## Resumen

Conway es un proyecto de investigacion de codigo abierto, publicado por el usuario jnjnkj en Hugging Face y desarrollado en GitHub por jovial-liu, que propone una arquitectura abierta para agentes digitales persistentes. No se trata de un modelo de lenguaje con pesos entrenados y publicados, sino de un runtime (arnes de ejecucion) y una linea de investigacion de politicas visuales que envuelve modelos VLM existentes para convertirlos en agentes capaces de observar un entorno digital, actuar sobre el y retener experiencia entre ciclos. El repositorio de Hugging Face actua como distribucion de codigo fuente, no como repositorio de pesos.

La unidad basica del sistema es un bucle de accion continuo: el propietario define objetivos y alcance en ficheros Markdown (`constitution.md` y `goals.md`), el modelo elige la siguiente accion a partir de observaciones y memoria, el runtime la ejecuta, registra el resultado y lo incorpora como evidencia para la siguiente decision. La memoria se persiste en Markdown, JSON y JSONL, lo que permite mantener contexto mas alla de la ventana del modelo y sobrevivir a reinicios. El modelo es reemplazable: la arquitectura esta disenada para que politicas cada vez mas capaces reutilicen las mismas herramientas, memoria y limites de ejecucion.

El estado actual declarado por el autor es un prototipo de investigacion v0.10.0. El runtime, las conexiones de ecosistema (MCP, Agent Skills), la memoria en ficheros, la exportacion de experiencia y las herramientas de aceptacion estan implementados; los pesos entrenados por Conway, el aprendizaje online y la mejora recursiva son objetivos de investigacion, no capacidades publicadas. El propio autor senala que las pruebas con modelos pequenos han expuesto carencias sustanciales de fiabilidad en tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arnes de agente continuo sobre VLM reemplazable (no se publican pesos propios) |
| Parametros totales | no disponible (depende del VLM conectado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limitada por el modelo servido; la memoria en ficheros mitiga el limite) |
| Tipos de cuantizacion | no disponible (depende del servidor de inferencia, p. ej. llama-server) |
| Idiomas soportados | no disponible (documentacion en ingles y chino; el modelo subyacente define los idiomas) |
| Licencia | MIT |
| Formato de pesos | no disponible (distribucion de codigo fuente; no se publican safetensors ni GGUF) |

## Arquitectura y entrenamiento

Conway se organiza en cinco componentes: objetivos (identidad y alcance en `constitution.md`, trabajo en curso en `goals.md`, releido en cada ciclo), modelo (politica visual local o externa que interpreta el entorno y selecciona la accion), arnes (un unico bucle continuo que gestiona observacion, validacion de acciones, ejecucion, resultados, recuperacion y controles de ciclo de vida), entorno (GUI, ficheros y shell, con herramientas MCP y Agent Skills opcionales) y memoria (Markdown, JSON y JSONL para conservar progreso, decisiones y resultados entre ventanas de contexto y reinicios). La configuracion por defecto tiene un modelo actuante y un bucle, y funciona sin ventana de chat.

El proyecto se divide en dos lineas. Conway Runtime es el arnes ejecutable con operacion continua, interfaces de computador y herramientas, memoria en ficheros, controles de ciclo de vida e informes de tarea verificables de forma independiente. Conway Policy es la linea de investigacion de modelos: parte de VLM abiertos existentes y ofrece episodios visuales opcionales, revision independiente, exportacion de datasets y un script experimental de ajuste fino offline que traza un camino desde la experiencia hasta politicas candidatas. El bucle de accion esta implementado; la ruta de aprendizaje esta en desarrollo, con adaptadores que hoy solo hacen inferencia y una interfaz de retroalimentacion opcional reservada para futuros modelos con estado o aprendizaje. No se publican datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO, porque no hay pesos entrenados liberados.

## Capacidades

- Ejecucion de un bucle de accion continuo sobre un entorno digital, sin necesidad de turnos de conversacion.
- Interaccion con GUI, sistema de ficheros y shell como superficie de actuacion.
- Grounding visual: captura de pantalla real y planificacion de acciones a partir de la observacion, con modo `--observe` que planifica sin despachar acciones.
- Memoria persistente en ficheros (Markdown, JSON, JSONL) que conserva progreso y decisiones entre ventanas de contexto y reinicios.
- Conexion con herramientas externas mediante MCP (Model Context Protocol) y Agent Skills reutilizables.
- Informes de tarea verificables de forma independiente y controles de ciclo de vida del agente.
- Exportacion de episodios de experiencia y script experimental de ajuste fino offline para generar politicas candidatas.
- Modo mock completamente offline para pruebas: PNG sintetico, sin descarga de VLM, sin permisos de escritorio y sin acciones sobre el computador.
- Compatibilidad con servidores multimodales existentes mediante autodescubrimiento del ID de modelo servido en `/v1/models`.

## Casos de uso

- Automatizacion de tareas de escritorio de larga duracion: el agente observa la pantalla, decide la siguiente accion y la ejecuta de forma continua, manteniendo el progreso en `goals.md` entre ciclos y reinicios, lo que resulta adecuado para flujos que superan la ventana de contexto de un unico modelo.
- Investigacion en agentes de computer-use: el runtime sirve como banco de pruebas reproducible donde distintas politicas visuales se evaluan contra el mismo sistema de herramientas, memoria y limites de ejecucion.
- Generacion y mantenimiento de codigo asistido por agente: el acceso a shell y ficheros permite inspeccionar repositorios, aplicar cambios y registrar resultados, con informes de tarea comprobables de forma independiente.
- Construccion de datasets de experiencia: la exportacion de episodios visuales y la revision independiente permiten acumular trazas de observacion-accion-resultado para ajuste fino posterior de VLM.
- Orquestacion de herramientas existentes: mediante MCP y Agent Skills, el agente puede reutilizar capacidades ya desarrolladas (APIs, scripts, servicios) sin reentrenar el modelo subyacente.
- Prototipado seguro en CI o entornos sin escritorio: el modo mock permite validar el bucle, la configuracion y el protocolo del modelo sin descargar pesos ni conceder permisos de escritorio.
- Evaluacion comparativa de modelos: al ser el modelo reemplazable, un mismo conjunto de tareas puede ejecutarse contra distintos VLM servidos localmente o via endpoint compatible con OpenAI, midiendo fiabilidad de tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a un informe de revalidacion de retroalimentacion (`docs/validation/2026-09-26-feedback-recheck.md`) que documenta carencias sustanciales de fiabilidad en tareas con modelos pequenos, pero no se proporcionan cifras de MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del VLM conectado. El runtime en si es Python 3.11 o superior y no requiere GPU propia.
- GPU recomendadas: no disponibles. Para inferencia local real el autor indica instalar un `llama-server` compatible; la GPU necesaria vendra determinada por el modelo servido.
- Cabe en GPU de consumo: no disponible para el modelo, ya que no se publican pesos; el arnes se ejecuta en CPU y el consumo de VRAM lo fija la politica visual elegida.
- Opciones de despliegue: `llama-server` local, o cualquier servidor multimodal con endpoint compatible con `/v1` (autodescubrimiento de modelo via `/v1/models`). El modo `--mock` funciona completamente offline sin servidor.
- Latencia y throughput: no disponibles. No se publican mediciones.

## Comparativa con modelos similares

No disponible. Conway no es un modelo con pesos comparables a LLM o VLM convencionales, sino un arnes de agente; la comparacion relevante seria con otros frameworks de agentes de computer-use, para los que no se proporcionan datos en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conway | no disponible (sin pesos propios) | no disponible | sin benchmarks publicados | MIT | codigo fuente en HF y GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se publican pesos entrenados: el rendimiento depende del VLM que se conecte; Conway no aporta capacidades de modelo propias.
- El autor reconoce carencias sustanciales de fiabilidad en tareas con modelos pequenos, documentadas en su informe de revalidacion.
- El aprendizaje online, el ajuste con pesos entrenados por Conway y la mejora recursiva son objetivos de investigacion, no capacidades liberadas.
- No hay dialogo de aprobacion por accion: `conway run` ejecuta herramientas del usuario actual de forma continua, lo que exige definir con cuidado el alcance en `constitution.md` y los objetivos en `goals.md`.
- Riesgo de alucinacion y de acciones erroneas sobre el entorno real inherente a cualquier agente que opera GUI, ficheros y shell sin supervision paso a paso.
- Idiomas soportados no documentados; la documentacion esta en ingles y chino, y la cobertura linguistica dependera del modelo subyacente.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia MIT permite uso comercial del codigo, pero las licencias de los VLM conectados y de las herramientas MCP deben verificarse por separado.
- Estado de prototipo de investigacion v0.10.0: no recomendado como base de produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/jnjnkj/conway
- GitHub: https://github.com/jovial-liu/conway
- Arquitectura: docs/ARCHITECTURE.md (en el repositorio)
- Investigacion de modelos: docs/MODELS.md (en el repositorio)
- Instalacion: docs/INSTALL.md (en el repositorio)
- Evidencia y limitaciones: docs/VALIDATION.md (en el repositorio)
- Semantica del runtime: docs/AUTONOMOUS.md (en el repositorio)
- MCP y Skills: docs/ECOSYSTEM.md (en el repositorio)
- Interfaces futuras de modelo: docs/FUTURE.md (en el repositorio)
- Configuracion: docs/CONFIGURATION.md (en el repositorio)
- Hitos de vida digital: docs/DIGITAL_LIFE.md (en el repositorio)
- Informe de revalidacion: docs/validation/2026-09-26-feedback-recheck.md (en el repositorio)
- Changelog: CHANGELOG.md (en el repositorio)
- README en chino: README.zh-CN.md (en el repositorio)
