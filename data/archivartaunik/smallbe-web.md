# archivartaunik/SmallBE-web

## Resumen

SmallBE-web es un paquete de artefactos web (no un unico modelo) publicado por el usuario archivartaunik para la pagina «Bielorrusian voz en el navegador» (tuteishygpt.pro/tools/holas/). Combina dos piezas principales: un modelo de sintesis de voz (TTS) en ONNX INT8, obra del proyecto tuteishygpt, con 4 voces y 22 emociones; y un modelo de reconocimiento automatico del habla (ASR) `en-ru-be.tzf` derivado de `small_be_asr`, afinado a partir del proyecto tinyasr, que cubre bielorruso, ruso e ingles. El repositorio ocupa unos 0,1 GB.

Su relevancia practica reside en la distribucion: los pesos y motores llegan comprimidos en gzip y troceados en partes de hasta 8 MB descritas por `models/manifest.json` (orden, tamanos y SHA-256), de modo que todo se carga y se ejecuta en el propio navegador mediante WebAssembly y ONNX Runtime Web. El texto y el audio no salen del dispositivo, lo que abre la puerta a dictado, lectura de articulos o apoyo linguistico bielorruso en sitios estaticos sin coste de inferencia en servidor.

El modelo cubre tres de los origenes linguisticos menos atendidos en el ecosistema de voz: el bielorruso (be) como idioma principal, y ruso (ru) e ingles (en) en la parte de reconocimiento. La model card declara arquitectura de sintesis basada en liltts (Apache-2.0) y un motor ASR basado en tinyasr (GPL-3.0-or-later); las cifras de parametros y longitud de contexto no se indican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en liltts (arquitectura de liltts, Apache-2.0); ASR basado en tinyasr (WebAssembly); fonemizador `be-phonemizer` con modelo de acentos StressML (int8) |
| Parametros totales | No disponible (el dato no aparece en la model card ni en la informacion del repositorio) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TTS: ONNX INT8; ASR: pesos `en-ru-be.tzf` para el motor tinyasr; StressML: conversión declarada de float32 a int8 |
| Idiomas soportados | Bielorruso (be), ruso (ru) e ingles (en); el TTS se orienta al bielorruso y el ASR cubre los tres idiomas |
| Licencia | Mixta (`mixed-see-readme`): TTS bajo CC BY-NC-ND 4.0; ASR bajo GPL-3.0-or-later; tinyasr bajo GPL-3.0-or-later; Silero VAD y ONNX Runtime Web bajo MIT; g2p-wasm bajo LGPL-3.0-only; diccionario GrammarDB bajo CC BY-SA 4.0; diccionarios de acentos BelVoice LGPL-3.0; StressML LGPL-3.0 |
| Formato de pesos | ONNX (INT8) para TTS, `.tzf` para ASR, WebAssembly para los motores; todo distribuido en gzip y troceado en partes de hasta 8 MB con manifiesto SHA-256 |

## Arquitectura y entrenamiento

El componente de sintesis sigue la arquitectura de liltts (libreria del proyecto skypro1111, licencia Apache-2.0) y se distribuye como modelo ONNX cuantizado a INT8. Delante del sintetizador hay una cadena de procesamiento linguistico implementada en WebAssembly: un fonemizador `be-phonemizer` derivado de belg2p-rs y BelG2P (LGPL-3.0), normalizacion de texto tomada de uhlas-tts (MIT, Evgen Bodunov), un modelo de acentos StressML de BelVoice convertido a int8 y diccionarios de acentos y de pronunciacion generados a partir de GrammarDB (CC BY-SA 4.0) y de las redes gramaticales construidas con GrammarDB, UD Belarusian HSE y las Wikipedias en bielorruso. El autor informa de que el modelo TTS ofrece 4 voces y 22 emociones, aunque no detalla el tamano, el dataset ni el numero de horas de entrenamiento.

