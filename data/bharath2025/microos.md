# Bharath2025/MicroOS

## Resumen

MicroOS no es un modelo de inteligencia artificial, sino un sistema operativo independiente y arrancable para arquitectura x86_64 de 64 bits, desarrollado por el autor Bharath2025 y publicado en Hugging Face bajo licencia MIT. Su propuesta principal es operar dentro de un presupuesto estricto de 50 MB por imagen ISO, algo que cumple con margen amplio: la edicion grafica ocupa 3,63 MB y la edicion de terminal 12,77 MB. El proyecto se enmarca en el ambito de la docencia y la investigacion en sistemas operativos (osdev), no en el de modelos de lenguaje.

El repositorio incluye dos ediciones arrancables: una edicion grafica con gestor de ventanas propio, compositor software de doble buffer a 60 FPS, barra de tareas multitarea, tienda Snap con interfaz grafica y gestion de red Wi-Fi 6; y una edicion CLI basada en el kernel Linux 6.6 LTS con BusyBox ash, arquitectura de gestor de paquetes APT compatible con Debian Bookworm y ocho juegos de terminal en C. Tambien se distribuye una imagen de disco virtual (VDI) preconfigurada para VirtualBox de 5,24 MB.

El proyecto es relevante como ejemplo de ingenieria de sistemas minimalista y como material academico: el repositorio incluye un registro de laboratorio de 118 paginas y varios informes de investigacion sobre analisis de estados seguros, inyeccion de fallos en el algoritmo del banquero e instrumentacion del kernel Linux via `/proc`. No obstante, la ficha se redacta siguiendo la estructura solicitada, indicando explicitamente los campos que no aplican o no estan disponibles por tratarse de un sistema operativo y no de un modelo de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (sistema operativo x86_64; edicion CLI sobre kernel Linux 6.6 LTS) |
| Parametros totales | No disponible (no es un modelo de IA) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (artefactos distribuidos como ISO y VDI) |

Datos adicionales del proyecto:

| Parametro | Valor |
|---|---|
| Edicion grafica (ISO) | 3,63 MB (3.638.272 bytes) |
| Edicion grafica (VDI) | 5,24 MB (5.242.880 bytes) |
| Edicion terminal CLI (ISO) | 12,77 MB (12.769.280 bytes) |
| Presupuesto maximo declarado | 50 MB (50.000.000 bytes) |
| Arquitectura de CPU | x86_64, 64 bits |
| Kernel (edicion CLI) | Linux 6.6 LTS con BusyBox ash |
| Gestion de paquetes | APT (dpkg, `.deb`) y Snap (`.snap`) |
| Tamano del repositorio en Hugging Face | 0,0 GB |
| Descargas y likes | 0 descargas, 0 likes |
| Fecha de creacion | 22 de noviembre de 2026 |
| Ultima actualizacion | 24 de noviembre de 2026 |

## Arquitectura y entrenamiento

No aplica en el sentido habitual de un modelo de IA: MicroOS no tiene pesos, no se entrena con datos y no dispone de una arquitectura de red neuronal. Su arquitectura es la de un sistema operativo completo. La edicion grafica implementa un gestor de ventanas nativo con compositor software de doble buffer que evita tearing a 60 FPS, botones de maximizar y restaurar en todas las ventanas, atajo F11 para modo pantalla completa (area de trabajo de 800x568 sobre la barra de tareas) y una barra de tareas multitarea con menu de inicio, panel de telemetria en tiempo real, descubrimiento de hardware y gestion de red Wi-Fi 6.

La edicion CLI se apoya en el kernel Linux 6.6 LTS con shell BusyBox ash y una arquitectura de gestor de paquetes APT compatible con Debian Bookworm glibc, junto con sondeo nativo de hardware y ocho juegos de arcade de terminal escritos en C. El ecosistema de paquetes es dual: dpkg para `.deb` y Snap para `.snap`, con una tienda Snap grafica con pestanas por categoria (Featured, Development, Productivity, Games & Media, Utilities), catalogo que incluye VS Code, Firefox, Spotify, VLC, Docker CE, Blender, Postman, Telegram, Discord, htop, OBS Studio y GNOME Calculator, insignias de confinamiento (`classic` frente a `strict`) y barra de progreso de instalacion con simulacion de montaje loop de squashfs. La CLI de Snapcraft cubre `snap list`, `snap find`, `snap install [--classic]`, `snap remove`, `snap info`, `snap refresh` y `snap version`.

El control de entrada es dual: navegacion con raton PS/2 mediante interrupciones del puerto auxiliar (STI) y navegacion completa por teclado como alternativa (F1 como atajo de clic). El terminal incluye un conjunto amplio de comandos (`whoami`, `user`, `id`, `uname -a`, `hostname`, `pwd`, `cd`, `ls -la`, `cat`, `date`, `uptime`, `free`, `df`, `ps`, `top`, `sysinfo`, `hardware`, `disks`, `wifi`, `ping`, `apt`, `snap`, `snap-store`, `neofetch`, `clear`, `help`, `history`) y un prompt autenticado `bharath@microos:~$`. No se dispone de informacion sobre procesos de entrenamiento, datasets ni tecnicas de optimizacion tipo RLHF o DPO, por no ser aplicables.

## Capacidades

