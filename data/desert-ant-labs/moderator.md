# desert-ant-labs/moderator

## Resumen

Moderator es un clasificador de imagenes para moderacion de contenido NSFW desarrollado por Desert-Ant-Labs. Su funcion es puntuar una imagen con un valor continuo entre 0 y 1 que indica la probabilidad de desnudez o actividad sexual, permitiendo decidir con un umbral configurable (0,5 por defecto) si una imagen debe bloquearse antes de subirse o mostrarse. El modelo esta disenado para ejecutarse integramente en el dispositivo, de modo que las imagenes nunca salen del terminal del usuario.

La propuesta diferencial es el despliegue en el borde: los pesos ocupan 9,3 MB en formato Ant Kernels con cuantizacion int8, y el SDK oficial (Swift, Kotlin y JavaScript) los descarga desde Hugging Face en el primer uso y los cachea. El modelo se ha entrenado exclusivamente con datos con licencia y sinteticos, y esta ajustado para no marcar como NSFW fotografias reales de banadores y lenceria, reduciendo falsos positivos en casos legitimos.

La salida no es solo una puntuacion global: el modelo devuelve confianza por region (pezones, genitales, nalgas, desnudez y acto sexual), lo que permite aplicar politicas granulares como permitir torso desnudo pero bloquear genitales expuestos. Es relevante ahora porque la moderacion en el cliente evita enviar imagenes privadas a servidores externos, un requisito creciente de privacidad y cumplimiento normativo en aplicaciones moviles y web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imagenes; el SDK construye un modelo Core ML a partir de Ant Kernels) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen) |
| Tipos de cuantizacion | int8 (formato Ant Kernels) |
| Idiomas soportados | no disponible (modelo de vision, sin salida de texto) |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | Ant Kernels (`ant/moderator.antk`, int8, 9,3 MB) |
| Resolucion de entrada | no disponible; imagenes de mas de 2^25 pixeles (33,5 millones) se reducen al decodificar manteniendo el aspecto |
| Tarea | image-classification (moderacion de contenido NSFW) |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node |
| Version de pesos | v1.3.0 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo: no se especifica si es una CNN, un transformer de vision o un hibrido, ni el numero de parametros o capas. Lo que si se documenta es el pipeline de inferencia: el SDK puntua varios recortes (crops) de la imagen y toma el maximo como puntuacion final. El ajuste `quality` controla cuantos recortes se evaluan: `fast` puntua un recorte central (pensado para fotogramas de video), `balanced` puntua cuatro teselas multiescala y `accurate` puntua esas teselas y sus reflejos, que es la configuracion con la que se evalua el modelo.

Sobre los datos de entrenamiento, la unica informacion disponible es que se ha entrenado solo con datos con licencia y sinteticos, y que esta ajustado para aprobar fotografias reales de banadores y lenceria mientras marca desnudez y contenido sexual reales. No se indican el numero de imagenes, la composicion del dataset, ni si hubo tecnicas de ajuste fino como RLHF o DPO (poco habituales en clasificacion de imagenes). Tampoco se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion binaria de NSFW con umbral configurable (0,5 por defecto) y puntuacion continua de 0 a 1.
- Puntuacion por region: `nipples`, `genitals`, `buttocks`, `nude` y `sexAct`, con una confianza independiente por region.
- Politicas de moderacion configurables: `standard` y `allowTopless` (ignora el pecho desnudo aislado, pero sigue marcando genitales, nalgas, desnudez total y acto sexual).
- Control de calidad/velocidad mediante tres modos de evaluacion (`fast`, `balanced`, `accurate`) que determinan el numero de recortes puntuados.
- Procesamiento en el dispositivo en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador (WebAssembly sobre Ant Kernels) y Node (binarios precompilados para linux-x64, linux-arm64 y darwin-arm64).
- Lectura coherente de pixeles entre plataformas: decodificacion respetando la orientacion EXIF, ignorando el canal alfa (el pixel transparente cuenta como el color subyacente) y reduccion de imagenes de mas de 33,5 millones de pixeles.
- Cancelacion cooperativa: cancelar la tarea en curso detiene el analisis y lanza `CancellationError`.
- Sin capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: es exclusivamente un clasificador de imagenes.

## Casos de uso

