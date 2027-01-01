# jaceraimi/FWAI_Win_Sandbox

## Resumen

FWAI Win Sandbox no es un modelo de inteligencia artificial, sino una herramienta de escritorio para Windows x64 destinada a la personalizacion de medios de instalacion de Windows. La desarrolla Jace Raimi dentro de la comunidad FWAI y se distribuye bajo licencia GPL-3.0, con la version v1.2B marcada como desarrollo y pruebas. El repositorio de Hugging Face ocupa 0,3 GB y contiene el instalador, releases y copias de versiones anteriores.

La aplicacion combina un lanzador en C#, interfaces Windows Forms y un backend en Windows PowerShell 5.1. Permite importar imagenes WIM/ESD, editar metadatos con `wimlib-imagex.exe`, reordenar y respaldar indices, eliminar paquetes Appx provisionados en modo offline, generar ISOs con `oscdimg.exe` y preparar medios USB arrancables mediante un ejecutable basado en Rufus.

Su relevancia es practica para tecnicos y administradores de sistemas que necesitan construir medios de instalacion multi-edicion o multi-idioma sin herramientas de pago. No incluye imagenes ISO de Windows, claves de producto ni licencias de activacion: el usuario debe aportar sus propias fuentes obtenidas legalmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; aplicacion C# con WinForms y backend PowerShell 5.1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (etiqueta `en` en la model card); existe un README en espanol |
| Licencia | GPL-3.0 |
| Formato de pesos | no disponible (distribucion como instalador `Setup.exe` y archivos de release) |

## Arquitectura y entrenamiento

No aplica: el proyecto es una utilidad de sistema operativo, no un modelo entrenado. La arquitectura del software es una aplicacion de escritorio Windows x64 compuesta por un lanzador en C#, interfaces WinForms y scripts de PowerShell 5.1. Se apoya en herramientas externas del sistema: DISM, comandos de gestion de imagenes de Windows, Robocopy, `oscdimg.exe` (Windows ADK Deployment Tools), `wimlib-imagex.exe` (wimlib) y `FWAI-Sandbox-Rufus.exe` para el modulo de escritura USB.

El flujo de trabajo se organiza en seis modulos: importacion de ISO (`install.wim`/`install.esd`), actualizacion de metadatos WIM, gestion del orden de indices, eliminacion selectiva de paquetes Appx provisionados offline, construccion de ISO para UEFI, BIOS/MBR o ambos, y preparacion de USB arrancable. Tambien permite dividir `install.wim` en segmentos `.swm` de 1, 2 o 3 GB para compatibilidad con FAT32. No hay datos de entrenamiento, RLHF ni tecnicas de decodificacion porque no procede.

## Capacidades

- Construccion de medios de instalacion con una o varias ediciones de Windows (por ejemplo, Home y Pro).
- Organizacion de imagenes de dos o mas idiomas en un flujo de instalacion multi-index. La model card advierte que combinar imagenes en distintos idiomas no anade automaticamente paquetes de idioma a una misma edicion.
- Edicion de nombres y descripciones de imagenes WIM.
- Gestion, reordenacion, respaldo y restauracion de carpetas de imagenes de trabajo.
- Inspeccion y eliminacion selectiva de paquetes Appx provisionados en imagenes offline mediante perfiles.
- Generacion de ISOs UEFI, BIOS/MBR o mixtas cuando existen los archivos de arranque necesarios.
- Division de `install.wim` en segmentos `.swm` de 1, 2 o 3 GB para medios FAT32.
- Preparacion de medios USB con un ejecutable personalizado basado en Rufus, si se incluye.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agentes, al no ser un modelo de IA.

## Casos de uso

