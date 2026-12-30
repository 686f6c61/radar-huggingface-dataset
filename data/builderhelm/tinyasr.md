# BuilderHelm/TinyASR

## Resumen

TinyASR es una familia de reconocedores de voz pequeños desarrollados por Telegram (repositorio base `TelegramMessenger/TinyASR`) que se ejecutan de forma totalmente offline sobre CPU. Esta publicacion de BuilderHelm distribuye los paquetes de idioma descomprimidos y sin modificar para ZenVoice, una aplicacion de dictado para macOS, de modo que una app pueda verificar los ficheros y cargarlos directamente.

Cada fichero cubre un idioma o un grupo de idiomas emparentados y ocupa entre 35 y 50 MB; los 37 paquetes suman 1,52 GB. En total, la coleccion cubre 75 idiomas, con modelos cuantizados en INT4 y un detector de actividad vocal (Silero VAD en formato ONNX) que se entrega aparte al cargador.

Es relevante ahora porque demuestra que la transcripcion multilingue de calidad usable se puede llevar a dispositivos sin GPU ni red: la libreria C `tinyasr` (version 10) carga un fichero `.tzf` de idioma y el detector ONNX, sin dependencias de servidor. Las tasas de error de palabra en FLEURS (beam 1) van del 3,8 % en eslovaco al 33,3 % en tamil, con un 4,9 % en espanol y un 6,8 % en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de voz; los ficheros se distribuyen en formato `.tzf`, no se detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (segun tags del repositorio) |
| Idiomas soportados | 75 (af, am, ar, as, az, ba, be, bg, bn, bs, ckb, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tzf` (ficheros de paquete de idioma, uno por idioma o grupo) mas detector `silero_vad.onnx` |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo en la informacion disponible. Lo que si se especifica es el formato de despliegue: cada idioma, o grupo de idiomas relacionados, empaqueta su modelo en un fichero `.tzf` de 35 a 50 MB, y la inferencia se hace a traves de la libreria C `tinyasr` (version 10, en `dkaraush/tinyasr`), que combina el fichero de idioma con el detector Silero VAD en ONNX. Los pesos estan cuantizados en INT4 y el modelo esta disenado para ejecutarse en CPU sin conectividad.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles. La evaluacion publicada se realizo sobre los primeros 100 clips de cada conjunto de test de FLEURS (habla leida en voz alta), con busqueda greedy (beam 1), midiendo la tasa de error de palabra y, en idiomas sin espaciado regular y en coreano, la tasa de error de caracter. Se ignoran mayusculas y puntuacion y se excluyen los clips con digitos a ambos lados.

## Capacidades

- Transcripcion de voz a texto offline en 75 idiomas, ejecutada enteramente en CPU.
- Deteccion de actividad vocal previa o integrada mediante el detector `silero_vad.onnx`.
- Seleccion de variantes por idioma dentro del mismo paquete: por ejemplo, chino tradicional (`zh-Hant`) o uzbeko en cirilico (`uz-Cyrl`), o kuerdu en sus variantes sorani y kurmanji.
- Cobertura de idiomas de escrituras muy distintas: latina, cirilica, arabe, hebrea, devanagari, bengali, tamil, tailandesa, etiope, coreana, japonesa y china.
- Funcionamiento sin conexion a red y sin dependencias de servidor, pensado para integracion en aplicaciones nativas.
- Soporte de multiples modelos cargados simultaneamente: la API permite instanciar ficheros por idioma y llamar a la carga de cada uno (`tinyasr_load_file`, `tinyasr_file_new`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling; es un modelo exclusivamente de reconocimiento automatico del habla.

## Casos de uso

- Dictado en aplicaciones de escritorio: ZenVoice lo usa en macOS con un fichero de idioma cargado desde disco mediante `tinyasr`, sin conexion, de modo que el usuario dicta en su lengua y la transcripcion no sale del dispositivo.
- Transcripcion de reuniones y notas de voz en portatiles: con paquetes de 35-50 MB en INT4 es viable mantener varios idiomas residentes en memoria y transcribir sin GPU.
- Subtitulado de videos en tiempo casi real: la combinacion de VAD (que segmenta el habla) con un reconocedor de bajo coste permite generar subtitulos en equipos de edicion sin acelerador grafico.
- Sector con requisitos de confidencialidad: hospitales, despachos juridicos o administraciones publica que no pueden enviar audio a APIs en la nube; la ejecucion en CPU local resuelve el requisito de residencia de datos.
- Aplicaciones moviles y embebidas con varios idiomas: el paquete por idioma permite descargar solo los grupos necesarios (por ejemplo `en-es-it-pt.tzf` para un mercado hispanohablante) y limitar el espacio en disco.
- Extraccion de texto para pipelines de indexacion: transcripts de audio para buscadores internos, con el detector VAD filtrando silencios antes de la transcripcion para reducir consumo de CPU.
- Registro de reuniones multilingues en organizaciones internacionales: cargando paquetes como `bg-sr-hr-bs-sl-mk.tzf` o `gu-bn-pa-si-or-as.tzf` se cubre un grupo de lenguas con un solo fichero de 35-50 MB.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los primeros 100 clips de cada conjunto de test de FLEURS, greedy (beam 1). Las cifras son tasas de error de palabra; en idiomas sin espaciado regular y en coreano, se mide tasa de error de caracter (indicado en la tabla). Menor es mejor.

| Idioma | Codigo | Paquete | Tasa de error |
|---|---|---|---:|
| Afrikans | af | nl-sv-no-da-is-af.tzf | 17,0 % |
| Albanes | sq | ro-sq.tzf | no medido |
| Amharico | am | am.tzf | 17,4 % |
| Arabe | ar | ar.tzf | 8,6 % |
| Armenio | hy | ka-hy.tzf | 6,4 % |
| Asames | as | gu-bn-pa-si-or-as.tzf | 20,1 % |
| Azeri | az | tr-az.tzf | 10,0 % |
| Baskir | ba | tt-ba.tzf | no medido |
| Belarruso | be | be.tzf | 11,8 % |
| Bengali | bn | bn.tzf | 11,1 % |
| Bosnio | bs | bg-sr-hr-bs-sl-mk.tzf | 7,5 % |
| Bulgaro | bg | bg-sr-hr-bs-sl-mk.tzf | 8,1 % |
| Birmano | my | my.tzf | 6,2 % (caracter) |
| Cantones | yue | yue.tzf | 10,3 % (caracter) |
| Kurdo central | ku-Sorani | ku.tzf | 32,5 % |
| Croata | hr | bg-sr-hr-bs-sl-mk.tzf | 7,1 % |
| Checo | cs | pl-cs-sk.tzf | 7,6 % |
| Danes | da | nl-sv-no-da-is-af.tzf | 13,6 % |
| Neerlandes | nl | nl-sv-no-da-is-af.tzf | 12,3 % |
| Ingles | en | en-ru-uk.tzf | 6,8 % |
| Estonio | et | hu-fi-et.tzf | 9,1 % |
| Finés | fi | hu-fi-et.tzf | 8,0 % |
| Frances | fr | fr-de.tzf | 8,3 % |
| Georgiano | ka | ka-hy.tzf | 12,4 % |
| Aleman | de | fr-de.tzf | 7,6 % |
| Griego | el | el.tzf | 10,7 % |
| Gujarati | gu | gu-bn-pa-si-or-as.tzf | 16,7 % |
| Hebreo | he | he.tzf | 19,6 % |
| Hindi | hi-Deva | hi-mr-ur.tzf | 10,0 % |
| Hungaro | hu | hu-fi-et.tzf | 12,6 % |
| Islandes | is | nl-sv-no-da-is-af.tzf | 8,2 % |
| Indonesio | id | id-ms.tzf | 5,8 % |
| Italiano | it | en-es-it-pt.tzf | 4,7 % |
| Japones | ja | ja.tzf | 6,9 % (caracter) |
| Kannada | kn | ta-te-kn-ml.tzf | 15,4 % |
| Kazajo | kk | kk-ky.tzf | 7,4 % |
| Jemer | km | en-km.tzf | 7,2 % (caracter) |
| Coreano | ko | ko.tzf | 4,3 % (caracter) |
| Kurdo kurmanji | ku-Kurmanji | ku.tzf | no medido |
| Kirguis | ky | kk-ky.tzf | 9,2 % |
| Lao | lo | th-lo.tzf | 11,8 % (caracter) |
| Leton | lv | lt-lv.tzf | 5,3 % |
| Lituano | lt | lt-lv.tzf | 7,1 % |
| Macedonio | mk | bg-sr-hr-bs-sl-mk.tzf | 5,2 % |
| Malayo | ms | id-ms.tzf | 6,6 % |
| Malayalam | ml | ta-te-kn-ml.tzf | 18,0 % |
| Chino mandarin | zh-Hans | zh.tzf | 9,3 % (caracter) |
| Marathi | mr-Deva | hi-mr-ur.tzf | 18,0 % |
| Mongol | mn | mn.tzf | 12,8 % |
| Noruego bokmal | no-Bokmål | nl-sv-no-da-is-af.tzf | 8,1 % |
| Noruego nynorsk | no-Nynorsk | nl-sv-no-da-is-af.tzf | no medido |
| Odia | or | gu-bn-pa-si-or-as.tzf | 19,9 % |
| Persa | fa | fa.tzf | 9,7 % |
| Polaco | pl | pl-cs-sk.tzf | 7,8 % |
| Portugues | pt | en-es-it-pt.tzf | 6,5 % |
| Punjabi | pa | gu-bn-pa-si-or-as.tzf | 16,9 % |
| Rumano | ro | ro-sq.tzf | 11,5 % |
| Ruso | ru | en-ru-uk.tzf | 6,9 % |
| Serbio | sr | bg-sr-hr-bs-sl-mk.tzf | 6,3 % |
| Cingales | si | gu-bn-pa-si-or-as.tzf | no medido |
| Eslovaco | sk | pl-cs-sk.tzf | 3,8 % |
| Esloveno | sl | bg-sr-hr-bs-sl-mk.tzf | 11,9 % |
| Espanol | es | en-es-it-pt.tzf | 4,9 % |
| Sueco | sv | nl-sv-no-da-is-af.tzf | 14,4 % |
| Tayiko | tg | tg.tzf | 11,1 % |
| Tamil | ta | ta-te-kn-ml.tzf | 33,3 % |
| Tatar | tt | tt-ba.tzf | no medido |
| Telugu | te | ta-te-kn-ml.tzf | 18,8 % |
| Tailandes | th | th-lo.tzf | 8,9 % |

No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el diseno es offline y sobre CPU; no se especifica numero de nucleos ni requisitos minimos de RAM en la informacion disponible.
- Memoria: el repositorio completo ocupa 1,52 GB; cada paquete de idioma individual pesa entre 35 y 50 MB. La RAM necesaria sera aproximadamente la del modelo cargado (INT4) mas el detector ONNX, aunque no se publican cifras exactas.
- GPU: no son necesarias ni se recomienda ninguna en concreto; el formato `.tzf` y la libreria `tinyasr` estan pensados para ejecucion en CPU.
- Cabe en cualquier equipo de consumo, incluidos portatiles y dispositivos Apple con macOS (ZenVoice es una app de dictado para Mac) y, por el tamano de los ficheros, tambien en moviles con el paquete de idioma pertinente.
- Opciones de despliegue: la libreria C `tinyasr` (version 10) carga ficheros `.tzf` y el detector `silero_vad.onnx`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a LLM y no figuran en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, los modelos comparables de ASR multilingue en el ecosistema open source serian Whisper (small/medium) y modelos derivados, pero no se dispone de sus cifras bajo las mismas condiciones de evaluacion, por lo que no se puede afirmar superioridad ni inferioridad.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| TinyASR (BuilderHelm/TelegramMessenger) | no disponible | no disponible | 75 | Apache 2.0 | `.tzf` + ONNX VAD |
| Whisper (variantes) | no disponible en la info | no disponible | no disponible | MIT (segun el proyecto original, no en la info) | no disponible |
| Otros ASR ligeros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento es muy desigual por idioma: desde el 3,8 % de tasa de error en eslovaco hasta el 33,3 % en tamil o el 32,5 % en kurdo central. Los idiomas de escritura compleja y sin espaciado regular (tamil, telugu, malayalam, kannada, marathi, odia) superan el 18 % de error.
- Cinco idiomas no tienen medicion publicada: albanes (`sq`), baskir (`ba`), kurdo kurmanji, noruego nynorsk y cingales. Tampoco aparece medicion propia para uzbeko, vietnamita y turco en la tabla, aunque los codigos aparecen en el listado de idiomas del repositorio.
- La evaluacion se hace sobre habla leida (FLEURS) y con beam 1, sin ajuste; los resultados en habla espontanea, con ruido, acentos o dominio tecnico pueden ser notablemente peores.
- Se ignoran mayusculas y puntuacion en la evaluacion y se excluyen clips con digitos: el modelo no esta validado para formato, precision numerica, ortografia ni normalizacion de entidades.
- Es obligatorio nombrar un idioma por grabacion. La deteccion automatica de idioma no se menciona en la informacion disponible, por lo que no se debe asumir.
- No hay informacion sobre sesgos, contaminacion de datos de entrenamiento ni cobertura dialectal; la variedad de chino y de kuerdu debe seleccionarse expresamente.
- La licencia Apache 2.0 permite uso comercial y redistribucion, con obligacion de mantener el aviso de licencia; no se mencionan restricciones adicionales, pero el modelo base pertenece a Telegram y se distribuye aqui como copia sin modificar para ZenVoice.
- La libreria `tinyasr` se debe compilar desde el repositorio fuente; no se proporcionan librerias precompiladas ni paquetes de PyPI/conda en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/TinyASR
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Perfil del autor: https://huggingface.co/BuilderHelm
- Aplicacion ZenVoice: https://getzenvoice.com
- Libreria `tinyasr` (C, version 10): https://github.com/dkaraush/tinyasr
- Dataset de evaluacion FLEURS: https://huggingface.co/datasets/google/fleurs