- Arranque nativo en hardware x86_64 de 64 bits (bare-metal) y en VirtualBox mediante imagen VDI preconfigurada.
- Edicion grafica con gestor de ventanas, compositor de doble buffer a 60 FPS, maximizar/restaurar y pantalla completa con F11.
- Barra de tareas multitarea con menu de inicio, panel de telemetria en tiempo real y descubrimiento de hardware.
- Gestion de red Wi-Fi 6 con deteccion de hardware inalambrico del host (Realtek RTL8852BE) y de SSID circundantes, con interfaz grafica y por CLI.
- Terminal bash con identidad de usuario autenticada y suite de comandos de diagnostico y sistema.
- Doble gestion de paquetes: APT/dpkg (`.deb`) y Snap (`.snap`), con tienda grafica y CLI de Snapcraft.
- Ocho juegos de arcade de terminal en C: `snake`, `tetris`, `pong`, `mines`, `2048`, `guess`, `tictactoe` y `spaceinvaders`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes, por no ser un modelo de IA.

## Casos de uso

- Docencia de sistemas operativos: el proyecto sirve como material practico para asignaturas de osdev, con un registro de laboratorio de 118 paginas y experimentos documentados; es adecuado porque el codigo y las imagenes arrancables permiten reproducir practicas de gestion de procesos, memoria y concurrencia.
- Entornos virtualizados ligeros en VirtualBox: la imagen VDI de 5,24 MB permite desplegar una maquina con escritorio funcional en cuestion de segundos, adecuada para laboratorios con recursos limitados o pruebas rapidas de software.
- Demostracion de ingenieria minimalista: la restriccion de 50 MB y el cumplimiento con 3,63 MB en la edicion grafica lo convierten en un caso de estudio sobre optimizacion de tamano en imagenes de sistema.
- Pruebas de gestion de paquetes: la combinacion de APT y Snap con tienda grafica y CLI permite experimentar con flujos de instalacion, confinamiento `classic`/`strict` y simulacion de montaje squashfs sin depender de una distribucion completa.
- Analisis de red inalambrica: la deteccion de hardware Wi-Fi 6 y de SSID circundantes con interfaz grafica y CLI es util en practicas de sondeo de red y gestion de conexiones.
- Formacion en concurrencia y depuracion: los informes incluidos sobre inyeccion de fallos en el algoritmo del banquero y correccion de carreras de concurrencia sirven como ejercicios guiados de depuracion de sistemas.
- Entretenimiento y demostracion en terminal: los ocho juegos en C permiten mostrar capacidades de entrada/salida y control de teclado en un entorno minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es la renderizacion del compositor software a 60 FPS en la edicion grafica, sin cifras comparativas frente a otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no es un modelo de IA).
- GPU recomendadas: no aplica; el sistema usa renderizado por software.
- Compatibilidad con GPU de consumo: no aplica.
- CPU: x86_64 de 64 bits; arranque bare-metal o en VirtualBox.
- Memoria y disco: no disponibles en la informacion proporcionada; las imagenes ocupan 3,63 MB (ISO GUI), 5,24 MB (VDI) y 12,77 MB (ISO CLI).
- Opciones de despliegue: arranque directo desde ISO en hardware x86_64 o en VirtualBox mediante la imagen VDI.
- Latencia y throughput: no disponibles; se declara renderizado a 60 FPS en el compositor grafico.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de sistemas operativos comparables ni de modelos de IA equivalentes; MicroOS no pertenece a la categoria de modelos de lenguaje, por lo que una comparativa con MMLU, HumanEval o GSM8K no resulta aplicable.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no ejecuta codigo de usuario como un LLM y no soporta tool calling ni agentes. Cualquier evaluacion como modelo de lenguaje carece de sentido.
- Sesgos conocidos: no disponibles; no hay datos de evaluacion de sesgo por no tratarse de un modelo entrenado.
- Riesgo de alucinacion: no aplica.
- Limitaciones de contexto o idioma: no disponibles; la informacion no detalla idiomas de interfaz ni localizacion.
- Restricciones de licencia: licencia MIT, permisiva y compatible con uso comercial, con obligacion de incluir el aviso de copyright y la licencia.
- Caveats para produccion: el proyecto tiene 0 descargas y 0 likes en Hugging Face, un tamano de repositorio de 0,0 GB y fechas de creacion y actualizacion muy recientes (noviembre de 2026); no hay evidencia de uso en produccion ni de auditoria de seguridad. La deteccion de Wi-Fi y la simulacion de montaje squashfs se describen como funcionalidades del proyecto, pero no se aportan pruebas de estabilidad fuera del entorno del autor.
- El contenido de la model card incluye afirmaciones sobre hardware y SSID concretos del entorno del autor; no deben interpretarse como capacidades garantizadas en otros equipos.
- No se dispone de informacion sobre soporte de hardware fuera de x86_64, ni sobre actualizaciones de seguridad del kernel o de los paquetes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bharath2025/MicroOS
- ISO de la edicion grafica: https://huggingface.co/Bharath2025/MicroOS/resolve/main/release/microos-gui.iso
- Disco virtual VDI para VirtualBox: https://huggingface.co/Bharath2025/MicroOS/resolve/main/release/microos-gui.vdi
- ISO de la edicion terminal CLI: https://huggingface.co/Bharath2025/MicroOS/resolve/main/release/microos.iso
- Directorio de entregas academicas: https://huggingface.co/Bharath2025/MicroOS/tree/main/submissions
- Registro de laboratorio de sistemas operativos (PDF, 118 paginas): https://huggingface.co/Bharath2025/MicroOS/blob/main/submissions/OS_Lab_Record_T_Bharath_(1).pdf
- Informe CA-2 de investigacion de rendimiento (PDF): https://huggingface.co/Bharath2025/MicroOS/blob/main/submissions/performance_ivestigation_(1).pdf
- Informe CA-3 de diseno y depuracion (PDF): https://huggingface.co/Bharath2025/MicroOS/blob/main/submissions/design_and_debugging_(1).pdf
- Informe CA-5 de ingenieria de sistemas Linux (PDF): https://huggingface.co/Bharath2025/MicroOS/blob/main/submissions/Bharath_269_linux_(1).pdf
