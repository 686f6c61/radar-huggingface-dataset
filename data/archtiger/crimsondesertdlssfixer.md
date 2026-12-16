# Archtiger/CrimsonDesertDlssFixer

## Resumen

CrimsonDesertDlssFixer no es un modelo de inteligencia artificial, sino una utilidad de escritorio para Windows x64 publicada en Hugging Face bajo el identificador `Archtiger/CrimsonDesertDlssFixer`. Su proposito es diagnosticar y reparar problemas de DLSS, Frame Generation, Multi-Frame Generation (MFG), comportamiento invertido del FG y parpadeos de pantalla en el videojuego Crimson Desert de Pearl Abyss, especialmente cuando una reinstalacion limpia en Steam no resuelve el fallo tras usar RHI (`RankFTW/RHI`), mods de override de DLSS/MFG o ajustes globales de la aplicacion de NVIDIA.

La herramienta actua sobre perfiles DRS del controlador NVIDIA (mediante `nvapi64.dll`, NVAPI v2 e inspeccion directa de `nvdrsdb0/1.bin`), ficheros XML de configuracion en `%LOCALAPPDATA%\Pearl Abyss\CD\`, el directorio `bin64` del juego (cuarentena de DLLs proxy de mods) y caches de RHI y shaders. Incluye copia de seguridad con marca de tiempo y rollback completo mediante `Restore Last Backup` o el flag `--restore`.

Su relevancia es acotada: se distribuye como ejecutable independiente de 61,93 MB sin requerir .NET, con licencia MIT, y resulta util para usuarios afectados por conflictos entre Streamline, Smooth Motion, RTX HDR y hooks de mods. No debe evaluarse como modelo generativo: no tiene parametros, contexto, idiomas ni pesos en el sentido habitual de una ficha de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (utilidad nativa de Windows x64; no es un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica; se distribuye como ejecutable `.exe` (61,93 MB) y codigo fuente compilable con .NET 10 SDK |

Datos adicionales del repositorio: tamano de 0,1 GB, 0 descargas, 0 likes, creado el 2026-11-22 y actualizado el 2026-11-28. Pipeline no disponible. SHA-256 del ejecutable: `C7246827835DD9090A04CA7FFA5BBBE38D996FE4DB7A6DE452F41940407ACCBD`.

## Arquitectura y entrenamiento

No aplica en el sentido de un modelo de IA: no hay arquitectura transformer, MoE ni SSM, ni datos de entrenamiento, RLHF o DPO. Tecnicamente, la utilidad es un programa .NET para Windows x64 que combina varias tecnicas de inspeccion y reparacion del entorno grafico:

- Acceso a los perfiles DRS de NVIDIA a traves de `nvapi64.dll`, NVAPI v2 e inspeccion directa de los ficheros `nvdrsdb0.bin` y `nvdrsdb1.bin`, con borrado de ajustes mediante `NvAPI_DRS_DeleteProfileSetting`.
- Analisis y validacion de XML de configuracion de Pearl Abyss, deteccion de bloqueos de solo lectura, XML malformado y cadenas no nativas de DLSS 5 u OptiScaler.
- Cuarentena (movimiento, no borrado permanente) de DLLs proxy y carpetas de respaldo en `bin64`, y verificacion de firma Authenticode de las nueve DLLs oficiales `nvngx_dlss*` y `sl.*`.
- Limpieza de entradas obsoletas en `dlss_trusted_paths.json`, `game_library.json` y `settings.json` bajo `%LOCALAPPDATA%\RHI`.
- Analisis del log `Launcher_*.log` para detectar desajustes de version de Streamline y errores `proxyBuffer is NULL`, con limpieza opcional de cache de shaders de las ultimas 72 horas.

Toda modificacion queda registrada en `backup_manifest.json` dentro de `%LOCALAPPDATA%\CrimsonDesertDlssFixer\Backups\backup_<timestamp>\`.

## Capacidades

- Diagnostico de solo lectura mediante `--scan` y salida estructurada con `--scan --json`.
- Reparacion automatica con `--fix`, aplicando copia de seguridad previa.
- Restauracion del ultimo backup con `--restore` o desde la interfaz.
- Eliminacion de overrides obsoletos o forzados de DLSS, DLSS-RR, DLSS-FG, MFG y Streamline en los perfiles DRS (claves como `0x10E41E06`, `0x10308298`, `0x104D6667`, `0x10AFB768`, `0x10BD9423`, `0x10E41E01-03`, `0x10E41DF*`).
- Desactivacion explicita, solo en el perfil de Crimson Desert, de NVIDIA Smooth Motion (`0xB0D384C0`), Low Latency override (`0x0005F543`), RTX HDR (`0x00DD48FB`), preset global de modelo DLSS (`0x00634291`), RTX Dynamic Vibrance / DeepDVC (`0x00980880`), Driver Sharpening (`0x00598928`), Transparency Supersampling (`0x10D48A85`) y Forced V-Sync (`0x00A879CF`), preservando los ajustes globales para otros juegos.
- Deteccion de problemas en configuraciones XML de Pearl Abyss sin tocar las ranuras de guardado (`CD\save\<steamid>\slot*`).
- Cuarentena de DLLs de mods (RHI, DLSS 5, Neural Rendering, MFG unlocker, OptiScaler, ReShade, RenoDX) y verificacion de DLLs oficiales firmadas por NVIDIA.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues.

## Casos de uso

- Reparacion de DLSS y Frame Generation tras reinstalacion limpia en Steam: el perfil DRS del controlador NVIDIA, los overrides globales de Streamline y las caches de RHI no se reinician con la reinstalacion del juego; la herramienta detecta y borra esos restos.
- Correccion del comportamiento invertido de Frame Generation/MFG: cuando Smooth Motion global (`0xB0D384C0`) colisiona con el hook de swapchain de `sl.dlss_g.dll` y provoca `slHookGetBuffer: proxyBuffer is NULL`, la herramienta desactiva Smooth Motion en el perfil del juego.
- Eliminacion de parpadeos y pulsos de iluminacion: desactiva en el perfil de Crimson Desert los overrides globales de RTX HDR, DeepDVC, Driver Sharpening, preset DLSS y V-Sync forzado que interfieren con el HDR nativo del juego.
- Resolucion de errores masivos de Streamline (`kBufferTypeDepth`, `kBufferTypeMotionVectors`): elimina el override global `Enable Streamline override` (`0x10E41E06 = 1`) que inyecta DLLs OTA incompatibles sobre `bin64\sl.*.dll`.
- Limpieza de mods residuales en `bin64`: pone en cuarentena `dxgi.dll`, `version.dll`, `winmm.dll`, `nvngx_dlssnr.dll`, `*.addon64` y carpetas `_BACKUPNV` dejadas por RHI u otros mods, sin borrarlas definitivamente.
- Integracion en flujos de soporte tecnico: `--scan --json` permite generar informes de diagnostico automatizados para adjuntar en tickets, y `--fix` aplica la reparacion con backup verificable.
- Recuperacion tras pruebas fallidas: `--restore` revierte todos los cambios DRS, XML, JSON de RHI y ficheros en cuarentena a partir del manifiesto de backup.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Sistema operativo: Windows x64.
- Requisitos de ejecucion: ninguno adicional para el ejecutable independiente (no requiere instalacion de .NET).
- Compilacion desde codigo fuente: .NET 10 SDK en Windows x64 (`dotnet build -c Release`).
- VRAM: no aplica; la utilidad no ejecuta inferencia.
- GPU: no requiere GPU propia, aunque su funcion depende de un controlador NVIDIA instalado con perfiles DRS y de las DLLs de Streamline/DLSS del juego.
- Almacenamiento: ejecutable de 61,93 MB; los backups se almacenan en `%LOCALAPPDATA%\CrimsonDesertDlssFixer\Backups\`.
- Despliegue: ejecucion directa del `.exe` o uso por linea de comandos (`--scan`, `--scan --json`, `--fix`, `--restore`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada utilidades comparables de la misma categoria (reparacion de DLSS/MFG/Streamline para Crimson Desert).

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse ni desplegarse como tal.
- El ejecutable es de codigo abierto pero no esta firmado, por lo que Windows SmartScreen puede mostrar una advertencia; el autor indica comprobar el SHA-256 o compilar desde fuente.
- Requiere cerrar Crimson Desert y RHI antes de aplicar cambios.
- La herramienta modifica perfiles del controlador NVIDIA y ficheros de configuracion del juego; aunque crea backup y permite rollback, un fallo durante el proceso podria dejar el entorno en estado inconsistente.
- Las claves DRS y los identificadores de override son especificos de versiones concretas de controlador y juego; cambios futuros podrian invalidar parte de las reparaciones.
- La limpieza de cache de shaders se limita a las ultimas 72 horas, pero sigue siendo una operacion con impacto en el primer arranque de otros juegos si comparten cache.
- No toca las ranuras de guardado, pero si ficheros XML de configuracion de Pearl Abyss; conviene revisar el manifiesto de backup.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- No se dispone de datos de idiomas soportados en la interfaz ni de resultados de pruebas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Archtiger/CrimsonDesertDlssFixer
- Descarga directa del ejecutable: https://huggingface.co/Archtiger/CrimsonDesertDlssFixer/resolve/main/CrimsonDesertDlssFixer.exe
- GitHub (mirror y releases): https://github.com/CosmicFungi/CrimsonDesertDlssFixer
- .NET SDK: https://dotnet.microsoft.com/
