# mrzenin/LFM3-Omni-Reasoning-Uncensored

## Resumen

LFM3-Omni-Reasoning-Uncensored es una variante de la serie LFM3-Omni de Liquid AI, publicada por el usuario mrzenin en Hugging Face. Se trata de un modelo omni-modal de extremo a extremo que comprende texto, imágenes, vídeo y audio, y que puede responder tanto en texto como en voz (speech-to-speech). La ficha original corresponde a LFM3-Omni-2B, el primer modelo omni-modal de la familia LFM3, con aproximadamente 2.2B de parámetros y diseñado para ejecutarse en dispositivos de borde (teléfonos, portátiles y hardware embebido).

El modelo integra en un único checkpoint lo que normalmente requeriría varios sistemas separados: un modelo ASR, un modelo visión-lenguaje, un LLM y un modelo TTS. La arquitectura combina un encoder de audio, un encoder de visión, conectores específicos por modalidad y el backbone LFM3-1.7B (Liquid Foundation Model), con una salida que alimenta tanto una cabeza de lenguaje para texto como un depthformer y un códec de audio (Liquid Audio Codec) para generar voz a 24 kHz.

La relevancia de esta variante concreta radica en que es una versión "uncensored" con modo de razonamiento, orientada a casos de uso donde se requiere menor filtrado en las respuestas. No obstante, la información pública disponible sobre esta variante es muy escasa (0 descargas, 0 likes, sin benchmarks publicados), por lo que muchos datos técnicos deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Omni-modal (encoder de audio + encoder de visión + conectores + backbone LFM3-1.7B + depthformer + Liquid Audio Codec) |
| Parametros totales | ~2.2B (según la model card de LFM3-Omni-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr (23 idiomas) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors (tamaño del repo: 4.5 GB) |

## Arquitectura y entrenamiento

La arquitectura de LFM3-Omni es un sistema omni-modal de extremo a extremo. Según el diagrama de arquitectura de la model card, una pregunta hablada pasa por el encoder de audio de LFM3 y su conector de audio; una imagen pasa por el encoder de visión y su conector de visión; y un prompt de texto pasa por el tokenizador y el embedding. Todo ello se introduce en el backbone LFM3-1.7B (Liquid Foundation Model). El flujo de salida de tokens de texto y audio alimenta la cabeza del modelo de lenguaje (LM head) para texto, y un depthformer junto con el Liquid Audio Codec para generar voz a 24 kHz.

El modelo está diseñado para uso en dispositivo (on-device), de modo que un único modelo sustituye a un modelo ASR, un modelo visión-lenguaje, un LLM y un modelo TTS. La model card menciona que la familia LFM3 incluye modelos base, de texto, visión, audio, omni y de decisión. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La variante concreta "Reasoning-Uncensored" sugiere un ajuste orientado a razonamiento y a reducir el filtrado de respuestas, pero no se detallan los procedimientos de entrenamiento empleados.

## Capacidades

- Comprensión de texto, imágenes, vídeo y audio en un único modelo de extremo a extremo.
- Generación de respuestas en texto y en voz (speech-to-speech) a 24 kHz mediante el Liquid Audio Codec.
- Procesamiento conjunto de vídeo con sonido: el modelo "ve y escucha" simultáneamente, lo que permite responder preguntas que requieren ambas modalidades.
- Transcripción y traducción de voz.
- Conversación por voz (chat out loud) y preguntas sobre una foto mediante voz.
- Soporte multilingüe en 23 idiomas (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr).
- Modo de razonamiento (según el nombre de la variante "Reasoning").
- Capacidad "any-to-any" (pipeline_tag: any-to-any).
- No se especifica en la información disponible soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Asistente de voz en dispositivo: el modelo puede gestionar conversaciones habladas de extremo a extremo (entrada de audio, salida de voz) en teléfonos o portátiles, sustituyendo la combinación separada de ASR + LLM + TTS por un único modelo de ~2.2B parámetros.
- Accesibilidad para personas con discapacidad visual: un usuario puede hacer una foto o grabar un vídeo y preguntar por voz sobre su contenido; el modelo responde en voz, lo que resulta adecuado por su capacidad de visión y speech-to-speech.
- Transcripción y traducción de reuniones o notas de voz: el modelo puede transcribir audio y traducirlo entre los 23 idiomas soportados, integrándose en flujos de trabajo de documentación.
- Análisis de vídeo con audio: para vídeos con sonido, el modelo puede responder preguntas que requieren comprender tanto la imagen como la banda sonora (por ejemplo, identificar quién habla y qué se muestra en pantalla), gracias a su procesamiento conjunto de vídeo y audio.
- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con entrada de texto, imagen o voz, aunque la longitud de contexto no está documentada y debe verificarse antes de producción.
- Asistentes de borde para robótica o IoT: al estar diseñado para hardware de borde, puede desplegarse en dispositivos con recursos limitados para tareas de percepción y diálogo local sin depender de la nube.
- Generación de descripciones de imágenes y vídeos para catalogación de contenido: el modelo puede describir imágenes o vídeos en texto, útil en pipelines de indexación de medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, un modelo de ~2.2B parámetros en precisión completa (FP16/BF16) requeriría aproximadamente 4.4-5 GB de VRAM solo para los pesos, más memoria para activaciones y el códec de audio; el tamaño del repo es de 4.5 GB.
- GPU recomendadas: no disponible. Por el tamaño del modelo, es plausible que funcione en GPUs de consumo, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado en la información disponible; el diseño está orientado a dispositivos de borde (teléfonos, portátiles), lo que sugiere que puede ejecutarse en hardware de consumo, pero no se detallan requisitos.
- Opciones de despliegue: la librería indicada es transformers (custom_code). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La model card menciona que la familia LFM3 incluye modelos base, de texto, visión, audio, omni y decisión, y que LFM3-Omni-2B es el primer modelo omni-modal de la familia, pero no se ofrecen comparativas numéricas con alternativas de otros fabricantes.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM3-Omni-Reasoning-Uncensored (esta ficha) | ~2.2B | no disponible | lfm1.0 | Omni-modal, 23 idiomas, any-to-any |
| LFM3-Omni-2B (original de Liquid AI) | ~2.2B | no disponible | lfm1.0 | Modelo base omni-modal de la familia LFM3 |
| Otras alternativas omni-modales | no disponible | no disponible | no disponible | No se proporcionan datos comparativos |

## Limitaciones y advertencias

- La variante es "Uncensored": implica un filtrado reducido de respuestas, lo que puede aumentar el riesgo de generar contenido inapropiado, sesgado o dañino en producción.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad ni tasas de alucinación.
- Longitud de contexto no documentada: no se puede planificar el uso en conversaciones multi-turno largas sin verificar este dato.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: la licencia es lfm1.0 (license: other), por lo que el uso comercial está sujeto a los términos de dicha licencia, que no se detallan en la información disponible; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- El modelo requiere custom_code en transformers, lo que puede complicar el despliegue y la compatibilidad con herramientas estándar.
- Publicación con 0 descargas y 0 likes: no hay evidencia de validación comunitaria ni de mantenimiento.
- No se especifican requisitos de hardware ni opciones de cuantización, lo que dificulta la planificación de despliegue.
- La información sobre entrenamiento (datos, RLHF/DPO) no está disponible, lo que limita la evaluación de su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mrzenin/LFM3-Omni-Reasoning-Uncensored
- Modelo original LFM3-Omni-2B (referencia): https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Colección LFM3: https://huggingface.co/collections/LiquidAI/lfm3
- Blog de lanzamiento LFM3: https://www.liquid.ai/blog/lfm3
- Documentación LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/talk
- Consola API: https://console.liquid.ai/dashboard
- Artículo arXiv referenciado en tags: arxiv:2612.00514 (no verificado en la información disponible)
