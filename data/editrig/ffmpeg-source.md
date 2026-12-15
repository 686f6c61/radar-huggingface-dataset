# editrig/ffmpeg-source

## Resumen

`editrig/ffmpeg-source` no es un modelo de inteligencia artificial, sino un repositorio de cumplimiento de licencia publicado por Blackwhip Private Limited (Editrig) en Hugging Face. Contiene el codigo fuente correspondiente de las bibliotecas FFmpeg que la aplicacion Editrig distribuye en su instalador, tal y como exige la GNU Lesser General Public License (LGPL) v2.1 o posterior.

El repositorio incluye el tarball oficial de FFmpeg 8.1.3 sin modificar, su firma criptografica, el script de compilacion empleado para generar los binarios que se envian (`ffmpeg-n8.1.3-editrig-linux64-lgpl-shared.tar.xz`) y los textos de licencia. La build esta restringida a Linux x64 y no habilita componentes GPL ni nonfree.

Su relevancia es puramente legal y de trazabilidad: permite a terceros verificar que los binarios distribuidos por Editrig se compilan a partir de fuentes publicas y reconstruirlos. No hay pesos, arquitectura de red neuronal ni datos de entrenamiento asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un repositorio de codigo fuente de FFmpeg 8.1.3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | LGPL-2.1 (GNU Lesser General Public License v2.1 o posterior) |
| Formato de pesos | no disponible (el repo contiene `ffmpeg-8.1.3.tar.xz`, `ffmpeg-8.1.3.tar.xz.asc`, scripts de build y textos de licencia) |

## Arquitectura y entrenamiento

No aplica. El contenido del repositorio es el codigo fuente de FFmpeg 8.1.3 publicado por el proyecto FFmpeg en ffmpeg.org/releases, verificado contra la clave de firma de release de FFmpeg (`FCF9 86EA 15E6 E293 A564 4F10 B432 2F04 D676 58D8`, firma `ffmpeg-8.1.3.tar.xz.asc`). No se ha modificado el tarball original.

La build de Editrig se documenta en `build/build-ffmpeg-linux.sh` y `build/ffmpeg-n8.1.3-editrig-linux64-lgpl-shared.build.json`, que registran cada opcion de `configure` y el tag y commit de cada biblioteca enlazada. No se habilitan `--enable-gpl`, `--enable-nonfree` ni `--enable-version3`, y no se incluye encoder software de H.264 ni HEVC (sin libopenh264, libx264 ni libx265). Las demas bibliotecas compiladas (zlib, libvpx, SVT-AV1, libaom, Opus, dav1d, libwebp, libvpl, libdrm, libva, AMF y nv-codec-headers) estan bajo licencias permisivas y sus fuentes se referencian por commit en el script de compilacion.

## Capacidades

- No es un modelo de lenguaje ni de vision: no genera texto, codigo, matematicas ni razonamiento.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues en el sentido de un LLM.
- Su funcion es servir como fuente correspondiente de FFmpeg para cumplir con la LGPL.
- Permite reconstruir las bibliotecas FFmpeg que Editrig enlaza dinamicamente y sustituirlas en la carpeta de instalacion de la aplicacion.
- Proporciona hashes SHA-256 para verificar la integridad de los artefactos: el tarball oficial `7138d28c96d9d3e3af4ee3d8cad72741f8ffb40da90c1112235dea3ecd3178a3` y el archivo distribuido `597d13b5e19b72678b03378febf17138c70e2a0c297fbd3145c772fe48d63d1e` (17.478.776 bytes).

## Casos de uso

