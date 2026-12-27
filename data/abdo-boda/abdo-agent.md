# abdo-boda/abdo-agent

## Resumen

`abdo-boda/abdo-agent` no es un modelo de pesos abiertos, sino un paquete de codigo en Python que implementa un asistente de IA agente de ejecucion local, distribuido como repositorio en Hugging Face. El proyecto lo firma el usuario `abdo-boda` y su model card esta redactada en arabe egipcio. El componente de lenguaje no es un checkpoint propio del autor: el asistente funciona como cliente de la API de Gemini de Google, de modo que la inferencia se delega en un modelo propietario y el repositorio aporta la capa de orquestacion, herramientas, memoria y control de permisos.

La propuesta tecnica se centra en un bucle de tool calling con 45 herramientas reales (busqueda web, navegacion con Playwright, lectura y escritura de ficheros, ejecucion de codigo y comandos de shell, correo y calendario de Google, recordatorios, procesamiento de imagenes y memoria persistente) y en una capacidad poco habitual: el propio asistente puede escribir nuevas herramientas en Python, registrarlas en caliente y usarlas en la misma sesion. Todas las acciones potencialmente peligrosas (envio de correo, pagos, borrados, comandos destructivos) pasan por una puerta de aprobacion que detiene la ejecucion hasta que el usuario acepta o rechaza, con registro de auditoria en disco.

Su relevancia ahora es la de un ejemplo practico y autocontenido de agente local con permisos granulares y autoextension de herramientas, util para estudiar patrones de diseno de agentes antes de llevarlos a produccion. No hay informacion publicada sobre parametros, ventana de contexto, cuantizaciones ni licencia del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible: no es un modelo de pesos; es un agente en Python 3.10 o superior sobre la API de Gemini |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (la fija el modelo Gemini invocado a traves de la API) |
| Tipos de cuantizacion | No disponible (inferencia remota por API) |
| Idiomas soportados | No disponibles a nivel de modelo; la interfaz, los mensajes de aprobacion y la documentacion estan en arabe |
| Licencia | No disponible |
| Formato de pesos | No disponible: el repositorio contiene codigo fuente y no pesos (no se indica safetensors ni GGUF) |

Otros datos del repositorio: ID `abdo-boda/abdo-agent`, autor `abdo-boda`, etiqueta `region:us`, 0 descargas y 0 likes en el momento de la consulta, creado el 23 de diciembre de 2026 y actualizado el 24 de diciembre de 2026. Requisitos declarados: Python 3.10 o superior, clave de API de Gemini de Google AI Studio y, de forma opcional, las librerias `playwright` (control de navegador) y `pillow` (procesamiento de imagenes); el resto se apoya en la biblioteca estandar de Python.

## Arquitectura y entrenamiento

No hay informacion sobre entrenamiento porque el proyecto no publica un modelo. La arquitectura real es la de un agente: un bucle de conversacion que pasa al modelo remoto de Gemini un catalogo de herramientas descrito con JSON Schema y ejecuta las llamadas devueltas en la maquina del usuario. Las herramientas se agrupan en busqueda y red (`web_search`, `fetch_url`, `download_file`), navegador completo (abrir, leer, listar enlaces, pulsar, escribir, capturar pantalla y cerrar), ficheros confinados al directorio `workspace/` (`read_file`, `write_file`, `append_file`, `list_files`, `file_search`, `file_info`, `copy_file`, `move_file`, `zip_files`, `unzip_file`, `delete_file`), ejecucion de codigo (`run_python`, `run_shell`), correo y calendario de Google autenticados una sola vez con `--google-auth`, memoria (`remember_fact`, `list_facts`, `forget_fact`, `search_history`), recordatorios locales, utilidades de imagen y metadatos de tiempo (`current_time`).

La innovacion destacada es la autoextension de herramientas: el asistente invoca `create_tool` con nombre, descripcion, esquema de parametros y codigo Python; el fichero resultante se escribe en `tools_user/`, se importa y se registra en el `registry` sin reiniciar el proceso, y el modelo puede llamarlo en el mismo turno. Antes del registro se aplica un analisis estatico que eleva la categoria de riesgo aunque el modelo declare `safe`: la presencia de `urllib`, `requests`, `socket`, `smtplib`, `.post(` o `googleapis` la reclasifica como `external`; `stripe`, `paypal`, `checkout` o `payment` como `money`; `os.remove`, `unlink` o `shutil.rmtree` como `delete`; y `subprocess`, `os.system`, `eval` o `exec` como `destructive`. Ademas, una herramienta nueva no puede usar el nombre de una herramienta integrada, y el codigo invalido se rechaza y su fichero se elimina automaticamente. La puerta de aprobacion reside en `agent/approval.py`: las acciones `safe` se ejecutan directamente y el resto exige confirmacion interactiva (en terminal con `توافق؟ [y/N]`, en navegador con un panel de aceptar o rechazar que caduca a los 10 minutos), y cada decision queda registrada en `memory/audit.jsonl`.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno mediante la API de Gemini, con interfaz en terminal y en navegador (`python app.py` y `python app.py --web`, en `http://127.0.0.1:8000`).
- Orquestacion de 45 herramientas mediante function calling, con registro de categorias de riesgo por herramienta.
- Autoextension: creacion, registro y recarga en caliente de herramientas nuevas en Python (`create_tool`, `list_tools`, `tool_source`, `delete_tool`, `reload_tools`).
- Navegacion web automatizada de varias fases (abrir, leer, seguir enlaces, rellenar formularios, captura de pantalla) si se instala Playwright.
- Ejecucion de codigo Python y de comandos de shell, con bloqueo de aprobacion para comandos destructivos.
- Acceso a Gmail y Google Calendar en lectura, busqueda, envio y creacion o borrado de eventos, previa autenticacion OAuth con `--google-auth`.
- Memoria persistente entre sesiones: hechos en `memory/facts.md` y busqueda sobre el historial de conversaciones en `memory/history.jsonl`.
- Recordatorios locales sin necesidad de cuenta de usuario.
- Procesamiento de imagenes basicas: dimensiones y tipo, redimensionado y conversion de formato con Pillow.
- Gestion de ficheros dentro de un directorio de trabajo aislado `workspace/`.
- Interfaz y mensajes de aprobacion en arabe; soporte multilingue no documentado fuera del propio modelo Gemini.

