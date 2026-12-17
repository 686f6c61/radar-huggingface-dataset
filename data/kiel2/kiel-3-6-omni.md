# kiel2/kiel-3.6-Omni

## Resumen

kiel-3.6-Omni es un modelo multimodal unificado desarrollado por KielTech, construido sobre Janus-Pro-7B mediante la fusión de pesos afinados. Combina en un único checkpoint de aproximadamente 7.420 millones de parámetros la comprensión de texto, visión, generación de imágenes y un pipeline de voz/audio, además de soporte específico para robótica y flujos de trabajo con ROS 2 Humble (workspace `kiel_ws`, nodo `head_controller_node`).

El modelo resuelve el problema de disponer de un único artefacto que cubra razonamiento textual, análisis de imágenes, síntesis de imágenes autoregresiva mediante tokens visuales discretos y transcripción/síntesis de voz, evitando orquestar varios modelos especializados. Es relevante porque integra en un mismo checkpoint tareas que habitualmente requieren modelos separados (VLM, difusión, ASR y TTS) y añade utilidades de dominio robótico con licencia MIT.

El repositorio incluye un módulo Python de runtime (`kiel_3_6_omni.py`) con funciones auxiliares para decodificación de tokens, generación de texto, generación de imágenes con classifier-free guidance y síntesis WAV. El checkpoint se distribuye en un único `model.safetensors` en `float16` de 14,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal unificada basada en Janus-Pro-7B (transformer causal multimodal con tokenizador visual discreto) |
| Parametros totales | 7.420.434.059 (~7,42 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en float16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float16, 14,8 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Janus-Pro-7B, una arquitectura multimodal que desacopla la comprensión visual y la generación de imágenes mediante representaciones separadas: por un lado codifica imágenes para comprensión y, por otro, utiliza tokens visuales discretos para la generación autoregresiva de imágenes. El checkpoint publicado es el resultado de la fusión de pesos afinados ("merged fine-tuned weights"), según indica la model card.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. La model card menciona utilidades técnicas concretas: recuperación de límites de palabra mediante `decode_omni_tokens`, generación de imágenes con classifier-free guidance (`cfg_weight`) y un pipeline de voz que empareja transcripción speech-to-text (`transcribe_audio_if_needed`) con síntesis text-to-speech a WAV (`speak_reply_to_wav`, `voice_chat_kiel_3_6`).

## Capacidades

- Generación de texto y razonamiento general, incluyendo explicaciones técnicas y preguntas y respuestas cotidianas.
- Comprensión de imágenes junto a prompts de texto mediante marcador `<image_placeholder>`, orientada a inspección de escenas, revisión de UI, documentos o hardware.
- Generación de imágenes autoregresiva a partir de prompts de texto con tokens visuales discretos y classifier-free guidance.
- Pipeline de audio/voz: transcripción de audio a texto y síntesis de respuesta en WAV.
- Soporte de dominio robótico y ROS 2 Humble: diagnóstico de nodos y flujos de trabajo en `kiel_ws` y `head_controller_node`.
- Utilidades de desarrollo de software y aplicaciones dentro del razonamiento textual.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Inspección visual de hardware robótico: el modelo analiza imágenes de componentes o montajes junto a un prompt de texto para revisar estado, cableado o configuración, aprovechando la comprensión visual integrada en el mismo checkpoint.
- Diagnóstico de ROS 2 Humble: consultas en lenguaje natural sobre el estado de nodos en `kiel_ws` o `head_controller_node`, con respuestas técnicas generadas por el mismo modelo que procesa el contexto textual.
- Generación de imágenes para documentación técnica: creación de renders o ilustraciones de producto a partir de descripciones textuales mediante `generate_omni_image` con `cfg_weight` y semilla fija para reproducibilidad.
- Asistente de voz para operadores: conversaciones habladas mediante `voice_chat_kiel_3_6`, que transcribe la entrada de audio y sintetiza la respuesta en WAV, útil en entornos donde no se puede usar teclado.
- Revisión de interfaces y documentos: análisis de capturas de UI o documentación escaneada junto a preguntas concretas, apoyándose en el marcador de imagen y el razonamiento textual.
- Desarrollo de aplicaciones y scripts: generación y explicación de código y flujos de software dentro del razonamiento textual del modelo, con la ventaja de no requerir un segundo modelo para tareas de texto.
- Prototipado multimodal en un solo artefacto: equipos que necesitan texto, visión, imagen y voz en un único despliegue pueden usar el checkpoint consolidado y el módulo `kiel_3_6_omni.py` sin orquestar varios modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 15 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda disponer de 16-24 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en servidor; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) son las opciones realistas para float16.
- No cabe en GPUs consumer de 8-12 GB en float16 sin cuantización; la model card no documenta versiones cuantizadas (GGUF, AWQ, GPTQ), por lo que habría que cuantizar manualmente.
- Opciones de despliegue: carga directa con `transformers` y `trust_remote_code=True` según el ejemplo de la model card; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiel-3.6-Omni | ~7,42 B | no disponible | Texto, visión, generación de imagen, audio | MIT | Hugging Face (kiel2/kiel-3.6-Omni) |
| Janus-Pro-7B (base) | ~7 B | no disponible | Texto, visión, generación de imagen | MIT (según el proyecto Janus) | Hugging Face (deepseek-ai) |
| Qwen2.5-VL-7B | ~7 B | 128K (según versión) | Texto, visión | Apache 2.0 (según versión) | Hugging Face |
| Llama 3.2 Vision 11B | ~11 B | 128K | Texto, visión | Licencia Llama | Hugging Face |

Nota: los datos de los modelos comparables provienen de conocimiento general y no de la información proporcionada en esta búsqueda; verifíquense antes de usarlos en producción. kiel-3.6-Omni se diferencia de Janus-Pro-7B por añadir pipeline de audio/voz y utilidades de robótica ROS 2, a costa de un mayor tamaño de checkpoint consolidado.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al ser un modelo afinado sobre Janus-Pro-7B, hereda los sesgos del modelo base y de los datos de ajuste, no auditados en la model card.
- Riesgo de alucinación en razonamiento textual, diagnóstico de ROS 2 y descripción de imágenes; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con conversaciones o documentos largos.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe fuera del inglés.
- La licencia MIT permite uso comercial, pero el modelo depende de Janus-Pro-7B y de código con `trust_remote_code=True`, por lo que conviene revisar las licencias y el código remoto antes de producción.
- El pipeline de voz depende de `pyttsx3` y `gTTS` como dependencias opcionales; `gTTS` requiere conexión a red, lo que puede ser un caveat en entornos aislados.
- El checkpoint se publica solo en float16 sin cuantizaciones oficiales, lo que limita el despliegue en GPUs consumer de gama media.
- El modelo tiene muy poca tracción en el Hub (125 descargas, 0 likes en el momento de la consulta), por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/kiel-3.6-Omni
- Repositorio Janus (modelo base): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Demo o espacio: no disponible en la información proporcionada
