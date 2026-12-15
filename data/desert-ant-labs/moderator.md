# desert-ant-labs/moderator

## Resumen

Moderator es un modelo de clasificacion de imagenes desarrollado por desert-ant-labs, especializado en deteccion on-device de contenido NSFW (desnudez y actividad sexual). A diferencia de los clasificadores basados en modelos de lenguaje multimodal de gran tamano, Moderator es un modelo compacto (9,3 MB en int8) disenado para ejecutarse localmente en el dispositivo del usuario, de modo que las imagenes nunca abandonan el terminal. Devuelve una puntuacion continua de 0 a 1, una decision booleana segun un umbral configurable (0,5 por defecto) y puntuaciones por region anatomica (pezones, genitales, nalgas, desnudez y actividad sexual).

El modelo se distribuye a traves de SDKs nativos para Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android), JavaScript/TypeScript (navegador via WebAssembly y Node con builds nativos para linux-x64, linux-arm64 y darwin-arm64), y soporta tambien Linux y Windows mediante pixeles decodificados. Su relevancia actual radica en que permite moderacion de contenido en el borde (edge) sin coste de servidor ni envio de datos sensibles a terceros, un requisito habitual en aplicaciones de mensajeria, redes sociales y plataformas UGC con regulacion de privacidad estricta.

