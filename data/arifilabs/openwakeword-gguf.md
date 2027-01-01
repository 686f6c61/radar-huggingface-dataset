# ArifiLabs/openWakeWord-GGUF

## Resumen
openWakeWord-GGUF es una conversión a formato GGUF de la pipeline openWakeWord de David Scripka, empaquetada por ArifiLabs para su ejecución en `llama-voice.cpp`. Agrupa las tres etapas de la pipeline (melspectrogram, embedding de voz de Google y cinco clasificadores de wake word) y las cinco palabras de activación integradas (`hey_jarvis`, `alexa`, `hey_mycroft`, `hey_rhasspy` y `timer`) en un único archivo de 4,71 MiB.

El objetivo es sustituir la ejecución habitual en Python con ONNX Runtime por un binario C++20 de bajo consumo, pensado para detección continua 24/7 en dispositivos de borde y asistentes de voz autoalojados (por ejemplo, servidores Wyoming para Home Assistant). El autor reporta un consumo de aproximadamente 3 a 5 % de un núcleo de CPU y 0 MiB de VRAM en GPU.

El modelo es relevante para despliegues de voz locales que necesitan minimizar dependencias y latencia, ya que funciona sin Python y se combina con etapas posteriores de verificación fonética, VAD y reconocimiento de voz. El repositorio se mantiene como archivo histórico: ArifiLabs anuncia que reemplazará `llama-voice.cpp` por su motor Sada basado en Vulkan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de clasificación de audio (melspectrogram + embedding de voz de Google + 5 clasificadores de wake word) empaquetada en GGUF |
| Parametros totales | 1.234.214 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de audio por ventanas; valor no disponible) |
| Tipos de cuantizacion | No disponible (el archivo publicado es un GGUF único de 4,71 MiB; no se detallan niveles de cuantización) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (pesos); runtime y scripts de conversión de Arifi Labs: MITNC-1.0 |
| Formato de pesos | GGUF (`openwakeword.gguf`, 4,7 MiB) |

## Arquitectura y entrenamiento
El modelo reproduce la pipeline original de openWakeWord: una primera etapa calcula el melspectrogram del audio de entrada, una segunda genera embeddings de voz con el modelo de speech embedding de Google y una tercera aplica cinco clasificadores de wake word independientes, uno por palabra de activación. Las tres etapas y los cinco cabezales se han fusionado en un único GGUF que `llama-voice.cpp` ejecuta en C++20.

Según la model card, el runtime incluye verificación fonética de etapa 2 y un componente denominado `VAD-SPOTTER`. No se proporcionan datos sobre el conjunto de entrenamiento, el número de tokens o muestras, ni sobre el uso de técnicas de ajuste como RLHF o DPO; esa información no está disponible en el repositorio. El autor reporta que el modelo se verificó sobre `llama-voice.cpp v0.7.3`, con 48/48 tests superados en el runtime.

## Capacidades
- Detección de palabras de activación en audio continuo: `hey_jarvis`, `alexa`, `hey_mycroft`, `hey_rhasspy` y `timer`.
- Clasificación de audio en tiempo real con ventanas deslizantes (pipeline tipo streaming).
- Verificación fonética de etapa 2 para reducir falsos positivos.
- Integración con VAD (`VAD-SPOTTER` y, opcionalmente, Silero VAD v5) para segmentar voz antes de la detección.
- Ejecución sin Python en C++20 mediante `llama-voice.cpp`.
- Soporte de servidor Wyoming para Home Assistant (`llama-voice-server`), combinable con modelos STT como `cohere-transcribe-2.0-nano-q5_0.gguf`.
- Cabezales personalizados adicionales: la model card indica 616 KiB por cabezal personalizado.
- No dispone de generación de texto, razonamiento, código, visión ni tool calling; es exclusivamente un clasificador de audio.

## Casos de uso
- Asistente de voz para Home Assistant: el modelo se ejecuta como servidor Wyoming (`llama-voice-server --wake models/openwakeword.gguf`) y detecta las palabras de activación antes de pasar el audio al modelo STT, con un consumo de 3-5 % de un núcleo de CPU y 0 MiB de VRAM.
- Dispositivos de borde 24/7: al caber en 4,71 MiB y no requerir GPU, puede desplegarse en Raspberry Pi, mini-PC o routers para escucha continua sin agotar CPU ni memoria.
- Kioscos y terminales de atención al público: detección de `alexa` o `hey_jarvis` para activar interfaces de voz en pantallas táctiles o puestos de información, con verificación fonética que reduce activaciones por ruido ambiental.
- Automatización doméstica con comandos de temporizador: el cabezal `timer` permite lanzar temporizadores por voz en cocinas o talleres sin enviar audio a la nube.
- Integración en pipelines de grabación y transcripción: combinado con Silero VAD v5 y un modelo STT, permite transcribir solo los segmentos posteriores a una palabra de activación, ahorrando cómputo y almacenamiento.
- Evaluación y banco de pruebas de wake words: el comparador público de ArifiLabs permite contrastar este GGUF frente a otros 25 modelos de voz con audio real antes de elegir un despliegue.
- Cabezales personalizados: el autor documenta 616 KiB por cabezal adicional, lo que permite añadir palabras de activación propias manteniendo el paquete base de 4,7 MiB.

