# LiquidAI/LFM3-Omni-2B

## Resumen

LFM3-Omni-2B es el primer modelo ómnimodal de la familia LFM3 desarrollado por Liquid AI. Se trata de un modelo end-to-end único que comprende texto, imágenes, vídeo y audio, y produce respuestas tanto en texto como en voz sintetizada a 24 kHz. Su propuesta central es sustituir en un solo checkpoint la combinación habitual de modelo ASR, modelo visión-lenguaje, LLM y modelo TTS, reduciendo así la complejidad de los pipelines multimodales en producción.

Con 2.166.928.384 parámetros (aproximadamente 2,2B) y un tamaño de repositorio de 4,5 GB, el modelo está diseñado explícitamente para ejecución en dispositivo (on-device): teléfonos, portátiles y hardware de borde. Internamente combina el modelo de lenguaje LFM3-1.7B con un codificador de audio, un codificador de visión, un codificador de códec de audio y un depthformer que genera los tokens de habla.

Es relevante ahora porque consolida en un único modelo de tamaño contenido capacidades que tradicionalmente requerían varios modelos especializados y orquestación externa, e incorpora soporte de 24 idiomas, incluido el castellano. La licencia es LFM1.0 (lfm1.0), lo que condiciona su uso comercial y conviene revisar antes de desplegarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ómnimodal end-to-end: LFM3-1.7B (modelo de lenguaje base) + codificador de audio + codificador de visión + conectores + depthformer + Liquid Audio Codec |
| Parámetros totales | 2.166.928.384 (~2,2B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr (24 idiomas) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

La arquitectura es un ensamblaje multimodal end-to-end. Una pregunta hablada pasa por el codificador de audio LFM3 y un conector de audio; una imagen pasa por el codificador de visión LFM3 y un conector de visión; y un prompt de texto pasa por el tokenizador y el módulo de embeddings. Todas las modalidades convergen en el modelo de lenguaje LFM3-1.7B (Liquid Foundation Model). El flujo de salida de tokens de texto y audio alimenta, por un lado, la cabeza del modelo de lenguaje para texto y, por otro, un depthformer junto con el Liquid Audio Codec para generar habla a 24 kHz. El modelo está marcado con `custom_code` en transformers, lo que implica que requiere código propio del autor para cargarse.

El checkpoint es un modelo ómnimodal post-entrenado. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles de alineación (RLHF/DPO). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La innovación destacable es la integración de ASR, visión-lenguaje, LLM y TTS en un único modelo de 2,2B orientado a hardware de borde.

## Capacidades

- Comprensión de texto, imágenes, vídeo y audio en un mismo modelo.
- Generación de respuestas en texto y en habla sintetizada (speech-to-speech) a 24 kHz.
- Procesamiento conjunto de vídeo con sonido: el modelo ve y escucha simultáneamente para responder preguntas que requieren ambas modalidades.
- Transcripción de voz (ASR) y traducción de habla.
- Conversación por voz: preguntar sobre una foto hablando, chatear en voz alta.
- Soporte multilingüe en 24 idiomas, incluido el castellano.
- Capacidad de sustituir pipelines de ASR + VLM + LLM + TTS por un único modelo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio de entrada adicional o visión especial: no disponible en la información proporcionada.

## Casos de uso

- Asistente de voz en dispositivo: el modelo recibe audio del micrófono y responde con habla a 24 kHz, lo que permite construir asistentes conversacionales que funcionan en teléfonos y portátiles sin depender de la nube.
- Descripción y accesibilidad de imágenes: el usuario dicta una pregunta por voz sobre una foto y el modelo responde en texto o voz, útil para aplicaciones de accesibilidad para personas con discapacidad visual.
- Análisis de vídeo con audio: al ver y escuchar el vídeo a la vez, el modelo puede responder preguntas que combinan lo visual y lo sonoro (por ejemplo, qué se dice mientras ocurre una acción en pantalla), adecuado para herramientas de análisis de contenido.
- Transcripción y traducción de reuniones: el modelo transcribe habla y traduce entre los 24 idiomas soportados, lo que permite generar actas o subtítulos multilingües en local.
- Atención al cliente por voz: al integrar ASR, LLM y TTS en un solo checkpoint, se simplifica el despliegue de agentes telefónicos o de chat por voz con menor latencia de orquestación.
- Interfaces conversacionales en hardware de borde: por su tamaño de 2,2B, encaja en dispositivos con recursos limitados (wearables, electrodomésticos, kioscos) donde no cabe un stack multimodal completo.
- Traducción de voz a voz: el modelo puede recibir habla en un idioma y responder en otro, útil en aplicaciones de viaje o atención presencial multilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia de orden de magnitud, un modelo de 2,2B en safetensors ocupa aproximadamente 4,5 GB en el repositorio; las necesidades reales dependen de la cuantización y de los codificadores adicionales.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? El modelo está diseñado para hardware de borde (teléfonos, portátiles), por lo que en principio está pensado para entornos con recursos limitados, aunque no se detallan requisitos concretos.
- Opciones de despliegue: transformers (librería indicada, con `custom_code`). Otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones completas de modelos alternativos comparables de la misma categoría (ómnimodal de ~2B orientado a borde). Por tanto, la comparativa cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B | ~2,2B | no disponible | texto, imagen, vídeo, audio (entrada); texto y habla (salida) | lfm1.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; cabe esperar los sesgos derivados de los datos de entrenamiento, no detallados.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir respuestas incorrectas, especialmente en tareas de percepción (audio, vídeo) donde los errores de transcripción o interpretación pueden propagarse.
- Limitaciones de contexto: la longitud de contexto no está publicada, lo que impide planificar conversaciones o documentos largos con garantías.
- Limitaciones de idioma: aunque soporta 24 idiomas, no se especifica el nivel de calidad por idioma; el castellano figura entre los soportados, pero sin métricas.
- Restricciones de licencia: la licencia es lfm1.0 (license: other); es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial, ya que puede imponer condiciones específicas.
- Requiere `custom_code` en transformers, lo que añade dependencia de código del autor y complica la portabilidad a otros runtimes.
- No se documentan detalles de cuantización ni de despliegue en servidores de inferencia de alto rendimiento, lo que limita la planificación de producción a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Blog de la familia LFM3: https://www.liquid.ai/blog/lfm3
- Documentación: https://docs.liquid.ai/lfm/getting-started/welcome
- Consola / API: https://console.liquid.ai/dashboard
- Playground (talk): https://playground.liquid.ai/talk
- Colección LFM3 en Hugging Face: https://huggingface.co/collections/LiquidAI/lfm3
- Repositorio del modelo base de la familia (referencia): https://huggingface.co/LiquidAI/LFM3-1.7B
- Paper (arXiv, según tags): arXiv:2612.00514
