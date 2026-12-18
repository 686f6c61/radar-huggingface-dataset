# EthicalSecurity-Agency-ceo/gemma-4-E2B

## Resumen

Gemma 4 E2B es el modelo de menor tamaño de la familia Gemma 4, desarrollada por Google DeepMind y publicada con pesos abiertos bajo licencia Apache 2.0. Se trata de un modelo multimodal de arquitectura transformer con atención híbrida (ventana deslizante local intercalada con atención global) que procesa texto, imagen y audio, y genera texto. Su diseño está optimizado para ejecución en dispositivo (móviles y portátiles), con 2,3B de parámetros efectivos y 5,1B contando las tablas de embeddings por capa (PLE, Per-Layer Embeddings).

La relevancia de este modelo radica en que ofrece capacidades de razonamiento configurable, soporte nativo de llamadas a funciones y una ventana de contexto de 128K tokens en un formato lo suficientemente pequeño para inferencia local. El repositorio de Hugging Face ocupa 10,3 GB, con 5.123.178.051 parámetros de pesos según los metadatos del Hub, y está etiquetado con el pipeline `any-to-any`.

La ficha se basa en la model card publicada en el repositorio `EthicalSecurity-Agency-ceo/gemma-4-E2B`, que reproduce la documentación de la familia Gemma 4 de Google DeepMind. No se dispone de datos de benchmarks ni de resultados de evaluación en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención híbrida (sliding window local + atención global), Per-Layer Embeddings (PLE) |
| Parametros totales | 5,1B con embeddings (2,3B efectivos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens (ventana deslizante de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Más de 140 idiomas (según la model card de la familia) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Gemma 4 E2B emplea un transformer decoder-only con un mecanismo de atención híbrido que intercala capas de atención local con ventana deslizante de 512 tokens y capas de atención global, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para optimizar la memoria en contextos largos. El modelo tiene 35 capas y un vocabulario de 262K tokens.

La innovación principal de los modelos "E" (effective) es el uso de Per-Layer Embeddings (PLE): en lugar de añadir más capas o parámetros, cada capa del decoder dispone de su propia tabla de embeddings pequeña para cada token. Estas tablas son grandes pero solo se usan para búsquedas rápidas, lo que explica que el recuento efectivo de parámetros (2,3B) sea mucho menor que el total con embeddings (5,1B). El modelo incorpora además un codificador de visión de aproximadamente 150M de parámetros y un codificador de audio de aproximadamente 300M de parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto con razonamiento configurable mediante modos de pensamiento (thinking modes).
- Procesamiento multimodal de entrada: texto, imagen (con soporte de relación de aspecto y resolución variables) y audio.
- Generación de código y soporte para tareas de programación.
- Soporte nativo de llamadas a funciones (function calling) para agentes autónomos.
- Soporte nativo del rol `system` en las conversaciones, lo que permite conversaciones más estructuradas y controlables.
- Capacidades multilingües en más de 140 idiomas.
- Capacidad de razonamiento multi-paso para flujos agénticos.
- No se especifica soporte de salida de audio ni de vídeo como modalidad de salida; la model card indica que la entrada de vídeo está soportada en la familia, pero la tabla de modalidades del E2B lista texto, imagen y audio.

## Casos de uso

- Asistente local en dispositivos móviles: con 2,3B de parámetros efectivos y soporte de audio e imagen, el modelo puede ejecutarse en un teléfono de gama alta para transcripción y respuesta a consultas por voz, además de descripción de imágenes capturadas por la cámara.
- Atención al cliente automatizada: la ventana de contexto de 128K tokens permite gestionar conversaciones multi-turno con historial extenso y documentación de referencia, manteniendo el rol `system` para definir el comportamiento del asistente.
- Generación de código en pipelines de desarrollo: el soporte nativo de function calling y las mejoras en benchmarks de programación lo hacen adecuado para integrarse en asistentes de código que invocan herramientas externas (linters, ejecutores de tests, APIs).
- Agentes autónomos de automatización: el razonamiento configurable y el soporte multi-paso permiten construir agentes que descomponen tareas, llaman a funciones y verifican resultados en entornos de escritorio o servidor.
- Procesamiento de documentos con imágenes: la entrada multimodal con resolución variable permite extraer información de capturas, formularios escaneados o gráficos combinados con texto en un mismo flujo.
- Traducción y atención multilingüe: con más de 140 idiomas soportados, el modelo puede usarse para traducción automática, resumen multilingüe o clasificación de contenido en entornos con usuarios de distintos idiomas.
- Análisis de audio en local: el codificador de audio de ~300M permite transcribir o resumir grabaciones sin enviar datos a servicios externos, relevante para aplicaciones con requisitos de privacidad.
- Prototipado de investigación en IA multimodal: al ser un modelo pequeño con pesos abiertos y licencia Apache 2.0, es adecuado para experimentación académica con ajuste fino en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 5,1B parámetros en fp16 requiere aproximadamente 10 GB de VRAM solo para los pesos, y en cuantización de 4 bits alrededor de 3 GB; sin embargo, estos cálculos no proceden de la documentación del modelo.
- GPU recomendadas: no disponible. La model card indica que los modelos E2B y E4B están diseñados para ejecución en portátiles y dispositivos móviles, pero no especifica GPU concretas.
- Cabe en GPU de consumo: la model card afirma que los modelos pequeños están optimizados para ejecución local en portátiles y móviles, lo que sugiere compatibilidad con GPU de consumo, pero no se detallan modelos concretos.
- Opciones de despliegue: el repositorio usa la librería `transformers` y está etiquetado como `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La model card menciona que la familia Gemma 4 incluye los tamaños E2B, E4B, 12B Unified, 26B A4B (MoE) y 31B Dense, pero no ofrece comparativas con modelos de otros fabricantes.

| Modelo | Parámetros | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| Gemma 4 E2B | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 26B A4B | 25,2B totales, 3,8B activos | 256K | Texto, imagen | Apache 2.0 |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen | Apache 2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; como todo modelo entrenado con datos web, es probable que herede sesgos de sus datos de entrenamiento, pero no se detallan.
- Riesgo de alucinación: no se cuantifica en la model card; el modelo incorpora modos de razonamiento configurable, pero no se ofrecen tasas de alucinación.
- Limitaciones de contexto: la ventana es de 128K tokens con ventana deslizante de 512 tokens; las capas locales solo ven 512 tokens, lo que puede afectar a tareas que requieran atención precisa a distancias medias dentro del contexto.
- Limitaciones de idioma: se declaran más de 140 idiomas, pero no se especifica el nivel de calidad por idioma ni si el rendimiento es homogéneo.
- Restricciones de licencia: la model card declara Apache 2.0, pero el campo `license_link` apunta a la página de licencia de Gemma 4 de Google (`ai.google.dev/gemma/docs/gemma_4_license`), lo que introduce una discrepancia que conviene verificar antes de uso comercial. El repositorio pertenece a un autor de terceros (`EthicalSecurity-Agency-ceo`), no a Google DeepMind, por lo que la procedencia y la integridad de los pesos no están garantizadas por el fabricante original.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es la organización oficial de Google; se recomienda contrastar los pesos con el repositorio oficial de la colección Gemma 4 antes de desplegar en producción.
- No se dispone de información sobre cuantizaciones oficiales, requisitos de hardware verificados ni resultados de benchmarks que permitan validar el rendimiento real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-4-E2B
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
