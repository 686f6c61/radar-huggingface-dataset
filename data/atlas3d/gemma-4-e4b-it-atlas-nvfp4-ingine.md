# Atlas3D/gemma-4-E4B-it-atlas-nvfp4-ingine

## Resumen

`Atlas3D/gemma-4-E4B-it-atlas-nvfp4-ingine` es un reempaquetado comunitario en formato NVFP4 del modelo `google/gemma-4-E4B`, la variante de tamaño eficiente con instrucciones de la familia Gemma 4 de Google DeepMind. Gemma 4 es una familia multimodal que acepta texto, imagen, vídeo y audio (audio nativo en E2B, E4B y 12B) y produce texto, con una ventana de contexto de 128K tokens en los modelos pequeños y más de 140 idiomas soportados.

El modelo base E4B emplea una arquitectura híbrida de atención que alterna atención local de ventana deslizante (512 tokens) con atención global completa, manteniendo la última capa siempre global. Incorpora Per-Layer Embeddings (PLE) para maximizar la eficiencia por parámetro en despliegue local, lo que da lugar a 4,5B parámetros efectivos frente a unos 8B con embeddings. El checkpoint aquí publicado contiene 6.244.411.978 parámetros en safetensors y ocupa 10,3 GB en el repositorio.

Este reempaquetado resulta relevante porque cuantiza el modelo a NVFP4 (formato de 4 bits de NVIDIA), reduciendo sustancialmente la huella de memoria para inferencia en GPUs con soporte de NVFP4. Se distribuye bajo licencia Apache 2.0 y es compatible con la librería `transformers`, con pipeline `any-to-any`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal híbrido (atención local de ventana deslizante + atención global), con Per-Layer Embeddings (PLE); codificadores dedicados de visión (~150M) y audio (~300M) |
| Parametros totales | 4,5B efectivos (~8B con embeddings); 6.244.411.978 parámetros reportados en los metadatos del Hub para este checkpoint |
| Parametros activos | No aplica (modelo denso; la familia incluye una variante MoE, 26B A4B, con 3,8B activos) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | NVFP4 (4 bits, según el identificador del repositorio); no se documentan otros formatos en la información disponible |
| Idiomas soportados | Más de 140 idiomas según la model card del modelo base; la lista concreta no está disponible |
| Licencia | Apache 2.0 (con enlace a la licencia específica de Gemma 4) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Gemma 4 E4B es un transformer decodificador multimodal con atención híbrida: intercala capas de atención local con ventana deslizante de 512 tokens y capas de atención global completa, garantizando que la última capa sea global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar la memoria en contextos largos. El modelo tiene 42 capas, vocabulario de 262K tokens y codificadores separados para visión (~150M parámetros) y audio (~300M parámetros). El "E" de E4B indica parámetros efectivos: las Per-Layer Embeddings añaden tablas de embedding grandes por capa que solo se usan para búsquedas rápidas, de modo que el coste efectivo (4,5B) es muy inferior al total con embeddings (~8B).

La familia Gemma 4 se publica en variantes preentrenadas y ajustadas con instrucciones; E4B incluye modos de pensamiento configurables y soporte nativo del rol `system`. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni el uso concreto de RLHF o DPO. El checkpoint de Atlas3D es un reempaquetado cuantizado en NVFP4 del modelo base ajustado con instrucciones, no un entrenamiento nuevo.

## Capacidades