El componente de reconocimiento usa el motor tinyasr (dkaraush/tinyasr, GPL-3.0-or-later) compilado a WebAssembly —se incluyen cuatro variantes: `tinyasr`, `tinyasr-mt`, `tinyasr-relaxed` y `tinyasr-mt-relaxed`— junto con el fichero de pesos `en-ru-be.tzf` procedente de `small_be_asr`, afinado sobre tinyasr. La deteccion de actividad de voz recae en Silero VAD (MIT) y la ejecucion en ONNX Runtime Web (MIT). No se documentan detalles sobre composicion del dataset de entrenamiento, uso de tecnicas de alineamiento o datos de post-entrenamiento.

## Capacidades

- Sintesis de voz en bielorruso con cuatro voces y veintidos emociones declaradas por el autor.
- Reconocimiento automatico del habla en bielorruso, ruso e ingles en un unico fichero de pesos (`en-ru-be.tzf`).
- Ejecucion en el navegador del usuario mediante WebAssembly y ONNX Runtime Web, sin envio de texto ni audio a servidores.
- Deteccion de voz (VAD) integrada con Silero VAD para segmentar audio antes de transcribir.
- Modulo de fonemizacion y asignacion de acentos para bielorruso, con normalizacion de texto y diccionarios derivados de GrammarDB.
- Carga perezosa mediante un manifiesto (`models/manifest.json`) que verifica la integridad de cada trozo con SHA-256 y ordena su ensamblado.
- Variantes relajadas del motor ASR (`tinyasr-relaxed`, `tinyasr-mt-relaxed`) que permiten ajustar el comportamiento del reconocimiento.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision ni audio generativo mas alla de la sintesis indicada.

## Casos de uso

- Lectura accesible de articulos bielorrusos en un sitio web: el navegador descarga los trozos ONNX de TTS por demanda y sintetiza el texto del articulo en el dispositivo; el modelo es adecuado porque el unico soporte linguistico realmente cubierto en sintesis es el bielorruso y no requiere servidor.
- Dictado y transcripcion de notas en bielorruso dentro de formularios web: se integra un boton que graba con la API del navegador, segmenta con Silero VAD y transcribe con el fichero `en-ru-be.tzf`; es adecuado porque el modelo ASR reconoce be, ru y en sin salir de la pagina.
- Subtitulado en directo de video en bielorruso: con los cuatro motores WASM disponibles se puede elegir una variante relajada para reducir carga de CPU y emitir subtitulos en el navegador.
- Apoyo linguistico en entornos de baja conectividad o con requisitos de privacidad: como todo el procesamiento ocurre en el cliente, encaja en kioscos, aulas o dispositivos personales donde no se puede enviar audio a un tercero.
- Prototipado de interfaces de voz para aplicaciones de aprendizaje del bielorruso: permite practicar pronunciacion y dictado en un mismo componente, con voces y emociones para articular el resultado.
- Despliegue en sitios estaticos (GitHub Pages, Cloudflare Pages, servidores CDN) sin backend: la distribucion gzip troceada en menos de 8 MB y el manifiesto con SHA-256 encajan con la carga progresiva y la verificacion de integridad en CDN.
- Integracion en herramientas de transcripcion mixtas ru/en orientadas a publico que maneja los tres idiomas: el fichero unificado `en-ru-be.tzf` evita mantener tres modelos separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: al ejecutarse en el navegador mediante WebAssembly y ONNX Runtime Web, no se asigna VRAM; el consumo es de memoria del sistema (heap del navegador). No se indican cifras concretas de memoria.
- CPU recomendada: cualquier CPU de escritorio o portatil moderna; las variantes `relaxed` de tinyasr estan pensadas para escenarios con menos margen de computo segun la model card.
- GPU: no se documenta uso de GPU. No hay memoria de A100, H100 ni RTX 4090 documentada para este paquete.
- Cabe en hardware de consumo: por diseno si, porque la inferencia es en cliente y los artefactos estan troceados en partes de hasta 8 MB sobre un repositorio de 0,1 GB.
- Opciones de despliegue: solo cliente web mediante WebAssembly y ONNX Runtime Web; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SmallBE-web (este repositorio) | Paquete TTS + ASR en WASM/ONNX | be, ru, en | no disponible | no disponible | mixta (CC BY-NC-ND 4.0 para TTS, GPL-3.0-or-later para ASR y tinyasr, MIT/LGPL-3.0/CC BY-SA 4.0 para componentes) | Hugging Face, repo de 0,1 GB |
| `small_be_asr` (archivartaunik) | Modelo ASR | be (y variantes ru/en en el fichero en-ru-be) | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| tinyasr (dkaraush) | Motor ASR WebAssembly | no disponible | no disponible | no disponible | GPL-3.0-or-later | GitHub |
| liltts (skypro1111) | Arquitectura TTS | no disponible | no disponible | no disponible | Apache-2.0 | GitHub |

