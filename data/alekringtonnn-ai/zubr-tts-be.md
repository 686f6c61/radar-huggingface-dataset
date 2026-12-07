# alekringtonnn-ai/zubr-tts-be

## Resumen

Zubr TTS BE es un modelo de síntesis de voz (text-to-speech) especializado en bielorruso, desarrollado por alekringtonnn-ai y publicado bajo licencia Apache 2.0. Su función es convertir texto escrito en audio con una voz masculina natural, y forma parte de la familia Zubr de modelos centrados en esta lengua. El modelo parte de k2-fsa/OmniVoice, una arquitectura de generación de habla construida sobre el backbone lingüístico Qwen3-0.6B, y ha sido afinado específicamente para bielorruso.

La relevancia del modelo radica en su compacidad: con unos 612 millones de parámetros y un único archivo de pesos de aproximadamente 2,45 GB en fp32, puede ejecutarse en hardware de consumo, incluidos portátiles, lo que facilita el despliegue local de TTS para una lengua con pocos recursos tecnológicos como el bielorruso. La distribución en un solo `model.safetensors` simplifica la integración.

Se trata de un modelo de síntesis, no de reconocimiento de voz ni de chat: el autor lo desaconseja explícitamente para ASR o generación de texto conversacional. Su interés principal es servir como base para aplicaciones de accesibilidad, doblaje o lectura automática en bielorruso sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje de habla basado en Qwen3-0.6B (OmniVoice) |
| Parametros totales | 612.577.288 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | Bielorruso (be) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un único archivo, ~2,45 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura OmniVoice de k2-fsa, que adapta el backbone de lenguaje Qwen3-0.6B a la generación de habla. Se carga como un modelo de Hugging Face (`AutoModelForCausalLM` + `AutoTokenizer`) y se invoca mediante una plantilla de chat (`chat_template.jinja`) que formatea el texto de entrada para producir audio. El repositorio incluye un archivo de configuración de entrenamiento (`train_config.json`) y artefactos de entrenamiento (estado del optimizador de ~4,9 GB, scheduler y estados aleatorios), lo que indica un proceso de fine-tuning supervisado sobre el modelo base OmniVoice.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de la propia adaptación de OmniVoice al bielorruso. La model card menciona una voz masculina como configuración principal, aunque incluye un ejemplo de audio con voz femenina.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en bielorruso.
- Voz masculina natural como configuración principal.
- Ejecución sobre el backbone Qwen3-0.6B mediante plantilla de chat.
- Distribución en un único archivo de pesos para inferencia.
- No soporta tool calling ni function calling (no es un modelo conversacional).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada al bielorruso.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: convertir artículos o documentos en bielorruso a audio con una voz masculina, ejecutando el modelo localmente en un portátil sin depender de servicios externos.
- Lectura automática de noticias o blogs: integrar el modelo en un pipeline que genere versiones en audio de contenidos web en bielorruso, aprovechando su compacidad para desplegarlo en servidores modestos.
- Doblaje y locución de bajo coste: generar pistas de voz para vídeos divulgativos o material educativo en bielorruso donde no se dispone de presupuesto para locutores profesionales.
- Audiolibros y contenido educativo: sintetizar capítulos de texto a audio para plataformas de aprendizaje de la lengua bielorrusa, con la ventaja de que el modelo cabe en hardware de consumo.
- Sistemas de megafonía y avisos automatizados: producir anuncios hablados en bielorruso para estaciones, aeropuertos o edificios públicos, con inferencia local y sin latencia de red.
- Prototipado de asistentes de voz en bielorruso: usar el modelo como componente TTS en un asistente de voz junto a un ASR (por ejemplo, zubr-whisper) para construir un pipeline completo de voz a voz en esa lengua.
- Investigación en lenguas de bajos recursos: servir como punto de partida para experimentos de fine-tuning y evaluación de TTS en bielorruso, dado su tamaño reducido y su licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en fp32 para los pesos; con cuantización (no documentada) podría reducirse, pero no hay datos oficiales.
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. También funciona en CPU, aunque más lento.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM, e incluso en portátiles.
- Opciones de despliegue: carga mediante `transformers` (AutoModelForCausalLM + AutoTokenizer); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zubr-tts-be | 612,6 M | No disponible | Bielorruso | Apache 2.0 | Hugging Face |
| k2-fsa/OmniVoice (base) | ~0,6 B (Qwen3-0.6B) | No disponible | Multilingüe (según base) | No disponible | Hugging Face |
| zubr-whisper (mismo autor) | No disponible | No disponible | Bielorruso (ASR) | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo sintetiza voz; no realiza reconocimiento de voz ni generación de texto conversacional.
- Está limitado al bielorruso; no se documenta soporte para otras lenguas.
- Voz principal masculina; el ejemplo de voz femenina incluido no implica que el modelo genere múltiples voces de forma controlada.
- Riesgo de alucinación o artefactos en la pronunciación de palabras poco frecuentes o nombres propios, aunque no se documenta explícitamente.
- No se especifican sesgos conocidos ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad o idoneidad en producción.
- El repositorio incluye artefactos de entrenamiento (optimizer.bin de ~4,9 GB) que no deben descargarse para inferencia.
- No hay información sobre latencia, throughput ni cuantizaciones soportadas, lo que dificulta planificar despliegues a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alekringtonnn-ai/zubr-tts-be
- Modelo base OmniVoice: https://huggingface.co/k2-fsa/OmniVoice
- Modelo ASR relacionado (zubr-whisper): https://huggingface.co/alekringtonnn-ai/zubr-whisper
- Modelo conversacional de la familia (zubr-mini-1.9-3b): https://huggingface.co/alekringtonnn-ai/zubr-mini-1.9-3b
- Ejemplo de voz masculina: https://huggingface.co/alekringtonnn-ai/zubr-tts-be/blob/main/primer1.mp3
- Ejemplo de voz femenina: https://huggingface.co/alekringtonnn-ai/zubr-tts-be/blob/main/primer2.mp3