- Generación de texto multimodal: entrada de texto, imagen (con soporte de relación de aspecto y resolución variables), vídeo y audio (audio nativo en E4B), con salida de texto.
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Generación de código y matemáticas, con mejoras notables en benchmarks de programación respecto a la generación anterior.
- Soporte nativo de function calling / tool calling para flujos agénticos.
- Agentes autónomos y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones más estructuradas y controlables.
- Comprensión de audio (transcripción y comprensión de voz) gracias al codificador de audio de ~300M parámetros.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con hasta 128K tokens de contexto, con rol `system` nativo para definir políticas y function calling para consultar sistemas internos (pedidos, tickets).
- Asistentes de voz en local: la entrada de audio nativa permite transcribir y responder consultas habladas sin un ASR separado, con despliegue en portátiles o equipos de borde.
- Generación de código asistida en IDE: el modelo puede autocompletar y refactorizar código y usar tool calling para invocar linters, tests o documentación dentro de un flujo de desarrollo.
- Procesamiento de documentos con imágenes: análisis de capturas, facturas o gráficos combinando entrada visual y texto de hasta 128K tokens por conversación.
- Agentes de automatización de tareas: razonamiento multi-paso con modos de pensamiento y llamadas a herramientas para orquestar workflows (por ejemplo, consultar APIs y resumir resultados).
- Clasificación y resumen multilingüe: procesamiento de contenido en más de 140 idiomas en pipelines de moderación, extracción o resumen sin modelos por idioma.
- Inferencia en GPUs para desarrolladores: la cuantización NVFP4 reduce la memoria necesaria, permitiendo ejecutar el modelo en GPUs de gama de consumo o estaciones de trabajo con menos VRAM que la versión en punto flotante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 10,3 GB en safetensors (NVFP4); se puede estimar alrededor de 10-12 GB de VRAM con la cuantización incluida, más el coste de la caché KV para contextos largos (no se proporcionan cifras oficiales de VRAM en la información disponible).
- GPUs recomendadas: GPUs NVIDIA con soporte de NVFP4 (familias recientes de数据中心 y estación de trabajo); el modelo base E4B está diseñado para despliegue local y de borde en portátiles y dispositivos móviles.
- ¿Cabe en GPU de consumo?: el tamaño del checkpoint (10,3 GB) sugiere que puede caber en GPUs de consumo con 12-16 GB o más, aunque la compatibilidad exacta con NVFP4 depende de la GPU y del runtime (no disponible).
- Opciones de despliegue: `transformers` (librería declarada), vLLM, llama.cpp y Ollama si existen kernels/convertidores compatibles con NVFP4 (disponibilidad no confirmada en la información proporcionada); en general, el modelo base E4B soporta despliegue en entorno de código abierto estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B (este checkpoint, NVFP4) | 4,5B efectivos (~8B con embeddings); 6,24B en metadatos del Hub | N/A (denso) | 128K tokens | Apache 2.0 | Hugging Face (Atlas3D) |
| Gemma 4 E2B | 2,3B efectivos (5,1B con embeddings) | N/A (denso) | 128K tokens | Apache 2.0 | Google DeepMind / Hugging Face |
| Gemma 4 12B Unified | 11,95B | N/A (denso) | 256K tokens | Apache 2.0 | Google DeepMind / Hugging Face |
| Gemma 4 26B A4B (MoE) | 25,2B | 3,8B | 256K tokens | Apache 2.0 | Google DeepMind / Hugging Face |

No se dispone de comparativas de rendimiento con modelos de terceros (por ejemplo, familias equivalentes de otros laboratorios) en la información proporcionada.

## Limitaciones y advertencias

- Alucinaciones: como cualquier LLM multimodal, puede generar contenido incorrecto o inventado, especialmente en razonamiento largo o tareas con ambigüedad; requiere verificación en producción.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero no se han publicado evaluaciones al respecto.
- Idiomas y contexto: aunque se declaran más de 140 idiomas, el rendimiento puede variar por idioma y no se detalla la cobertura concreta; el contexto de 128K no garantiza el mismo rendimiento en los extremos.
- Licencia: la model card declara Apache 2.0, pero enlaza a una licencia específica de Gemma 4; conviene revisar los términos reales antes de un uso comercial en producción, ya que la familia Gemma históricamente ha usado licencias propias con condiciones adicionales.
- Cuantización NVFP4: el modelo es un reempaquetado comunitario con cuantización de 4 bits; puede perder precisión en tareas sensibles y requiere kernels compatibles con NVFP4, que no están disponibles en todos los entornos ni GPUs.
- El checkpoint tiene 0 descargas y 0 likes, y no cuenta con documentación propia: los datos de fidelidad respecto al modelo original no están verificados.
- No se publican números de benchmark para este checkpoint cuantizado; el rendimiento puede diferir del modelo base en punto flotante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/gemma-4-E4B-it-atlas-nvfp4-ingine
- Informe técnico Gemma 4 (arXiv): https://arxiv.org/abs/2607.02770
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Modelo base: https://huggingface.co/google/gemma-4-E4B
