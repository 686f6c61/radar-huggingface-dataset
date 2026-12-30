# Delias-Labs/Delias

## Resumen
Delias es un sistema de memoria persistente para agentes de IA desarrollado por Delias-Labs, distribuido a través de un repositorio en Hugging Face. No es un modelo de lenguaje en sentido estricto, sino un demonio local escrito en Rust que captura los transcripts que ya generan agentes como Claude Code o Codex, extrae notas tipadas mediante un modelo elegido por el usuario y las devuelve en sesiones posteriores a través de hooks y del protocolo MCP (Model Context Protocol). Resuelve el problema de la amnesia entre sesiones de los agentes: el contexto se llena, la sesión se compacta o termina y la siguiente arranca sin las decisiones, reglas y callejones sin salida previos.

La arquitectura es local-first: el demonio escucha solo en 127.0.0.1, no hay cuenta ni telemetría, y las memorias y conversaciones se guardan cifradas con una clave separada. La extracción de notas puede hacerse con un modelo local o con una API externa, de modo que la privacidad total es opcional según la configuración elegida. El repositorio tiene licencia Apache-2.0 y se distribuye como binario mediante curl, npx o Homebrew para macOS y Linux.

Es relevante ahora porque estandariza la memoria de agentes sobre MCP, que se ha convertido en el protocolo de facto para conectar herramientas y clientes, y porque evita el lock-in: `delias export` vuelca todas las memorias a JSON-LD aunque el demonio esté detenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: demonio local en Rust con búsqueda híbrida (palabras clave + embeddings) y almacén cifrado; no es un modelo de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo que el usuario conecte para extraer notas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible; la búsqueda semántica cruza idiomas ("una pregunta en un idioma encuentra una nota escrita en otro") |
| Licencia | Apache-2.0 |
| Formato de pesos | no aplica; memorias exportables a JSON-LD, almacén cifrado local |

## Arquitectura y entrenamiento
Delias no entrena ni publica pesos propios. Su arquitectura es un pipeline de tres fases documentado como: transcripts y hooks → filtro local → modelo del usuario que escribe notas → almacén cifrado → agente. En la captura, el demonio sigue los transcripts de Claude Code y Codex y descarta la salida de herramientas, los fragmentos marcados con la etiqueta private y las credenciales que reconoce. En la extracción, un modelo configurable (la sesión de Claude Code ya autenticada, una clave de API propia o un modelo local) convierte el texto restante en notas tipadas. En la recuperación, los hooks inyectan las notas coincidentes antes de que el usuario escriba, con hasta tres memorias por mensaje posterior, y el agente puede solicitar más mediante la herramienta `recall`.

Como innovaciones destacables: la sustitución de hechos en lugar de acumulación ("el presupuesto es de 70.000 dólares" reemplaza a "el presupuesto es de 50.000 dólares", conservando la versión antigua en el historial), la combinación de búsqueda por palabras clave con embeddings (del proveedor del usuario o de un modelo pequeño local), la separación de sesiones en work, personal u off-the-record, y el funcionamiento degradado sin modelo: sin modelo, Delias sigue guardando conversaciones y el agente puede guardar notas él mismo.

## Capacidades
- Captura automática de transcripts de Claude Code y Codex, más integración MCP para que el agente guarde y busque memorias explícitamente.
- Inyección de contexto proactiva: las reglas y notas del proyecto entran en contexto antes de que el usuario escriba, y los mensajes posteriores recuperan hasta tres memorias coincidentes.
- Búsqueda semántica híbrida (palabras clave + embeddings) con un modelo local pequeño o el proveedor elegido; cruce de idiomas.
- Gestión de versiones de hechos: sustitución de valores obsoletos con historial.
- Retención de conversaciones completas para respaldar notas cortas.
- Modos de sesión: work, personal y off-the-record mediante los comandos `/delias:work`, `/delias:personal` y `/delias:off` en Claude Code.
- Panel local (`delias dashboard`) para navegar, editar y ocultar memorias.
- Exportación a JSON-LD con `delias export`, incluso con el demonio detenido.
- Diagnóstico y reparación con `delias doctor`; pausa de lectura de conversaciones con `delias pause` y reanudación con `delias resume`.

