# desert-ant-labs/gist

## Resumen

Gist es un clasificador de texto multilingüe desarrollado por Desert Ant Labs, diseñado específicamente para la generación de temas y etiquetas en publicaciones y artículos. A diferencia de los modelos basados en transformers, Gist emplea una arquitectura compacta de dos flujos que combina embeddings estáticos con n-gramas hasheados, eliminando por completo el transformer en la fase de inferencia. El modelo desplegable ocupa 74 MB (embedding multilingüe int8 con vocabulario podado más una pequeña cabeza fp16) y está pensado para ejecutarse íntegramente en dispositivo, sin coste por llamada.

El modelo resuelve el problema de la clasificación temática multilingüe en entornos con recursos limitados, cubriendo 101 idiomas y una taxonomía fija de 36 temas. Es relevante porque demuestra que tareas de etiquetado semántico pueden abordarse sin transformers, con un despliegue que abarca iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. La versión actual de pesos es la v2.2.0, publicada bajo licencia source-available de Desert Ant Labs.

Su diseño multi-etiqueta asigna de forma natural dos o tres temas por elemento, y permite agregar puntuaciones a nivel de colección (por ejemplo, temas de un canal o feed) mediante la función `channelTopics`, que es pura y no ejecuta el modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador de dos flujos: embedding estático int8 + n-gramas hasheados, sin transformer en inferencia |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (optimizado para texto corto: títulos y descripciones) |
| Tipos de cuantización | int8 (embedding), fp16 (cabeza Core ML), float32 (cabeza LiteRT) |
| Idiomas soportados | 101 |
| Licencia | desert-ant-labs-source-available (source-available) |
| Formato de pesos | Core ML (.mlmodelc), LiteRT (.tflite), embedding int8 (.i8), tokenizer Unigram (.bin) |

## Arquitectura y entrenamiento

Gist no utiliza un transformer en inferencia. Su arquitectura consta de dos flujos: un embedding estático multilingüe de 101 idiomas cuantizado a int8 (64 MB, con vocabulario podado) que actúa como extractor de características semánticas, y una cabeza clasificadora pequeña que transforma características de dimensión 8448 en 36 probabilidades de tema. La cabeza se distribuye en dos formatos: Core ML (6 MB, fp16) para plataformas Apple y LiteRT (13 MB, float32) para Android, Linux, Windows, Node y web. El tokenizador es Unigram multilingüe de 4 MB.

El modelo está diseñado para texto corto (títulos, publicaciones, descripciones) y es multi-etiqueta por construcción: la salida es un vector de 36 probabilidades y se conservan los top-k temas por encima de un umbral ajustado en `gist_config.json`. La taxonomía de 36 temas está mapeada a IAB Content Taxonomy 2.2 (con IDs enteros estables) y a categorías de Apple Podcasts, lo que permite integrar la salida en sistemas existentes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación temática multilingüe de texto corto en 36 temas fijos, con soporte para 101 idiomas.
- Clasificación multi-etiqueta: asigna de forma natural dos o tres temas por elemento, con puntuaciones por tema.
- Agregación a nivel de colección mediante `channelTopics`, que combina los temas de cada publicación en temas de canal o feed, con soporte opcional de decaimiento por recencia (half-life configurable).
- Ejecución completamente en dispositivo, sin coste por llamada ni dependencia de red.
- Despliegue multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- SDKs en Swift, Kotlin y JavaScript/TypeScript, con variante inglesa de 15 MB frente a la multilingüe de 74 MB.
- Salida con slug, nombre y puntuación por tema, más un mapa completo de 36 puntuaciones.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso; es exclusivamente un clasificador.

## Casos de uso

