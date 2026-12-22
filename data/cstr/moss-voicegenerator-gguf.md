# cstr/MOSS-VoiceGenerator-GGUF

## Resumen

MOSS-VoiceGenerator es un modelo de síntesis de voz (text-to-speech) desarrollado por OpenMOSS-Team, distribuido originalmente en Hugging Face bajo licencia Apache-2.0. Esta ficha corresponde a la conversión a formato GGUF realizada por el usuario cstr, pensada para su uso con el motor CrispASR, que permite ejecutar el modelo en entornos ligeros y con cuantización de bajo bit.

El modelo cuenta con aproximadamente 2.114 millones de parámetros en sus pesos completos (según metadatos del Hub) y se distribuye en tres variantes GGUF: F16 (3,94 GB), Q8_0 (2,8 GB) y Q4_K (2,1 GB). La conversión mantiene las capas de embedding y las cabezas de audio en F16 para preservar la calidad de la salida, mientras que el backbone del transformer se cuantiza.

Su relevancia radica en que permite desplegar un generador de voz de calidad razonable en hardware de consumo, sin necesidad de GPUs de datacenter, gracias a la cuantización GGUF y a la integración con CrispASR.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer para TTS (text-to-speech), con backbone LLM y cabezas de audio dedicadas (`llm.embed`, `llm.lm_head`, `moss.audio_embed.*`, `moss.audio_head.*`) |
| Parámetros totales | 2.114.118.656 (~2,11 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F16, Q8_0, Q4_K |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base `OpenMOSS-Team/MOSS-VoiceGenerator` emplea una arquitectura de transformer con un backbone de tipo LLM (con capas `llm.embed` y `llm.lm_head`) y módulos específicos de audio (`moss.audio_embed.*`, `moss.audio_head.*`) que convierten representaciones textuales en representaciones de audio para la generación de voz. La conversión a GGUF conserva los 343 tensores del modelo original; las capas de embedding y las cabezas de audio se mantienen en F16 en todas las variantes cuantizadas para no degradar la calidad de la síntesis, mientras que el backbone se cuantiza a Q8_0 o Q4_K.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card de la conversión no incluye esos datos y no se ha proporcionado información adicional del modelo base.

## Capacidades

- Generación de voz (text-to-speech) a partir de texto de entrada.
- Producción de audio mediante cabezas de audio dedicadas integradas en la arquitectura.
- Ejecución en formato GGUF con cuantización Q8_0 y Q4_K para reducir requisitos de memoria.
- Compatibilidad con el motor CrispASR (según la model card de la conversión).
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües específicas.
- No se ha documentado modo de pensamiento (thinking), visión ni audio de entrada.

## Casos de uso

- Síntesis de voz para asistentes locales: el modelo puede integrarse en un asistente conversacional ejecutado en local para generar respuestas habladas, aprovechando la variante Q4_K (2,1 GB) para reducir el consumo de memoria.
- Generación de audiolibros y locuciones: permite convertir texto largo en audio narrado en un equipo de sobremesa, sin depender de servicios en la nube, gracias a la licencia Apache-2.0 que facilita el uso comercial.
- Accesibilidad: conversión de texto a voz para personas con discapacidad visual o dificultades de lectura, desplegando el modelo F16 (3,94 GB) en una GPU de consumo para maximizar la calidad.
- Prototipado de aplicaciones de voz: desarrolladores que necesitan un TTS local para pruebas de integración en pipelines de audio, usando Q8_0 como compromiso entre calidad y tamaño.
- Sistemas de megafonía o avisos automatizados: generación de mensajes hablados en entornos industriales o de transporte, donde la inferencia local y sin conexión es un requisito.
- Investigación en procesamiento de audio: uso del modelo como referencia para experimentos de TTS, comparación de cuantizaciones o evaluación de motores como CrispASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB para F16 (3,94 GB de pesos), 3,2-3,5 GB para Q8_0 (2,8 GB) y 2,5-2,8 GB para Q4_K (2,1 GB), considerando overhead de contexto y buffers.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para las tres variantes; A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: sí, en GPUs con 6 GB o más de VRAM (Q4_K y Q8_0) y en GPUs con 8 GB o más (F16).
- Opciones de despliegue: CrispASR (motor objetivo de esta conversión); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-VoiceGenerator (GGUF, cstr) | ~2,11 mil millones | No disponible | Apache-2.0 | GGUF (F16, Q8_0, Q4_K) | Hugging Face |
| OpenMOSS-Team/MOSS-VoiceGenerator | ~2,11 mil millones | No disponible | Apache-2.0 | Safetensors | Hugging Face |
| Alternativas TTS de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos TTS comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni de la conversión.
- Riesgo de alucinación en la síntesis de voz: no se han publicado evaluaciones de fidelidad o inteligibilidad en la información disponible.
- Limitaciones de idioma: la model card no especifica qué idiomas soporta el modelo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución, siempre que se mantenga el aviso de licencia y la atribución correspondiente.
- La conversión GGUF está pensada específicamente para CrispASR; su uso en otros motores (llama.cpp, Ollama, vLLM) no está documentado y puede no funcionar.
- Las capas de embedding y las cabezas de audio se mantienen en F16 incluso en las variantes cuantizadas, por lo que el ahorro de memoria es menor que en una cuantización completa.
- No hay información sobre la longitud de contexto ni sobre el rendimiento en producción (latencia, throughput).

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/MOSS-VoiceGenerator-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-VoiceGenerator
