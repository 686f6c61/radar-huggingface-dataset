# ganzoai/tinyasr-models

## Resumen

`ganzoai/tinyasr-models` es un espejo (mirror) de los ficheros de runtime del sistema TinyASR, el motor de reconocimiento automatico del habla (ASR) por defecto de Ganzo. El contenido es una copia byte a byte de los pesos publicados por Telegram en `TelegramMessenger/TinyASR` (revision `7a22af6ecb5b28aab96afb92be6b528b079a4d7d`), verificable mediante el `manifest.json` con SHA-256 por fichero.

El repositorio no distribuye un unico modelo monolitico, sino un conjunto de paquetes de idioma y componentes auxiliares pensados para ejecucion en dispositivo (on-device) y en streaming. Incluye dos paquetes principales: `en-ru-uk.tzf.gz` (31,9 MiB, ingles, ruso y ucraniano) y `en-es-it-pt.tzf.gz` (30,7 MiB, ingles, espanol, italiano y portugues), acompanados de tres ficheros compartidos: Silero VAD para deteccion de actividad vocal (1,8 MiB), `tinylid` para identificacion de idioma (3,7 MiB) y `tinypar` (0,7 MiB).

Su relevancia radica en el binomio tamano reducido y cuantizacion INT4: el repo completo ocupa 0,1 GB, lo que permite desplegar ASR multilingue en dispositivos con recursos limitados o en flujos de streaming con baja latencia. La licencia es GPL-3.0-or-later tanto para la biblioteca como para los pesos, y el espejo nombra explicitamente la fuente y conserva el aviso de redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (runtime TinyASR; componentes auxiliares Silero VAD y `tinylid`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (segun tags del repositorio); resto de cuantizaciones no disponible |
| Idiomas soportados | en, ru, uk (paquete `en-ru-uk`); en, es, it, pt (paquete `en-es-it-pt`). Hasta 75 idiomas en 38 paquetes disponibles upstream |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | `.tzf.gz` (paquetes de modelo TinyASR comprimidos con gzip), `.onnx.gz` (Silero VAD), `.bin.gz` (`tinylid`), `.tpar.gz` (`tinypar`) |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion / actualizacion | 2026-12-27 |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna de la red: no se especifica si el reconocedor es un transformer, un modelo convolucional o una variante hibrida, ni el numero de parametros de cada paquete. Si se detalla la composicion funcional del runtime: un modelo ASR por paquete de idiomas, un detector de actividad vocal basado en Silero VAD (licencia MIT) y dos componentes compartidos, `tinylid` (identificacion de idioma) y `tinypar` (funcion no descrita en la informacion disponible).

En cuanto a datos de entrenamiento, la model card indica que los modelos se entrenaron principalmente con YODAS v3 (licencia CC BY 3.0). No se informa del numero de tokens, de la composicion detallada del dataset, ni de si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. El tag `int4` confirma cuantizacion a 4 bits para reducir la huella de memoria, pero no se detalla el metodo de cuantizacion (por ejemplo GPTQ, AWQ o cuantizacion propia del runtime) ni de la perdida de precision asociada.

La innovacion tecnica destacable es el formato de paquete `.tzf` propio de la biblioteca `tinyasr` de dkaraush, que junto con el VAD y el detector de idioma forma un pipeline autocontenido de ASR en streaming y on-device. La integridad se garantiza fijando la revision del `manifest.json` y verificando SHA-256 por fichero, tarea que el gestor de modelos de la propia engine realiza de forma automatica.

## Capacidades

- Reconocimiento automatico del habla en modo streaming y on-device.
- Deteccion de actividad vocal (VAD) mediante Silero VAD para segmentar audio antes de la inferencia.
- Identificacion automatica de idioma mediante `tinylid`, util en entornos multilingues.
- Cobertura de dos paquetes en este espejo: ingles, ruso y ucraniano; e ingles, espanol, italiano y portugues.
- Posibilidad de anadir mas paquetes de idioma desde el upstream: 38 paquetes que cubren 75 idiomas en la misma revision.
- Ejecucion con pesos cuantizados a INT4, orientada a dispositivos con memoria limitada.
- No se documentan capacidades de vision, audio-to-text con traduccion, tool calling, function calling, agentes o modo de razonamiento extenso (etiquetas think no mencionadas).

## Casos de uso

- **Transcripcion en movil o dispositivo embebido:** con paquetes de 30-32 MiB y cuantizacion INT4, el modelo cabe en sandbox de aplicaciones moviles o en dispositivos con poca memoria, permitiendo dictado y transcripcion sin conexion.
- **Subtitulado y transcripcion de audio en streaming:** la combinacion de VAD (Silero) y reconocedor permite segmentar el audio entrante y transcribirlo por tramos, adecuada para notas de voz, llamadas o reuniones grabadas.
- **Asistentes de voz y comandos por voz:** la identificacion de idioma con `tinylid` permite enrutar peticiones de usuarios en espanol, ingles, italiano o portugues dentro de un mismo asistente, evitando configuraciones manuales.
- **Enrutado por idioma en aplicaciones de soporte multilingue:** `tinylid` puede clasificar el idioma de una intervencion antes de seleccionar el paquete de ASR y el modelo de respuesta, lo que simplifica pipelines con varios Idiomas.
- **Verificacion de integridad en produccion:** el flujo de fijar revision y comprobar SHA-256 mediante `manifest.json` encaja en sistemas de distribucion de modelos donde se requiere auditar exactamente que pesos se cargan; util en entornos regulados.
- **Investigacion en ASR ligero:** la licencia GPL-3.0 y la disponibilidad del codigo de la biblioteca `tinyasr` facilitan reproducir y modificar el pipeline (VAD, LID, modelo ASR) para experimentos academicos o comparativas de cuantizacion INT4.
- **Transcripcion offline con privacidad:** al ejecutarse on-device y requirir solo los ficheros del pack, los datos de audio pueden procesarse sin enviarlos a servicios externos, lo que es relevante en escenarios con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM estimada:** no se publica una cifra exacta; como referencia, los pesos completos de los dos paquetes suman cerca de 62 MiB, mas los componentes compartidos (VAD 1,8 MiB, `tinylid` 3,7 MiB, `tinypar` 0,7 MiB). La huella en memoria durante la inferencia es mayor e incluye estados internos no documentados, por lo que debe medirse en el dispositivo objetivo.
- **GPU recomendadas:** no disponible. El diseno on-device y la cuantizacion INT4 sugieren prioridad para ejecucion en CPU, lo que no excluye aceleracion por GPU si el runtime lo soporta, pero no se documenta.
- **Consumer GPU:** no disponible; no se indica compatibilidad con tarjetas concretas como RTX 4090 u otras.
- **Opciones de despliegue:** la via documentada es el runtime `tinyasr` y su fork `xeonai44/tinyasr`, usando el gestor de modelos que fija revision y verifica SHA-256. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, lo que es esperable al no ser un modelo de lenguaje con backend estandar.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos (parametros, contexto, rendimiento) de este modelo ni de alternativas de ASR en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel de condiciones de uso, conviene senalar que la licencia GPL-3.0-or-later impone obligaciones de copyleft sobre el software que enlace o distribuya el modelo, a diferencia de licencias permisivas habituales en ASR.

## Limitaciones y advertencias

- La model card no documenta arquitectura, numero de parametros, contexto ni benchmarks, por lo que no es posible evaluar su precision frente a otros sistemas ASR sin pruebas propias.
- La licencia GPL-3.0-or-later obliga a liberar el codigo derivado en los terminos de la GPL; no es apta para productos propietarios que no deseen cumplir obligaciones de copyleft.
- El repositorio es un espejo, no la fuente original: la mantenibilidad y las actualizaciones dependen de que Ganzo republique las nuevas revisiones de `TelegramMessenger/TinyASR`.
- Solo se incluyen dos paquetes de idioma; los 75 idiomas de cobertura requieren descargar el resto de paquetes desde el upstream en la revision fijada.
- La cuantizacion INT4 puede introducir perdida de precision frente a versiones de mayor ancho de bits; no se cuantifica esa degradacion.
- No hay informacion sobre sesgos, tasas de alucinacion (transcripciones incorrectas), comportamiento en audio ruidoso ni calidad por idioma. Tampoco se documenta el tratamiento de vocabulario fuera de dominio o nombres propios.
- El entrenamiento con YODAS v3 (dataset abierto de YouTube) implica que la distribucion de dominios y acentos condiciona el rendimiento; no se detalla el reparto por idioma.
- Antes de ejecutar cualquier fichero conviene verificar el SHA-256 con `manifest.json` y descomprimir los paquetes (`*.tzf`, `*.onnx`, `*.bin`, `*.tpar`), tal como indica la model card.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/ganzoai/tinyasr-models
- Upstream del modelo: https://huggingface.co/TelegramMessenger/TinyASR
- Biblioteca `tinyasr`: https://github.com/dkaraush/tinyasr
- Fork de la biblioteca: https://github.com/xeonai44/tinyasr
- Coleccion `ganzo-voice`: https://huggingface.co/collections/ganzoai/ganzo-voice
- Revision upstream fijada: `7a22af6ecb5b28aab96afb92be6b528b079a4d7d` (ver `manifest.json` en el repositorio para los SHA-256)
