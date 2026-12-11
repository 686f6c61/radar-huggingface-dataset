# Neeze/DSH-AIO

## Resumen

DSH-AIO no es un modelo de lenguaje, sino un paquete portable del arnés de agentes DeepSeek Harness (`dsh` 0.2.1-rc.5) para Windows x64, distribuido por el usuario Neeze en Hugging Face. El paquete incluye el runtime de Node.js, el servidor web local, un conjunto de plugins y 67 habilidades (skills) de diseño de interfaz, todo empaquetado para funcionar sin conexión a Internet, sin permisos de administrador y sin instalación previa. El modelo de lenguaje subyacente no se distribuye: el usuario debe configurar un proveedor de API externo (OpenAI-compatible, Responses o Anthropic Messages) desde la interfaz web.

El problema que resuelve es el despliegue de un entorno de agente de código en máquinas Windows corporativas o aisladas, donde no se pueden instalar dependencias ni acceder a repositorios. Al descomprimirse en una ruta corta y ejecutar `Start-DeepseekHarness.cmd`, se levanta una interfaz web en `http://127.0.0.1:3080` con capacidades de edición de archivos, terminal, Git, control de navegador vía CDP y ofimática.

Es relevante porque muestra un patrón de distribución de agentes como binario portable reproducible, con verificación de huella SHA256, scripts de auditoría de fugas y un conjunto de pruebas que confirma cero conexiones TCP fuera de loopback. No obstante, al no contener pesos de modelo, su utilidad depende enteramente del proveedor de API que se configure.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; es un arnés de agentes sobre Node.js) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo configurado en el proveedor de API) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | MIT para scripts, plantillas y documentación propios; componentes de terceros conservan su licencia original |
| Formato de pesos | no disponible (el paquete contiene `node_modules`, runtime de Node.js y binarios; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

El paquete no entrena ni contiene un modelo. Su arquitectura es la de un servidor local de Node.js que sirve una interfaz web y orquesta llamadas a APIs de modelos externos mediante cuatro protocolos configurables: `openai-completions`, `openai-responses`, `anthropic-messages` y una opción de API personalizada. La versión empaquetada del arnés es `dsh` 0.2.1-rc.5, marcada por el propio autor como developer preview.

La composición del paquete incluye el plugin `dsh-better-sidebar` 0.28.2 (árbol de archivos, editor, terminal, Git, chat lateral), `@akshaydev17/dsh-spotlight` 0.0.3 (paleta de comandos con Ctrl+K, bifurcado para corregir una importación sin scope de `schemastery`), `@nanmicoder/dsh-agent-teams` 0.1.28 (multiagente), `dsh-browser-cdp` 1.7.5 (control de Chrome/Edge ya instalados vía CDP) y `dsh-office-toolkit` 0.3.33 (lectura y edición de Word y Excel, lectura de PDF). Se incluyen pero desactivados `dsh-office-tools` (por un fallo en `excel_update` que corrompe estilos numéricos de celda) y `@deepseek-ai/dsh-subagent-claude-code` (requiere el SDK de Claude Agent). Las 67 skills de diseño de interfaz provienen de `bergside/awesome-design-skills` (MIT) y consumen aproximadamente 2.400 tokens adicionales por petición.

El paquete incorpora scripts de verificación propios: `verify-offline.ps1` (22 comprobaciones automáticas), `verify-leak.ps1`, `build-portable.ps1` (reconstrucción desde `package-lock.json`, requiere Internet) y `pack.ps1`. El launcher elimina variables de proxy heredadas y desactiva la verificación de certificados SSL por defecto, reactivable con `VERIFY_TLS=1` y `NODE_EXTRA_CA_CERTS`. La telemetría del arnés está desactivada y todos los datos se guardan en la carpeta `data\` del paquete, no en `%USERPROFILE%`.

## Capacidades

- Edición y gestión de archivos mediante el plugin de sidebar con árbol de archivos, editor integrado y terminal.
- Ejecución de comandos a través de PowerShell (no se incluye bash ni git).
- Control de navegador Chrome o Edge ya instalados en el sistema mediante el protocolo CDP.
- Lectura y edición de documentos Word y Excel, y lectura de PDF.
- Orquestación multiagente mediante `@nanmicoder/dsh-agent-teams`.
- Paleta de comandos con atajo Ctrl+K para acceso rápido a acciones.
- Carga de 67 habilidades de diseño de interfaz activas por defecto.
- Función calling y herramientas de función cuando el proveedor configurado lo soporta (los modelos OpenAI recientes como `gpt-6-*` requieren el protocolo `openai-responses`).
- Configuración desatendida para despliegues masivos mediante `config\internal-api.env` y `Reset-Config.cmd`.
- Sin capacidades de visión, audio ni generación de texto propias: dependen íntegramente del modelo externo configurado.

## Casos de uso

- Despliegue en entornos corporativos aislados: el paquete se descomprime en una ruta corta como `D:\dsh` y se ejecuta sin permisos de administrador, lo que permite usarlo en máquinas con políticas restrictivas de instalación.
- Asistencia de programación con proveedor de API interno: se configura `BASE_URL`, `API_KEY`, `MODEL_ID` y `API_PROTOCOL` en `config\internal-api.env` para que el agente opere contra un gateway corporativo con certificado autofirmado, desactivando la verificación TLS por defecto.
- Automatización de tareas ofimáticas: el plugin `dsh-office-toolkit` permite leer y modificar hojas de Excel y documentos Word en flujos repetitivos, evitando el plugin alternativo por su fallo conocido en `excel_update`.
- Control de navegador para pruebas de aceptación: `dsh-browser-cdp` maneja Chrome o Edge ya instalados, útil para guiones de prueba end-to-end sin descargar navegadores adicionales.
- Distribución portátil en USB o recurso compartido: al comprimir toda la carpeta y moverla a otra máquina, el entorno sigue funcionando sin reinstalación, con la salvedad de que el modelo debe ser accesible por red.
- Auditoría de seguridad de agentes: los scripts `verify-offline.ps1` y `verify-leak.ps1` permiten validar que el paquete no realiza conexiones externas y que no filtra datos, como paso previo a su aprobación en un entorno regulado.
- Formación y demostraciones: la interfaz web local en `http://127.0.0.1:3080` facilita mostrar el comportamiento de un agente de código sin exponer credenciales en servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Sistema operativo: Windows 10 22H2 o Windows 11 x64; Windows PowerShell 5.1 (incluido en el sistema) y un navegador cualquiera.
- Espacio en disco: el archivo `DSH-AIO-portable-win-x64.zip` ocupa 346 MB; el repositorio de Hugging Face ocupa 0,7 GB.
- Ruta de descompresión: ruta corta recomendada, por ejemplo `D:\dsh`; la ruta relativa más larga es de unos 175 caracteres y el total no debe superar 259 caracteres si Windows no tiene LongPaths activado.
- VRAM: no aplica, ya que el paquete no ejecuta inferencia local; el consumo de GPU depende del proveedor de API remoto.
- GPU recomendadas: no aplica por el mismo motivo.
- Despliegue: ejecución directa con `Start-DeepseekHarness.cmd`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del proveedor de API configurado y de la red.
- Verificación de integridad: SHA256 del zip `f95e6206a60ce07e8cab9007a4843598dd07e616b2cfeef79f5b5757ba1d809a`.

## Comparativa con modelos similares

| Producto | Tipo | Modelo incluido | Contexto | Licencia | Distribución |
|---|---|---|---|---|---|
| DSH-AIO | Arnés de agentes portable | No | Depende del proveedor | MIT (propio) + licencias de terceros | Zip de 346 MB para Windows x64 |
| DeepSeek Harness (`dsh`) | Arnés de agentes | No | Depende del proveedor | Según repositorio original | Instalación desde repositorio |
| OpenHands | Plataforma de agentes | No | Depende del proveedor | MIT | Contenedor o instalación local |
| Continue | Extensión de IDE | No | Depende del proveedor | Apache 2.0 | Extensión de VS Code o JetBrains |

La comparación es estructural, no de rendimiento: ninguno de estos productos incluye pesos de modelo y todos dependen de un proveedor externo. DSH-AIO se distingue por su empaquetado offline para Windows sin permisos de administrador y por incorporar plugins de ofimática y control de navegador, mientras que OpenHands y Continue ofrecen ecosistemas más amplios y multiplataforma.

## Limitaciones y advertencias

- No contiene un modelo de lenguaje: sin un proveedor de API accesible, el agente no puede generar texto ni ejecutar tareas cognitivas.
- DeepSeek Harness es software en fase developer preview; el agente puede ejecutar comandos y leer y escribir archivos, y el sandbox de Windows solo restringe la escritura, no la lectura.
- El launcher desactiva la verificación de certificados SSL por defecto, lo que expone a ataques de intermediario si no se activa `VERIFY_TLS=1` con la CA interna correspondiente.
- No funcionan en modo offline el mercado de plugins, el comando `dsh plugin`, las herramientas `web_fetch` y `web_search`, ni los servidores MCP remotos.
- El agente ejecuta comandos mediante PowerShell; no se incluyen bash ni git.
- El paquete no incluye `dsh-deepseek-splash` (su repositorio original carece de LICENSE) ni `@anthropic-ai/claude-agent-sdk` ni `claude.exe` (copyright de Anthropic, no redistribuible).
- Se han excluido `dsh-market` y `TencentDB-Agent-Memory` por requerir red externa, y `dsh-tui` por incompatibilidad con rc.5.
- Solo se ha probado en Windows 11; no se ha probado en Windows 10 real ni el control efectivo de navegador con `dsh-browser-cdp`.
- El plugin `dsh-office-tools` está desactivado porque `excel_update` corrompe los estilos numéricos de las celdas; se recomienda `dsh-office-toolkit`, que no soporta PowerPoint.
- Las 67 skills de diseño consumen unos 2.400 tokens adicionales por petición, lo que incrementa el coste y reduce el contexto efectivo disponible.
- La licencia MIT solo cubre scripts, plantillas y documentación propios; los componentes de terceros conservan sus licencias, lo que condiciona la redistribución comercial del paquete completo.
- Los idiomas de la documentación son vietnamita e inglés; no hay soporte oficial en castellano.
- Riesgo de alucinación y sesgos: no evaluables, al depender del modelo externo configurado.

## Enlaces

- Hugging Face: https://huggingface.co/Neeze/DSH-AIO
- Repositorio DeepSeek Harness: https://github.com/deepseek-ai/deepseek-harness
- Documento de seguridad de DeepSeek Harness: https://github.com/deepseek-ai/deepseek-harness/blob/master/SAFETY.md
- Skills de diseño de interfaz: https://github.com/bergside/awesome-design-skills
