# desert-ant-labs/toxic

## Resumen

Toxic es un clasificador de texto multilingüe especializado en detección de discurso de odio, abuso y amenazas, desarrollado por Desert Ant Labs. El modelo está diseñado para funcionar íntegramente en el dispositivo (on-device), sin enviar texto a servidores externos, lo que lo hace adecuado para moderación de contenido en aplicaciones móviles, de escritorio y web. Cubre 35 idiomas y clasifica el contenido en tres cabeceras de contenido (HATEFUL, ABUSIVE, THREAT) y ocho cabeceras de colectivo objetivo (RACE, RELIGION, NATIONAL_ETHNIC_ORIGIN, SEXUAL_ORIENTATION, GENDER, DISABILITY, AGE, OTHER).

La arquitectura es un modelo compacto de tipo embedding + graph optimizado para inferencia en el edge: la tabla de embeddings se almacena en 4 bits (50 MB) y el grafo se compila en Core ML (8 bits, 43 MB) para plataformas Apple y LiteRT/TFLite (8 bits, 44 MB) para Android, Linux, Windows, Node y navegador. En un iPhone 16 Pro, el modelo puntúa un mensaje corto en 2,0 ms, lo que lo sitúa como una opción de triaje en tiempo real para moderación previa a la publicación.

El modelo se encuentra en estado beta (versión de pesos v0.2.2) y su licencia es propietaria de tipo source-available (desert-ant-labs-source-available), no open source. Su relevancia actual radica en la creciente demanda de moderación de contenido local y con baja latencia, sin dependencia de APIs en la nube y con cumplimiento de privacidad por diseño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de clasificación de texto con embedding table + grafo optimizado para edge (Core ML / LiteRT); no se especifica la topología interna (transformer u otra) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens por ventana (aprox. 80 palabras); textos largos se procesan con ventanas solapadas |
| Tipos de cuantizacion | 8 bits en las capas del grafo (Core ML y LiteRT); 4 bits en la tabla de embeddings (toxic_table.bin) |
| Idiomas soportados | 35 idiomas (ar, bg, ca, cs, da, de, el, en, es, et, fi, fr, he, hi, hr, hu, id, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh) |
| Licencia | desert-ant-labs-source-available (propietaria, source-available) |
| Formato de pesos | Core ML compilado (.mlmodelc), LiteRT/TFLite (.tflite), tabla de embeddings binaria (.bin), tokenizer binario (.bin); también se mencionan ONNX y Core ML en los tags |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna (tipo de transformer, número de capas, dimensión oculta o mecanismo de atención) en la información proporcionada. El modelo se distribuye como un grafo compilado con una tabla de embeddings separada: la tabla se almacena en 4 bits (50 MB) y el SDK realiza la búsqueda de tokens y alimenta el grafo, que tiene sus capas cuantizadas a 8 bits. En Apple, todos los operadores se ejecutan en la Neural Engine; en el resto de plataformas se usa LiteRT.

Tampoco se especifican los datos de entrenamiento (número de tokens, composición del corpus, si hubo RLHF/DPO o ajuste fino supervisado). La model card indica que los umbrales por defecto de cada cabecera se eligieron sobre texto de validación, lo que sugiere un proceso de calibración supervisado, pero no se detalla la metodología de entrenamiento ni las fuentes de datos. El modelo se encuentra en estado beta y la versión de pesos documentada es v0.2.2.

## Capacidades

- Clasificación de contenido tóxico en tres dimensiones: HATEFUL (incitación al odio o violencia contra un grupo), ABUSIVE (lenguaje insultante o degradante) y THREAT (amenaza de violencia).
- Identificación del colectivo objetivo en textos hateful mediante ocho cabeceras: RACE, RELIGION, NATIONAL_ETHNIC_ORIGIN, SEXUAL_ORIENTATION, GENDER, DISABILITY, AGE y OTHER.
- Salida de probabilidades (0–1) por cada cabecera, umbrales por cabecera y lista de cabeceras activadas (`flagged`).
- Procesamiento multilingüe en 35 idiomas, incluyendo árabe, chino, japonés, coreano, hindi, tailandés, vietnamita, hebreo, turco, ruso y la mayoría de lenguas europeas.
- Ejecución on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Procesamiento de textos largos mediante ventanas solapadas de 128 tokens, asignando al texto la puntuación máxima de cualquiera de sus ventanas.
- Umbrales configurables por cabecera para ajustar la sensibilidad (subir para flaggear menos, bajar para flaggear más).
- No se mencionan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es exclusivamente un clasificador.

## Casos de uso

