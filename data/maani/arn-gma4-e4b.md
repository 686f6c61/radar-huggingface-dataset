# Maani/ARN.GMA4-E4B

## Resumen

ARN.GMA4-E4B es una recopilación de pesos cuantizados en formato GGUF del modelo google/gemma-4-E4B-it, publicada por el usuario Maani en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una redistribución de los GGUF dinámicos generados por Unsloth a partir del modelo oficial de Google DeepMind, orientada a su ejecución local con llama.cpp y entornos compatibles.

Gemma 4 es la familia de modelos abiertos de Google DeepMind publicada en 2026, con arquitecturas densas y Mixture-of-Experts en cuatro tamaños (E2B, E4B, 26B A4B y 31B). La variante E4B combina 4.500 millones de parámetros efectivos con 8.000 millones si se incluyen los embeddings, y está diseñada para ejecutarse en portátiles, dispositivos móviles y GPUs de consumo. El modelo es multimodal de entrada (texto, imagen y audio en los modelos pequeños) con salida de texto y una ventana de contexto de 128.000 tokens.

La relevancia de esta ficha radica en que ofrece una versión lista para desplegar en local de un modelo de última generación con capacidades de razonamiento configurable, llamada a funciones y soporte nativo del rol de sistema, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención de ventana deslizante local y atención global intercalada; capas globales con claves y valores unificados y Proportional RoPE (p-RoPE) |
| Parametros totales | 4,5B efectivos (8B incluyendo embeddings); los metadatos del Hub indican 7.518.069.290 pesos |
| Parametros activos | No aplica (variante densa) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | GGUF (cuantizaciones dinámicas de Unsloth, formato Dynamic 2.0); el repositorio ocupa 14,0 GB |
| Idiomas soportados | Más de 140 idiomas según la documentación de la familia Gemma 4 |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base google/gemma-4-E4B-it) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google DeepMind y emplea una arquitectura transformer densa con atención híbrida: intercala capas de atención local con ventana deslizante de 512 tokens y capas de atención global, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. La variante E4B tiene 42 capas, un vocabulario de 262.000 tokens y admite entrada de texto, imagen y audio, con salida únicamente de texto.

La versión "-it" del modelo base está ajustada para instrucciones y conversación, con soporte nativo del rol de sistema y modos de razonamiento configurables (etiquetas think). El repositorio ARN.GMA4-E4B no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos corresponden al modelo original de Google y no están disponibles en la información proporcionada. Los pesos GGUF provienen de Unsloth y aplican cuantización dinámica 2.0, que asigna mayor precisión a las capas más sensibles.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (etiquetas think).
- Comprensión de imágenes con soporte de relación de aspecto y resolución variables.
- Entrada de audio nativa en los modelos pequeños E2B y E4B.
- Generación de código y matemáticas, con mejoras notables en benchmarks de programación según la documentación de la familia.
- Llamada a funciones y herramientas de forma nativa, orientada a flujos agénticos.
- Razonamiento multi-paso y ejecución de agentes autónomos.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol de sistema para conversaciones estructuradas.
- Capacidad conversacional multi-turno con contexto de hasta 128.000 tokens.

## Casos de uso

- Asistente local en portátil: el modelo cabe en GPUs de consumo con cuantización de 4 bits y permite conversaciones multi-turno con hasta 128.000 tokens de contexto, adecuado para resumir documentos extensos sin enviar datos a la nube.
- Atención al cliente automatizada: con soporte nativo del rol de sistema y llamada a funciones, puede gestionar diálogos multi-turno e invocar APIs internas para consultar pedidos o tickets.
- Agentes de automatización de tareas: su soporte de function calling y razonamiento multi-paso permite encadenar herramientas (búsqueda, cálculo, acceso a ficheros) en flujos de trabajo autónomos.
- Análisis de imágenes en el borde: la entrada multimodal con resolución variable permite clasificar o describir imágenes en aplicaciones móviles o embebidas sin conexión.
- Generación y revisión de código en local: puede integrarse en editores o pipelines de CI/CD para sugerencias y revisión estática, aprovechando las mejoras en benchmarks de programación de Gemma 4.
- Transcripción y comprensión de audio en dispositivos: la entrada de audio nativa en E4B facilita asistentes de voz locales para notas o accesibilidad.
- Procesamiento de documentos largos: con 128.000 tokens de contexto puede resumir contratos, informes o artículos completos en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a los benchmarks de cuantización de Unsloth Dynamic 2.0, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K u otras pruebas para este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con cuantización Q4_K_M; alrededor de 8-9 GB con Q8_0; el repositorio completo ocupa 14,0 GB, lo que sugiere que incluye múltiples cuantizaciones.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización de 4 bits; también en portátiles con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, Unsloth Studio, entornos compatibles con GGUF y endpoints compatibles según las etiquetas del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARN.GMA4-E4B (Gemma 4 E4B) | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 E2B | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Pesos oficiales y GGUF |
| Gemma 4 26B A4B | MoE, 26B totales con 4B activos | 256K | Texto, imagen | Apache 2.0 | Pesos oficiales y GGUF |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen | Apache 2.0 | Pesos oficiales y GGUF |

Dentro de la propia familia, E4B duplica la capacidad efectiva de E2B manteniendo el mismo contexto de 128K y las mismas modalidades, a cambio de mayores requisitos de memoria. Frente a 26B A4B y 31B, E4B sacrifica contexto (128K frente a 256K) y capacidades de razonamiento, pero es el único tramo junto con E2B que admite audio nativo y está optimizado para ejecución en dispositivo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; como todo modelo entrenado con datos web, puede reflejar sesgos de género, idioma o cultura.
- Riesgo de alucinación: presente como en cualquier modelo generativo; conviene validar salidas en aplicaciones críticas.
- Limitaciones de contexto o idioma: el contexto es de 128.000 tokens, inferior a los 256.000 de los modelos medianos de la familia; aunque se declaran más de 140 idiomas, el rendimiento puede variar según el idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card enlaza a la licencia de Gemma 4 de Google, por lo que conviene revisar ambos documentos antes de desplegar en producción.
- Caveats para producción: este repositorio es una redistribución de terceros de GGUF de Unsloth, no una publicación oficial de Google; la model card indica que los pesos provienen de unsloth/gemma-4-E4B-it-GGUF. Se recomienda verificar la integridad y la versión de la plantilla de chat, ya que la model card menciona actualizaciones de la plantilla y correcciones de llama.cpp.
- El repositorio no incluye información sobre idiomas soportados en sus metadatos (aparece como no disponible), aunque la documentación de la familia declara más de 140.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Maani/ARN.GMA4-E4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Colección de Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Colección de GGUF de Gemma 4 de Unsloth: https://huggingface.co/collections/unsloth/gemma-4
- Guía de ejecución de Gemma 4 de Unsloth: https://docs.unsloth.ai/models/gemma-4
- Benchmarks de cuantización Unsloth Dynamic 2.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Guía de MTP de Unsloth: https://unsloth.ai/docs/models/mtp
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma 4: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- GitHub de Google Gemma: https://github.com/google-gemma
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
