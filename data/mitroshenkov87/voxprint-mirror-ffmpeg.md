# Mitroshenkov87/voxprint-mirror-ffmpeg

## Resumen

Este repositorio no contiene un modelo de inteligencia artificial, sino un espejo (mirror) de una compilación binaria de FFmpeg para Windows. Concretamente, aloja el archivo `ffmpeg-n8.1.4-4-g49be4137df-win64-lgpl-shared-8.1.zip`, una build de la rama de release 8.1 de FFmpeg generada por el proyecto BtbN/FFmpeg-Builds y publicada el 6 de diciembre de 2026. El autor lo mantiene como dependencia fija del programa VOXPrint AI Audiobook Builder, que lo descarga bajo demanda a través de un gestor (MDL) para exportar audiolibros a MP3, FLAC y M4B.

El interés de esta ficha no está en capacidades cognitivas —no las tiene—, sino en documentar la trazabilidad de la dependencia: hash SHA-256 del artefacto, origen exacto del binario, variante de licencia y limitaciones de la build. Es relevante para cualquiera que audite la cadena de suministro de VOXPrint o que necesite replicar el entorno de exportación de audio en Windows.

Al tratarse de un binario y no de un modelo, la mayoría de los campos de una ficha de modelo (parámetros, contexto, cuantización, benchmarks) no aplican y se marcan como no disponibles. El repositorio ocupa 0,1 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un binario de FFmpeg) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | LGPL v3 o posterior (variante `lgpl`, sin componentes GPL ni no libres) |
| Formato de pesos | no disponible (artefacto: ZIP con binarios `ffmpeg.exe` y librerías compartidas) |

Datos adicionales del artefacto:

| Parámetro | Valor |
|---|---|
| Nombre del archivo | `ffmpeg-n8.1.4-4-g49be4137df-win64-lgpl-shared-8.1.zip` |
| SHA-256 | `ad928fad6b559d505922dadb4e28f827b9972ae8db5c2cdb2cff10e78e4c2027` |
| Plataforma | Windows 64 bits |
| Variante de build | `lgpl-shared` (librerías compartidas) |
| Versión de FFmpeg | release 8.1 (n8.1.4-4-g49be4137df) |
| Origen | BtbN/FFmpeg-Builds, autobuild 2026-12-06-12-40 |
| Tamaño del repositorio | 0,1 GB |
| Modificaciones | ninguna (archivo sin modificar) |

## Arquitectura y entrenamiento

No aplica: el artefacto es una compilación de FFmpeg, no un modelo entrenado. La build corresponde a la rama de release 8.1 y se distribuye como binarios compartidos para Windows x86-64, generada automáticamente por los scripts de BtbN/FFmpeg-Builds a partir del código fuente oficial de FFmpeg (etiqueta n8.1.4).

La elección de la variante `lgpl-shared` es deliberada: excluye componentes con licencia GPL o no libre (x264, x265, fdk-aac) e incluye codificadores y decodificadores compatibles como libmp3lame, libopus y libvorbis. Esto permite distribuir el binario bajo LGPL v3 sin arrastrar obligaciones de la GPL al producto que lo invoca. VOXPrint ejecuta `ffmpeg.exe` como proceso separado y no enlaza contra sus librerías, lo que refuerza la separación de licencias.

## Capacidades

- Codificación y decodificación de audio mediante FFmpeg 8.1 en Windows de 64 bits.
- Exportación a MP3 (vía libmp3lame), FLAC y M4B, que son los formatos que VOXPrint usa para guardar audiolibros.
- Soporte de Opus (libopus) y Vorbis (libvorbis) entre los códecs incluidos en la build.
- No incluye x264, x265 ni fdk-aac, por lo que no puede codificar vídeo H.264/H.265 ni AAC mediante esas librerías en esta variante.
- Se distribuye como binario compartido (`.dll` + `ffmpeg.exe`), apto para invocación por línea de comandos desde otro proceso.
- Verificable por hash: el SHA-256 publicado permite comprobar la integridad del ZIP descargado.
- No tiene capacidades de razonamiento, generación de texto, visión, tool calling ni agentes.

