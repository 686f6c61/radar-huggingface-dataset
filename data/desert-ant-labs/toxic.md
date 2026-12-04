# desert-ant-labs/toxic

## Resumen

Toxic es un clasificador de toxicidad y discurso de odio disenado para ejecucion en dispositivo (on-device), desarrollado por Desert Ant Labs. Resuelve un problema concreto: detectar texto odioso, abusivo o amenazante antes de que se publique, sin enviar el contenido a un servidor. El modelo clasifica el texto en tres cabeceras de contenido (HATEFUL, ABUSIVE, THREAT) y ocho cabeceras de colectivo objetivo (RACE, RELIGION, NATIONAL_ETHNIC_ORIGIN, SEXUAL_ORIENTATION, GENDER, DISABILITY, AGE, OTHER), devolviendo probabilidades en el rango 0-1 y un conjunto de etiquetas activadas segun umbrales calibrados.

La relevancia actual del modelo radica en su enfoque de despliegue: se distribuye compilado para Core ML (Neural Engine en Apple) y LiteRT/TFLite (Android, Linux, Windows, Node y navegador), con pesos cuantizados a 8 bits en las capas y una tabla de embeddings a 4 bits. Segun la model card, procesa un mensaje corto en 2,0 ms en un iPhone 16 Pro, lo que lo hace viable para moderacion en tiempo real en clientes moviles y web.

No es un modelo generativo ni un LLM: es un clasificador de texto de tipo encoder con ventana de 128 tokens (unas 80 palabras) y ventanas solapadas para textos mas largos. Su interes esta en la cobertura multilingue (35 idiomas declarados en la model card, 24 en los metadatos de Hugging Face) y en que el texto nunca sale del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de texto tipo encoder (detalles de capas no disponibles); grafo compilado para Core ML y LiteRT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens por ventana (unas 80 palabras); ventanas solapadas para textos largos |
| Tipos de cuantizacion | Capas a 8 bits; tabla de embeddings a 4 bits |
| Idiomas soportados | 35 segun la model card (ar, bg, ca, cs, da, de, el, en, es, et, fi, fr, he, hi, hr, hu, id, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh); los metadatos de Hugging Face listan 24 |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | Core ML compilado (.mlmodelc), LiteRT (.tflite), tabla de embeddings binaria (.bin), tokenizer binario; tambien se mencionan ONNX y Core ML en los tags |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un clasificador de texto con multiples cabeceras de salida (tres de contenido y ocho de colectivo objetivo) y de que el grafo se exporta compilado para Core ML y LiteRT. El modelo se distribuye como artefactos ya compilados y cuantizados, no como pesos en safetensors, lo que sugiere un pipeline de entrenamiento propio seguido de conversion y cuantizacion para despliegue en edge.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas de atencion. Lo que si se documenta es el mecanismo de inferencia: lectura de 128 tokens por ventana con solapamiento para textos largos, asignacion al texto de la puntuacion maxima de cualquiera de sus ventanas, y umbrales por cabecera calibrados sobre texto de validacion. El SDK no normaliza la entrada (no pasa a minusculas, no recorta, no elimina puntuacion, emoji ni marcado), lo que implica que el tokenizer y el modelo fueron entrenados para consumir el texto tal cual se escribe.

## Capacidades

