# JilapiAi/Claude-Code-5-Free-Plugins-Hub

## Resumen

JilapiAi/Claude-Code-5-Free-Plugins-Hub no es un modelo de inteligencia artificial, sino un repositorio de documentacion alojado en Hugging Face que recopila guias de instalacion de cinco proyectos de codigo abierto que se integran como plugins o skills en Claude Code. El repositorio lo mantiene el usuario JilapiAi y se presenta como una guia independiente, sin vinculacion con Anthropic.

Los cinco proyectos documentados son FreeLLM API (enrutador autoalojado de niveles gratuitos de multiples proveedores), Ponytail (plugin que reduce el consumo de tokens de las sesiones), NVIDIA SkillSpector (escáner de seguridad de skills), Lemo Opuscar (skill de generacion de video animado por codigo) y Agent Reach (acceso de solo lectura a canales web y sociales). El contenido incluye pasos de instalacion, requisitos previos, listas de comprobacion de seguridad y resolucion de problemas.

Su relevancia es documental y operativa: sirve como referencia para desarrolladores que evaluan la instalacion de extensiones en Claude Code, pero no aporta pesos, arquitectura ni capacidades de inferencia. No hay informacion sobre parametros, contexto ni entrenamiento porque el repositorio no contiene ningun modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un hub de documentacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | documentation-hub (campo `license: other`, `license_name: documentation-hub`) |
| Formato de pesos | no disponible (no contiene pesos; el repositorio incluye documentacion y un banner SVG) |

Metadatos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID en Hugging Face | JilapiAi/Claude-Code-5-Free-Plugins-Hub |
| Autor | JilapiAi |
| Etiquetas | claude-code, claude, plugins, agent-skills, skill, setup-guide, region:us |
| Descargas | 0 |
| Likes | 0 |
| Pipeline | no disponible |
| Fecha de creacion | 2026-12-26T08:22:12.000Z |
| Ultima actualizacion | 2026-12-26T08:22:18.000Z |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. Se trata de un documento en Markdown con una model card que describe cinco herramientas de terceros. No hay informacion sobre arquitectura de red, conjunto de datos, tokens de entrenamiento ni tecnicas de alineacion como RLHF o DPO, porque no existe ningun proceso de entrenamiento asociado a este identificador.

Los proyectos descritos en la guia son, segun el propio documento: FreeLLMAPI (autor tashfeenahmed, licencia MIT), Ponytail (autor DietrichGebert, licencia MIT), SkillSpector (autor NVIDIA, licencia Apache-2.0), Lemo-Opuscar (autor Lemomo/LemoLab, codigo MIT y prompts de estilo CC BY-NC 4.0) y Agent Reach (autor Panniantong, licencia MIT). La guia indica que fue verificada contra los repositorios activos el 26 de diciembre de 2026 (zona horaria Asia/Dhaka).

## Capacidades

- Recopilacion de instrucciones de instalacion para cinco extensiones de Claude Code, con enlaces a los repositorios originales.
- Documentacion de requisitos previos por proyecto: Docker o aplicacion de escritorio y claves de proveedor para FreeLLMAPI; soporte de plugins en Claude Code para Ponytail; Python 3.12 o 3.13 (uv o pipx) o Docker para SkillSpector; Node 20+, ffmpeg 7+ y Python 3.11+ o uv para Lemo Opuscar; uv y credenciales de varios canales para Agent Reach.
- Lista de comprobacion de seguridad y seccion de resolucion de problemas, con el consejo de instalar SkillSpector primero y analizar con el las otras cuatro extensiones antes de incorporarlas.
- Datos de rendimiento citados por el propio documento para Ponytail: 45 % menos tokens y 26 % menos coste en 39 tareas, con la advertencia de que los resultados varian segun la tarea.
- No ofrece generacion de texto, razonamiento, codigo, vision, tool calling, capacidades de agente ni soporte multilingue propio, porque no es un modelo.

## Casos de uso