- Etiquetado automático de publicaciones en redes sociales: dado un título o descripción, Gist devuelve los temas principales en cualquiera de los 101 idiomas soportados, permitiendo categorizar contenido generado por usuarios sin enviar datos a un servidor.
- Moderación y organización de foros comunitarios: integrado en la app móvil, clasifica hilos entrantes en temas como tecnología, finanzas o mascotas para enrutarlos al canal adecuado, con latencia de inferencia local y sin coste por publicación.
- Generación de temas a nivel de canal o feed: usando `channelTopics` sobre las publicaciones de un creador, se obtienen los temas dominantes del canal con su cuota de participación, útil para recomendaciones y páginas de descubrimiento.
- Enriquecimiento de metadatos en pipelines editoriales: en un servicio Node o Linux, Gist puede etiquetar lotes de artículos con la taxonomía IAB 2.2, facilitando la integración con sistemas publicitarios y de análisis existentes.
- Clasificación de episodios de podcast: el mapeo directo a categorías de Apple Podcasts permite asignar temas a episodios a partir de su título y descripción, agilizando la publicación y el descubrimiento.
- Filtrado y personalización en el navegador: la variante LiteRT para web permite clasificar contenido en el cliente, habilitando recomendaciones y filtros temáticos sin exponer el texto del usuario a un backend.
- Procesamiento offline en dispositivos sin conectividad: al ejecutarse íntegramente en local, resulta adecuado para aplicaciones de notas o lectores RSS que necesitan organizar contenido sin acceso a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo desplegable ocupa 74 MB en la variante multilingüe y 15 MB en la inglesa, por lo que cabe en memoria de cualquier dispositivo móvil o de escritorio.
- GPU recomendadas: no requiere GPU; la inferencia se ejecuta en CPU (o en el hardware disponible vía Core ML en Apple y LiteRT en el resto).
- Cabe en cualquier GPU de consumo, aunque no es necesario disponer de una: el modelo está diseñado para ejecución en dispositivo.
- Opciones de despliegue: SDKs oficiales para Swift (Core ML), Kotlin (LiteRT) y JavaScript/TypeScript (LiteRT para navegador y núcleo nativo para Node). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; el autor destaca ejecución local con coste cero por llamada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Temas | Tamaño | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| Gist (desert-ant-labs) | Clasificador sin transformer (embedding estático + n-gramas) | 101 | 36 fijos | 74 MB (15 MB inglés) | source-available | On-device multiplataforma |
| Modelos de clasificación basados en transformers (p. ej. variantes de BERT/XLM-R) | Transformer encoder | Variable, habitualmente decenas | Depende del fine-tuning | Cientos de MB a varios GB | Variable | Servidor o dispositivo con más recursos |
| Clasificadores de texto ligeros tipo fastText | Bolsa de n-gramas | Decenas | Depende del entrenamiento | Decenas de MB | MIT | CPU, multiplataforma |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Gist con alternativas concretas; la comparación anterior es estructural.

## Limitaciones y advertencias

- La taxonomía está fija en 36 temas; no es posible añadir temas personalizados sin reentrenar o adaptar el modelo.
- Optimizado para texto corto (títulos y descripciones); su rendimiento en documentos largos no está documentado.
- No genera texto ni razona: es exclusivamente un clasificador, por lo que no sirve para tareas generativas o de tool calling.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede asignar temas incorrectos en textos ambiguos o muy cortos.
- La licencia es source-available, no open source: es necesario revisar los términos en el enlace de licencia antes de un uso comercial.
- No se han publicado datos sobre sesgos por idioma o dominio, ni métricas de precisión por idioma.
- La variante inglesa de 15 MB solo puede seleccionarse desde el SDK de Swift; el resto de plataformas usa la multilingüe de 74 MB.
- El modelo fue creado en julio de 2026 y actualizado en diciembre de 2026; conviene verificar la versión de pesos (v2.2.0) y la compatibilidad de los SDKs (6.0.1) en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/gist
- Pesos v2.2.0: https://huggingface.co/desert-ant-labs/gist/tree/v2.2.0
- Demo en vivo (Space): https://huggingface.co/spaces/desert-ant-labs/gist-demo
- Demo oficial: https://desertant.com/models/gist/
- Licencia: https://license.desertant.com/
- Repositorio core (SDKs y documentación): https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación de requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Documentación de requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Documentación de requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
