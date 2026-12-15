# editrig/ffmpeg

## Resumen

`editrig/ffmpeg` no es un modelo de inteligencia artificial, sino un repositorio de Hugging Face que distribuye compilaciones de FFmpeg 8.1 (variante LGPL shared) para Linux arm64, Windows x64 y Windows arm64, junto con el codigo fuente correspondiente. Lo publica Editrig (editrig.app) con el unico proposito de servir los binarios que su aplicacion descarga para reparar copias danadas, cumpliendo asi con las obligaciones de la GNU Lesser General Public License.

Las compilaciones son copias sin modificar del release `autobuild-2026-11-30-12-45` del proyecto BtbN/FFmpeg-Builds, y corresponden al commit `945159fc5b` de FFmpeg (version `n8.1.3-1018-g945159fc5b-20261130`). El repositorio incluye tambien los scripts de compilacion (FFmpeg-Builds en el tag del release) y los ficheros de licencia. El tamano total del repositorio es de 0,2 GB.

Es relevante para desarrolladores que necesiten binarios de FFmpeg verificables y con trazabilidad de fuente, ya que cada archivo incluye su SHA-256 y la correspondencia exacta con el commit de origen. No debe confundirse con un modelo de lenguaje: no tiene pesos, arquitectura neuronal ni capacidad de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (binarios de FFmpeg 8.1, no es un modelo de IA) |
| Parametros totales | no aplica |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no aplica |
| Licencia | LGPL-3.0-or-later (binarios); FFmpeg LGPL-2.1-or-later; scripts FFmpeg-Builds MIT |
| Formato de pesos | no aplica; se distribuyen archivos `.tar.xz` y `.zip` con binarios y fuentes |

## Arquitectura y entrenamiento

No aplica: este repositorio no contiene ningun modelo entrenado. Su contenido son compilaciones de la herramienta de linea de comandos FFmpeg, un conjunto de bibliotecas y programas para conversion, grabacion y streaming de audio y video. Las compilaciones se generaron con `--enable-version3` y sin `--enable-gpl` ni `--enable-nonfree`, lo que las situa bajo LGPL version 3 o posterior.

El contenido del repositorio se organiza en cinco archivos: tres compilaciones (`linuxarm64`, `win64`, `winarm64`), el archivo de fuentes de FFmpeg en el commit `945159fc5ba05803b630b64bfe62ace6d50b85ad` y el archivo de scripts de FFmpeg-Builds en el commit `c749f2e6531ef8ff4b83c5babe7af739d5243aa6` (tag `autobuild-2026-11-30-12-45`). El repositorio no replica las fuentes de las bibliotecas de terceros enlazadas; estas se identifican mediante `scripts.d/`.

## Capacidades

- Distribucion de binarios de FFmpeg 8.1 para Linux arm64, Windows x64 y Windows arm64 en variante LGPL shared.
- Trazabilidad completa: cada archivo incluye SHA-256 y la URL exacta de origen en BtbN/FFmpeg-Builds.
- Correspondencia documentada entre binarios, commit de FFmpeg y scripts de compilacion.
- Incluye los ficheros de licencia (`licenses/LGPL-3.0.txt`, `licenses/GPL-3.0.txt`, `licenses/LGPL-2.1.txt`, `licenses/FFmpeg-LICENSE.md`, `licenses/FFmpeg-Builds-MIT.txt`).
- No ofrece capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling, porque no es un modelo de IA.

## Casos de uso

