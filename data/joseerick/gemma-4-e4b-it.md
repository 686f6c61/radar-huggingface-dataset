# JoseErick/gemma-4-E4B-it

## Resumen

Gemma 4 E4B-it es la variante instruction-tuned del modelo E4B de la familia Gemma 4, desarrollada por Google DeepMind y redistribuida en el Hub por el usuario JoseErick. Se trata de un modelo multimodal any-to-any que procesa texto, imagen y audio como entrada y genera texto como salida, con un total de 7.996.156.490 parámetros en pesos y un tamaño de repositorio de 16,0 GB en formato safetensors. La nomenclatura "E4B" indica parámetros efectivos: el modelo emplea Per-Layer Embeddings (PLE) para lograr una eficiencia de parámetros de aproximadamente 4,5B efectivos frente a 8B totales con embeddings.

La relevancia de esta variante radica en su ventana de contexto de 128K tokens (frente a los 256K de los modelos medios de la familia), su soporte nativo de audio e imagen, y su diseño orientado a ejecución en dispositivos locales como portátiles y móviles. Incluye modos de razonamiento configurables (etiquetas think), soporte nativo del rol system y function calling, lo que la sitúa como una opción para agentes autónomos y despliegue en el borde.

La ficha se basa en los metadatos del Hub y en la model card del autor, que reproduce la documentación oficial de la familia Gemma 4. La licencia declarada es Apache 2.0, aunque el enlace de licencia de la model card apunta a los términos específicos de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención híbrida (sliding window de 512 tokens + atención global), Per-Layer Embeddings (PLE), p-RoPE y claves/valores unificados en capas globales |
| Parametros totales | 7.996.156.490 (8B con embeddings; 4,5B efectivos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Más de 140 idiomas (según la model card de la familia) |
| Licencia | Apache 2.0 (con enlace a los términos de licencia de Gemma 4) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 42 capas con un vocabulario de 262K tokens. Emplea un mecanismo de atención híbrido que intercala atención local de ventana deslizante de 512 tokens con atención global, garantizando que la última capa sea siempre global. Para optimizar la memoria en contextos largos, las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE). Los modelos E2B y E4B incorporan Per-Layer Embeddings (PLE): cada capa del decoder dispone de su propia tabla de embeddings pequeña por token, lo que reduce el recuento efectivo de parámetros sin añadir capas.