No se dispone de comparativa medida con otros paquetes de voz en bielorruso porque no se ofrecen cifras de calidad en la informacion disponible.

## Limitaciones y advertencias

- La licencia del modelo TTS es CC BY-NC-ND 4.0: prohibe uso comercial y obras derivadas; no es apta para productos comerciales sin permiso del autor.
- El ASR y el motor tinyasr estan bajo GPL-3.0-or-later, licencia copyleft que afecta a la distribucion combinada si se integra en un producto propietario.
- Los componentes de fonemizacion y acentos tienen licencias LGPL-3.0 y LGPL-3.0-only, y los diccionarios derivados de GrammarDB son CC BY-SA 4.0; hay que cumplir obligaciones de atribucion y de compartir bajo la misma licencia los datos derivados.
- La model card no documenta la composicion del dataset de entrenamiento, por lo que no se conoce el equilibrio de las tres lenguas ni la cobertura dialectal del bielorruso.
- Al tratarse de modelos pequenos y de ejecucion en cliente, la calidad de sintesis y de transcripcion puede degradarse con ruido, vocabulario tecnico o acentos no representados; no se aportan datos de evaluacion.
- No hay cifras de latencia ni de memoria para distintos dispositivos, de modo que el rendimiento es dificil de presupuestar.
- La deteccion de voz depende de Silero VAD (MIT); los errores de segmentacion afectan directamente a la transcripcion de audio continuo.
- El repositorio tiene muy poca actividad publica (0 descargas y 0 likes en la informacion proporcionada) y fue creado el mismo dia de la consulta; conviene verificar su mantenimiento.
- El contenido de la model card clasifica el modelo como `text-to-speech` en la pipeline de Hugging Face, pero el repositorio no contiene un unico modelo: es un paquete con dos modelos Mezclados, por lo que las integraciones automaticas deben leer el manifiesto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/archivartaunik/SmallBE-web
- Pagina de la aplicacion: https://tuteishygpt.pro/tools/holas/
- Manifiesto de los ficheros: https://huggingface.co/archivartaunik/SmallBE-web/blob/main/models/manifest.json
- Licencias en el repositorio: https://huggingface.co/archivartaunik/SmallBE-web/blob/main/README.md
- Modelo de reconocimiento base: https://huggingface.co/archivartaunik/small_be_asr
- Motor tinyasr: https://github.com/dkaraush/tinyasr
- Firmware concreto de tinyasr citado en la model card: https://github.com/dkaraush/tinyasr/tree/38aa5d9370674cf8be4a9643c2b6db18cdbde9ab
- Silero VAD: https://github.com/snakers4/silero-vad
- ONNX Runtime Web: https://github.com/microsoft/onnxruntime
- Fonemizador `be-phonemizer`: https://github.com/tuteishygpt/Live_be_translation/tree/8d2d876c97e95dfddef0517f98425126f20838c8/phonemizer
- GrammarDB: https://github.com/Belarus/GrammarDB
- BelVoice: https://github.com/Belarus/BelVoice
- belg2p-rs: https://github.com/idegterov/belg2p-rs
- BelG2P: https://github.com/Belarus/BelG2P
- uhlas-tts: https://github.com/molind/uholas-tts
- liltts (arquitectura TTS): https://github.com/skypro1111/liltts
- Licencia CC BY-NC-ND 4.0: https://creativecommons.org/licenses/by-nc-nd/4.0/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia GPL-3.0: https://www.gnu.org/licenses/gpl-3.0.html
- Licencia LGPL-3.0: https://www.gnu.org/licenses/lgpl-3.0.html
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia MIT: https://opensource.org/licenses/MIT
