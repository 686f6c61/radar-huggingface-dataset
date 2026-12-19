# Atherweb/opencode

## Resumen

Atherweb/opencode no es un modelo de lenguaje, sino un Space de Hugging Face con licencia MIT que empaqueta OpenCode, un agente de programación con IA de código abierto que soporta más de 75 proveedores de LLM. El repositorio contiene un Dockerfile que instala OpenCode mediante el script oficial y lo ejecuta en modo web (`opencode web`) sobre el puerto 4096, accesible a través del proxy inverso de Hugging Face con autenticación básica HTTP.

El proposito del Space es ofrecer un agente de programación accesible desde el navegador en la capa gratuita de CPU de Hugging Face Spaces, sin necesidad de infraestructura local. El agente en si no incluye pesos ni capacidades de inferencia propias: delega toda la generacion en proveedores externos (Anthropic, OpenAI, Gemini u OpenCode Zen) que el usuario configura mediante secretos.

Su relevancia es practica para desarrolladores que quieren probar un agente de codigo con interfaz web y panel de ficheros sin montar un entorno. Conviene tener claro que el recurso alojado es una aplicacion contenedorizada, no un checkpoint de modelo, por lo que las fichas de arquitectura, parametros y cuantizacion no aplican en sentido estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: aplicacion contenedorizada (Dockerfile + OpenCode web), no es un modelo de lenguaje |
| Parametros totales | No disponible (no es un modelo con pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del proveedor LLM configurado por el usuario) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (depende del LLM subyacente) |
| Licencia | MIT |
| Formato de pesos | No disponible (no contiene pesos; el artefacto es un Dockerfile y configuracion del Space) |

## Arquitectura y entrenamiento

El artefacto es un Space de tipo Docker (`sdk: docker`, `app_port: 4096`) cuyo Dockerfile instala OpenCode con el script oficial y arranca `opencode web` escuchando en `0.0.0.0:4096` para que el proxy de Hugging Face pueda alcanzarlo. La interfaz web queda protegida con autenticacion basica HTTP mediante el secreto `OPENCODE_SERVER_PASSWORD`, y el espacio de trabajo del usuario se ubica en `/home/user/workspace` dentro del contenedor.

