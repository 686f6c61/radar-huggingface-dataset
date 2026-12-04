# blastforce/arctic

## Resumen

Project Arctic no es un modelo de inteligencia artificial, sino una distribucion de sistema operativo hibrido publicado en Hugging Face bajo el identificador `blastforce/arctic`. El repositorio contiene una imagen ISO de aproximadamente 2,6 GB (`arctic.iso`) que combina un nucleo Linux 7.2.6 como capa de controladores de hardware con un entorno NT nativo para ejecutar aplicaciones de Windows sin `wineserver`. El autor del repositorio es el usuario `blastforce`, aunque la model card remite al proyecto alojado en GitHub bajo la cuenta `77450danik`.

El objetivo declarado del proyecto es ofrecer un escritorio que "se ve y funciona como Windows 11" listo para usar, con controladores de Intel, AMD y NVIDIA, Google Chrome, PowerShell 7, Git, WSL y soporte de juegos mediante DXVK y vkd3d-proton. Tecnicamente, las APIs del nucleo NT (`ntos`, `win32k`, `ntimage`, `ntsync`) se ejecutan dentro del propio kernel del sistema, y el compositor `dwm.exe` usa Vulkan sobre DRM/KMS directamente, sin X11 ni Wayland.

Es relevante ahora por su enfoque poco habitual: en lugar de emular la API Win32 en espacio de usuario como hace Wine, integra el ejecutivo NT en el kernel y monta un unico volumen NTFS `C:` con un registro unificado. La build disponible es "Arctic dev" del 26 de noviembre de 2026, en estado pre-alpha y como Live ISO no persistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema operativo hibrido: kernel Linux 7.2.6 + ejecutivo NT (`ntos`, `win32k`, `ntimage`, `ntsync`) en kernel; compositor Vulkan sobre DRM/KMS |
| Parametros totales | no disponible (no es un modelo de IA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | LGPL-2.1+ / GPL-2.0 para codigo original; binarios de terceros incluidos en las imagenes |
| Formato de pesos | no aplica; artefactos: `arctic.iso` (ISO 9660, ~2,46 GiB) y `arctic-usb.img.xz` (Live USB persistente) |

## Arquitectura y entrenamiento

No hay entrenamiento ni modelo neuronal. La arquitectura del sistema se divide en dos capas: por un lado, el kernel Linux 7.2.6 actua como capa de abstraccion de hardware y controladores (Wi-Fi via `iwd`, audio ALSA/WASAPI, drivers de GPU de Intel, AMD y NVIDIA). Por otro, el ejecutivo NT corre dentro del propio kernel del sistema, incluyendo `ntos` (servicios ejecutivos), `win32k` (subsistema grafico y de ventanas), `ntimage` (mapeo de secciones PE compartidas) y `ntsync` (primitivas de sincronizacion).

El compositor `dwm.exe` es nativo PE y renderiza con Vulkan sobre DRM/KMS, sin servidor grafico X11 ni Wayland; los juegos a pantalla completa usan escaneo directo KMS. El sistema de ficheros presenta un unico volumen NTFS `C:` con una `dcache` insensible a mayusculas implementada en el kernel, y un unico registro de Windows. No se documenta en la informacion disponible el proceso de parcheo de ReactOS ni el detalle de las modificaciones al kernel, mas alla de la mencion a "kernel/runtime/ReactOS patches" en la seccion de licencias.

## Capacidades

- Ejecucion nativa de aplicaciones Windows en formato PE sin `wineserver`, mediante APIs NT integradas en el kernel.
- Composicion grafica con Vulkan sobre DRM/KMS a traves de un `dwm.exe` nativo PE.
- Soporte de juegos mediante DXVK y vkd3d-proton, con escaneo directo KMS en pantalla completa.
- Controladores integrados para GPU Intel, AMD y NVIDIA, Wi-Fi (`iwd`) y audio (ALSA/WASAPI).
- Volumen unificado NTFS `C:` con `dcache` insensible a mayusculas en kernel y registro unico.
- Software preinstalado: Google Chrome, PowerShell 7, Git y contenedores WSL.
- Arranque en QEMU con KVM y en Windows con WHPX mediante `tools/vm-test.py`.
- Consumo de memoria bajo: ~0,8 GB de RAM tras el arranque en QEMU con una VM de 6 GB.

## Casos de uso

- Evaluacion de sistemas operativos hibridos: investigadores pueden arrancar la ISO en QEMU (`qemu-system-x86_64 -m 6G -smp 4 -cpu host -enable-kvm -cdrom arctic.iso -boot d`) para estudiar la integracion del ejecutivo NT en el kernel Linux sin modificar hardware.
- Pruebas de compatibilidad de aplicaciones Windows: el entorno NT nativo permite validar binarios PE y APIs `ntos`/`win32k` en un contexto distinto de Wine, util para desarrolladores que necesitan reproducir comportamiento de bajo nivel.
- Desarrollo y depuracion de drivers: al ejecutarse `ntos` y `win32k` dentro del kernel, el sistema sirve como banco de pruebas para parches de kernel y runtime sobre ReactOS.
- Gaming en Linux con capa de traduccion: DXVK y vkd3d-proton con escaneo directo KMS permiten probar juegos de Windows en un escritorio sin X11 ni Wayland.
- Estaciones de trabajo con WSL y PowerShell 7: la imagen incluye contenedores WSL, Git y PowerShell 7, adecuada para entornos de desarrollo mixtos Windows/Linux.
- Formacion y demos: al ser una Live ISO no persistente de ~2,46 GiB, se puede distribuir en medio optico o VM para demostraciones sin instalacion.
- Auditoria de seguridad de un escritorio Windows-like: el codigo original esta bajo LGPL-2.1+/GPL-2.0, lo que permite revisar la implementacion del subsistema grafico y del ejecutivo NT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no es un modelo de IA).
- RAM: ~0,8 GB en uso tras el arranque en QEMU con una VM de 6 GB; se recomienda al menos 6 GB para la VM de prueba.
- CPU: x86-64 con virtualizacion (KVM en Linux, WHPX en Windows) para ejecucion en VM.
- GPU: controladores integrados para Intel, AMD y NVIDIA; el compositor requiere Vulkan y DRM/KMS.
- Almacenamiento: la ISO ocupa ~2,46 GiB (`2641315840` bytes); la Live USB persistente se distribuye como `arctic-usb.img.xz`.
- Opciones de despliegue: arranque desde medio optico, VM QEMU/KVM, VM con WHPX en Windows o Live USB persistente desde GitHub Releases.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Enfoque de compatibilidad Windows | Base | Licencia | Estado |
|---|---|---|---|---|
| Project Arctic | Ejecutivo NT (`ntos`, `win32k`) en kernel, sin `wineserver` | Linux 7.2.6 + NT | LGPL-2.1+ / GPL-2.0 | Pre-alpha (build 2026-11-26) |
| Wine | Reimplementacion de API Win32 en espacio de usuario | Sin kernel propio | LGPL-2.1 | Estable, ampliamente usado |
| ReactOS | Reimplementacion de NT en espacio de usuario y kernel propio | NT-like desde cero | GPL-2.0 / LGPL | Alpha |
| Windows 11 | NT nativo propietario | NT | Propietaria | Produccion |

