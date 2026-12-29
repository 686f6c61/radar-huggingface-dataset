# ggufvault/Qwen3-TTS-12Hz-1.7B-Base-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-GGUF es un repositorio de cuantizaciones en formato GGUF generadas por el usuario ggufvault a partir del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base, publicado originalmente por el equipo Qwen (Alibaba). El modelo original es un sistema de síntesis de voz (text-to-speech) de 1,7B de parámetros con una frecuencia de muestreo de tokenización acústica de 12 Hz, orientado a la generación de audio hablado a partir de texto con control de contenido.

Aunque la ficha del Hub declara `pipeline_tag: text-generation` y la arquitectura `Qwen3TTSForConditionalGeneration`, se trata de un modelo de TTS y no de un modelo de lenguaje generativo al uso. Esta cuantización empaqueta los pesos en GGUF estáticos (Q8_0 y Q6_K) mediante llama.cpp para ejecución local en Ollama, LM Studio, Jan, Open WebUI y llama.cpp, con licencia Apache 2.0.

Su relevancia radica en que permite desplegar un modelo TTS de 1,7B en hardware de consumo sin GPU dedicada de gran tamaño, reduciendo el repositorio a 3,4 GB y facilitando la integración en aplicaciones locales de síntesis de voz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (`qwen3_tts`) |
| Parámetros totales | 1.733.157.888 (1,73B; la model card indica 1,93B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K (y la model card cita Q5_K_M y Q4_K_M como método de conversión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantización estática K-Quant) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `Qwen3TTSForConditionalGeneration`, orientada a síntesis de voz con tokenización acústica a 12 Hz. La variante 12Hz-1.7B-Base es la de mayor calidad de la familia Qwen3-TTS en los benchmarks publicados por Qwen. La cuantización es estática K-Quant generada con llama.cpp.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card del repositorio copia únicamente las figuras de benchmarks del modelo original. Los parámetros de muestreo por defecto del modelo base son `temperature=0.9`, `top_p=1.0`, `top_k=50`, `repetition_penalty=1.05`. El formato de prompt es ChatML con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con tokenización acústica de 12 Hz.
- Control de consistencia de contenido evaluado en SEED test-zh y test-en.
- Formato de prompt ChatML compatible con el ecosistema transformers y llama.cpp.
- Soporte de plantilla de tool calling en el formato ChatML (definida en la model card del repositorio).
- Ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

## Casos de uso

- Narración de contenidos en local: generar audio de locución a partir de artículos o guiones sin enviar texto a servicios en la nube, usando los GGUF Q6_K o Q8_0 en un portátil o estación de trabajo.
- Sistemas de accesibilidad: convertir texto en voz en aplicaciones de lectura para personas con discapacidad visual, ejecutando el modelo íntegramente en el dispositivo.
- Asistentes de voz offline: integrar el modelo en pipelines de agentes locales con llama.cpp u Ollama para producir respuestas habladas sin conexión externa.
- Prototipado de interfaces conversacionales: generar muestras de audio de prueba en fase de diseño de productos de voz, con cuantización Q4_K_M/Q5_K_M para máxima velocidad.
- Automatización de locución de contenido en GGUF: producir narraciones de vídeos o pódcasts de forma reproducible y determinista con los parámetros de muestreo por defecto.
- Aplicaciones embebidas de lectura: integrar el modelo en escritorios Linux con LM Studio o Jan como backend de TTS local para aplicaciones de lectura de correo, noticias o documentos.

## Benchmarks y rendimiento

La model card del repositorio reproduce las métricas de consistencia de contenido (SEED, test-zh y test-en) del modelo base original Qwen3-TTS-12Hz-1.7B-Base frente a sistemas de TTS comparables. Valores más bajos son mejores.

| Modelo | SEED test-zh | SEED test-en |
|---|---|---|
| Seed-TTS | 1.12 | 2.25 |
| MaskGCT | 2.27 | 2.62 |
| E2 TTS | 1.97 | 2.19 |
| F5-TTS | 1.56 | 1.83 |
| Spark TTS | 1.20 | 1.98 |
| Llasa-8B | 1.59 | 2.97 |
| KALL-E | 0.96 | 1.94 |
| FireRedTTS 2 | 1.14 | 1.95 |
| CosyVoice 3 | 0.71 | 1.45 |
| MiniMax-Speech | 0.83 | 1.65 |
| Qwen3-TTS-25Hz-0.6B-Base | 1.18 | 1.64 |
| Qwen3-TTS-25Hz-1.7B-Base | 1.10 | 1.49 |
| Qwen3-TTS-12Hz-0.6B-Base | 0.92 | 1.32 |
| Qwen3-TTS-12Hz-1.7B-Base | 0.77 | 1.24 |

No se publican métricas específicas de la versión cuantizada GGUF en el repositorio.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB en Q8_0 (1,73B × 1 byte/parámetro) y unos 1,5 GB en Q6_K, más memoria para el runtime de audio y buffers.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; en CPU es viable gracias a llama.cpp, aunque el rendimiento será menor.
- Cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090, así como en Apple Silicon con Metal.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño total del repositorio: 3,4 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base-GGUF (esta) | 1,73B | GGUF (Q8_0, Q6_K) | Apache 2.0 | Cuantización comunitaria para local |
| Qwen3-TTS-12Hz-1.7B-Base (original) | 1,73B | safetensors (presumible) | Apache 2.0 | Modelo base oficial de Qwen |
| Qwen3-TTS-12Hz-0.6B-Base | 0,6B (aprox.) | no disponible | no disponible | Menor tamaño, SEED 0.92 / 1.32 |
| CosyVoice 3 | no disponible | no disponible | no disponible | SEED 0.71 / 1.45 |
| F5-TTS | no disponible | no disponible | no disponible | SEED 1.56 / 1.83 |

## Limitaciones y advertencias

- A pesar de la etiqueta `text-generation`, se trata de un modelo TTS: no debe utilizarse para generación de texto convencional.
- La model card no indica los idiomas soportados ni la longitud máxima de entrada; conviene verificarlo antes de producción.
- Los benchmarks reproducidos corresponden al modelo original sin cuantizar; la cuantización puede degradar la calidad acústica, especialmente en Q6_K y cuantizaciones menores.
- Existe riesgo de artefactos o pérdida de inteligibilidad con entradas fuera del dominio de entrenamiento.
- El repositorio es una cuantización comunitaria (ggufvault) con 0 descargas y 0 likes en el momento de la ficha; no cuenta con soporte oficial de Qwen.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base original.
- Es necesario validar la calidad del audio generado en cada cuantización antes de desplegarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Organización ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