El modelo se entrena exclusivamente con datos con licencia y sinteticos, y esta ajustado para no marcar falsos positivos en fotos reales de bano y lenceria. La licencia es source-available propietaria de desert-ant-labs, no open source en sentido estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imagenes; el SDK compila un modelo Core ML en Swift y ejecuta Ant Kernels en el resto de plataformas) |
| Parametros totales | no disponible (pesos de 9,3 MB en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | int8 (formato Ant Kernels) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | desert-ant-labs-source-available (propietaria, source-available) |
| Formato de pesos | Ant Kernels (`.antk`, int8); el SDK de Swift genera un modelo Core ML a partir de este fichero |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del clasificador (no se especifica si es una CNN, un ViT o un hibrido). Lo que si se documenta es el pipeline de inferencia: el SDK puntua varios recortes (crops) de la imagen y toma el maximo como puntuacion final. El ajuste `quality` controla cuantos recortes se evaluan: `fast` puntua un recorte central (pensado para fotogramas de video), `balanced` puntua cuatro teselas multiescala y `accurate` (configuracion de evaluacion) puntua esas teselas mas sus reflejos.

El entrenamiento se realizo unicamente con datos con licencia y datos sinteticos, segun indica la model card. No se especifica el numero de imagenes, la composicion del dataset ni si hubo fases de ajuste fino o calibracion. El modelo esta explicitamente ajustado para aprobar fotos reales de trajes de bano y lenceria mientras marca desnudez y contenido sexual reales. Las puntuaciones por region se presentan como rankings, no como probabilidades calibradas (un 0,8 no implica un 80 % de probabilidad).

## Capacidades

- Clasificacion binaria de contenido NSFW con puntuacion continua de 0 a 1 y umbral configurable (0,5 por defecto).
- Puntuacion por region anatomica: `nipples`, `genitals`, `buttocks`, `nude` y `sexAct`.
- Politicas configurables: `standard` y `allowTopless` (ignora el torso desnudo aislado pero sigue marcando genitales, nalgas, desnudez total y actividad sexual).
- Control de calidad/velocidad mediante el ajuste `quality` (`fast`, `balanced`, `accurate`).
- Procesamiento on-device: las imagenes no salen del dispositivo.
- Lectura consistente de pixeles entre plataformas (ignora alfa, aplica orientacion EXIF, reduce imagenes de mas de 2^25 pixeles manteniendo relacion de aspecto).
- Cancelacion cooperativa de la tarea de analisis (lanza `CancellationError` en Swift).
- No soporta texto, tool calling, agentes ni capacidades multilingues: es exclusivamente un clasificador de imagenes.

## Casos de uso

- Moderacion de subidas en aplicaciones UGC: el SDK puntua cada imagen antes de enviarla al servidor y aplica desenfoque o bloqueo si supera el umbral, evitando transmitir contenido sensible y reduciendo costes de moderacion en backend.
- Mensajeria privada y redes sociales: filtrado en el cliente de fotos recibidas o enviadas, con la ventaja de que las imagenes nunca abandonan el dispositivo, lo que facilita el cumplimiento de normativas de privacidad.
- Plataformas con politicas diferenciadas por region: usando `allowTopless` o umbrales distintos por mercado, el modelo permite implementar politicas como permitir torso desnudo pero bloquear genitales o actividad sexual.
- Moderacion de fotogramas de video en directo: con `quality: fast` (un recorte central) se puede puntuar cada fotograma con baja latencia en el propio dispositivo.
- Aplicaciones infantiles y control parental: deteccion automatica de imagenes inapropiadas en galerias o feeds antes de mostrarlas, sin depender de servicios en la nube.
- Pipelines de moderacion en servidor Node: mediante el subpath `/native` (linux-x64, linux-arm64, darwin-arm64) se puede integrar el clasificador en un backend Node sin GPU, con pesos de 9,3 MB.
- Aplicaciones de escritorio en Linux y Windows: pasando pixeles RGB(A) decodificados al SDK se puede moderar contenido local en clientes de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; los pesos ocupan 9,3 MB en int8 y la inferencia se ejecuta en CPU/GPU integrada o en el runtime del dispositivo.
- GPU recomendadas: no se requiere GPU dedicada. En Swift se compila a Core ML (aprovecha Neural Engine/GPU de Apple cuando esta disponible); en el resto de plataformas se ejecutan Ant Kernels (WebAssembly en navegador, builds nativos en Node).
- Cabe en cualquier dispositivo consumer: moviles iOS/Android, navegadores, Raspberry Pi y equipos de escritorio sin GPU.
- Opciones de despliegue: SDKs oficiales de Swift, Kotlin y JavaScript/TypeScript; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. La model card indica que `fast` puntua un recorte y `accurate` ocho (cuatro teselas mas sus reflejos), pero no publica tiempos por imagen.
- Memoria: las imagenes de mas de 2^25 pixeles (33,5 millones, p. ej. 8192 x 4096) se reducen a ese tamano al decodificar para acotar el consumo de memoria.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas frente a otros clasificadores NSFW (como NSFW-detector de GantMan o clasificadores basados en CLIP) en la informacion proporcionada. La principal diferencia cualitativa documentada es el despliegue on-device multiplataforma con SDKs nativos y pesos de 9,3 MB, frente a alternativas que suelen requerir PyTorch o servicios en la nube.

| Modelo | Parametros | Contexto | Licencia | Despliegue on-device |
|---|---|---|---|---|
| Moderator (desert-ant-labs) | no disponible (9,3 MB int8) | no aplica | source-available propietaria | Si (iOS, Android, navegador, Node, Linux, Windows) |
| Alternativas NSFW basadas en CLIP | no disponible | no aplica | variable | No documentado |
| Clasificadores NSFW en PyTorch | no disponible | no aplica | variable | No documentado |

## Limitaciones y advertencias

- Las puntuaciones por region no estan calibradas como probabilidades: un 0,8 no equivale a un 80 % de probabilidad, solo a un ranking.
- Riesgo de falsos positivos y falsos negativos dependiente del umbral; la model card recomienda ajustar `threshold` segun la politica de cada producto.
- El modelo solo evalua imagenes; no procesa texto, audio ni video de forma nativa (el video requiere extraer fotogramas).
- La licencia es source-available propietaria (`desert-ant-labs-source-available`), no open source; es necesario revisar los terminos en https://license.desertant.com/ antes de uso comercial.
- El modelo se descarga pesos de Hugging Face en el primer uso y los cachea; en entornos sin red o con proxies restrictivos hay que prever la distribucion de los 9,3 MB.
- En Android, para conservar el color bajo pixeles transparentes hay que decodificar con `inPremultiplied = false`; un `Bitmap` premultiplicado pierde esa informacion.
- En Swift sobre Linux y Windows no se aceptan imagenes directamente: hay que pasar pixeles decodificados (`ImagePixels`).
- El modelo esta marcado como `not-for-all-anecdotes` (etiqueta `not-for-all-audiences`), lo que refleja que su dominio de entrenamiento incluye contenido sensible.
- No se documentan sesgos especificos ni evaluaciones por demografia, iluminacion o tipo de cuerpo; conviene validar con un conjunto propio antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/moderator
- Pesos v1.3.0: https://huggingface.co/desert-ant-labs/moderator/tree/v1.3.0
- Demo: https://desertant.com/models/moderator/
- Repositorio SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Licencia: https://license.desertant.com/
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y cache: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