- Auditoria de cumplimiento LGPL: un equipo legal o de seguridad puede inspeccionar el script de build y el registro JSON para confirmar que la distribucion de Editrig no incorpora componentes GPL ni nonfree y que las bibliotecas enlazadas estan bajo licencias permisivas.
- Reconstruccion reproducible de FFmpeg: ejecutando `build/build-ffmpeg-linux.sh` en Linux x64 se obtiene una build equivalente a la distribuida, util para verificar que los binarios enviados coinciden con las fuentes publicadas.
- Sustitucion de bibliotecas en la instalacion: un usuario puede colocar su propia compilacion de las bibliotecas FFmpeg en la carpeta de instalacion de Editrig, ya que la aplicacion las enlaza dinamicamente.
- Analisis de cadena de suministro: los hashes SHA-256 y la firma GPG permiten validar que el tarball de FFmpeg 8.1.3 procede del release oficial y no ha sido alterado.
- Referencia de opciones de configure para builds LGPL: el script documenta que combinacion de codecs y bibliotecas (SVT-AV1, libaom, dav1d, libvpx, Opus, etc.) es compatible con una distribucion LGPL sin encoders software de H.264/HEVC.
- Base para forks o integraciones: otros proyectos que enlacen FFmpeg dinamicamente pueden reutilizar el patron de publicacion de fuentes y registro de build como plantilla de cumplimiento.
- Soporte a usuarios avanzados: permite a quienes necesiten una copia fisica del codigo fuente solicitarla via discussion en el repositorio, segun indica el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica en el sentido de inferencia de un modelo: el repositorio no contiene pesos ni requiere GPU para su uso principal.
- Para ejecutar el script de compilacion (`build/build-ffmpeg-linux.sh`) se necesita un entorno Linux x64 con las dependencias de build de FFmpeg y de las bibliotecas listadas (zlib, libvpx, SVT-AV1, libaom, Opus, dav1d, libwebp, libvpl, libdrm, libva, AMF, nv-codec-headers).
- No se especifican requisitos de VRAM, GPU recomendadas ni opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI, porque no es un modelo.
- No se proporcionan datos de latencia ni throughput.
- El tamano del repositorio en Hugging Face figura como 0.0 GB, aunque el archivo distribuido referenciado ocupa 17.478.776 bytes.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en el sentido de la ficha, ya que se trata de un repositorio de codigo fuente de FFmpeg y no de un modelo de IA. Como referencia cualitativa, otros repositorios de cumplimiento LGPL de proyectos que distribuyen FFmpeg siguen el mismo patron (tarball oficial, script de build, registro de commits y textos de licencia), pero no se dispone de datos concretos de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse ni desplegarse como tal. Cualquier expectativa de generacion de texto, codigo o vision es incorrecta.
- La build documentada cubre unicamente Linux x64 (`ffmpeg-n8.1.3-editrig-linux64-lgpl-shared.tar.xz`); no se detallan builds para otras plataformas.
- No se habilitan encoders software de H.264 ni HEVC (sin libopenh264, libx264 ni libx265), lo que limita la codificacion a codecs alternativos o aceleracion por hardware segun las bibliotecas enlazadas.
- La licencia LGPL-2.1 impone obligaciones de redistribucion de fuentes y de permitir la sustitucion de las bibliotecas enlazadas dinamicamente; el uso comercial esta permitido bajo esas condiciones, pero debe respetarse la licencia.
- El codigo propio de Editrig es cerrado y no forma parte de este repositorio; solo se publica la fuente correspondiente de FFmpeg.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso o validacion por parte de la comunidad.
- No se proporcionan datos de idiomas, pipeline ni metadatos de modelo porque no aplican.
- Para obtener una copia fisica del codigo fuente es necesario abrir una discussion en el repositorio, segun indica el autor; no hay un canal de contacto adicional documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/editrig/ffmpeg-source
- Sitio del producto Editrig: https://editrig.app (mencionado en la model card)
- Releases oficiales de FFmpeg (origen del tarball `ffmpeg-8.1.3.tar.xz`): https://ffmpeg.org/releases
- Clave de firma de release de FFmpeg: `FCF9 86EA 15E6 E293 A564 4F10 B432 2F04 D676 58D8` (firma `ffmpeg-8.1.3.tar.xz.asc`)
