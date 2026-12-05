# happiness7/summary-keeper

## Resumen

Summary Keeper es una herramienta de linea de comandos escrita en Python 3 que no contiene ningun modelo de lenguaje ni pesos neuronales. Su proposito es gestionar la continuidad del trabajo con agentes de IA: cuando una conversacion o tarea se alarga, el contexto del agente se comprime y se pierden decisiones, avances y pendientes. La herramienta permite guardar "checkpoints" en un fichero local `checkpoints.json` con campos estructurados (proposito, posicion actual, decisiones, pendientes, siguiente paso y precauciones) que una sesion posterior del agente puede leer para retomar la tarea.

El autor es happiness7 (distribuido por AIS, "AIS Douguten"), que la publica en Hugging Face como copia de distribucion gratuita de la edicion "Free". No es un modelo entrenado: es codigo auxiliar de gestion de contexto para flujos con agentes. Por ello, las secciones de arquitectura, parametros, contexto, cuantizacion y benchmarks no aplican y se indican como no disponibles.

Es relevante en la practica para desarrolladores que orquestan agentes con ventanas de contexto limitadas: ofrece un mecanismo manual, sin red y con controles de privacidad (rechaza cadenas con aspecto de correo electronico o telefono), para persistir el estado de una tarea entre sesiones. Su edicion gratuita limita el guardado a 10 checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (herramienta CLI en Python 3, no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica; depende del agente que consuma los checkpoints) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | en, ja (documentacion y manual en japones; interfaz de comandos en ingles) |
| Licencia | other (licencia no estandar; ediciones de pago distribuidas aparte) |
| Formato de pesos | no disponible (no hay pesos; el codigo es `summary.py` y los datos se guardan en `checkpoints.json`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. La herramienta es un script unico (`summary.py`) que usa exclusivamente la biblioteca estandar de Python 3, sin dependencias externas ni acceso a red. Persiste los checkpoints en un fichero JSON local con identificadores del tipo `S-0001` y ofrece los comandos `save`, `list`, `show`, `latest` y `search`.

La "innovacion" es de flujo de trabajo, no de modelado: estructura el estado de una tarea en campos fijos (titulo, proposito, posicion, decisiones, pendientes, siguiente paso, precauciones) y aplica un filtro que impide guardar entradas con cadenas que parezcan correo electronico o telefono. No hay captura automatica: solo se conserva lo que el usuario o el agente escriben explicitamente.

## Capacidades

- Guardado de checkpoints estructurados con campos de proposito, posicion, decisiones, pendientes, siguiente paso y precauciones.
- Listado, visualizacion, busqueda por palabra y lectura del ultimo checkpoint (`list`, `show`, `search`, `latest`).
- Persistencia local en `checkpoints.json`, sin acceso a red.
- Filtro de privacidad que rechaza entradas con cadenas similares a correo electronico o telefono.
- Uso desde cualquier agente o persona que pueda ejecutar comandos de shell.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling nativo ni capacidades multilingues propias mas alla de la documentacion en ingles y japones.

## Casos de uso

- Continuidad de tareas largas con agentes: antes de que el contexto se comprima, se guarda un checkpoint con decisiones y pendientes; una sesion nueva ejecuta `latest` y retoma desde el siguiente paso.
- Traspaso entre sesiones o entre modelos distintos: el ledger JSON es independiente del proveedor y sirve para migrar el estado de una tarea de un agente a otro.
- Documentacion de decisiones en proyectos asistidos por IA: el campo `decisions` deja rastro auditable de lo acordado en cada etapa.
- Busqueda de contexto historico: `search WORD` localiza checkpoints previos sobre un tema concreto sin releer conversaciones completas.
- Entornos con requisitos de privacidad: al no usar red y filtrar datos personales, es apto para equipos que no pueden enviar contexto a servicios externos.
- Automatizacion en pipelines: al ser un CLI puro de Python, se puede invocar desde scripts de CI/CD o wrappers de agentes para registrar hitos de forma programatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no ser un modelo de lenguaje, no aplican metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No requiere GPU ni VRAM: es un script de Python 3 con biblioteca estandar.
- Cualquier maquina capaz de ejecutar Python 3 es suficiente (portatil, servidor, contenedor).
- No cabe hablar de consumer GPU: no hay inferencia de modelo.
- Despliegue: ejecucion directa con `python3 summary.py`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste es el de lectura/escritura de un fichero JSON local.

## Comparativa con modelos similares

| Herramienta | Tipo | Persistencia | Limite | Licencia | Coste |
|---|---|---|---|---|---|
| Summary Keeper (Free) | CLI Python, ledger JSON | Local, manual | 10 checkpoints guardados | other | Gratis |
| Summary Keeper (Full) | CLI Python, ledger JSON | Local, manual | Sin limite | other (edicion de pago) | 20.000 JPY |
| Herramientas de memoria de agentes con almacen vectorial | Libreria/servicio | Base vectorial, a menudo automatica | Segun implementacion | Variable | Variable |

No se dispone de datos de benchmarks ni de comparativas de rendimiento con alternativas concretas en la informacion proporcionada; la comparacion anterior es cualitativa y basada solo en el tipo de herramienta.

## Limitaciones y advertencias

- No amplia la memoria del agente: solo conserva lo que se escribe y guarda explicitamente.
- No hay captura automatica de conversaciones ni de trabajo; depende de la disciplina del usuario o del agente.
- La calidad del checkpoint depende de lo que se redacte en el; la seleccion de lo relevante es responsabilidad del autor de la entrada.
- La vista de reanudacion no sustituye a la conversacion original; es solo un punto de partida.
- La edicion gratuita limita el guardado a 10 checkpoints; el resto de operaciones son ilimitadas.
- Licencia "other" no estandar: conviene revisar las condiciones antes de uso comercial o redistribucion; las ediciones de pago se venden por separado y no equivalen a las copias de distribucion.
- La copia de Hugging Face se distribuye sin soporte.
- Riesgo de sesgo o alucinacion no aplica al no ser un modelo generativo, pero si el agente que redacta los checkpoints alucina, el ledger heredara esos errores.
- Documentacion principal en japones (`README-ja.md`, `manual-ja.md`); la interfaz de comandos esta en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/happiness7/summary-keeper
- GitHub: https://github.com/xyz7963gold79-glitch/wikipedia-capsule/tree/main/tools/summary-tool
- Zenodo (DOI): https://doi.org/10.5281/zenodo.24741171
- BOOTH (edicion Free, 0 JPY): https://ais-douguten.booth.pm/items/9284460
- BOOTH (edicion Lite, 4.500 JPY): https://ais-douguten.booth.pm/items/9300353
- BOOTH (pack de tres herramientas Lite, 10.800 JPY): https://ais-douguten.booth.pm/items/9300380
- Tienda AIS en BOOTH (edicion Full): https://ais-douguten.booth.pm/
