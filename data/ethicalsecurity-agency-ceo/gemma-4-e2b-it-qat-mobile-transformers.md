# EthicalSecurity-Agency-ceo/gemma-4-E2B-it-qat-mobile-transformers

## Resumen

Gemma 4 E2B-it QAT Mobile es una versión del modelo Gemma 4 E2B-it de Google DeepMind optimizada mediante Quantization-Aware Training (QAT) para ejecución en dispositivos móviles. Concretamente, este repositorio aloja el checkpoint en formato mobile-optimized (wNa8o8), un esquema de cuantización de 8 bits diseñado por Google para hardware móvil que incorpora capas de decodificación de 2 bits, KV caches optimizadas y activaciones estáticas. El modelo tiene 2,335 millones de parámetros en peso (2,3B efectivos, 5,1B contando embeddings) y se distribuye en safetensors para la librería transformers.

Es relevante porque demuestra que un modelo multimodal (texto, imagen y audio) con 128K tokens de contexto puede comprimirse para caber en dispositivo con calidad cercana a bfloat16, manteniendo capacidades de razonamiento con modo de pensamiento configurable, function calling nativo y soporte multilingüe en más de 140 idiomas. La licencia declarada en el repositorio es Apache 2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local de ventana deslizante (512 tokens) intercalada con atención global; RoPE proporcional (p-RoPE) y claves/valores unificados en capas globales; Per-Layer Embeddings (PLE) |
| Parametros totales | 2.335.794.755 (metadatos del Hub); 2,3B efectivos y 5,1B incluyendo embeddings según model card |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | QAT en esquema mobile-optimized wNa8o8 (8 bits, con capas de decodificación de 2 bits y activaciones estáticas); el repo contiene pesos en 8 bits |
| Idiomas soportados | Más de 140 idiomas según la model card; no se detallan en los metadatos del Hub |
| Licencia | Apache 2.0 declarada en el repositorio; enlace de licencia a los términos de Gemma 4 de Google |
| Formato de pesos | safetensors (2,5 GB de tamaño de repositorio) |
| Capas | 35 |
| Vocabulario | 262K tokens |
| Modalidades | Texto, imagen y audio como entrada; salida de texto |
| Encoders | Vision ~150M parámetros; audio ~300M parámetros |
| Librería y pipeline | transformers; pipeline any-to-any |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso híbrido de 35 capas que alterna atención local de ventana deslizante (512 tokens) con atención global, garantizando que la capa final sea siempre global. Las capas globales utilizan claves y valores unificados y RoPE proporcional (p-RoPE) para reducir el coste de memoria en contextos largos. Los modelos E2B y E4B incorporan Per-Layer Embeddings (PLE): cada capa decodificadora dispone de una tabla de embeddings propia por token, de gran tamaño pero de acceso rápido, lo que explica la diferencia entre parámetros efectivos (2,3B) y parámetros totales con embeddings (5,1B).

El checkpoint ha sido sometido a Quantization-Aware Training (QAT), una técnica que simula el efecto de la cuantización durante el entrenamiento para que el modelo adquiera robustez frente a la reducción de precisión. El esquema wNa8o8 incluye capas de decodificación específicas de 2 bits, KV caches optimizadas y activaciones estáticas para minimizar el consumo de memoria. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El modelo base es la variante instruction-tuned (it), con soporte nativo del rol `system` y modos de pensamiento configurables mediante etiquetas think.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (etiquetas think).
- Entrada multimodal: texto e imagen con soporte de relación de aspecto y resolución variables, además de audio en la familia E2B.
- Generación de código y capacidades agénticas mejoradas, con function calling nativo.
- Soporte de system prompt nativo, que permite conversaciones estructuradas y controlables.
- Capacidades multilingües en más de 140 idiomas.
- Procesamiento de vídeo mentionado a nivel de familia Gemma 4, aunque la tabla de modalidades de E2B solo cita texto, imagen y audio.
- Contexto extenso de 128K tokens, adecuado para tareas de documento largo y conversaciones multi-turno.

## Casos de uso

