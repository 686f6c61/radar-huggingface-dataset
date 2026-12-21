# engrai-initiative/gemma-4-E4B-it-mobile-mlx

## Resumen

Gemma 4 E4B-it-mobile-mlx es un fork cuantizado a 8 bits del modelo Gemma 4 E4B instruction-tuned de Google DeepMind, publicado por engrai-initiative en formato MLX para su ejecución on-device en aplicaciones iOS. El modelo original pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B), con soporte multimodal de texto, imagen, vídeo y audio, y una ventana de contexto de hasta 256K tokens.

La variante E4B emplea Per-Layer Embeddings (PLE) para maximizar la eficiencia de parámetros en despliegues móviles: aunque el recuento total de parámetros ronda los 8B (incluyendo embeddings), el modelo opera con unos 4,5B efectivos. El fork de engrai-initiative está orientado a interfaces iOS de usuario de ENGRAI y se distribuye en formato MLX con pesos safetensors cuantizados a 8 bits, con un tamaño de repositorio de 3,5 GB.

Su relevancia radica en que permite ejecutar un modelo multimodal con capacidades de razonamiento, codigo y agentes directamente en dispositivos móviles, sin depender de infraestructura en la nube, lo que resulta crítico para aplicaciones con requisitos de privacidad, latencia baja o conectividad intermitente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención híbrida (sliding window local + atención global completa) y Per-Layer Embeddings (PLE); 42 capas |
| Parametros totales | 3.374.552.394 (según metadatos del Hub, pesos cuantizados); ~8B totales en el modelo original, ~4,5B efectivos |
| Parametros activos | No aplica (modelo denso; la variante MoE de la familia es 26B A4B) |
| Longitud de contexto | 128K tokens (modelos pequeños de la familia), ventana deslizante de 512 tokens |
| Tipos de cuantizacion | 8-bit (según tags del Hub) |
| Idiomas soportados | Inglés (según metadatos del Hub); el modelo original soporta más de 140 idiomas |
| Licencia | No disponible en el Hub; la model card referencia Apache 2.0 para el modelo original |
| Formato de pesos | MLX, safetensors |
| Tamaño del repositorio | 3,5 GB |
| Modalidades | Texto, imagen y audio (según model card del modelo original) |
| Encoder de visión | ~150M parámetros (según model card original) |
| Encoder de audio | ~300M parámetros (según model card original) |
| Vocabulario | 262K tokens |

## Arquitectura y entrenamiento

Gemma 4 E4B utiliza una arquitectura transformer decoder-only con un mecanismo de atención híbrido que intercala atención local de ventana deslizante (512 tokens) con atención global completa, garantizando que la última capa sea siempre global. Las capas globales emplean Keys y Values unificados y Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. La innovación clave de la variante E4B son los Per-Layer Embeddings (PLE): en lugar de añadir más capas o parámetros, cada capa del decoder dispone de su propia tabla de embeddings pequeña por token, lo que reduce el número de parámetros efectivos (~4,5B) frente al total (~8B con embeddings) y facilita el despliegue en dispositivos con memoria limitada.

El modelo original procesa texto, imagen (con soporte de relación de aspecto y resolución variable) y audio mediante encoders dedicados (~150M parámetros para visión, ~300M para audio). La familia Gemma 4 se distribuye en variantes pre-entrenadas e instruction-tuned, con soporte nativo del rol `system` en el prompt. La model card menciona modos de razonamiento configurables (etiquetas think) y mejoras en capacidades de codificación y agentes con function calling nativo. No se dispone de detalles específicos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think)
- Comprensión multimodal: texto, imagen (resolución y relación de aspecto variables), vídeo y audio
- Generación de código y resolución de problemas matemáticos
- Soporte nativo de function calling / tool calling
- Capacidades agénticas y razonamiento multi-paso para agentes autónomos
- Soporte multilingüe (más de 140 idiomas en el modelo original; el fork declara inglés)
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables
- Ejecución on-device optimizada para dispositivos móviles y portátiles
- Conversación multi-turno con contexto de 128K tokens

## Casos de uso