- Estandarizacion de medios de instalacion en departamentos de TI: un tecnico puede importar una ISO oficial de Windows 11 y construir una imagen con las ediciones Home y Pro en un unico medio, reduciendo el numero de llaves USB necesarias en despliegues masivos.
- Creacion de medios multi-idioma para organizaciones internacionales: el flujo multi-index permite reunir imagenes de dos o mas idiomas en una sola ISO, util para soporte en paises con varios idiomas oficiales.
- Reduccion de software preinstalado en imagenes corporativas: el modulo de eliminacion de bloatware inspecciona y retira selectivamente paquetes Appx provisionados offline, lo que permite aligerar la imagen antes de distribuirla.
- Adaptacion de imagenes para equipos con arranque UEFI o BIOS/MBR: el modulo de construccion de ISO permite generar medios para ambos esquemas de arranque segun los archivos disponibles en la fuente.
- Creacion de medios FAT32 para equipos con restricciones de firmware: la division de `install.wim` en `.swm` de 1, 2 o 3 GB permite sortear el limite de 4 GB por archivo de FAT32.
- Preparacion de USB de instalacion en campo: el modulo ISO to USB lanza un ejecutable basado en Rufus para crear medios arrancables, util para tecnicos que despliegan sistemas en ubicaciones sin acceso a herramientas adicionales.
- Gestion de versiones de imagenes de trabajo: las funciones de respaldo, restauracion y reordenacion de indices facilitan mantener variantes de imagen por departamento o por version de Windows.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de IA, no aplican metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el software no requiere GPU.
- GPU recomendadas: no aplica.
- Cabe en GPU consumer: no aplica.
- Requisitos de sistema: Windows x64, Windows PowerShell 5.1, .NET/WinForms, DISM, comandos de gestion de imagenes de Windows y Robocopy.
- Privilegios: se requieren permisos de administrador para las operaciones que necesitan elevacion.
- Dependencias externas: Windows ADK Deployment Tools (`oscdimg.exe`), `wimlib-imagex.exe` y `FWAI-Sandbox-Rufus.exe` para el modulo USB.
- Almacenamiento: espacio libre suficiente para imagenes, puntos de montaje, carpetas BUILD, OUTPUT y copias de seguridad.
- Opciones de despliegue: instalacion mediante `Setup.exe` desde el repositorio de releases; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado alternativas comparables en la informacion de la busqueda.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, codigo ni realiza tareas de razonamiento. Cualquier expectativa en ese sentido es erronea.
- La version v1.2B es una release de desarrollo y pruebas; algunas funciones de instalacion, comprobacion de dependencias y desinstalacion pueden estar incompletas.
- No incluye imagenes ISO de Windows, claves de producto ni licencias de activacion; el usuario debe aportar fuentes obtenidas legalmente.
- El procesamiento de imagenes ARM no esta validado en esta release.
- La compatibilidad declarada (Windows 11 22H2 a 26H2, Windows 10 20H2 a 22H2, Enterprise LTSC/LTSB y Windows Server 2016 a 2025) es el ambito de desarrollo declarado por el proyecto, no una certificacion de Microsoft ni una garantia para todas las builds.
- Eliminar componentes o modificar ajustes de seguridad offline puede afectar a la estabilidad, las actualizaciones y la seguridad; la documentacion desaconseja deshabilitar protecciones de seguridad.
- La escritura en USB puede borrar la unidad seleccionada; es necesario verificar el destino antes de continuar.
- Algunas funciones requieren privilegios de administrador y scripts de PowerShell; la politica documentada solicita permiso antes de establecer `RemoteSigned` en `CurrentUser`.
- Licencia GPL-3.0: el uso comercial esta permitido, pero la redistribucion de versiones modificadas debe cumplir las obligaciones de copyleft de la GPL.
- Conviene conservar las imagenes originales y copias de seguridad, y probar los medios generados antes de desplegarlos.

## Enlaces

- Hugging Face: https://huggingface.co/jaceraimi/FWAI_Win_Sandbox
- Releases del instalador: https://huggingface.co/jaceraimi/FWAI_Win_Sandbox/tree/main/FWAI_Sandbox_Installer_Releases
- Versiones anteriores y copias de seguridad: https://huggingface.co/jaceraimi/FWAI_Win_Sandbox/tree/main/FWAI_Sandbox_Version_Backups
- README en espanol: https://huggingface.co/jaceraimi/FWAI_Win_Sandbox/blob/main/Readme_ES_.md
- Apoyo al autor (Ko-fi): https://ko-fi.com/jaceraimi
- Windows ADK: https://learn.microsoft.com/en-us/windows-hardware/get-started/adk-install
- wimlib: https://wimlib.net/
- Rufus (codigo fuente): https://github.com/pbatard/rufus
- Descarga de medios de Windows: https://www.microsoft.com/software-download/