- Reparacion de instalaciones danadas: la aplicacion de Editrig descarga estos binarios para restaurar una copia de FFmpeg corrupta en el equipo del usuario, sin requerir compilacion local.
- Distribucion reproducible en entornos Windows y Linux arm64: los SHA-256 publicados permiten verificar la integridad de los binarios antes de ejecutarlos en pipelines de despliegue.
- Cumplimiento de licencias en productos derivados: al incluir el codigo fuente correspondiente y los scripts de compilacion, facilita a terceros satisfacer las obligaciones de la LGPL al redistribuir FFmpeg.
- Auditoria de cadena de suministro: la documentacion del commit exacto de FFmpeg y del tag de FFmpeg-Builds permite rastrear que revision se esta ejecutando en produccion.
- Base para compilaciones propias: los scripts de FFmpeg-Builds incluidos sirven como referencia para reproducir las mismas flags (`variants/defaults-lgpl-shared.sh`) en otras plataformas.
- Referencia para integracion de FFmpeg en aplicaciones de escritorio: los binarios shared permiten enlazar las bibliotecas desde aplicaciones nativas en Windows x64, Windows arm64 y Linux arm64.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de binarios de una herramienta de procesamiento multimedia y no de un modelo de IA, no aplican metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: no aplica; FFmpeg es una herramienta de CPU (puede usar aceleracion por GPU para codecs concretos, pero no requiere VRAM para funcionar).
- GPU recomendadas: no aplica; el rendimiento depende de la CPU y del codec utilizado.
- Cabe en cualquier equipo consumer: los binarios ocupan entre 42 MB (Linux arm64) y 82 MB (Windows x64) comprimidos.
- Opciones de despliegue: ejecucion directa del binario `ffmpeg` en Linux arm64, Windows x64 y Windows arm64; no requiere servidores de inferencia como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del codec.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de IA, por lo que no existen alternativas comparables en la misma categoria de modelos. Como referencia de distribucion de binarios de FFmpeg, la fuente original es el proyecto BtbN/FFmpeg-Builds, del que estas compilaciones son copias sin modificar.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de IA: no debe evaluarse ni desplegarse como tal.
- Las compilaciones son copias sin modificar de BtbN/FFmpeg-Builds; Editrig no compila ni modifica el codigo.
- Las fuentes de las bibliotecas de terceros enlazadas no estan replicadas en el repositorio; deben obtenerse de los repositorios y revisiones que indica `scripts.d/`.
- Las compilaciones enlazan OpenH264 (BSD-2-Clause, Cisco); segun la model card, Editrig nunca ejecuta el codificador OpenH264.
- Las compilaciones no incluyen componentes GPL ni nonfree (`--enable-gpl` y `--enable-nonfree` estan desactivados), por lo que ciertos codecs o funcionalidades de FFmpeg no estan disponibles.
- La licencia LGPL-3.0-or-later impone obligaciones de redistribucion (incluir fuente y avisos) a quien redistribuya estos binarios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario.
- No se declaran idiomas soportados ni metadatos de pipeline porque no aplican a este tipo de artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/editrig/ffmpeg
- Release de origen en BtbN/FFmpeg-Builds: https://github.com/BtbN/FFmpeg-Builds/releases/tag/autobuild-2026-11-30-12-45
- Compilacion Linux arm64: https://github.com/BtbN/FFmpeg-Builds/releases/download/autobuild-2026-11-30-12-45/ffmpeg-n8.1.3-1018-g945159fc5b-linuxarm64-lgpl-shared-8.1.tar.xz
- Compilacion Windows x64: https://github.com/BtbN/FFmpeg-Builds/releases/download/autobuild-2026-11-30-12-45/ffmpeg-n8.1.3-1018-g945159fc5b-win64-lgpl-shared-8.1.zip
- Compilacion Windows arm64: https://github.com/BtbN/FFmpeg-Builds/releases/download/autobuild-2026-11-30-12-45/ffmpeg-n8.1.3-1018-g945159fc5b-winarm64-lgpl-shared-8.1.zip
- Codigo fuente de FFmpeg (commit `945159fc5ba05803b630b64bfe62ace6d50b85ad`): https://github.com/FFmpeg/FFmpeg
- Scripts de compilacion (FFmpeg-Builds, commit `c749f2e6531ef8ff4b83c5babe7af739d5243aa6`): https://github.com/BtbN/FFmpeg-Builds
- Sitio del autor: https://editrig.app