## Casos de uso

- Automatizacion de tareas de investigacion web: el asistente encadena `web_search`, `fetch_url` y las herramientas de navegador para abrir paginas, extraer texto y enlaces y resumir hallazgos, con descarga de recursos mediante `download_file`.
- Envio de correo asistido con control humano: lee y busca mensajes con `read_emails`, redacta respuestas y las envia con `send_email`, pero la herramienta esta clasificada como peligrosa y exige confirmacion explicita antes de cualquier envio, con trazabilidad en `memory/audit.jsonl`.
- Gestion de agenda: crea, lista y elimina eventos de Google Calendar y fija recordatorios locales para avisos recurrentes sin depender de cuentas externas.
- Automatizacion de ficheros y tareas de mantenimiento: listado, busqueda, copiado, movimiento, compresion y descompresion dentro de `workspace/`, con `delete_file` protegido por aprobacion.
- Prototipado de scripts: `run_python` y `run_shell` permiten ejecutar fragmentos y automatizar tareas repetitivas, con revision obligatoria de comandos destructivos.
- Extension dinamica de capacidad: si el usuario necesita una funcion inexistente, el asistente la escribe como modulo en `tools_user/` con su `NAME`, `DESCRIPTION`, `PARAMETERS`, `CATEGORY` y `run(args, ctx)`, la registra y la usa en la misma sesion; sirve para prototipar utilidades sobre datos locales sin reiniciar el proceso.
- Asistente personal con memoria: guarda preferencias con `remember_fact` y recupera contexto de conversaciones anteriores con `search_history`.
- Tratamiento rapido de imagenes: obtener metadatos, redimensionar y convertir formatos en un flujo local sin subir archivos a servicios externos.
- Despliegue de bajo coste: toda la logica corre en local con biblioteca estandar de Python y una clave gratuita de Gemini de Google AI Studio, sin `pip install` obligatorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No hay requisitos de VRAM para inferencia local: el modelo linguistico se invoca en remoto a traves de la API de Gemini de Google.
- Hardware minimo: cualquier maquina con Python 3.10 o superior y conexion a internet; la model card no fija CPU, RAM ni disco concretos.
- GPU recomendadas: no disponibles; no se necesita GPU para el componente de modelo. Opcionalmente, una GPU local puede acelerar las tareas de navegador con Playwright o las operaciones con Pillow, pero no se documenta ningun requisito al respecto.
- Opciones de despliegue: ejecucion directa con `python app.py` (terminal) o `python app.py --web` (interfaz web local en `127.0.0.1:8000`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no se sirve un checkpoint propio.
- Latencia y throughput: no disponibles; dependen de la latencia de la API de Gemini y de las herramientas invocadas (por ejemplo, la navegacion con Playwright).
- La model card advierte de que la proteccion real frente a codigo generado por el propio asistente es ejecutar el proyecto en un contenedor Docker y no exponerlo en una red abierta.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros modelos o agentes comparables, ni resultados de rendimiento que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica permiso de uso comercial, modificacion ni redistribucion, por lo que debe contactarse con el autor antes de cualquier uso en produccion.
- El asistente depende de una clave de API de Gemini externa; los datos de la conversacion y el contenido de las herramientas se envian a la API de Google.
- El analisis estatico de las herramientas generadas por el propio modelo solo detecta patrones evidentes; la propia model card reconoce que codigo Python arbitrario puede eludirlo y recomienda aislar la ejecucion en Docker y no exponer el servicio en red abierta.
- Riesgo de alucinacion no mitigado de forma especifica: la generacion de herramientas puede producir codigo incorrecto o esquemas de parametros erroneos; los ficheros que fallan se eliminan, pero no se documenta verificacion funcional previa al registro.
- Confinamiento de ficheros limitado al directorio `workspace/`; no se detalla que ocurre si una herramienta nueva generada por el modelo omite `ctx.safe_path`.
- Las operaciones de correo y calendario exigen credenciales OAuth de Google, con los riesgos asociados a almacenarlas en la maquina del usuario; la model card indica que `.env` esta en `.gitignore`, pero no detalla el almacenamiento del token de Google.
- Documentacion e interfaz integramente en arabe egipcio; el soporte de otros idiomas depende del modelo Gemini invocado y no esta probado en el repositorio.
- Estado del repositorio: 0 descargas y 0 likes, creado el 23 de diciembre de 2026 y actualizado el 24 de diciembre de 2026, sin pipeline declarado; no hay evidencia de mantenimiento, versionado semantico ni tests publicados.
- No apto para uso en redes publicas ni para ejecutar acciones legales o financieras sin supervision humana: las acciones clasificadas como `money`, `delete`, `destructive` y `external` requieren aprobacion interactiva y caducan a los 10 minutos en la interfaz web.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abdo-boda/abdo-agent
- Clave de API de Gemini de Google AI Studio: https://aistudio.google.com/apikey
- Interfaz web local del proyecto: http://127.0.0.1:8000
- No se han encontrado en la busqueda web enlaces adicionales relevantes al proyecto; los resultados devueltos tratan sobre ejercicios abdominales y no guardan relacion con este repositorio.