## Benchmarks y rendimiento
La model card reporta los siguientes datos verificados sobre `llama-voice.cpp v0.7.3`:

| Metrica | Valor |
|---|---|
| Velocidad de procesamiento | 42,5x tiempo real en CPU |
| Falsos positivos | 0/10 |
| Recall | 100 % |
| Consumo de CPU | ~3-5 % de 1 núcleo |
| VRAM en GPU | 0 MiB |
| Tamano base | 4,7 MiB (+ 616 KiB por cabezal personalizado) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es un clasificador de audio y no un modelo de lenguaje.

## Requisitos de hardware
- VRAM estimada: 0 MiB; la inferencia es completamente en CPU.
- GPU recomendadas: no se requiere GPU; el autor no documenta aceleración por GPU para este GGUF.
- Compatibilidad con GPU de consumo: irrelevante, al no usar GPU.
- CPU: cualquier CPU moderna es suficiente; el consumo reportado es de 3-5 % de un núcleo para escucha continua.
- Opciones de despliegue: `llama-voice.cpp` (CLI `llama-voice-cli` y servidor `llama-voice-server`) en versión v0.7.3; integración con Wyoming para Home Assistant. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 42,5x tiempo real en CPU según el autor; no se publican cifras absolutas de latencia en milisegundos.
- Almacenamiento: 4,7 MiB para el paquete base, más 616 KiB por cada cabezal personalizado.

## Comparativa con modelos similares

| Modelo | Formato / runtime | Tamano | Palabras de activación | Licencia | Notas |
|---|---|---|---|---|---|
| ArifiLabs/openWakeWord-GGUF | GGUF / llama-voice.cpp (C++20) | 4,71 MiB | 5 integradas + cabezales personalizados | Apache-2.0 (pesos) | Sin Python, 0 MiB VRAM, verificación fonética |
| dscripka/openWakeWord (original) | ONNX / Python + ONNX Runtime | No disponible en la información | 5 integradas | Apache-2.0 | Requiere Python y ONNX Runtime |
| Otros modelos de wake word | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información |

El único comparable documentado es el proyecto original de David Scripka, del que este GGUF deriva; la diferencia principal es el runtime (C++20 frente a Python/ONNX) y el empaquetado en un solo archivo.

## Limitaciones y advertencias
- Solo soporta inglés (`en`); las palabras de activación integradas son en inglés.
- Solo reconoce las cinco palabras incluidas (`hey_jarvis`, `alexa`, `hey_mycroft`, `hey_rhasspy`, `timer`) salvo que se añadan cabezales personalizados de 616 KiB.
- En entornos ruidosos o con televisión y pódcasts de fondo, la model card recomienda combinar con `--wake-verify`, `WeSpeaker` y `DPDFNet` para reducir falsos positivos; por sí solo puede activarse con audio de fondo.
- El repositorio está marcado como archivo histórico: ArifiLabs sustituirá `llama-voice.cpp` por el motor Sada (Vulkan). El funcionamiento está garantizado con `llama-voice.cpp v0.7.3`, pero no se detalla el plan de soporte futuro.
- La licencia de los pesos es Apache-2.0, pero el runtime y los scripts de conversión de Arifi Labs usan MITNC-1.0; conviene revisar esa licencia antes de uso comercial.
- No se publican datos de entrenamiento, composición del dataset ni métricas formales de evaluación más allá de las cifras del autor (0/10 FP, 100 % recall), por lo que la generalización a dominios acústicos distintos no está documentada.
- La cuantización concreta del GGUF publicado no se detalla en la información disponible.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ArifiLabs/openWakeWord-GGUF
- Proyecto original openWakeWord: https://github.com/dscripka/openWakeWord
- Runtime llama-voice.cpp v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostración: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección de GGUFs de voz de ArifiLabs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Página del producto: https://arifilabs.com/llama-voice-cpp/