No hay entrenamiento, dataset, RLHF ni innovacion algorítmica asociada a este repositorio: es "glue" de despliegue, tal como reconoce la propia model card. El comportamiento del agente depende por completo del proveedor LLM seleccionado mediante secretos (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY` u `OPENCODE_API_KEY`).

## Capacidades

- Agente de programacion conversacional con sesiones nuevas donde se describe que construir, refactorizar o corregir.
- Panel de ficheros para explorar el workspace, subir codigo y editar en el navegador.
- Modo plan (tecla Tab) para que el agente redacte un plan antes de modificar nada.
- Comando `/init` que genera un `AGENTS.md` para conservar contexto entre sesiones.
- Comando `/share` para obtener un enlace publico de una sesion.
- Soporte de mas de 75 proveedores LLM mediante claves de API configurables.
- Acceso a terminal dentro del contenedor para operaciones como `git clone`, `git commit` y `git push`.
- No incluye inferencia local: la capa gratuita es solo CPU y no permite ejecutar LLMs en el propio Space.

## Casos de uso

- Pruebas rapidas de un agente de codigo en el navegador: duplicar el Space, anadir las claves de API y lanzar sesiones para evaluar como se comporta OpenCode con distintos proveedores sin instalar nada en local.
- Refactorizacion asistida de proyectos pequenos: clonar un repositorio en `workspace`, pedir cambios acotados y revisar el resultado en el panel de ficheros antes de hacer commit.
- Generacion de documentacion tecnica: usar el modo plan y `/init` para producir un `AGENTS.md` y documentacion de contexto del proyecto.
- Formacion y demos: compartir una sesion con `/share` para mostrar a un equipo como el agente plantea y ejecuta una tarea de programacion.
- Exploracion de codigo ajeno: clonar repositorios publicos y pedir explicaciones o busquedas dentro del codigo desde la interfaz web.
- Prototipado sin entorno local: trabajar en un espacio efimero para scripts puntuales, recordando hacer `git push` antes de que el Space se reinicie.
- Comparativa de proveedores LLM: cambiar entre Anthropic, OpenAI, Gemini y OpenCode Zen para medir calidad y latencia del agente en tareas equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo con pesos propios, no hay metricas de MMLU, HumanEval, GSM8K ni similares atribuibles a este repositorio; el rendimiento dependera del proveedor LLM configurado y de los limites de CPU de la capa gratuita de Hugging Face Spaces.

## Requisitos de hardware

- VRAM: no aplica; el Space se ejecuta en CPU y no carga pesos de modelo.
- GPU recomendadas: ninguna; la model card indica explicitamente que la capa gratuita es solo CPU y que no se pueden ejecutar LLMs locales.
- Cabe en GPU de consumo: no aplica, no hay inferencia local.
- Despliegue: Hugging Face Spaces con SDK Docker en capa gratuita de CPU; opciones de mejora documentadas: CPU de pago (aproximadamente 0,03 USD/hora, unos 5 USD/mes), bucket de almacenamiento persistente, upgrades `cpu-upgrade` o `cpu-performance`, o autoalojamiento en Oracle Cloud Always Free (24 GB de RAM, 4 nucleos ARM).
- Latencia y throughput: no disponibles; dependen del proveedor LLM y de la limitacion de CPU del Space. La model card advierte de que los refactors grandes multiarchivo pueden ser mas lentos que en desarrollo local.
- Persistencia: los Spaces gratuitos de CPU son efimeros; el contenido no enviado a git se pierde tras unos 48 horas de inactividad o al reiniciarse la cuota.

## Comparativa con modelos similares

| Aspecto | Atherweb/opencode (Space) | OpenCode autoalojado | Agentes de codigo en IDE (p. ej. extensiones tipo Continue o Cline) |
|---|---|---|---|
| Naturaleza | Aplicacion Docker en HF Spaces | Aplicacion local o en servidor propio | Extension de editor |
| Pesos incluidos | No | No | No |
| Proveedores LLM | Mas de 75 mediante claves de API | Mas de 75 | Habitualmente varios, segun extension |
| Interfaz | Web con panel de ficheros y terminal | Terminal y web | Integrada en el editor |
| Hardware | CPU gratuita de HF (efimera) | Maquina del usuario o servidor | Maquina del usuario |
| Licencia | MIT | MIT | Variable segun extension |
| Persistencia | Efimera salvo git push | Persistente | Persistente en el proyecto local |

No se dispone de comparativas de rendimiento cuantitativas entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no contiene pesos ni puede generar texto por si mismo sin un proveedor externo configurado.
- Solo CPU: no permite ejecutar LLMs locales en el Space.
- Espacio efimero: los Spaces gratuitos de CPU se suspenden tras unas 48 horas de inactividad y pierden los datos no enviados a git; hay que hacer commit y push con frecuencia.
- Limites de recursos: la capa gratuita esta limitada en CPU y memoria frente a desarrollo local, lo que penaliza tareas pesadas.
- Sin puertos salientes adicionales: el agente puede clonar repositorios publicos, pero no se pueden exponer servicios extra.
- Sesiones en el sistema de ficheros del contenedor: los reinicios las borran; conviene usar `/share` para conservar enlaces.
- Seguridad: requiere definir `OPENCODE_SERVER_PASSWORD`; las claves de API se gestionan como secretos del Space y su filtracion comprometeria la cuenta del proveedor.
- Licencia MIT del repositorio y del Dockerfile; OpenCode es copyright de Anomaly. El uso comercial del agente y de los proveedores LLM queda sujeto a las condiciones de cada proveedor.
- Riesgo de alucinacion y sesgos: dependen del modelo LLM subyacente elegido, no de este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Atherweb/opencode
- OpenCode: https://opencode.ai
- Documentacion de OpenCode: https://opencode.ai/docs/
- OpenCode Zen (modelos curados): https://opencode.ai/zen
- Consola de Anthropic: https://console.anthropic.com
- Plataforma de OpenAI: https://platform.openai.com/api-keys
- Google AI Studio: https://aistudio.google.com/apikey
