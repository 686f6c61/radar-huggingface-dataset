# GhaythMahadin/sawti-catalog

## Resumen

`sawti-catalog` no es un modelo de inteligencia artificial, sino un repositorio de datos que actúa como catálogo remoto para la aplicación de escritorio «صوتي» (Sawti), una herramienta de transcripción de voz y síntesis de voz local desarrollada por GhaythMahadin. El repositorio contiene un único artefacto relevante, el fichero `catalog.json`, que la aplicación descarga una vez al día y cachea en el dispositivo para mantener actualizada la lista de modelos de transcripción, voces sintéticas y modelos locales de IA disponibles.

El propósito del catálogo es desacoplar la lista de modelos que ofrece la aplicación del propio binario de la aplicación: permite añadir, ocultar o deshabilitar voces y modelos sin publicar una nueva versión del programa, y ofrece a los usuarios la posibilidad de modificar la lista manualmente o desde una página de administración (disponible desde la versión 1.19.0). El esquema del catálogo (`schema: 1`) define entradas para modelos de transcripción en formato GGUF/GGML, voces en formato ONNX (VITS, MMS, Piper, Kokoro), F5-TTS y voca, y modelos locales gestionados mediante Ollama.

La relevancia de este repositorio es operativa, no de modelado: sirve como fuente de verdad curada y firmada por el autor para una aplicación de IA local en árabe, con controles de seguridad que restringen las descargas al propio espacio de nombres del autor (`GhaythMahadin/…`) o a la biblioteca oficial de Ollama, y con verificación de integridad mediante huellas para los modelos de transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de datos, no modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el catalogo referencia modelos con campo `lang`, p. ej. `ar`) |
| Licencia | MIT |
| Formato de pesos | JSON (`catalog.json`); los artefactos referenciados son ONNX, GGUF, GGML y modelos de Ollama |

## Arquitectura y entrenamiento

No aplica: `sawti-catalog` es un repositorio de datos versionado que expone un fichero JSON con un esquema definido (`schema: 1`). El fichero se estructura en secciones: `hide` (lista de identificadores de modelos de transcripción, modelos de Ollama y voces que se ocultan en la aplicación salvo que estén descargados o seleccionados), `ai` (modelos locales de IA mostrados en la página de Ollama), `voices` (voces reproducibles por el motor `player`, con soporte para `sherpa` —VITS, MMS, Piper y Kokoro en ONNX—, `f5` —F5-TTS, como Habibi— y `voca`), `transcription` (modelos de transcripción GGUF/GGML descargados desde una URL), `pending` (modelos copiados sin reproductor todavía, ocultos al usuario) y `player_requests` (solicitudes de reproductor para versiones futuras).

Cada entrada comparte los campos `name_ar`, `name_en`, `family`, `version`, `size_mb`, `lang`, `source` (repositorio original), `added`, `license`, `nc` (marcador booleano de licencia no comercial, que muestra un aviso único antes de la descarga) y `enabled` (`false` oculta la voz sin eliminarla). El mecanismo de seguridad de la aplicación acepta únicamente entradas bajo la cuenta del autor (`GhaythMahadin/…` o `hf.co/GhaythMahadin/…` para modelos de Ollama) o nombres simples de la biblioteca de Ollama (p. ej. `qwen3:8b`), y descarta cualquier otra procedencia; los modelos de transcripción incluidos de fábrica se validan con huellas embebidas en el binario.

## Capacidades

- Distribución remota de un catálogo JSON consumido por la aplicación «صوتي» desde la versión 1.17.0, con refresco diario y caché local.
- Funcionamiento sin conexión: en ausencia de red se usa la última copia descargada; si no existe ninguna, se mantienen las listas embebidas en el programa.
- Edición del catálogo desde la página de administración de la aplicación (cinco pulsaciones rápidas sobre el número de versión en Ajustes › Acerca de, desde la versión 1.19.0) o manualmente en el repositorio.
- Descripción de voces sintéticas para motores `sherpa` (VITS, MMS, Piper, Kokoro en ONNX), `f5` (F5-TTS) y `voca`.
- Descripción de modelos de transcripción en GGUF/GGML con URL de descarga.
- Descripción de modelos locales de IA gestionados por Ollama.
- Marcado de licencias no comerciales (`nc: true`) con aviso al usuario antes de la descarga.
- Ocultación selectiva de entradas (`hide`, `enabled: false`) y gestión de modelos pendientes de reproductor (`pending`, `player_requests`).
- No implementa generación de texto, razonamiento, código, visión, tool calling ni agentes: esas capacidades, si existen, residen en los modelos referenciados en el catálogo, no en este repositorio.