- Asistente móvil conversacional offline: el modelo puede gestionar conversaciones multi-turno con 128K tokens de contexto directamente en un iPhone, sin conexión a la nube, gracias a su formato MLX cuantizado a 8 bits y su tamaño de 3,5 GB.
- Atención al cliente en aplicaciones iOS: integrado en front-ends móviles, puede responder consultas con contexto largo y mantener el historial de la conversación localmente, cumpliendo requisitos de privacidad al no enviar datos a servidores externos.
- Análisis de imágenes en el dispositivo: con su encoder de visión de ~150M parámetros, puede describir imágenes, extraer texto de capturas o responder preguntas sobre fotos tomadas con la cámara del teléfono.
- Transcripción y comprensión de audio: el encoder de audio de ~300M parámetros permite procesar notas de voz o grabaciones directamente en el dispositivo para resumirlas o responder preguntas sobre ellas.
- Generación de código asistida en movilidad: con soporte de function calling y capacidades de codificación mejoradas, puede ayudar a desarrolladores a escribir o revisar fragmentos de código desde un portátil o tableta.
- Agentes autónomos locales: el soporte nativo de tool calling y razonamiento multi-paso permite construir agentes que ejecuten acciones en el dispositivo (consultar calendario, enviar mensajes, buscar en archivos) sin depender de APIs externas.
- Resumen y análisis de documentos largos: la ventana de 128K tokens permite procesar informes extensos o múltiples documentos en una sola pasada en un portátil con Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB con cuantización de 8 bits (tamaño del repositorio: 3,5 GB); en precisión completa (bf16) el modelo original de ~8B parámetros requeriría ~16 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) para ejecución con MLX; el modelo está optimizado para dispositivos iOS (iPhone y iPad con chip A17 Pro o superior y Apple Silicon).
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; en GPUs NVIDIA consumer (RTX 3060 12 GB, RTX 4090) requeriría conversión desde MLX a otro formato como GGUF.
- Opciones de despliegue: MLX (formato nativo del fork), llama.cpp y Ollama (previa conversión a GGUF), vLLM y TGI (para el modelo original en formato safetensors estándar).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 E4B-it-mobile-mlx (este fork) | 3,37B en pesos cuantizados (~4,5B efectivos, ~8B totales) | 128K | Texto, imagen, audio | No disponible en el Hub (original: Apache 2.0) | MLX, safetensors 8-bit |
| Gemma 4 E2B | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 (según model card) | Safetensors |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 (según model card) | Safetensors |
| Gemma 4 26B A4B MoE | 25,2B totales / 3,8B activos | 256K | Texto, imagen | Apache 2.0 (según model card) | Safetensors |

El fork se diferencia de las variantes oficiales por su cuantización a 8 bits y formato MLX, orientado específicamente a ejecución en iOS. Frente al E2B, ofrece más parámetros efectivos y mayor capacidad de razonamiento a cambio de un mayor consumo de memoria; frente al 12B Unified, sacrifica contexto (128K vs. 256K) y capacidad bruta a cambio de viabilidad en dispositivos móviles.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible; al ser un fork cuantizado, puede heredar los sesgos del modelo original de Google DeepMind.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; la cuantización a 8 bits puede incrementar ligeramente la degradación en tareas de razonamiento complejo.
- Limitaciones de contexto o idioma: el fork declara únicamente inglés en sus metadatos, aunque el modelo original soporta más de 140 idiomas; la ventana de contexto efectiva es de 128K tokens con ventana deslizante de 512 tokens, lo que puede afectar a tareas que requieran atención fina sobre documentos muy largos.
- Restricciones de licencia: la licencia no está disponible en el Hub para este fork; la model card enlaza a la licencia de Gemma 4 (Apache 2.0 según la propia model card), pero conviene verificar los términos antes de uso comercial.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub, lo que sugiere que es un fork reciente sin validación comunitaria; el formato MLX limita su despliegue a ecosistema Apple; la cuantización a 8 bits puede reducir la precisión en tareas sensibles; no se han publicado benchmarks específicos de este fork.
- El fork está vinculado a un proyecto concreto (ENGRAI) y podría no recibir mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/engrai-initiative/gemma-4-E4B-it-mobile-mlx
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Google DeepMind: https://deepmind.google/models/gemma/
