# jaceraimi/FWAI_WIn_Sandbox

## Resumen

FWAI Win Sandbox (Flexible Workflow for Automated Imaging) es una herramienta de escritorio para Windows x64 que automatiza la personalización de medios de instalación de Windows. La desarrolla Jace Raimi dentro de la comunidad FWAI y se distribuye bajo licencia GPL-3.0 a través de Hugging Face. No es un modelo de inteligencia artificial: es una utilidad de software que combina un lanzador en C#, interfaces Windows Forms y un backend en Windows PowerShell 5.1.

El problema que resuelve es la preparación manual de imágenes de instalación de Windows: unir varias ediciones (Home, Pro) o varios idiomas en un mismo índice, editar metadatos de WIM, eliminar paquetes Appx aprovisionados en modo offline, generar ISOs para UEFI y/o BIOS/MBR y particionar `install.wim` en segmentos `.swm` de 1, 2 o 3 GB para medios FAT32. Todo ello mediante seis módulos encadenados que delegan en herramientas de sistema como DISM, `wimlib-imagex.exe`, `oscdimg.exe` (Windows ADK) y una build personalizada de Rufus.

Es relevante para administradores de sistemas y técnicos de despliegue que necesitan flujos reproducibles y auditables sin depender de suites propietarias. La versión publicada, v1.2B, es una release de desarrollo y pruebas: algunas funciones de instalación, comprobación de dependencias y desinstalación pueden estar incompletas. El repositorio ocupa unos 0,3 GB e incluye instaladores y copias de versiones anteriores.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (utilidad de escritorio Windows: lanzador C#, WinForms y backend PowerShell 5.1); no es un modelo de IA |
| Parametros totales | No disponible (no es un modelo de IA) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Interfaz y documentación en inglés (etiqueta `language: en`); README traducido al español disponible en el repositorio |
| Licencia | GPL-3.0 |
| Formato de pesos | No disponible; distribución como instalador `Setup.exe` y ejecutables para Windows x64 |

## Arquitectura y entrenamiento

No es un modelo entrenado. La arquitectura del proyecto es una aplicación Windows x64 con tres capas: un lanzador en C#, una capa de interfaz en Windows Forms y un motor de operaciones en Windows PowerShell 5.1. Los módulos delegan las operaciones de imagen en utilidades externas: DISM y comandos de gestión de imágenes de Windows, Robocopy, `wimlib-imagex.exe` para edición de metadatos WIM, `oscdimg.exe` del Windows ADK Deployment Tools para la creación de ISOs y `FWAI-Sandbox-Rufus.exe` para la grabación de USB.

El flujo de trabajo se organiza en seis módulos numerados: importación de ISO (detección de `install.wim`/`install.esd` y enumeración de índices), actualización de metadatos, ordenación y respaldo de índices, eliminación selectiva de bloatware Appx offline mediante perfiles, construcción de ISO y conversión de ISO a USB. Requiere privilegios de administrador para las operaciones que elevan permisos y espacio libre en disco suficiente para imágenes, puntos de montaje, `BUILD`, `OUTPUT` y copias de seguridad. No se documenta ningún proceso de entrenamiento ni ajuste, porque no aplica.

## Capacidades

- Construcción de medios de instalación con una o varias ediciones de Windows (por ejemplo, Home y Pro) en un único índice.
- Organización de imágenes de dos o más idiomas en un flujo multi-índice; la combinación no añade paquetes de idioma a una misma edición de forma automática.
- Edición de nombres y descripciones de imágenes WIM.
- Gestión, reordenación, respaldo y restauración de carpetas de imágenes de trabajo.
- Inspección y eliminación selectiva de paquetes Appx aprovisionados en imágenes offline mediante perfiles.
- Generación de ISOs para UEFI, BIOS/MBR o ambos, cuando existen los archivos de arranque necesarios.
- Partición de `install.wim` en segmentos `.swm` de 1, 2 o 3 GB para medios compatibles con FAT32.
- Preparación de medios USB mediante un ejecutable basado en Rufus incluido en el paquete.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agentes: no es un modelo de lenguaje.

## Casos de uso

- Estandarización de imágenes corporativas: combinar en un solo ISO las ediciones Home y Pro con los idiomas necesarios y guardar copias de los índices antes de modificar metadatos, para que el equipo de despliegue parta siempre de una base reproducible.
- Eliminación de bloatware en imágenes offline: aplicar perfiles de eliminación de paquetes Appx aprovisionados antes de instalar el sistema, reduciendo el número de aplicaciones preinstaladas en el parque de equipos sin tocar cada máquina.
- Despliegue en equipos con arranque UEFI o BIOS/MBR: generar ISOs con ambos esquemas de arranque cuando los archivos de arranque estén presentes, útil en parques mixtos con hardware de distintas generaciones.
- Instalación desde medios FAT32: dividir `install.wim` en segmentos `.swm` de hasta 1 GB para superar el límite de 4 GB por archivo del sistema de archivos FAT32 en memorias USB.
- Soporte técnico y reparación: preparar memorias USB arrancables con Rufus personalizado para reinstalaciones rápidas en campo, verificando previamente el destino porque la escritura borra el contenido de la unidad.
- Flujos de trabajo con Windows Server: procesar imágenes de Windows Server 2016, 2019, 2022 y 2025 junto con ediciones cliente para un único repositorio de medios de instalación del entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU ni VRAM: no es un modelo de IA, sino una utilidad de escritorio que consume CPU, disco y, opcionalmente, una memoria USB.
- Sistema operativo: Windows x64 con Windows PowerShell 5.1 y .NET/WinForms.
- Dependencias externas: DISM y comandos de gestión de imágenes de Windows, Robocopy, Windows ADK Deployment Tools (`oscdimg.exe`), `wimlib-imagex.exe` y `FWAI-Sandbox-Rufus.exe` si se usa el módulo de USB.
- Permisos: privilegios de administrador para las operaciones que requieren elevación.
- Almacenamiento: espacio libre suficiente para imágenes, puntos de montaje, `BUILD`, `OUTPUT` y copias de seguridad; el repositorio de ejemplos ocupa 0,3 GB.
- Memoria USB: necesaria para el módulo ISO a USB; la escritura puede borrar la unidad seleccionada.
- Opciones de despliegue: instalación mediante `Setup.exe` desde la carpeta de releases del repositorio de Hugging Face. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables; las alternativas del mismo ámbito serían herramientas de personalización de imágenes de Windows como NTLite o DISM Tool, sobre las que esta ficha no dispone de datos verificados para comparar.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse como tal ni usarse en tareas de generación, razonamiento o visión.
- El repositorio no incluye imágenes ISO de Windows, claves de producto ni licencias de activación; el usuario debe partir de medios obtenidos legítimamente de Microsoft o de una fuente autorizada.
- La versión v1.2B es una release de desarrollo y pruebas: algunas funciones de instalación, comprobación de dependencias y desinstalación pueden no estar disponibles en todas las builds.
- La licencia GPL-3.0 impone obligaciones de copyleft si se redistribuye o se modifica el software; hay que revisar su compatibilidad con el uso comercial previsto.
- Eliminar componentes o cambiar ajustes de seguridad offline puede afectar la estabilidad, las actualizaciones y la seguridad del sistema resultante; deshabilitar protecciones de seguridad no está recomendado.
- La escritura en USB puede borrar la unidad seleccionada: es necesario verificar el destino antes de continuar.
- La combinación de imágenes en distintos idiomas no añade automáticamente paquetes de idioma a una misma edición.
- El alcance de compatibilidad declarado (Windows 11 22H2-26H2, Windows 10 20H2-22H2, LTSC/LTSB 2016-2024 y Windows Server 2016-2025) es el ámbito de desarrollo del proyecto, no una certificación de Microsoft ni una garantía en todas las builds.
- El procesamiento de imágenes ARM no está validado en esta versión.
- No se dispone de pipeline, número de descargas ni interacciones en el momento de redactar la ficha (0 descargas, 0 likes).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jaceraimi/FWAI_Win_Sandbox
- README en español: https://huggingface.co/jaceraimi/FWAI_Win_Sandbox/blob/main/Readme_ES_.md
- Instaladores: https://huggingface.co/jaceraimi/FWAI_Win_Sandbox/tree/main/FWAI_Sandbox_Installer_Releases
- Versiones anteriores y respaldos: https://huggingface.co/jaceraimi/FWAI_Win_Sandbox/tree/main/FWAI_Sandbox_Version_Backups
- Windows ADK: https://learn.microsoft.com/en-us/windows-hardware/get-started/adk-install
- wimlib: https://wimlib.net/
- Código fuente de Rufus: https://github.com/pbatard/rufus
- Descarga de medios de Windows: https://www.microsoft.com/software-download/
- Apoyo al autor: https://ko-fi.com/jaceraimi