- Asistente móvil offline: el modelo cabe en memoria de dispositivo gracias al esquema wNa8o8 y puede atender consultas de texto, imagen y audio sin conexión, manteniendo un contexto de 128K tokens para conversaciones largas.
- Transcripción y análisis de audio en el borde: al incorporar encoder de audio de ~300M parámetros, puede resumir grabaciones, clasificar audio o extraer información de llamadas directamente en el dispositivo.
- Descripción y extracción de información de imágenes en aplicaciones de cámara: el encoder de visión de ~150M parámetros permite generar descripciones y responder preguntas visuales para apps de escaneo de documentos o accesibilidad.
- Atención al cliente multilingüe integrada en aplicaciones: los 140+ idiomas y el system prompt nativo permiten configurar asistentes consistentes y con rol de sistema controlado.
- Copiloto de código en el editor: el function calling nativo y las mejoras en benchmarks de código permiten sugerencias e invocación de herramientas desde entornos de desarrollo locales.
- Agentes autónomos de bajo consumo: la combinación de razonamiento con modo de pensamiento, function calling y 128K de contexto posibilita flujos multi-paso en entornos con recursos limitados.
- Clasificación y resumen de documentos largos en el borde: el contexto de 128K permite procesar informes extensos completos sin fragmentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica mejoras generales en benchmarks de código y razonamiento respecto a la familia anterior, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,5 GB en 8 bits, por lo que la inferencia requiere aproximadamente 3-4 GB de memoria considerando KV cache para contextos medios; con 128K tokens completos el consumo crece de forma significativa.
- GPU recomendadas: ninguna específica indicada en la información; por tamaño cabe en GPU consumer como RTX 3060, RTX 4070 o RTX 4090.
- Dispositivos móviles: el esquema wNa8o8 está diseñado explícitamente para ejecución eficiente en hardware móvil.
- Opciones de despliegue: transformers (formato del repo); para versiones alternativas de Gemma 4 QAT existen GGUF Q4_0 y compressed-tensors (w4a16) compatibles con vLLM, aunque no para este repo concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B-it QAT Mobile (este) | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 (enlace a términos Gemma 4) | Hugging Face, 0 descargas, 0 likes |
| Gemma 4 E4B-it QAT Mobile | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Igual que familia Gemma 4 | Colección QAT Mobile de Google |
| Gemma 4 E2B-it Unquantized QAT (Q4_0) | 2,3B efectivos | 128K | Texto, imagen, audio | Igual que familia Gemma 4 | Colección QAT de Google |
| Gemma 4 12B QAT Mobile | 11,95B | 256K | Texto, imagen, audio | Igual que familia Gemma 4 | Colección QAT Mobile de Google |

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación comunitaria; el autor (EthicalSecurity-Agency-ceo) no es el autor original (Google DeepMind) y la procedencia del espejo no está verificada.
- La cuantización a 8 bits con capas de 2 bits introduce pérdida de calidad frente a bfloat16; la model card declara calidad "similar", no equivalente.
- Riesgo de alucinación estándar en modelos de 2B, especialmente en tareas de razonamiento complejo y contextos largos.
- La licencia del repositorio es Apache 2.0, pero el enlace apunta a los términos de Gemma 4 de Google; hay que revisar la licencia real antes de uso comercial.
- Idiomas no listados explícitamente en los metadatos; el soporte de 140 idiomas proviene de la model card genérica de la familia.
- El modelo base es instruction-tuned; no se recomienda su uso en tareas de generación sin instrucciones sin adaptación.
- Los pesos están en formato específico wNa8o8 y solo en safetensors del repo; no hay conversiones GGUF ni compatibilidad documentada con vLLM o llama.cpp en este repositorio.
- La ventana de atención local de 512 tokens puede afectar la precisión en dependencias muy lejanas dentro de contextos de 128K.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-4-E2B-it-qat-mobile-transformers
- Colección Gemma 4 QAT Mobile: https://huggingface.co/collections/google/gemma-4-qat-mobile
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de QAT para Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma en DeepMind: https://deepmind.google/models/gemma/