- Clasificacion de contenido toxico en tres categorias: HATEFUL (incitacion al odio o a la violencia contra un colectivo), ABUSIVE (lenguaje insultante o degradante, dirigido o no) y THREAT (amenaza de violencia).
- Identificacion del colectivo objetivo en textos odiosos mediante ocho cabeceras: raza, religion, origen nacional o etnico, orientacion sexual, genero, discapacidad, edad y otros.
- Salida de probabilidades por cabecera (0-1), umbrales aplicados y conjunto de etiquetas activadas, ademas de un booleano `isToxic`.
- Umbrales configurables por cabecera para ajustar la sensibilidad (subir para marcar menos, bajar para marcar mas).
- Procesamiento multilingue en 35 idiomas segun la model card.
- Ejecucion completamente en dispositivo: Neural Engine en Apple, LiteRT en Android, Linux, Windows, Node y navegador; el texto no sale del dispositivo.
- Procesamiento de textos largos mediante ventanas solapadas de 128 tokens.
- Cancelacion de analisis en curso mediante `CancellationError` en Swift.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Moderacion en tiempo real en apps de mensajeria y redes sociales: el modelo clasifica cada mensaje antes de enviarlo (2,0 ms en iPhone 16 Pro) y permite retener la publicacion para revision o avisar al autor sin salir del cliente.
- Filtrado de comentarios en foros y secciones de noticias: con ventanas solapadas de 128 tokens cubre comentarios largos y devuelve la puntuacion maxima, adecuado para pipelines de moderacion previa a publicacion.
- Revision de contenido generado por usuarios en marketplaces y plataformas de reviews: detecta insultos y amenazas en resenas de producto o perfiles sin enviar texto a un backend, lo que simplifica el cumplimiento de privacidad.
- Moderacion en dispositivos sin conectividad o con requisitos de soberania del dato: al ejecutarse offline en iOS, Android, Linux, Windows y navegador, encaja en entornos donde el texto no puede salir del dispositivo (salud, educacion, administracion).
- Triaje previo en herramientas de soporte al cliente: clasifica mensajes abusivos hacia agentes y los enruta a un flujo distinto, con la ventaja de que el contenido sensible no abandona el terminal del agente.
- Moderacion en comunidades infantiles y apps educativas: la deteccion de amenazas y de colectivos objetivo permite alertar a tutores o moderadores con etiquetas concretas (religion, genero, edad), no solo con un score generico.
- Analisis de toxicidad en navegador para extensiones: el paquete npm `@desert-ant-labs/toxic` con LiteRT.js permite clasificar texto en el cliente sin backend, util para previsualizar el tono de un borrador antes de publicarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento documentada es la latencia de inferencia: 2,0 ms para un mensaje corto en un iPhone 16 Pro, con el modelo ejecutandose integramente en el Neural Engine.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para ejecucion en dispositivo, no para GPU de servidor.
- Tamano de los artefactos: 43 MB (Core ML compilado, capas a 8 bits), 44 MB (LiteRT/TFLite, capas a 8 bits) y 50 MB (tabla de embeddings a 4 bits). Repositorio completo: 1,1 GB.
- GPU recomendadas: no aplica en el sentido habitual; en Apple se ejecuta en el Neural Engine y en el resto de plataformas sobre CPU o aceleradores LiteRT. El SDK permite elegir unidades de computo en Apple mediante `computeUnits:`.
- Cabe en cualquier dispositivo movil moderno: iPhone, iPad, Mac, Apple TV, Vision Pro, Android, Linux, Windows, navegador y Node.
- Opciones de despliegue: SDK Swift (Swift Package Manager), SDK Kotlin (Maven con BOM `ai.desertant:bom:6.0.1`), SDK JavaScript (`@desert-ant-labs/toxic` para navegador con `@litertjs/core`, y variante nativa para Node).
- Latencia: 2,0 ms por mensaje corto en iPhone 16 Pro segun la model card. Throughput no disponible.
- Los pesos se descargan de Hugging Face en el primer uso y se cachean localmente.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| Toxic (Desert Ant Labs) | Clasificador multi-cabecera | no disponible | 128 tokens/ventana | 35 (24 en metadatos) | source-available | Core ML, LiteRT, Node, navegador |
| Modelos de toxicidad tipo BERT multilingue (p. ej. variantes de toxic-bert) | Clasificador encoder | cientos de millones | 512 tokens | variable, a menudo solo ingles | habitualmente Apache 2.0 o similar | PyTorch, ONNX, servidor |
| APIs de moderacion en la nube (p. ej. servicios gestionados de content moderation) | Servicio propietario | no disponible | variable | amplio | propietaria | API remota |

La comparativa con modelos concretos no esta disponible en la informacion proporcionada; las filas anteriores son categorias genericas y no deben interpretarse como resultados medidos. La diferencia principal de Toxic frente a clasificadores tipo BERT es el despliegue on-device con artefactos compilados y cuantizados, y frente a APIs en la nube, que el texto no abandona el dispositivo.

## Limitaciones y advertencias

- Modelo en estado beta segun la propia model card; no se recomienda como unico mecanismo de moderacion en produccion sin validacion propia.
- Ventana de 128 tokens (unas 80 palabras): los textos largos se evaluan por ventanas solapadas y se asigna la puntuacion maxima, lo que puede sobrerreaccionar a un fragmento aislado.
- No normaliza la entrada: el texto debe pasarse tal cual se escribio; preprocesar (minusculas, eliminar emoji o marcado) puede degradar la clasificacion.
- Los umbrales por defecto se calibraron sobre texto de validacion del autor; la sensibilidad y la tasa de falsos positivos pueden variar en dominios distintos y requieren ajuste.
- Cobertura multilingue declarada de forma inconsistente: 35 idiomas en la model card frente a 24 en los metadatos de Hugging Face; conviene verificar el rendimiento en los idiomas concretos de cada despliegue.
- Sesgos conocidos: no se documentan en la informacion disponible; como clasificador de discurso de odio, es esperable sensibilidad a variacion dialectal, argot y contexto cultural, que debe evaluarse por idioma.
- Riesgo de alucinacion no aplica (no es generativo), pero si riesgo de falsos positivos y falsos negativos en la clasificacion.
- Licencia source-available (`desert-ant-labs-source-available`), no open source: revisar los terminos en https://license.desertant.com/ antes de uso comercial; las condiciones concretas no estan disponibles en la informacion proporcionada.
- La descarga de pesos desde Hugging Face en el primer uso introduce una dependencia de red y de cache local en el arranque.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/toxic
- Pesos v0.2.2: https://huggingface.co/desert-ant-labs/toxic/tree/v0.2.2
- Demo: https://desertant.com/models/toxic/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y cache de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
- Licencia: https://license.desertant.com/
