# desert-ant-labs/gist

## Resumen

Gist es un clasificador de temas y etiquetas para publicaciones y articulos, desarrollado por Desert Ant Labs. A diferencia de los clasificadores basados en transformers, Gist emplea una arquitectura de dos flujos (two-stream) que combina una embedding estatica multilingue de 101 idiomas con caracteristicas de n-gramas hasheados, sin transformer en la fase de inferencia. El resultado es un modelo compacto de 74 MB que se ejecuta completamente en dispositivo, con coste por llamada nulo y latencia minima.

El modelo resuelve un problema concreto: asignar de forma automatica entre uno y tres temas, de una taxonomia fija de 36, a textos cortos como titulos, posts o descripciones. Es multilingue por diseno (101 idiomas) y multi-etiqueta, lo que permite agregar las puntuaciones por item para obtener los temas dominantes de un canal o feed mediante la funcion `channelTopics`.

Su relevancia actual radica en el despliegue on-device: se distribuye en formato LiteRT (TFLite) y Core ML, con SDKs para Swift, Kotlin y JavaScript, y funciona en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. La version 2.2.0 esta disponible en Hugging Face con 1165 descargas y 14 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de dos flujos: embedding estatica int8 + n-gramas hasheados; sin transformer en inferencia |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (optimizado para texto corto: titulos, posts, descripciones) |
| Tipos de cuantizacion | Embedding int8 con vocabulario podado; cabeza clasificadora en fp16 (Core ML) y float32 (LiteRT) |
| Idiomas soportados | 101 |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | `.mlmodelc` (Core ML), `.tflite` (LiteRT), embedding int8 (`.i8` + `.json`), tokenizer Unigram (`.bin`) |

## Arquitectura y entrenamiento

Gist es un clasificador de dos flujos que prescinde de transformer en la inferencia. El primer flujo es una embedding estatica multilingue de 101 idiomas, almacenada en int8 con vocabulario podado (64 MB), que actua como extractor de caracteristicas semanticas. El segundo flujo emplea n-gramas hasheados. Ambos flujos se fusionan en una cabeza clasificadora compacta que produce 36 probabilidades de tema a partir de un vector de caracteristicas de dimension 8448 (`features [1, 8448]` → `topic_probs [1, 36]`).

La cabeza se distribuye en dos formatos: Core ML (6 MB, fp16) para plataformas Apple y LiteRT (13 MB, float32) para Android, Linux, Windows, Node y web. El tokenizer es Unigram multilingue (4 MB). No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion tecnica principal es la eliminacion del transformer en inferencia, lo que permite un despliegue de 74 MB con coste por llamada nulo y ejecucion totalmente on-device.

## Capacidades

- Clasificacion de texto multi-etiqueta sobre una taxonomia fija de 36 temas (la mayoria de items reciben dos o tres temas).
- Clasificacion multilingue en 101 idiomas, incluyendo ejemplos en espanol ("Como invertir en fondos indexados" → finance) y chino ("投资指数基金入门" → finance).
- Agregacion de temas a nivel de canal o feed mediante `channelTopics`, con soporte de decaimiento por recencia (half-life configurable).
- Salida de puntuaciones por tema (`scores`, 36 entradas) ademas de la clasificacion top-k con umbral ajustado.
- Mapeo de los 36 temas a taxonomias estandar de la industria: IAB Content Taxonomy 2.2 (con ID entero estable) y categorias de Apple Podcasts.
- Ejecucion on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Variante solo-ingles de 15 MB para texto en ingles y escritura latina (seleccionable solo desde el SDK de Swift).
- No soporta tool calling, function calling, agentes ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Etiquetado automatico de blogs y publicaciones: pasar titulo y descripcion a `classify` para obtener los temas de cada articulo y alimentar sistemas de recomendacion o busqueda facetada, sin coste por inferencia.
- Organizacion de feeds de podcasts: usar `scores` por episodio y `channelTopics` para derivar los temas dominantes de un canal, con decaimiento por recencia para reflejar la linea editorial actual.
- Moderacion y enrutado de contenido en el cliente: clasificar posts en el propio dispositivo (iOS, Android, navegador) antes de enviarlos al servidor, reduciendo latencia y preservando privacidad.
- Filtrado y personalizacion en aplicaciones moviles: la variante inglesa de 15 MB permite clasificar en tiempo real en apps con recursos limitados, sin conexion de red.
- Enriquecimiento de datos en pipelines de backend: integrar el paquete de Node (`@desert-ant-labs/gist/native`) para etiquetar lotes de titulos y descripciones y unir la salida a sistemas existentes mediante el crosswalk de IAB y Apple Podcasts.
- Analitica de contenido editorial: agregar las puntuaciones de todos los posts de un medio para medir la distribucion tematica de su produccion y detectar desviaciones respecto a la estrategia editorial.
- Clasificacion multilingue en foros y comunidades: aplicar el modelo a contenido en cualquiera de los 101 idiomas soportados para categorizar hilos y comentarios de forma homogenea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo desplegable ocupa 74 MB (variante multilingue) o 15 MB (variante solo-ingles), por lo que cabe en cualquier dispositivo movil o de escritorio moderno.
- No requiere GPU dedicada: la inferencia se ejecuta en CPU mediante LiteRT o Core ML.
- Plataformas soportadas: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Opciones de despliegue: SDKs oficiales para Swift (Swift Package Manager), Kotlin (Maven, `ai.desertant:gist`) y JavaScript (`@desert-ant-labs/gist` para navegador y Node).
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica coste por llamada nulo y ejecucion totalmente on-device.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificadores de temas on-device sin transformer). Como referencia de categoria, los clasificadores basados en transformers como los modelos BERT multilingues requieren ordenes de magnitud mas de memoria y computo, pero no se dispone de datos de rendimiento de Gist para una comparacion cuantitativa.

## Limitaciones y advertencias

- La licencia `desert-ant-labs-source-available` no es open source; es necesario revisar los terminos en https://license.desertant.com/ antes de cualquier uso comercial.
- El modelo esta disenado para texto corto (titulos, posts, descripciones); no se ha validado para documentos largos y no dispone de ventana de contexto documentada.
- La taxonomia es fija de 36 temas; no admite categorias personalizadas ni ampliacion sin reentrenamiento.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de clasificacion erronea en textos ambiguos, muy cortos o con jerga; el umbral ajustado y el top-k deben validarse en el dominio de produccion.
- No se han publicado datos sobre sesgos por idioma o dominio en la informacion disponible.
- La variante solo-ingles (15 MB) solo puede seleccionarse desde el SDK de Swift; en el resto de plataformas debe usarse la variante multilingue de 74 MB.
- El contenido de la model card se genera desde el repositorio `desert-ant-core`; los cambios en Hugging Face se sobrescriben.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/gist
- Pesos v2.2.0: https://huggingface.co/desert-ant-labs/gist/tree/v2.2.0
- Crosswalk de taxonomias: https://huggingface.co/desert-ant-labs/gist/blob/v2.2.0/taxonomy_crosswalk.json
- Demo: https://desertant.com/models/gist/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
