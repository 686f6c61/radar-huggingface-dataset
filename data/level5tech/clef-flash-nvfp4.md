# Level5Tech/clef-flash-NVFP4

## Resumen

clef-flash-NVFP4 es una compilación cuantizada en NVFP4 (W4A4) del modelo Cloudflare/clef-flash, un modelo de decisión multimodal de aproximadamente 9.400 millones de parámetros. La cuantización ha sido realizada por Level5Tech (Aleks Blagojevich y Trevor Sunderland) con la herramienta llm-compressor y está optimizada para su despliegue en vLLM. No se trata de un lanzamiento oficial de Cloudflare, sino de un artefacto experimental producido en el contexto del artículo "The Noise Floor of a Quantization Comparison".

El modelo base pertenece a la familia Qwen3.5 (tag `qwen3_5` en Hugging Face) y adopta una pipeline image-text-to-text, es decir, acepta entradas de imagen y texto y genera respuestas conversacionales. La compilación mantiene en BF16 componentes sensibles a la precisión: la cabeza de esquema conjunta, la torre de visión, las capas de normalización y las proyecciones de compuerta del mecanismo Gated DeltaNet. El resto de pesos se almacenan en formato NVFP4 de 4 bits.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible para estudiar cómo afecta la cuantización agresiva (4 bits en pesos y activaciones) al comportamiento de un modelo de decisión multimodal, comparándolo con alternativas de 8 bits. El repositorio ocupa 9,1 GB y la licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención híbrida (incluye Gated DeltaNet), familia Qwen3.5 |
| Parametros totales | 9.409.813.744 (~9,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (4 bits pesos y activaciones); componentes en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash es un transformer multimodal de tipo image-text-to-text con 9.400 millones de parámetros. La model card de esta compilación menciona explícitamente que el modelo incorpora un mecanismo Gated DeltaNet con proyecciones de compuerta, una torre de visión y una "joint schema head" (cabeza de esquema conjunta), lo que sugiere una arquitectura híbrida que combina atención con componentes de estado recurrente/lineal para procesar secuencias largas.

La compilación NVFP4 se ha generado con llm-compressor aplicando cuantización de 4 bits tanto en pesos como en activaciones (W4A4). Para preservar la calidad, se dejan en BF16 la cabeza de esquema conjunta, la torre de visión, las capas de normalización y las proyecciones de compuerta del Gated DeltaNet. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. Tampoco se detalla si la compilación empleó calibración específica más allá de las recetas publicadas en el repositorio.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imágenes combinadas con texto (image-text-to-text), incluyendo la torre de visión en BF16.
- Razonamiento de decisión: el modelo se etiqueta como `decision-model`, orientado a tareas de clasificación o elección estructurada.
- Salida estructurada mediante la cabeza de esquema conjunta.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de cuantización en producción: usar esta compilación como referencia para medir la degradación de un modelo multimodal de 9B al pasar de BF16 a NVFP4, comparando con las compilaciones de 8 bits del mismo autor.
- Clasificación multimodal de documentos: procesar imágenes de formularios o capturas junto con texto para emitir decisiones estructuradas gracias a la cabeza de esquema conjunta.
- Servicio conversacional con imagen: desplegar un asistente que reciba capturas de pantalla y responda preguntas sobre su contenido, aprovechando la torre de visión preservada en BF16.
- Despliegue de bajo coste en vLLM: servir el modelo en una sola GPU con 9,1 GB de pesos, reduciendo los requisitos de VRAM frente a la versión BF16.
- Investigación en robustez de cuantización: reproducir los experimentos del artículo sobre deriva de motor, reinicio, batch y kernel comparando esta build con las demás del mismo autor.
- Prototipado de pipelines de decisión automatizada: integrar el modelo en flujos que requieran elegir entre opciones predefinidas a partir de entradas mixtas de texto e imagen.
- Validación de recetas de cuantización: reutilizar las recetas publicadas en el repositorio para generar builds NVFP4 de otros modelos de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las mediciones del artículo y al repositorio de GitHub del autor, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni de tareas multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,1 GB solo para los pesos; con overhead de activaciones y caché KV se recomienda al menos 16 GB.
- GPU recomendadas: NVIDIA H100, A100 o L40S para despliegue en vLLM con NVFP4; las GPU con soporte nativo de FP4 (Blackwell, serie RTX 50) son las más adecuadas.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, RTX 4090, RTX 5080). En GPUs sin soporte NVFP4 el rendimiento puede degradarse al emularse el formato.
- Opciones de despliegue: vLLM (objetivo principal de la compilación), transformers con compressed-tensors. llama.cpp y Ollama no están indicados en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada; el artículo del autor mide deriva de rendimiento entre motores y configuraciones de batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-flash-NVFP4 (este) | ~9,4 B | no disponible | NVFP4 W4A4 | Apache-2.0 | Hugging Face |
| Cloudflare/clef-flash (base) | ~9,4 B | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Otras builds de Level5Tech (8-bit) | ~9,4 B | no disponible | 8 bits | Apache-2.0 | Hugging Face (colección del autor) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Cloudflare; los pesos han sido modificados por cuantización, según el NOTICE incluido.
- La cuantización W4A4 puede introducir degradación en tareas sensibles a la precisión numérica; el artículo del autor cuantifica esta deriva pero no se ofrecen cifras en la model card.
- Componentes críticos (torre de visión, normalizaciones, proyecciones de compuerta y cabeza de esquema) se mantienen en BF16, lo que limita la reducción de memoria a esas capas.
- El soporte NVFP4 depende del hardware y del motor; en GPUs sin FP4 nativo el rendimiento puede no ser representativo.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos específicos de alucinación.
- Aunque la licencia es Apache-2.0, conviene revisar el LICENSE y el NOTICE del repositorio antes de uso comercial.
- El modelo tiene pocas descargas (143) y ningún like, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Level5Tech/clef-flash-NVFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Paper: https://arxiv.org/abs/2611.15671
- Repositorio de mediciones y recetas: https://github.com/Level5Tech/clef-quant-bench
- Colección con las seis builds: https://huggingface.co/collections/Level5Tech/the-noise-floor-of-a-quantization-comparison-6afd62e8288cc5e14becefaf
- Release archivada (Zenodo): https://doi.org/10.5281/zenodo.24184497