## Casos de uso
- Continuidad entre sesiones de agentes de código: el agente conserva las decisiones arquitectónicas y las reglas del proyecto entre sesiones cerradas o compactadas, lo que evita repetir instrucciones y reintentar enfoques ya descartados.
- Gestión de proyectos personales en Claude Code o Codex: el usuario anota "el informe semanal sale el jueves" y en una sesión nueva el agente responde correctamente gracias a la inyección de notas por hooks.
- Cumplimiento de privacidad en entornos sensibles: conectando solo modelos locales, ni conversaciones ni memorias salen de la máquina, ya que el demonio escucha exclusivamente en 127.0.0.1 y no envía telemetría.
- Separación de contextos laboral y personal: marcando sesiones como work, personal u off-the-record, las memorias de un ámbito no se mezclan con las del otro, útil en una misma máquina compartida.
- Recuperación de hallazgos en bases de conocimiento personales: la búsqueda híbrida con embeddings permite preguntar en un idioma y encontrar notas escritas en otro, con exportación a JSON-LD para auditoría o migración.
- Memoria compartida entre clientes MCP: Claude Code, Codex y cualquier otro cliente MCP ven la misma memoria, lo que permite cambiar de agente sin perder el contexto acumulado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a un directorio `bench/README.md` que describe qué se mide y cómo repetir las mediciones, pero no incluye cifras en el contenido proporcionado. El tamaño del repositorio es de 0,0 GB, coherente con un proyecto de código y binarios distribuidos fuera del repositorio de pesos.

## Requisitos de hardware
- No hay pesos ni parámetros que cargar: el consumo lo marca el demonio en Rust (no se publican cifras de memoria en la información disponible) y el modelo que el usuario conecte para extraer notas.
- Con un modelo local para la extracción, los requisitos de VRAM son los de ese modelo, no los de Delias; la documentación de modelos enlazada indica cómo elegirlo, pero no se proporcionan cifras concretas.
- Sistemas operativos soportados: macOS y Linux (requisito explícito de la model card).
- Opciones de despliegue: binario único mediante `install.sh`, `npx @delias-labs/delias install` o `brew install delias-labs/tap/delias`; integración con Claude Code, Codex y la aplicación de escritorio de Claude; conexión MCP con cualquier cliente compatible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
La información disponible no permite comparar con productos concretos de memoria para agentes (no se citan alternativas ni datos numéricos). Como referencia estructural, Delias se diferencia de las memorias integradas en un propio agente (por ejemplo, la memoria nativa de un cliente) en que no está atada a un solo cliente: comparte almacén entre Claude Code, Codex y cualquier cliente MCP, y exporta a JSON-LD. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias
- No es un modelo generativo: no se puede evaluar con benchmarks de LLM ni tiene contexto o parámetros propios.
- Las conversaciones y memorias se envían al modelo que el usuario configure para escribir notas; solo con modelos locales se mantiene todo en la máquina. Conviene revisar `docs/privacy.md`, que detalla qué peticiones hace Delias y qué no cubre el cifrado.
- Delias consulta GitHub una vez al día para comprobar si hay versión nueva; es desactivable, pero por defecto existe esa petición de red.
- La captura depende de los transcripts de Claude Code y Codex; otros clientes MCP solo pueden guardar y buscar mediante las herramientas expuestas, sin seguimiento automático de transcripts.
- La sesión de Claude Code o las claves API usadas para la extracción implican coste del modelo subyacente; la información no da cifras concretas.
- Licencia Apache-2.0 permite uso comercial, pero el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la madurez y el soporte de la comunidad no están contrastados.
- No se publican idiomas soportados ni resultados de benchmarks en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Delias-Labs/Delias
- Script de instalación: https://raw.githubusercontent.com/Delias-Labs/Delias/main/install.sh
- Skill de configuración para agentes: https://raw.githubusercontent.com/Delias-Labs/Delias/main/plugins/delias/skills/setup/SKILL.md
- Documentación de instalación: docs/install.md
- Cómo funciona la memoria: docs/memory.md
- Sesiones y etiquetas: docs/sessions.md
- Modelos y coste: docs/models.md
- Privacidad y datos: docs/privacy.md
- Referencia de comandos: docs/cli.md
- Rendimiento: docs/performance.md
- Benchmarks: bench/README.md
- Política de seguridad: SECURITY.md