- Moderacion previa a la subida en aplicaciones moviles: el SDK analiza la imagen en el dispositivo antes de enviarla al servidor; si `isNSFW` es verdadero con el umbral configurado, se bloquea o se difumina la miniatura sin que la foto salga del telefono, lo que reduce costes de servidor y cumple requisitos de privacidad.
- Difuminado automatico en clientes de mensajeria: con el modo `fast` (un recorte central) se puede puntuar cada fotograma de video o cada imagen recibida y aplicar un blur local antes de mostrarla, dejando al usuario la opcion de revelarla.
- Politicas granulares por tipo de contenido: con las puntuaciones por region se puede implementar una regla `allowTopless` (permitir torso desnudo en una red social de playa) mientras se siguen bloqueando genitales, nalgas y acto sexual, algo imposible con un clasificador binario.
- Moderacion en el navegador para plataformas UGC: la build WebAssembly permite analizar imagenes en el cliente antes de mostrarlas en un foro o galeria, sin exponer las imagenes a un servicio de moderacion externo.
- Filtrado de datasets y pipelines de entrenamiento: en un pipeline en Node (con `sharp` para decodificar a pixeles crudos) se puede pasar un corpus de imagenes por el modelo y descartar las que superen el umbral antes de usarlas para entrenar o publicar.
- Control parental en dispositivos: integrado en una app de escritorio o movil, el modelo puede interceptar imagenes abiertas desde el navegador o el gestor de archivos y aplicar una pantalla de aviso cuando la puntuacion supera el umbral.
- Cumplimiento en entornos sin conectividad o con requisitos de residencia de datos: al ejecutarse en local en Linux, Windows, Android e iOS, encaja en despliegues donde no se permite enviar contenido de usuario a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (AUC, precision, recall, F1) ni comparaciones con otros clasificadores. Solo se indica cualitativamente que el modelo esta ajustado para aprobar fotografias reales de banadores y lenceria y que la configuracion de evaluacion es `quality=accurate`. Tambien se advierte de que las puntuaciones por region ordenan imagenes pero no son probabilidades calibradas: un 0,8 no equivale a un 80 % de probabilidad.

## Requisitos de hardware

- VRAM/almacenamiento: los pesos ocupan 9,3 MB en int8, por lo que el modelo cabe en cualquier dispositivo con unos pocos megabytes libres; no se especifica el pico de memoria durante la inferencia.
- GPU recomendadas: no aplica en el sentido habitual; el modelo esta pensado para CPU/NPU en dispositivos moviles y de escritorio. En iOS/macOS el SDK construye un modelo Core ML, que puede aprovechar el Neural Engine; en el resto de plataformas se ejecuta sobre Ant Kernels.
- Cabe en GPU de consumo: si, con un consumo de memoria despreciable, aunque el caso de uso objetivo es el dispositivo, no la GPU dedicada.
- Opciones de despliegue: SDK oficial de Desert-Ant-Labs para Swift (Swift Package Manager, producto `Moderator`), Kotlin (`ai.desertant:moderator`, BOM 7.0.1) y JavaScript (`@desert-ant-labs/moderator` para navegador y `/native` para Node). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagenes de este tipo.
- Latencia y throughput: no disponibles. El modo `fast` (un recorte) esta pensado para fotogramas de video, lo que sugiere latencias bajas, pero no se publican cifras.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia de categoria, existen clasificadores NSFW de codigo abierto como los basados en CLIP o en redes convolucionales, pero no se dispone de datos de este modelo para establecer una comparacion rigurosa en parametros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto/entrada | Licencia | Despliegue | Datos de rendimiento |
|---|---|---|---|---|---|
| desert-ant-labs/moderator | no disponible (9,3 MB int8) | imagen; recortes multiescala | source-available | on-device (Core ML, Ant Kernels, WASM) | no disponible |
| Clasificadores NSFW open source basados en CLIP | no disponible | imagen | variable | servidor/GPU | no disponible en esta ficha |
| Clasificadores NSFW open source basados en CNN | no disponible | imagen | variable | servidor/CPU | no disponible en esta ficha |

## Limitaciones y advertencias

- Licencia source-available (`desert-ant-labs-source-available`), no open source: hay que revisar los terminos en https://license.desertant.com/ antes de cualquier uso comercial o redistribucion.
- Las puntuaciones por region no son probabilidades calibradas; el umbral debe ajustarse con datos propios del dominio de la aplicacion.
- El umbral por defecto (0,5) es un compromiso: subirlo reduce falsos positivos pero aumenta los NSFW no detectados.
- El modelo solo cubre desnudez y actividad sexual; no detecta violencia, odio, ni otras categorias de moderacion.
- El canal alfa se ignora: un pixel transparente cuenta como el color subyacente. En Android hay que decodificar con `inPremultiplied = false` para conservar el color bajo la transparencia.
- Las imagenes de mas de 33,5 millones de pixeles se reducen al decodificar, por lo que detalles finos en imagenes muy grandes pueden perderse.
- No hay informacion sobre sesgos demograficos, sesgos por tono de piel, ni sobre el comportamiento con ilustraciones, anime o imagenes generadas por IA; la model card solo menciona el ajuste con banadores y lenceria reales.
- No se documenta el riesgo de alucinacion en el sentido de generacion de texto, pero si el riesgo de falsos positivos y falsos negativos inherente a cualquier clasificador.
- La licencia y el repositorio indican `not-for-all-audiences`: el propio modelo trata contenido para adultos, lo que puede afectar a su distribucion en algunas plataformas.
- El SDK descarga los pesos desde Hugging Face en el primer uso; en entornos sin red o con proxy hay que prever el cacheo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/moderator
- Pesos v1.3.0: https://huggingface.co/desert-ant-labs/moderator/tree/v1.3.0
- Demo: https://desertant.com/models/moderator/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y cacheo del modelo: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
- Licencia: https://license.desertant.com/
