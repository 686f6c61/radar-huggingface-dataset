# Maani/ARN.GMA4-E2B

## Resumen

ARN.GMA4-E2B es una cuantización en formato GGUF del modelo google/gemma-4-E2B-it, publicada por el usuario Maani y derivada de los pesos GGUF de unsloth (unsloth/gemma-4-E2B-it-GGUF). Se trata de una variante de la familia Gemma 4 de Google DeepMind, en concreto el modelo más pequeño de la gama (E2B), diseñado para ejecución local en dispositivos de borde como portátiles y móviles de gama alta.

El modelo es multimodal: procesa texto, imagen y audio (este último de forma nativa en los modelos pequeños E2B y E4B) y genera texto. Incorpora modos de razonamiento configurables ("thinking mode"), soporte nativo de system prompt y function calling, y una ventana de contexto de 128K tokens. La cuantización GGUF con imatrix busca reducir el peso en disco y la memoria necesaria para inferencia en hardware de consumo, manteniendo la calidad del modelo original.

Su relevancia actual radica en que permite desplegar un modelo multimodal con capacidades de agente y razonamiento en hardware modesto, con licencia Apache 2.0, lo que facilita su adopción en entornos de producción y en investigación aplicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window local + atención global), 35 capas, ventana deslizante de 512 tokens |
| Parametros totales | 2.3B efectivos (5.1B con embeddings); 4.647.450.147 en los metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | GGUF (cuantización dinámica de Unsloth, con imatrix) |
| Idiomas soportados | Más de 140 idiomas (según la model card de la familia Gemma 4) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer densa con un mecanismo de atención híbrido que intercala capas de atención local con ventana deslizante (512 tokens) y capas de atención global completa, garantizando que la última capa sea siempre global. Para optimizar la memoria en contextos largos, las capas globales utilizan claves y valores unificados y aplican Proportional RoPE (p-RoPE). El vocabulario es de 262K tokens.

La model card de la familia Gemma 4 indica que los modelos están disponibles en variantes preentrenadas y ajustadas por instrucciones, con soporte de razonamiento configurable y capacidades multimodales (texto, imagen, vídeo y audio). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en esta ficha. La cuantización GGUF con imatrix de Unsloth aplica una cuantización dinámica orientada a preservar la calidad de los pesos más sensibles.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión de imágenes con soporte de relación de aspecto y resolución variables.
- Comprensión de audio de forma nativa (característica de los modelos E2B y E4B).
- Generación de código y capacidades de agentes autónomos.
- Soporte nativo de function calling y tool calling.
- Soporte nativo del rol system prompt para conversaciones estructuradas.
- Capacidades multilingües en más de 140 idiomas.
- Procesamiento de vídeo (según la model card de la familia).
- Diseñado para ejecución en dispositivo (on-device) en portátiles y móviles.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 128K tokens y al soporte de system prompt nativo, lo que permite mantener instrucciones de negocio estables durante toda la sesión.
- Asistentes de código en local: con soporte de function calling y capacidades de agente, puede integrarse en editores y pipelines de CI/CD para generar y revisar código sin depender de servicios en la nube.
- Análisis de documentos con imágenes: su capacidad image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados en flujos de automatización documental.
- Transcripción y comprensión de audio en dispositivo: al soportar audio de forma nativa, puede usarse en aplicaciones de notas de voz o accesibilidad que funcionen sin conexión.
- Agentes autónomos de múltiples pasos: el soporte de tool calling y razonamiento configurable lo hace adecuado para orquestar llamadas a APIs y tareas encadenadas en entornos de borde.
- Despliegue en dispositivos móviles y portátiles: su tamaño efectivo de 2.3B parámetros y la cuantización GGUF permiten ejecución local en hardware de consumo, útil para aplicaciones privadas que no pueden enviar datos a la nube.
- Investigación en multimodalidad: como modelo pequeño con soporte de texto, imagen y audio, sirve como base para experimentos de fine-tuning y evaluación de técnicas de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 9.1 GB, por lo que las cuantizaciones GGUF individuales serán inferiores a ese tamaño. Con 2.3B parámetros efectivos, una cuantización de 4 bits rondaría los 1.5-2 GB de pesos, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible. Por el tamaño del modelo, es plausible su ejecución en GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, por el tamaño efectivo del modelo y el formato GGUF, aunque no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (formato GGUF), Unsloth Studio (mencionado en la model card), y compatibilidad con endpoints (tag endpoints_compatible). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maani/ARN.GMA4-E2B (Gemma 4 E2B) | 2.3B efectivos (5.1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 E4B | 4.5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | GGUF y 16-bit en Hugging Face |
| Gemma 4 31B Dense | 30.7B | 256K | Texto, imagen | Apache 2.0 | GGUF y 16-bit en Hugging Face |
| Gemma 4 26B A4B (MoE) | No disponible | 256K | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia Gemma 4, ya que no se proporcionan datos de modelos de otros fabricantes. El E2B es la variante más pequeña y la única, junto con el E4B, con soporte nativo de audio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado con datos web, es esperable que herede sesgos de esos datos.
- Riesgo de alucinación: no se cuantifica en la información proporcionada; como todo modelo generativo, puede producir contenido incorrecto.
- Limitaciones de contexto o idioma: la ventana de contexto es de 128K tokens (inferior a los 256K de las variantes medianas); el soporte de 140 idiomas proviene de la model card de la familia, no de una evaluación específica de esta cuantización.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card enlaza a la licencia de Gemma 4 de Google (ai.google.dev/gemma/docs/gemma_4_license), por lo que conviene revisar los términos de uso de Gemma 4 además de la licencia Apache 2.0.
- Caveats para producción: esta es una cuantización GGUF de terceros (Maani) derivada de los GGUF de Unsloth; no es una publicación oficial de Google. La calidad puede variar respecto al modelo original en 16 bits. La model card menciona actualizaciones (por ejemplo, soporte MTP y correcciones de llama.cpp) que pueden requerir descargar de nuevo los pesos.
- El repositorio tiene 0 likes y 1325 descargas en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Maani/ARN.GMA4-E2B
- GGUF de Unsloth (origen de los pesos): https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Guía de Unsloth para Gemma 4: https://docs.unsloth.ai/models/gemma-4
- Benchmarks de cuantización dinámica de Unsloth: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Guía MTP de Unsloth: https://unsloth.ai/docs/models/mtp
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Colección de Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Colección de GGUF de Gemma 4 de Unsloth: https://huggingface.co/collections/unsloth/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Google DeepMind sobre Gemma: https://deepmind.google/models/gemma/
