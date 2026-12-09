# benndevx/embeddinggemma-2-coreai

## Resumen

EmbeddingGemma 2 for Core AI es una conversión del modelo de embeddings multimodal EmbeddingGemma 2 de Google DeepMind al runtime Core AI de Apple, empaquetado por el desarrollador independiente benndevx. El objetivo es ejecutar los codificadores de texto e imagen sobre el Neural Engine (ANE) de los chips Apple Silicon en float16, con la tabla de tokens en la GPU, permitiendo búsqueda semántica completamente en dispositivo sin depender de servicios en la nube.

El modelo produce vectores normalizados de 768 dimensiones que replican fielmente los del modelo original: el autor reporta una similitud coseno de al menos 0,9998 frente al GGUF Q8_0 de llama.cpp, tanto en consultas y documentos de hasta 2.048 tokens como en imágenes con los dos presupuestos de tokens visuales disponibles. Esta fidelidad numérica es el dato técnico central de la conversión, ya que garantiza que los índices construidos con el modelo original siguen siendo válidos con esta versión.

La relevancia práctica del paquete radica en su integración concreta: es el motor detrás de Lookout, la búsqueda de ficheros en dispositivo de la aplicación DOKK, que descarga este repositorio una sola vez durante la configuración. El repositorio ocupa 1,2 GB e incluye dos bundles (texto más imágenes a 280 tokens, y un segundo bundle para fotos a 140 tokens), el tokenizador Gemma y los pesos en el formato propietario `.aimodel` de Core AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (texto e imagen), exportado a Core AI para Neural Engine; codificador de texto con buckets de longitud, codificador de imagen con soft tokens |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de texto (ampliado desde 1.024 en el export estándar); 280 soft tokens de imagen (bundle principal) y 140 soft tokens de imagen (bundle de fotos) |
| Tipos de cuantizacion | float16 en Neural Engine para los codificadores; el autor compara contra GGUF Q8_0 de llama.cpp como referencia de fidelidad |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache 2.0 (heredada de EmbeddingGemma 2); el exportador `apple/coreai-models` es BSD-3-Clause |
| Formato de pesos | `.aimodel` (formato de Core AI), `metadata.json` por bundle, tokenizador Gemma en `tokenizer/` |
| Dimension de embedding | 768, normalizados |
| Tamano del repositorio | 1,2 GB |
| Libreria / runtime | coreai (Core AI de Apple) |
| Modelo base | google/embeddinggemma-2 (revision f9972ac22e696a105c482202646979e33e4b5a1e) |

## Arquitectura y entrenamiento

El paquete no entrena ningún modelo nuevo: es una conversión de inferencia del EmbeddingGemma 2 original de Google DeepMind, que combina un codificador de texto y un codificador de imagen para producir embeddings alineados en un mismo espacio vectorial de 768 dimensiones. La exportación se realizó con el comando `coreai.embedding.export embeddinggemma-2` apuntando al target iOS (Neural Engine), usando `apple/coreai-models` en la revisión `632d152c7adee98af0f0a9a5d6dde1fbd8c1afd0`.

El autor introdujo dos modificaciones sobre el exportador estándar. La primera añade el valor `2048` a `ane_length_buckets`, lo que genera una función `embeds_len2048_b1` dentro de `encoder.aimodel` (9 MB) y eleva el límite de texto de 1.024 a 2.048 tokens mediante buckets de longitud precompilados. La segunda ejecuta una exportación adicional con `max_soft_tokens=140`, saltándose la comprobación del processor-config sobre ese valor, para producir un codificador de imagen de 140 soft tokens destinado al bundle de fotos; el export de serie siempre codifica 280 soft tokens. Los detalles de datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada, ya que pertenecen al modelo base original.

## Capacidades

- Generación de embeddings de texto normalizados de 768 dimensiones para similitud semántica y búsqueda.
- Extracción de características de imagen (image-feature-extraction) con dos presupuestos de tokens visuales: 280 soft tokens para capturas de pantalla y páginas, y 140 soft tokens para fotos.
- Búsqueda multimodal en un espacio vectorial compartido entre texto e imagen, apta para consultas de texto sobre un corpus de imágenes.
- Procesamiento de documentos de hasta 2.048 tokens gracias al bucket de longitud adicional.
- Ejecución completamente en dispositivo sobre Neural Engine (float16) con la tabla de tokens en GPU, sin llamadas a red.
- Compatibilidad de vectores con el ecosistema llama.cpp: los embeddings son intercambiables con los del GGUF Q8_0 del modelo original.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento, al tratarse de un modelo de embeddings y no generativo.

## Casos de uso