- Evaluacion previa de extensiones para Claude Code: un equipo puede consultar esta guia como indice de partida para decidir que plugin instalar y que requisitos necesita antes de tocar su entorno.
- Auditoria de seguridad de skills de terceros: la guia propone ejecutar SkillSpector, en modo estatico con `--no-llm` o con analisis LLM, antes de instalar cualquier skill; es util para equipos con politicas de cadena de suministro de software.
- Reduccion de coste en sesiones de Claude Code: el documento describe Ponytail como un plugin que orienta al agente hacia soluciones mas pequenas, con la cifra de referencia de 45 % menos tokens y 26 % menos coste en 39 tareas.
- Enrutado y failover de proveedores LLM gratuitos: siguiendo la seccion de FreeLLM API se puede levantar un endpoint compatible con la API de OpenAI en `http://localhost:3001/v1`, con cadena de respaldo entre proveedores; la guia menciona 87 proveedores gratuitos listados en su README.
- Generacion de video animado mediante codigo: la seccion de Lemo Opuscar describe 99 estilos cinematograficos y un flujo en el que el agente construye el video con Node 20+, ffmpeg 7+ y Python; la propia guia advierte de que cuesta entre 30 y 60 minutos y bastantes tokens por pelicula.
- Acceso de lectura a fuentes web y sociales para agentes: Agent Reach ofrece acceso de solo lectura a 14 canales sin API de pago, con la advertencia de que algunos requieren inicio de sesion y de que X, Instagram y Facebook son experimentales.
- Documentacion interna de incorporacion de herramientas: el orden recomendado (instalar SkillSpector primero, instalar solo lo que se vaya a usar y anotar lo instalado para poder desinstalarlo) sirve como procedimiento operativo estandar para equipos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo que aparece en el documento es la cifra declarada por el proyecto Ponytail: 45 % menos tokens y 26 % menos coste en 39 tareas, con la advertencia explicita del autor de que los resultados varian segun la tarea. No se aporta metodologia, conjunto de tareas ni comparativa reproducible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene ningun modelo que ejecutar.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no aplica al repositorio en si. Respecto a las herramientas documentadas, la guia cita Docker o aplicacion de escritorio para FreeLLM API (servidor sobre Node 20+), Python 3.12 o 3.13 con uv o pipx, o Docker, para SkillSpector, y Node 20+ con ffmpeg 7+ y Python 3.11+ o uv para Lemo Opuscar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El identificador corresponde a un hub de documentacion, no a un modelo, por lo que no hay comparativa de parametros, contexto, rendimiento ni licencia frente a modelos de la misma categoria. Como referencia de categoria documental, las alternativas serian colecciones de guias y listas de recursos sobre Claude Code, pero la informacion proporcionada no incluye ninguna.

## Limitaciones y advertencias

- No es un modelo de IA: no contiene pesos, no se puede cargar con transformers, vLLM, llama.cpp ni Ollama, y no ofrece ninguna capacidad de inferencia.
- La licencia declarada es `documentation-hub` bajo el campo `license: other`; no se aclaran los terminos exactos de reutilizacion del texto, por lo que conviene revisar el repositorio antes de redistribuir la guia.
- Las licencias de los cinco proyectos documentados son distintas entre si: MIT para FreeLLMAPI, Ponytail y Agent Reach, Apache-2.0 para SkillSpector, y MIT para el codigo de Lemo Opuscar con prompts de estilo bajo CC BY-NC 4.0. El uso comercial de los prompts de estilo de Lemo Opuscar queda restringido por la clausula no comercial.
- La guia advierte de que las ordenes de instalacion cambian con el tiempo y de que conviene abrir el repositorio enlazado si un paso no coincide con lo que aparece en pantalla.
- Riesgo de seguridad en la cadena de suministro: las instrucciones incluyen la ejecucion de scripts remotos mediante `curl ... | bash` y la instalacion de paquetes con `npx` y `uv`; el propio documento recomienda instalar SkillSpector antes y analizar el resto de extensiones.
- SkillSpector solo realiza analisis estatico cuando se ejecuta con `--no-llm`; marca riesgos, pero no aisla ni ejecuta la skill en un entorno seguro.
- Agent Reach requiere iniciar sesion en varios canales y el documento recomienda usar una cuenta secundaria; X, Instagram y Facebook se describen como experimentales.
- La guia indica que ninguno de los proyectos documentados esta hecho por Anthropic y que ninguno es un producto de pago.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y una unica actualizacion seis segundos despues de su creacion; no hay historial que permita valorar su mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JilapiAi/Claude-Code-5-Free-Plugins-Hub
- FreeLLMAPI (repositorio): https://github.com/tashfeenahmed/freellmapi
- FreeLLMAPI (sitio): https://freellmapi.co/
- FreeLLMAPI (script de instalacion): https://freellmapi.co/install.sh
- Perfil del autor de la guia: https://x.com/JilapiAi
- Banner del repositorio: https://huggingface.co/JilapiAi/Claude-Code-5-Free-Plugins-Hub/resolve/main/banner.svg
