# abdo-boda/abdo-agent

## Resumen

`abdo-boda/abdo-agent` es un repositorio publicado en Hugging Face que, segun su model card, no contiene un modelo con pesos propios, sino un agente de escritorio en Python que delega la generacion en la API de Gemini (requiere una clave `GEMINI_API_KEY` de Google AI Studio). El proyecto expone 44 herramientas locales al modelo, entre ellas busqueda web, navegacion con Playwright, lectura y escritura de ficheros, ejecucion de codigo y comandos, correo y calendario de Google, recordatorios, procesamiento de imagenes y una capa de memoria persistente en disco.

La caracteristica tecnica mas destacable es la autogeneracion de herramientas: el modelo puede crear nuevas funciones Python (`create_tool`), registrarlas en caliente en el mismo registry y utilizarlas en el mismo turno de conversacion. Un modulo de analisis estatico (`agent/approval.py` y clasificacion de codigo) asigna a cada herramienta una categoria de riesgo (`safe`, `external`, `money`, `delete`, `destructive`) y obliga a confirmacion explicita del usuario antes de ejecutar acciones externas o destructivas, registrando cada decision en `memory/audit.jsonl`.

No hay informacion sobre arquitectura, parametros, contexto o licencia del proyecto ni de los modelos Gemini subyacentes; el repositorio se limita a la interfaz de agente. Es relevante como ejemplo de patron de agentes locales con control de permisos y extension dinamica de capacidades, no como modelo para evaluar por rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un agente en Python que invoca la API de Gemini; no distribuye pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la ficha; el README y la interfaz estan en arabe egipcio |
| Licencia | no disponible |
| Formato de pesos | no disponible (el proyecto distribuye codigo Python; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

El proyecto no entrena ni publica un modelo propio: es un orquestador que envia el historial de conversacion y las definiciones de herramientas en formato JSON schema a la API de Gemini, y ejecuta localmente las llamadas a funcion que el modelo devuelve. El loop de agente se implementa con la biblioteca estandar de Python (sin `pip install` obligatorio); Playwright y Pillow son dependencias opcionales para navegacion y tratamiento de imagenes.

Las innovaciones tecnicas se concentran en el plano del control: registro dinamico de herramientas escritas por el propio modelo (`tools_user/`), carga en caliente sin reiniciar, prohibicion de sobrescribir nombres de herramientas integradas, rechazo automatico de codigo que no compila, y un clasificador estatico que eleva la categoria de riesgo si detecta `urllib`, `requests`, `socket`, `smtplib`, `.post(`, `googleapis`, `stripe`, `paypal`, `checkout`, `payment`, `os.remove`, `unlink`, `shutil.rmtree`, `subprocess`, `os.system`, `eval` o `exec`. No hay informacion sobre datos de entrenamiento, RLHF ni DPO, porque no se entrena ningun modelo en el repositorio.

## Capacidades

- Generacion de texto y conversacion multi-turno delegando en Gemini; el historial se inyecta desde `memory/history.jsonl`.
- Tool calling con 44 herramientas definidas: `web_search`, `fetch_url`, `download_file`, navegacion completa con Playwright (`browser_open`, `browser_read`, `browser_links`, `browser_click`, `browser_type`, `browser_screenshot`, `browser_close`).
- Gestion de ficheros restringida a `workspace/`: lectura, escritura, append, listado, busqueda, copia, movimiento, compresion y borrado.
- Ejecucion de codigo y comandos: `run_python` y `run_shell`, con marcado de riesgo si el comando es destructivo.
- Correo y calendario de Google mediante OAuth (`--google-auth`): `read_emails`, `read_email`, `send_email`, `calendar_list`, `calendar_create`, `calendar_delete`.
- Recordatorios locales persistentes (`set_reminder`, `list_reminders`, `cancel_reminder`).
- Procesamiento de imagenes con Pillow: `image_info`, `image_resize`, `image_convert`.
- Memoria persistente de hechos del usuario (`remember_fact`, `list_facts`, `forget_fact`) almacenada en `memory/facts.md`.
- Autogeneracion de herramientas: `create_tool`, `list_tools`, `tool_source`, `delete_tool`, `reload_tools`.
- Interfaz de terminal (`python app.py`) y web local (`python app.py --web`, servidor en `127.0.0.1:8000`) con tarjeta de aprobacion o rechazo de acciones sensibles.
- Registro de auditoria de todas las decisiones en `memory/audit.jsonl`.

## Casos de uso

- Automatizacion personal de busqueda y sintesis: el agente encadena `web_search`, `fetch_url` y `browser_read` para recopilar informacion de varias paginas y consolidarla en un informe, con aprobacion solo en el momento de descargar ficheros.
- Gestion de correo y agenda: con OAuth configurado, `read_emails` y `calendar_list` permiten clasificar mensajes y proponer huecos de reunion; el envio con `send_email` y la creacion de eventos quedan detras de la puerta de aprobacion.
- Asistente de escritorio con memoria: `remember_fact` y `memory/facts.md` persisten preferencias entre sesiones, y el historial de `memory/history.jsonl` se reinyecta al inicio de cada mensaje, lo que permite retomar tareas dias despues.
- Extensibilidad sobre la marcha: cuando falta una capacidad, el modelo escribe la herramienta con `create_tool`, se guarda en `tools_user/`, se registra en caliente y se ejecuta en el mismo turno, como ilustra el ejemplo `word_count` del README.
- Ejecucion de scripts auxiliares: `run_python` sirve para transformar ficheros del workspace (limpieza de CSV, renombrado masivo) sin salir de la sesion de chat.
- Tratamiento de imagenes: `image_info`, `image_resize` e `image_convert` cubren conversion de formato y redimensionado para adjuntos o publicacion, siempre que Pillow este instalado.
- Integracion en pipelines internos con aislamiento: ejecutando el proyecto dentro de un contenedor Docker sin acceso a red externa se limita el riesgo de las herramientas autogeneradas antes de habilitar permisos externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de MMLU, HumanEval, GSM8K ni de tasa de exito en tareas agente.

## Requisitos de hardware

- El proyecto no ejecuta inferencia local: requiere una clave de Gemini API y conexion a internet; el consumo de VRAM es el correspondiente a la longitud del contexto enviado a la API, no a un modelo local.
- CPU y RAM: Python 3.10 o superior; sin requisitos minimos declarados en el README.
- GPU: no disponible; no se necesita GPU para el agente en si.
- Despliegue: ejecucion directamente con `python app.py` o `python app.py --web`; el README recomienda ejecutarlo en Docker y no exponerlo a una red abierta.
- Latencia y throughput: no disponibles; dependen de la latencia de la API de Gemini y del tiempo de ejecucion de cada herramienta local.
- Opciones de servidor de inferencia (vLLM, llama.cpp, Ollama, TGI): no aplicables a este repositorio porque no distribuye pesos.

## Comparativa con modelos similares

| Proyecto | Tipo | Pesos propios | Numero de herramientas | Confirmacion de acciones | Licencia |
|---|---|---|---|---|---|
| `abdo-boda/abdo-agent` | Agente local sobre API de Gemini | No | 44, con autogeneracion | Si, por categoria de riesgo y con auditoria | no disponible |
| Claude Computer Use | Agente de sistema operativo | No (API) | Control grafico del escritorio | Si, segun configuracion del cliente | no disponible |
| GPT-4o Assistants con Code Interpreter | Agente gestionado en la nube | No (API) | Sandbox de codigo y ficheros | no disponible en detalle | no disponible |
| Modelos locales tipo Qwen o Llama con tool calling | Modelo con pesos | Si | Depende del framework de agentes | Depende del framework | dependen del modelo |

No se identifican alternativas abiertas directamente comparables por conjunto de herramientas y modelo de permisos; la comparativa anterior se apoya solo en caracteristicas publicas conocidas y no en mediciones de rendimiento.

## Limitaciones y advertencias

- El repositorio no incluye modelo ni pesos: cualquier evaluacion de calidad de respuesta corresponde al modelo Gemini que el usuario configure, no a `abdo-agent`.
- La licencia no aparece en la ficha de Hugging Face, por lo que el uso comercial no puede darse por permitido sin consultar al autor.
- El analisis estatico del codigo de las herramientas autogeneradas detecta patrones conocidos (`requests`, `subprocess`, `eval`, etc.) pero no garantiza seguridad: el propio README lo advierte y recomienda ejecucion en Docker sin acceso a red.
- Riesgo de alucinacion del modelo subyacente en un agente con acceso a ficheros, correo y shell: una llamada erronea a `send_email`, `run_shell` o `delete_file` puede causar dano real si el usuario aprueba sin revisar.
- El servidor web local (`--web`) no declara autenticacion ni cifrado; exponerlo fuera de `127.0.0.1` es desaconsejado por el autor.
- La documentacion y la interfaz estan en arabe egipcio, e incluye terminos coloquiales; no hay traduccion oficial al castellano ni al ingles.
- No hay pruebas de fiabilidad, cobertura de tokens de contexto ni soporte oficial descrito; las dependencias opcionales (Playwright, Pillow) y el OAuth de Google pueden cambiar sin versionado declarado.
- El proyecto se creo el 23 de diciembre de 2026 y no registra descargas ni likes; no existe comunidad ni soporte verificable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abdo-boda/abdo-agent
- Clave de Gemini API: https://aistudio.google.com/apikey
- Interfaz web local (tras ejecutar `python app.py --web`): http://127.0.0.1:8000
