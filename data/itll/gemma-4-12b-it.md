# ITLL/gemma-4-12B-it

## Resumen

ITLL/gemma-4-12B-it es un fine-tune del modelo Gemma 4 12B Unified de Google DeepMind, publicado por el usuario ITLL bajo licencia Apache 2.0. El modelo base pertenece a la familia Gemma 4, que Google describe como multimodal (texto, imagen, audio y vídeo) y con una ventana de contexto de hasta 256K tokens. La variante 12B Unified se caracteriza por ser "encoder-free": en lugar de usar codificadores dedicados para visión y audio, proyecta parches de imagen y formas de onda de audio directamente al espacio de embeddings del LLM mediante capas lineales ligeras.

El modelo tiene 11.959.730.224 parámetros y un tamaño de repositorio de 24 GB en formato safetensors, lo que sugiere pesos en precisión de 16 bits. La model card del autor reproduce íntegramente la documentación de la familia Gemma 4, pero no aporta detalles específicos sobre el proceso de fine-tuning aplicado por ITLL, los datos utilizados ni los resultados obtenidos.

Es relevante porque representa un ejemplo de adaptación comunitaria de un modelo multimodal de tamaño medio (12B) pensado para ejecución local en GPUs de consumo y estaciones de trabajo. Sin embargo, la ausencia de información sobre el fine-tune, los cero descargas y la falta de benchmarks publicados hacen que su evaluación rigurosa requiera pruebas propias antes de considerarlo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal unificado (encoder-free), con atención híbrida: sliding window local + atención global, capas globales con Keys y Values unificadas y Proportional RoPE (p-RoPE) |
| Parametros totales | 11.959.730.224 (11,95B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Más de 140 idiomas (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 48 |
| Ventana deslizante | 1024 tokens |
| Tamano de vocabulario | 262K |
| Modalidades | Texto, imagen, audio (sin codificadores dedicados) |
| Tamano del repositorio | 24.0 GB |

## Arquitectura y entrenamiento

El modelo base Gemma 4 12B Unified emplea una arquitectura transformer decoder-only con atención híbrida que intercala atención local de ventana deslizante (1024 tokens) con atención global, garantizando que la última capa sea siempre global. Para optimizar la memoria en contextos largos, las capas globales usan Keys y Values unificadas y aplican Proportional RoPE (p-RoPE). La innovación principal de esta variante es su carácter encoder-free: los parches de imagen y las formas de onda de audio se proyectan directamente al espacio de embeddings del LLM mediante capas lineales ligeras, eliminando los codificadores de visión y audio presentes en otros modelos de la familia. Esto reduce la latencia multimodal y permite ajustar todo el modelo en una sola pasada.

La model card del modelo base indica que la familia Gemma 4 está diseñada como razonadores con modos de pensamiento configurables, soporte nativo del rol `system` y capacidades mejoradas de código y agentes con function calling nativo. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. Respecto al fine-tune de ITLL, no hay información disponible sobre los datos, el método ni los objetivos del ajuste; la model card se limita a replicar la documentación de Google.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión de imagen con soporte de relación de aspecto y resolución variables.
- Comprensión de audio nativa, sin codificador separado.
- Procesamiento de vídeo (según la documentación de la familia).
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores.
- Function calling / tool calling nativo.
- Soporte de agentes y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Pipeline any-to-any: acepta texto, imagen y audio, y genera texto.

## Casos de uso

- Asistencia multimodal en local: el modelo puede recibir capturas de pantalla, fotos o audio y responder en texto sin depender de codificadores externos, lo que simplifica el despliegue en estaciones de trabajo con una sola GPU.
- Transcripción y análisis de audio: al procesar formas de onda directamente, puede integrarse en herramientas de reuniones o atención al cliente que necesiten resumir llamadas o extraer acciones sin un pipeline ASR separado.
- Generación de código en producción: su soporte de function calling y su contexto de 256K permiten integrarlo en pipelines de CI/CD para revisión de parches, generación de tests o explicación de errores con el repositorio completo en contexto.
- Agentes autónomos multi-paso: con tool calling nativo y ventana de 256K, puede orquestar flujos que consulten APIs, lean documentación y ejecuten acciones encadenadas.
- Análisis de documentos extensos con imágenes: informes con gráficos, tablas escaneadas y texto pueden procesarse en una sola pasada gracias al contexto largo y a la entrada de imagen.
- Chat de atención al cliente multi-turno: el contexto de 256K y el soporte del rol `system` permiten mantener historiales largos y políticas de empresa estructuradas.
- Prototipado e investigación: al ser un fine-tune comunitario con licencia Apache 2.0, sirve como base para experimentos de adaptación multimodal en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor no incluye métricas del fine-tune ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 24 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 32 GB de VRAM para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 12-14 GB para pesos, viable en GPUs de 24 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 7-8 GB para pesos, aunque la disponibilidad de GGUF no está confirmada en la información proporcionada.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto reducido o cuantización de 8 bits.
- GPUs de consumo: cabe en RTX 4090 y potencialmente en RTX 3090 con cuantización; en GPUs de 16 GB solo con cuantización agresiva y contexto limitado.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI si el soporte de la arquitectura gemma4_unified está disponible; llama.cpp/Ollama dependerían de la existencia de conversiones GGUF, no confirmadas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ITLL/gemma-4-12B-it | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Hugging Face (0 descargas) |
| google/gemma-4-12B (base) | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Hugging Face (oficial) |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face (oficial) |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen | Apache 2.0 | Hugging Face (oficial) |

No se dispone de datos de rendimiento comparativo del fine-tune frente al modelo base ni frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- No hay información publicada sobre el proceso de fine-tuning de ITLL: se desconoce qué datos se usaron, si hubo alineación adicional o si el ajuste degradó capacidades del modelo base.
- Riesgo de alucinación inherente a los modelos generativos; sin benchmarks del fine-tune no puede cuantificarse.
- Sesgos potenciales heredados del corpus de entrenamiento de Gemma 4, no documentados en la información disponible.
- La model card no detalla los idiomas efectivamente soportados tras el fine-tune; la cifra de 140 idiomas corresponde al modelo base.
- Aunque la licencia declarada es Apache 2.0, la model card enlaza a la licencia específica de Gemma 4 en ai.google.dev, que puede incluir términos de uso adicionales; conviene revisarla antes de un uso comercial.
- El modelo tiene cero descargas y cero likes, sin validación comunitaria ni informes de uso en producción.
- El soporte en herramientas de inferencia (vLLM, llama.cpp, Ollama) no está confirmado para la arquitectura gemma4_unified.
- El contexto de 256K requiere técnicas de gestión de memoria (p-RoPE, KV unificadas) y hardware con VRAM suficiente; en GPUs de consumo el contexto práctico será mucho menor.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/gemma-4-12B-it
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
