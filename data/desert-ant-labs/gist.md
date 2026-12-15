# desert-ant-labs/gist

## Resumen

Gist es un clasificador multilingüe de temas y etiquetas para publicaciones y artículos, desarrollado por Desert Ant Labs. A diferencia de los clasificadores basados en transformers, Gist emplea una arquitectura compacta de dos flujos (embedding estático + n-gramas hasheados) sin transformer en inferencia, lo que le permite ejecutarse íntegramente en dispositivo con coste cero por llamada.

El modelo etiqueta texto con hasta 36 temas de una taxonomía fija en 101 idiomas, con un enfoque multi-etiqueta que asigna típicamente entre dos y tres temas por elemento. La versión multilingüe pesa 75 MB en int8, y existe una variante en inglés de 12 MB. Su relevancia actual radica en que ofrece clasificación semántica de contenidos de forma local, sin depender de APIs externas ni de infraestructura GPU, en plataformas que van desde iOS y Android hasta navegador y Node.

El modelo está publicado en Hugging Face bajo licencia source-available de Desert Ant Labs, con SDKs oficiales en Swift, Kotlin y JavaScript, y una demostración pública en el sitio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de dos flujos: embedding estático + n-gramas hasheados, sin transformer en inferencia |
| Parametros totales | No disponible (peso del modelo 75 MB en int8; variante inglesa 12 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (diseñado para textos cortos: títulos, publicaciones y descripciones) |
| Tipos de cuantizacion | int8 (embedding estático y cabeza clasificadora) |
| Idiomas soportados | 101 |
| Licencia | desert-ant-labs-source-available (licencia "other" con enlace a license.desertant.com) |
| Formato de pesos | Ant Kernels (.antk), embedding int8 (.i8 + .json), tokenizer Unigram (.bin), configuración JSON |

## Arquitectura y entrenamiento

Gist es un clasificador de dos flujos que combina un embedding estático multilingüe de 101 idiomas con características de n-gramas hasheados. La entrada se transforma en un vector de características de dimensión 8448 (`features [1, 8448]`), que alimenta una cabeza clasificadora que produce probabilidades sobre 36 temas (`topic_probs [1, 36]`). No hay transformer en la fase de inferencia, lo que explica el tamaño reducido (75 MB en int8) y la capacidad de ejecutarse en dispositivo en todas las plataformas soportadas: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.

El tokenizador es Unigram (4 MB) y el modelo usa un umbral ajustado almacenado en `gist_config.json`. La taxonomía de 36 temas está mapeada a dos taxonomías estándar de la industria: IAB Content Taxonomy 2.2 (con IDs enteros estables) y Apple Podcasts, lo que permite agregar resultados o integrarlos en sistemas existentes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación multi-etiqueta de texto en 36 temas de una taxonomía fija, con probabilidades por tema.
- Soporte de 101 idiomas, incluyendo ejemplos en inglés, español y chino en la model card.
- Función `classify` con parámetros `topK` (por defecto 3) y `threshold` ajustable.
- Función `scores` que devuelve la puntuación de los 36 temas.
- Función `channelTopics` (función pura, sin modelo) para agregar temas por canal o feed, con decaimiento de recencia opcional mediante `halfLifeDays` y `nowMillis`.
- Ejecución en dispositivo en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node, con coste cero por llamada.
- SDKs en Swift, Kotlin y JavaScript (navegador vía WebAssembly y Node vía subruta `/native`).
- Variante en inglés de 12 MB seleccionable solo desde el SDK de Swift.
- No se mencionan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Etiquetado automático de publicaciones y artículos en un CMS: pasar el título y la descripción a `classify` para obtener los dos o tres temas principales y almacenarlos como metadatos, sin coste de inferencia en servidor.
- Clasificación de contenido en aplicaciones móviles sin conexión: el modelo de 75 MB en int8 se ejecuta en iOS o Android con el SDK nativo, útil para apps de lectura, podcasts o feeds que necesitan categorizar contenido localmente.
- Agregación de temas a nivel de canal o feed: usar `channelTopics` sobre las puntuaciones de cada publicación para obtener los temas dominantes de un canal (por ejemplo, tecnología con un 41 % de participación y 12 publicaciones), con decaimiento de recencia opcional.
- Moderación y organización de contenido generado por usuarios: filtrar o enrutar publicaciones cortas por tema en 101 idiomas antes de almacenarlas o mostrarlas.
- Integración con taxonomías publicitarias o de podcasts: mapear los 36 temas a IAB Content Taxonomy 2.2 o Apple Podcasts mediante `taxonomy.json` para unir resultados con sistemas existentes.
- Clasificación en el navegador o en edge: usar el paquete JavaScript con WebAssembly para etiquetar texto en el cliente sin enviar datos a un servidor.
- Procesamiento por lotes en Node: usar la subruta `/native` (precompilada para linux-x64, linux-arm64 y darwin-arm64) para clasificar grandes volúmenes de títulos y descripciones en pipelines de backend.
- Selección de variante para texto en inglés o latino: usar los pesos ingleses de 12 MB en lugar de los multilingües de 75 MB cuando el contenido lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo pesa 75 MB en int8 (variante multilingüe) o 12 MB (variante inglesa) y está diseñado para ejecutarse en CPU y en dispositivo.
- GPU recomendadas: no se requieren GPU; el modelo no usa transformer en inferencia.
- Cabe en cualquier dispositivo consumer: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Opciones de despliegue: SDKs oficiales de Swift (paquete `desert-ant-core` desde 7.0.0), Kotlin (`ai.desertant:gist` vía BOM 7.0.0) y JavaScript (`@desert-ant-labs/gist` para navegador y `/native` para Node).
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card destaca coste cero por llamada y ejecución completamente en dispositivo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada. Como referencia estructural, Gist se diferencia de clasificadores basados en transformers (como modelos de clasificación de texto de BERT o DeBERTa) por su ausencia de transformer en inferencia y su tamaño reducido (75 MB en int8), lo que permite despliegue en dispositivo, aunque no se han publicado métricas comparativas.

## Limitaciones y advertencias

- Diseñado para textos cortos (títulos, publicaciones y descripciones); su comportamiento en documentos largos no está documentado.
- La taxonomía es fija de 36 temas; no cubre categorías fuera de esa lista.
- Licencia source-available de Desert Ant Labs: es necesario revisar los términos en https://license.desertant.com/ antes de uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación (el modelo clasifica, no genera texto) ni evaluación de precisión por idioma.
- La variante en inglés de 12 MB solo es seleccionable desde el SDK de Swift; en Kotlin y JavaScript se usa la variante multilingüe de 75 MB.
- En Apple, el SDK de Swift construye la cabeza Core ML y genera `gist_embedding.i8` y `gist_embedding.json` a partir de `ant/gist.antk`; el resto de plataformas usan directamente los Ant Kernels.
- La agregación `channelTopics` es una función pura sin modelo; el decaimiento de recencia permanece desactivado salvo que se pasen `halfLifeDays` y `nowMillis`.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/gist
- Pesos v2.3.0: https://huggingface.co/desert-ant-labs/gist/tree/v2.3.0
- Demo: https://desertant.com/models/gist/
- Licencia: https://license.desertant.com/
- Repositorio SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