## Casos de uso

- Gestión centralizada del catálogo de voces de la aplicación: el autor publica nuevas voces (por ejemplo, `vits-mms-ara`, MMS árabe, 110 MB, licencia `cc-by-nc-4.0`) editando `catalog.json` sin necesidad de compilar y distribuir una nueva versión del binario.
- Retirada temporal de un modelo problemático: añadir su identificador a la lista `hide` permite ocultarlo de la interfaz de todos los usuarios en el siguiente refresco diario, sin romper las instalaciones que ya lo tengan descargado o seleccionado.
- Control de licencias en el cliente: el campo `nc: true` permite que la aplicación muestre un aviso único antes de descargar modelos con licencia no comercial, evitando usos inadvertidos fuera de los términos.
- Catálogo de modelos locales de IA para Ollama: la sección `ai` expone en la página de Ollama los modelos que la aplicación considera compatibles y recomendados, con su tamaño y familia.
- Planificación de soporte futuro: `pending` y `player_requests` permiten registrar modelos ya copiados al repositorio pero sin reproductor implementado, y recoger solicitudes de reproductor para versiones venideras, sin exponerlos al usuario final.
- Despliegue en entornos sin conectividad: la caché local del último `catalog.json` garantiza que la aplicación mantenga una lista actualizada en equipos aislados, con degradación controlada a las listas embebidas si nunca hubo descarga.
- Auditoría de procedencia: los campos `source`, `license` y `repo` documentan el origen de cada modelo y voz, facilitando revisiones de licencias y trazabilidad en despliegues institucionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica al repositorio en sí: `catalog.json` es un fichero de texto de tamaño reducido (kilobytes) que no requiere GPU ni aceleración.
- Los requisitos de hardware dependen de los modelos y voces referenciados en el catálogo. Como referencia de los datos incluidos, la entrada de ejemplo `vits-mms-ara` ocupa 110 MB en disco y se ejecuta mediante el motor `sherpa` en ONNX, por lo que es viable en CPU.
- Los modelos de transcripción en GGUF/GGML y los modelos locales de Ollama referenciados pueden requerir GPU según su tamaño; el catálogo no publica requisitos de VRAM por entrada.
- Opciones de despliegue: la aplicación «صوتي» actúa como cliente del catálogo; los modelos referenciados se ejecutan con los motores `sherpa`, `f5`, `voca` y Ollama.
- Latencia y throughput: no disponibles (dependen del modelo y del hardware, no del catálogo).

## Comparativa con modelos similares

No disponible. No se conocen repositorios comparables de catálogos remotos para aplicaciones de voz local con los datos proporcionados.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse como tal ni esperarse capacidades de generación, razonamiento o inferencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no declara idiomas soportados a nivel de repositorio (el idioma se especifica por entrada mediante el campo `lang`).
- La aplicación solo acepta entradas bajo la cuenta `GhaythMahadin` o nombres simples de la biblioteca de Ollama; cualquier otra fuente se ignora, lo que limita la extensibilidad por parte de terceros.
- Los modelos referenciados pueden tener licencias no comerciales (`nc: true`), como `cc-by-nc-4.0` en el ejemplo de MMS árabe; es responsabilidad del usuario verificar la licencia de cada entrada antes de un uso comercial.
- El catálogo se refresca una vez al día; los cambios no son instantáneos en los clientes y, sin conexión, se depende de la última copia cacheada o de las listas embebidas.
- La edición manual del repositorio puede desincronizar el esquema (`schema: 1`) respecto a versiones futuras de la aplicación; el autor recomienda usar la página de administración.
- No se publica información sobre sesgos, alucinación o limitaciones de contexto porque el repositorio no contiene modelos con esas características propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GhaythMahadin/sawti-catalog
- Repositorio de ejemplo referenciado en la model card: https://huggingface.co/GhaythMahadin/vits-mms-ara
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
