# myjellylabs/Helios-superthink

## Resumen
Helios-superthink es una variante de la familia Helios Meridian 27B de MyJellyLabs, un asistente de IA denso de 27.781 millones de parámetros en precisión BF16 orientado a razonamiento, generación de código y flujos agénticos. El modelo se publica en Hugging Face bajo licencia Apache 2.0 y se distribuye en formato safetensors (18 shards, 55,6 GB de repositorio), sin cuantización previa incluida.

Su rasgo diferencial es el modo de inferencia dual: permite alternar entre respuestas directas de baja latencia (Thinking-OFF) y deliberación estructurada en cadena de pensamiento (Thinking-ON), con un parámetro `reasoning_effort` controlable y etiquetas think en el chat template. La ficha del Hub lo etiqueta como `qwen3_5` e `image-text-to-text`, aunque la model card lo describe como un modelo de texto denso; esta discrepancia entre metadatos y documentación conviene verificarla antes de usarlo en producción.

La relevancia actual radica en que ofrece una alternativa de 27B con licencia permisiva (Apache 2.0) para cargas de trabajo de razonamiento y agentes, desplegable tanto en BF16 completo como en cuantizaciones de 4 bits sobre GPUs de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5 según tags del Hub; no se detalla en la model card) |
| Parámetros totales | 27.781.427.952 (~27,8B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 nativo; compatible con 4-bit NF4 (bitsandbytes), GGUF y AWQ según la model card |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards, BF16) |

## Arquitectura y entrenamiento
La model card describe Helios Meridian 27B como una familia de modelos densos de 27B parámetros en BF16, sin mezcla de expertos. Los tags del Hub apuntan a una base `qwen3_5`, pero no se publican detalles sobre el número de capas, dimensiones de atención, mecanismo de atención (estándar o lineal) ni innovaciones de decodificación especulativa.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. La model card menciona únicamente "safety-aligned refusals" como capacidad, sin detallar el proceso. El control de esfuerzo de razonamiento (`reasoning_effort`) y el modo dual Thinking-ON/Thinking-OFF son las características técnicas destacadas, implementadas mediante el chat template con `enable_thinking`.

## Capacidades
- Generación de texto conversacional en inglés.
- Razonamiento multi-paso con modo Thinking-ON y control de esfuerzo (`reasoning_effort`).
- Generación y depuración de código.
- Adherencia a salidas estructuradas (JSON y esquemas).
- Flujos agénticos y razonamiento multi-paso orientado a agentes.
- Respuestas directas de baja latencia con Thinking-OFF.
- Rechazos alineados con seguridad.
- Capacidad de visión: los tags del Hub incluyen `image-text-to-text`, pero la model card no documenta soporte multimodal; dato no confirmado.
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible.

## Casos de uso
- Asistente de programación en IDE: con Thinking-OFF para autocompletado y respuestas rápidas, y Thinking-ON para depuración de bugs complejos o diseño de algoritmos, aprovechando la ventana de contexto (longitud no disponible) para incluir varios ficheros.
- Generación de salidas estructuradas para APIs: la adherencia a JSON y esquemas permite usarlo como extractor de entidades o generador de payloads validados en pipelines de integración.
- Agentes autónomos multi-paso: el modo Thinking-ON con `reasoning_effort` ajustable permite planificar tareas encadenadas (búsqueda, cálculo, escritura) con trazabilidad del razonamiento.
- Análisis técnico y derivaciones STEM: la variante Super Thinking está orientada a derivaciones matemáticas y resolución de problemas complejos, adecuada para asistencia en documentación técnica o tutoría.
- Atención al cliente técnica: conversaciones multi-turno en inglés con respuestas concisas (Thinking-OFF) para reducir latencia en producción.
- Investigación y prototipado académico: licencia Apache 2.0 y pesos abiertos en BF16 permiten fine-tuning y experimentación sin restricciones comerciales.
- Evaluación comparativa de modos de razonamiento: el interruptor Thinking-ON/OFF facilita estudios de coste-calidad en pipelines propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- BF16 completo: ~55-60 GB de VRAM (1× A100/H100 80 GB o 2× GPU de 40 GB).
- Cuantización 4-bit (NF4/GGUF/AWQ): cabe en 2× 16 GB (p. ej. 2× T4) o en una única GPU de 24 GB con bitsandbytes NF4.
- GPU de consumo: viable en RTX 3090/4090 (24 GB) con cuantización 4-bit; no cabe en BF16 en GPUs de consumo.
- Frameworks de despliegue: `transformers`, `vLLM` y `SGLang` (según la model card); GGUF sugiere compatibilidad con llama.cpp/Ollama, aunque no se confirma explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Helios-superthink (MyJellyLabs) | ~27,8B denso | No disponible | Apache 2.0 | Modo dual Thinking-ON/OFF, inglés |
| Qwen3 32B (referencia de la familia base) | ~32B denso | No disponible en esta ficha | Apache 2.0 | Base probable según tags `qwen3_5`; comparación no verificada |
| Gemma 2 27B | ~27B denso | No disponible en esta ficha | Gemma Terms | Alternativa de tamaño similar con licencia más restrictiva |

La comparación con Qwen3 y Gemma 2 es orientativa: no se dispone de datos de benchmarks ni de contexto para Helios-superthink que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias
- Solo soporta inglés según los metadatos; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación estándar en LLM; la model card advierte de verificar código, decisiones de seguridad, médicas o legales antes de producción.
- Discrepancia entre metadatos del Hub (`qwen3_5`, `image-text-to-text`) y la model card (texto denso): verificar antes de asumir soporte multimodal o arquitectura concreta.
- Longitud de contexto no documentada, lo que dificulta planificar cargas con ventanas largas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Modelo con muy baja tracción en el Hub (20 descargas, 0 likes) y creado en diciembre de 2026: madurez y soporte comunitario limitados.
- La cuantización 4-bit puede degradar el razonamiento en tareas complejas; validar en el caso de uso concreto.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar obligaciones de atribución y avisos.

## Enlaces
- Hugging Face: https://huggingface.co/myjellylabs/Helios-superthink
- Variante Fast: https://huggingface.co/myjellylabs/Helios-Meridian-27B-lora-merged
- Variante Super: https://huggingface.co/myjellylabs/Helios-Meridian-27B
- Variante Super Thinking: https://huggingface.co/myjellylabs/Helios-Meridian-27B-super-think
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