## Casos de uso

- Exportación de audiolibros en VOXPrint: el programa invoca `ffmpeg.exe` como proceso externo para convertir la salida de audio a MP3, FLAC o M4B; esta build es la dependencia fijada para esa tarea.
- Auditoría de cadena de suministro: un equipo de seguridad puede descargar el ZIP y comprobar que el SHA-256 coincide con `ad928fad...c2027` antes de permitir su ejecución en estaciones Windows.
- Replicación de entornos: al estar fijada la versión (n8.1.4-4) y el origen (autobuild concreto), se puede reconstruir el mismo entorno de conversión de audio en otra máquina.
- Empaquetado de escritorio en Windows: sirve como dependencia embebida o descargada bajo demanda en instaladores de aplicaciones que necesiten transcodificar audio sin incorporar códecs GPL.
- Conversión de formatos de audio en pipelines locales: al incluir libmp3lame, libopus y libvorbis, cubre transcodificaciones MP3/Opus/Vorbis/FLAC sin salir del ecosistema LGPL.
- Verificación de cumplimiento de licencia: útil como ejemplo de distribución LGPL v3 con texto de licencia incluido (`LICENSE.txt` dentro del ZIP) y sin componentes GPL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al no ser un modelo de IA, no procede comparar con MMLU, HumanEval, GSM8K ni métricas similares.

## Requisitos de hardware

- No requiere GPU; es una herramienta de CPU para Windows x86-64.
- Sistema operativo: Windows de 64 bits (la build es `win64`).
- Espacio en disco: el ZIP ocupa aproximadamente 0,1 GB; el contenido descomprimido ocupa más, aunque la información disponible no detalla el tamaño final.
- Memoria RAM: no disponible en la información proporcionada; depende del códec y del tamaño de los archivos de audio procesados.
- Despliegue: ejecución directa de `ffmpeg.exe` desde línea de comandos o invocado por otro proceso (como hace VOXPrint).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el artefacto no es un modelo de IA. Como referencia de categoría, podría compararse con otras builds de FFmpeg para Windows (por ejemplo, variantes GPL de BtbN/FFmpeg-Builds o builds de gyan.dev), pero la información proporcionada no incluye datos de esas alternativas.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no procesa lenguaje natural. Cualquier expectativa en ese sentido es un error de categoría.
- La variante `lgpl` excluye x264, x265 y fdk-aac; si se necesita codificar H.264, H.265 o AAC con esas librerías, esta build no sirve.
- Solo Windows de 64 bits: no hay binarios para Linux, macOS ni ARM en este repositorio.
- Dependencia de un tercero: el binario procede de BtbN/FFmpeg-Builds y no está avalado por el proyecto FFmpeg; la integridad depende de que el hash publicado siga siendo correcto.
- Riesgo de cadena de suministro: al ser una descarga bajo demanda, conviene verificar el SHA-256 en cada actualización y fijar la versión, ya que las autobuilds cambian con frecuencia.
- Licencia LGPL v3: permite uso comercial, pero impone obligaciones de distribución del código fuente de FFmpeg y de la licencia; el uso como proceso separado (como hace VOXPrint) evita el enlace estático, pero no exime de cumplir la LGPL para el binario redistribuido.
- FFmpeg es una marca registrada de Fabrice Bellard; el repositorio no está afiliado ni respaldado por el proyecto.
- El repositorio no registra descargas ni likes, por lo que no hay señal de comunidad que valide su mantenimiento a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mitroshenkov87/voxprint-mirror-ffmpeg
- Origen del binario (BtbN/FFmpeg-Builds, autobuild 2026-12-06-12-40): https://github.com/BtbN/FFmpeg-Builds/releases/tag/autobuild-2026-12-06-12-40
- Scripts de compilación: https://github.com/BtbN/FFmpeg-Builds
- Código fuente de FFmpeg (etiqueta n8.1.4): https://ffmpeg.org/download.html
- Proyecto FFmpeg: https://ffmpeg.org