- Moderación previa a la publicación en redes sociales y foros: el SDK analiza el comentario antes de enviarlo y, si `isToxic` es verdadero, retiene el mensaje para revisión humana, con latencia de 2,0 ms en iPhone 16 Pro.
- Filtrado en aplicaciones de mensajería y chats: integración en el cliente móvil para advertir al autor antes de enviar un mensaje abusivo, sin enviar el texto a servidores externos.
- Moderación en plataformas de vídeo y streaming: análisis de comentarios y chats en directo en el dispositivo del usuario o en el servidor Node, con ventanas de 128 tokens para mensajes cortos.
- Cumplimiento normativo y privacidad: aplicaciones que deben moderar contenido sin transferir texto a terceros (sector sanitario, educativo o administración pública), aprovechando que el texto permanece en el dispositivo.
- Triaje en pipelines de moderación existentes: uso del clasificador como primera etapa de bajo coste para descartar contenido claramente tóxico antes de enviar el resto a modelos más grandes o a revisores humanos.
- Aplicaciones de control parental: detección de abuso y amenazas en mensajes recibidos por menores, con identificación del colectivo objetivo para contextualizar la alerta.
- Análisis de reseñas y comentarios en comercio electrónico: filtrado automatizado de reseñas con lenguaje abusivo en 35 idiomas, con ejecución en el navegador mediante el paquete JavaScript.
- Investigación en ciencias sociales y moderación: clasificación por lotes de corpus multilingües en local, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una latencia de 2,0 ms por mensaje corto en un iPhone 16 Pro, sin métricas de precisión, recall, F1 ni comparaciones con otros clasificadores.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo ocupa aproximadamente 43 MB (Core ML) o 44 MB (LiteRT) para el grafo, más 50 MB para la tabla de embeddings en 4 bits, con un total de repo de 1,1 GB (incluye todas las variantes y metadatos).
- GPU recomendadas: no requiere GPU dedicada; en Apple se ejecuta en la Neural Engine; en Android, Linux, Windows y Node usa LiteRT (CPU/GPU/NPU según el runtime); en navegador usa LiteRT.js con WebGPU/WebAssembly según disponibilidad.
- Cabe en cualquier dispositivo consumer: iPhone, iPad, Mac, Apple TV, Vision Pro, móviles Android, PC convencionales y navegadores modernos.
- Opciones de despliegue: SDKs oficiales Swift (Core ML), Kotlin (LiteRT) y JavaScript/TypeScript (LiteRT.js para navegador y núcleo nativo para Node); los pesos se descargan de Hugging Face en el primer uso y se cachean.
- Latencia: 2,0 ms por mensaje corto en iPhone 16 Pro (Neural Engine). No se dispone de datos de throughput ni de latencia en otras plataformas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, existen clasificadores de toxicidad multilingües de código abierto (por ejemplo, variantes de XLM-R o modelos de la familia BERT afinados para hate speech), pero no se han proporcionado datos de rendimiento, tamaño ni licencia de esos modelos en esta ficha, por lo que no se puede establecer una comparación cuantitativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Despliegue edge |
|---|---|---|---|---|
| Toxic (desert-ant-labs) | no disponible | 128 tokens/ventana | source-available propietaria | Sí (Core ML, LiteRT, navegador, Node) |
| Alternativas open source de clasificación de toxicidad | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo en estado beta (v0.2.2): la API y los pesos pueden cambiar sin garantías de estabilidad.
- Licencia propietaria source-available (desert-ant-labs-source-available): no es open source; es necesario revisar los términos en https://license.desertant.com/ antes de un uso comercial.
- Ventana de 128 tokens (aprox. 80 palabras): los textos largos se evalúan por ventanas solapadas y se asigna la puntuación máxima, lo que puede sobredimensionar la toxicidad de un documento largo por un fragmento aislado.
- No se han publicado métricas de precisión, recall ni F1: no es posible evaluar cuantitativamente el riesgo de falsos positivos y falsos negativos.
- Riesgo de sesgos: no se documenta la composición del corpus de entrenamiento ni se han publicado evaluaciones de equidad por idioma, dialecto o colectivo.
- Cobertura lingüística desigual: aunque se declaran 35 idiomas, no se especifica el rendimiento por idioma; los idiomas con menos recursos podrían tener una precisión inferior.
- El SDK no normaliza el texto (no pasa a minúsculas, no recorta ni elimina puntuación, emoji o marcado): el rendimiento puede variar según el preprocesado que aplique la aplicación.
- Dependencia de la descarga de pesos desde Hugging Face en el primer uso: requiere conectividad inicial y gestión de caché.
- No apto para generación de texto, razonamiento ni otras tareas distintas de la clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/toxic
- Pesos v0.2.2: https://huggingface.co/desert-ant-labs/toxic/tree/v0.2.2
- Demo: https://desertant.com/models/toxic/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/toxic.md
- Licencia: https://license.desertant.com/
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y caché de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