El modelo incluye un codificador de visión de aproximadamente 150M de parámetros y un codificador de audio de aproximadamente 300M. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí indica que la familia se distribuye en variantes pre-entrenada e instruction-tuned, y que esta última incorpora modos de razonamiento configurables, soporte nativo del rol system y function calling. No se dispone de información específica sobre el proceso de fine-tuning de esta variante concreta.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión de imagen con soporte de relación de aspecto y resolución variables.
- Comprensión de audio de forma nativa (codificador de audio de ~300M).
- Procesamiento de vídeo (según la model card de la familia, los modelos pequeños soportan vídeo).
- Generación de código y matemáticas, con mejoras declaradas en benchmarks de programación.
- Function calling nativo y soporte para agentes autónomos y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol system para conversaciones estructuradas.
- Pipeline any-to-any: entrada de texto, imagen y audio; salida de texto.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 128K tokens de contexto, manteniendo el historial completo de la interacción y usando el rol system para fijar políticas de atención.
- Asistentes de voz en dispositivos locales: gracias al codificador de audio nativo y a su tamaño efectivo de 4,5B, puede ejecutarse en portátiles y dispositivos móviles para transcripción y respuesta hablada sin depender de la nube.
- Análisis de documentos con imágenes: la entrada multimodal permite extraer información de capturas, gráficos y documentos escaneados junto con texto, con soporte de resoluciones variables.
- Agentes de automatización con function calling: el soporte nativo de llamadas a funciones permite integrar el modelo en pipelines que consultan APIs, bases de datos o servicios externos en flujos multi-paso.
- Generación de código asistida en el editor: puede integrarse en herramientas de desarrollo para autocompletado y explicación de código, con modos de razonamiento activables para tareas complejas.
- Procesamiento de vídeo para resúmenes: el soporte de vídeo de la familia permite generar descripciones y resúmenes de contenido audiovisual en flujos de moderación o catalogación.
- Traducción y atención multilingüe: con más de 140 idiomas soportados, es adecuado para sistemas de soporte y localización de contenido.
- Despliegue en el borde para privacidad: al ejecutarse localmente, permite procesar datos sensibles (audio, imagen, texto) sin enviarlos a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa basada en el tamaño de pesos (8B totales, 16,0 GB en safetensors en precisión original), la inferencia en fp16 requeriría del orden de 16 GB de VRAM, y en cuantizaciones de 4 bits podría reducirse a unos 5-6 GB, aunque estos valores no están confirmados por la documentación.
- GPU recomendadas: no disponible en la información proporcionada. La model card indica que los modelos E2B y E4B están diseñados para ejecución en portátiles y dispositivos móviles, y que los modelos medios (12B, 26B A4B, 31B) apuntan a GPUs de consumo y estaciones de trabajo.
- Cabe en GPU de consumo: la model card afirma que los modelos pequeños están optimizados para ejecución local en portátiles y móviles, pero no especifica modelos concretos de GPU.
- Opciones de despliegue: la librería declarada es transformers; el tag endpoints_compatible sugiere compatibilidad con endpoints gestionados. No se detallan soportes de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B-it (este) | 8B totales / 4,5B efectivos | 128K | Texto, imagen, audio | Apache 2.0 (términos Gemma 4) | Hub de Hugging Face (repo de terceros) |
| Gemma 4 E2B | 5,1B totales / 2,3B efectivos | 128K | Texto, imagen, audio | Apache 2.0 (términos Gemma 4) | Hub de Hugging Face (Google) |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 (términos Gemma 4) | Hub de Hugging Face (Google) |
| Gemma 4 26B A4B MoE | 25,2B totales / 3,8B activos | 256K | Texto, imagen | Apache 2.0 (términos Gemma 4) | Hub de Hugging Face (Google) |

La comparativa se limita a variantes de la misma familia, ya que la información disponible no incluye modelos de otros proveedores. Frente a E2B, E4B duplica aproximadamente los parámetros efectivos manteniendo el mismo contexto y modalidades. Frente a 12B Unified, E4B tiene menor contexto (128K frente a 256K) pero menor huella de parámetros. Frente a 26B A4B MoE, E4B no dispone de audio en el 26B (que solo soporta texto e imagen) pero sí lo soporta en E4B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; la model card de la familia no detalla sesgos específicos.
- Riesgo de alucinación: no se documenta una evaluación específica para esta variante; como todo modelo generativo, existe riesgo en tareas de conocimiento factual.
- Limitaciones de contexto: la ventana es de 128K tokens, la mitad que los modelos medios de la familia (256K); el rendimiento en contextos muy largos puede degradarse.
- Restricciones de licencia: la licencia declarada en el Hub es Apache 2.0, pero el enlace de licencia de la model card apunta a los términos específicos de Gemma 4 de Google; conviene revisar dichos términos antes de uso comercial.
- Repositorio de terceros: el modelo está publicado por el usuario JoseErick, no por Google DeepMind; el modelo base es google/gemma-4-E4B y no se documenta el proceso de fine-tuning ni su calidad.
- Idiomas: se declaran más de 140 idiomas, pero no hay evaluación por idioma en la información disponible.
- Cuantizaciones: no se especifican formatos de cuantización soportados ni pesos GGUF en el repositorio.
- Producción: al no haber benchmarks publicados ni datos de latencia, se recomienda validar el modelo en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JoseErick/gemma-4-E4B-it
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