## Limitaciones y advertencias

- Estado pre-alpha: la build es "Arctic dev" (2026-11-26) y la ISO es no persistente; para persistencia hay que usar `arctic-usb.img.xz`.
- No es un modelo de IA: no genera texto, codigo ni ofrece tool calling; cualquier expectativa en ese sentido es un error de clasificacion del repositorio.
- La licencia LGPL-2.1+/GPL-2.0 cubre solo el codigo original; las imagenes preconstruidas incluyen redistribuibles de terceros y drivers de fabricante (NVIDIA userspace, firmware, Google Chrome) sujetos a sus propias licencias, segun `THIRD_PARTY_NOTICES.md`.
- Dependencia de Vulkan y DRM/KMS: sin X11 ni Wayland, el soporte grafico queda ligado a los drivers de GPU y al compositor `dwm.exe` nativo.
- No hay datos publicados de benchmarks, latencia ni compatibilidad exhaustiva de aplicaciones; el uso en produccion no esta respaldado por la documentacion disponible.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de inestabilidad por la integracion de APIs NT en kernel y por los parches a ReactOS y al kernel Linux, sin proceso de validacion documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/blastforce/arctic
- Sitio web del proyecto: https://77450danik.github.io/project-arctic/
- Codigo fuente y documentacion: https://github.com/77450danik/project-arctic
- Releases y Live USB: https://github.com/77450danik/project-arctic/releases
- Script de prueba en VM: https://github.com/77450danik/project-arctic/blob/main/tools/vm-test.py
- Avisos de terceros: https://github.com/77450danik/project-arctic/blob/main/THIRD_PARTY_NOTICES.md