- Búsqueda semántica de ficheros en dispositivo: es el caso real de Lookout en DOKK, que indexa documentos locales y resuelve consultas en lenguaje natural sin enviar datos a la nube, aprovechando la ventana de 2.048 tokens para fragmentos largos.
- Indexación de capturas de pantalla y páginas: el bundle principal codifica imágenes a 280 soft tokens, suficiente para recuperar pantallas por su contenido textual y visual en herramientas de productividad.
- Organización de fototecas personales: el bundle `photos/` con codificador de 140 soft tokens permite clasificar y buscar fotografías por descripción textual con menor coste de cómputo por imagen.
- Deduplicación y agrupación de documentos: los embeddings normalizados de 768 dimensiones permiten calcular similitud coseno y agrupar documentos casi idénticos en pipelines de gestión documental local.
- Filtrado previo en sistemas RAG locales: al ejecutarse en el Neural Engine, sirve como primera etapa de recuperación en asistentes sobre documentos privados en Mac, manteniendo los datos en el dispositivo.
- Clasificación zero-shot de texto e imagen: comparar la similitud entre un embedding de consulta y un conjunto de embeddings de etiquetas precalculadas permite etiquetar contenido sin entrenamiento adicional.
- Verificación de integridad de índices: al garantizar coseno ≥ 0,9998 frente al modelo original, permite migrar índices construidos con llama.cpp al runtime de Apple sin reindexar el corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible. El único dato de rendimiento reportado por el autor es la fidelidad de los embeddings frente al modelo original:

| Metrica | Valor reportado |
|---|---|
| Similitud coseno vs. llama.cpp Q8_0 GGUF (consultas y documentos hasta 2.048 tokens) | ≥ 0,9998 |
| Similitud coseno vs. llama.cpp Q8_0 GGUF (imágenes, ambos presupuestos de tokens) | ≥ 0,9998 |
| Tiempo de preparación en primera carga (texto, Mac serie M) | ~95 s |
| Tiempo de preparación en primera carga (codificador de imagen, Mac serie M) | 20–40 s por codificador |

## Requisitos de hardware

- Hardware objetivo: chips Apple Silicon con Neural Engine (target iOS del exportador); el autor cita Macs de la serie M para la preparación inicial.
- Memoria: el repositorio completo ocupa 1,2 GB en disco; el consumo en RAM/VRAM unificada durante la inferencia no está disponible en la información proporcionada.
- No está pensado para GPU discretas NVIDIA ni para ejecución en servidores x86: el formato `.aimodel` y el runtime Core AI son específicos de Apple.
- Despliegue: mediante el paquete `CoreAIEmbeddings` de `apple/coreai-models`, cargando con `CoreAIEmbeddingModel(resourcesAt:)`; Core AI prepara cada modelo para el dispositivo en la primera carga (unos 95 s para texto y 20–40 s por codificador de imagen) y cachea el resultado.
- Latencia y throughput de inferencia en régimen estable: no disponibles en la información proporcionada.
- Alternativa fuera de Apple: el modelo original está disponible en otros formatos (incluido GGUF Q8_0 para llama.cpp), que sirve como referencia de fidelidad pero no se ejecuta con este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Runtime | Licencia |
|---|---|---|---|---|---|
| EmbeddingGemma 2 for Core AI (este) | no disponible | 2.048 tokens | Texto e imagen (280/140 soft tokens) | Core AI, Neural Engine | Apache 2.0 |
| google/embeddinggemma-2 (original) | no disponible | no disponible en la informacion | Texto e imagen | Multiples (incluido llama.cpp en GGUF) | Apache 2.0 |
| llama.cpp GGUF Q8_0 de EmbeddingGemma 2 | no disponible | no disponible en la informacion | no disponible en la informacion | llama.cpp | Apache 2.0 |

La comparación se limita al modelo base y a su cuantización GGUF porque la información proporcionada no incluye datos de otros modelos de embeddings comparables (dimensiones, contexto o resultados MTEB). No se dispone de cifras de rendimiento del modelo original en la información disponible para establecer una comparación cuantitativa más allá de la similitud coseno reportada.

## Limitaciones y advertencias

- El paquete está atado al runtime Core AI y al Neural Engine de Apple: no es portable a otras plataformas sin reexportar desde el modelo base.
- El enlace simbólico `photos/tokenizer` no se conserva en las descargas de Hugging Face; es necesario crearlo manualmente con `ln -s ../tokenizer photos/tokenizer` o el bundle de fotos no funcionará.
- La primera carga implica una preparación costosa (~95 s para texto y 20–40 s por codificador de imagen en un Mac serie M); en dispositivos con menos recursos este tiempo podría ser mayor, aunque el resultado se cachea.
- El límite de texto es de 2.048 tokens; documentos más largos requieren fragmentación previa.
- La exportación con 140 soft tokens se obtuvo saltando una comprobación del processor-config, por lo que es una modificación no estándar del exportador y conviene validarla en cada actualización de `apple/coreai-models`.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática en la información proporcionada; al ser un modelo de embeddings, el riesgo de alucinación se traslada a la etapa de recuperación (falsos positivos en la similitud semántica).
- La licencia Apache 2.0 permite uso comercial, pero Gemma es una marca registrada de Google LLC y el repositorio no está afiliado a Google ni a Apple; conviene revisar los términos de uso de Gemma del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/benndevx/embeddinggemma-2-coreai
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Exportador de Apple: https://github.com/apple/coreai-models
- Aplicación DOKK (Lookout): https://github.com/benjamin-kraatz/DeeDock
