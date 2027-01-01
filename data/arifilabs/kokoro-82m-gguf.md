# ArifiLabs/Kokoro-82M-GGUF

## Resumen

Kokoro-82M-GGUF es una conversión al formato GGUF de Kokoro-82M, un modelo de síntesis de voz (text-to-speech) de 82 millones de parámetros desarrollado originalmente por hexgrad. Este repositorio, mantenido por ArifiLabs, empaqueta los pesos del modelo junto con las 54 voces integradas, el diccionario CMUdict de inglés estadounidense y británico, y el front-end neural KG2P dentro de un único fichero GGUF autocontenido, eliminando la dependencia de Python, PyTorch y espeak-ng.

El modelo está pensado para ejecutarse con el runtime nativo en C++20 llama-voice.cpp (versión v0.7.3 verificada), y ofrece dos cuantizaciones: F16 (216 MiB) y Q8_0 (162 MiB). Según la model card, alcanza 22,8 veces tiempo real en GPU (159,9 ms para 3,65 s de audio) sobre una iGPU AMD Radeon 780M. Soporta 9 idiomas y 54 voces predefinidas, e incluye capacidad para leer código y expresiones matemáticas.

Su relevancia ahora radica en que permite desplegar TTS multilingüe de calidad en hardware de consumo y dispositivos embebidos (portátiles, hubs de domótica) sin pila de Python, con un tamaño de 162 MiB en su versión recomendada. Existe un aviso de deprecación de la librería llama-voice.cpp, que será sustituida por un motor llamado Sada con pesos sin pérdida F16/F32, aunque el repositorio permanecerá como archivo histórico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 / ISTFTNet (según model card del modelo original) |
| Parametros totales | 97.325.144 (según metadatos del Hub; el nombre del modelo indica 82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (216 MiB), Q8_0 (162 MiB) |
| Idiomas soportados | en, es, fr, hi, it, ja, pt, zh (la model card indica 9 idiomas) |
| Licencia | apache-2.0 (runtime y scripts de conversión: MITNC-1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Kokoro-82M emplea una arquitectura StyleTTS2 acoplada a ISTFTNet, un diseño de síntesis de voz neural que combina predicción de estilo y decodificación mediante STFT inversa. El modelo original fue entrenado por hexgrad y publicado bajo licencia Apache-2.0. La model card de esta conversión no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La innovación principal de esta conversión de ArifiLabs es el empaquetado: incluye en un solo fichero GGUF las 54 voces, el diccionario CMUdict para inglés estadounidense y británico, y un front-end neural KG2P (conversión grafema-a-fonema), de modo que la inferencia no requiere Python, PyTorch ni espeak-ng. El runtime llama-voice.cpp está escrito en C++20 y soporta aceleración GPU. Según la model card, la versión v0.7.3 de llama-voice.cpp rinde un 69 % más rápido que la v0.7.2.

## Capacidades

- Síntesis de voz multilingüe en 9 idiomas: inglés (US y GB), español, francés, hindi, italiano, japonés, portugués y chino.
- 54 voces predefinidas integradas en el propio fichero GGUF (por ejemplo `af_heart`, `bm_george`, `ef_dora`).
- Lectura de código, acrónimos, unidades, años y expresiones matemáticas (prosodia de código y matemáticas, según la model card).
- Front-end KG2P neural integrado y diccionarios CMUdict sin dependencias externas.
- Inferencia autocontenida sin Python ni espeak-ng mediante llama-voice-cli.
- Salida de audio a 24 kHz según el ejemplo de la model card.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.
- No incluye clonación de voz zero-shot (los autores remiten a OmniVoice-GGUF o Breeze-TTS-2-GGUF para ese caso).

## Casos de uso

- Asistentes de voz en portátiles y equipos de sobremesa: con 162 MiB en Q8_0 y sin dependencias de Python, se puede integrar un TTS local en aplicaciones de escritorio o scripts CLI usando llama-voice-cli para leer respuestas en tiempo real.
- Hubs de domótica y dispositivos embebidos: el tamaño reducido y la ejecución en CPU o iGPU permiten generar avisos hablados en español o inglés en dispositivos con memoria limitada, sin conexión a la nube.
- Lectura de código y documentación técnica: el soporte de prosodia de código y matemáticas permite narrar fragmentos de programación, expresiones y acrónimos en herramientas de accesibilidad o formación.
- Audiolibros y narración de contenidos multilingües: las 54 voces y 9 idiomas permiten generar locuciones en distintos registros y acentos desde un único fichero GGUF mediante lotes de llamadas a llama-voice-cli.
- Atención telefónica o mensajería con respuesta de voz: en pipelines que ya generan texto, el modelo convierte la respuesta en audio a 24 kHz con 22,8x tiempo real en GPU, reduciendo la latencia percibida.
- Pruebas y benchmarking de motores de voz: el repositorio incluye muestras WAV comparativas y un comparador en vivo contra otros 25 modelos, útil para evaluar calidad de voz en entornos de desarrollo.
- Generación de avisos en aplicaciones de accesibilidad: la lectura de números, unidades y años (probada con `72°`, `API`, `prefill`) facilita interfaces accesibles para usuarios con discapacidad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MOS, MMLU,etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son de velocidad, verificados por los autores en llama-voice.cpp v0.7.3:

| Metrica | Valor | Entorno |
|---|---|---|
| Velocidad GPU | 22,8x tiempo real (159,9 ms para 3,65 s de audio) | llama-voice.cpp v0.7.3, AMD Radeon 780M iGPU |
| Velocidad (referencia F16) | 13,5x tiempo real | llama-voice.cpp |
| Mejora vs v0.7.2 | +69 % | llama-voice.cpp |
| Tamaño Q8_0 | 162 MiB | — |
| Tamaño F16 | 216 MiB | — |
| Tests de runtime | 48/48 | llama-voice.cpp v0.7.3 |

## Requisitos de hardware

- VRAM estimada: 162 MiB en Q8_0 y 216 MiB en F16, más el overhead del runtime llama-voice.cpp; la model card indica ejecución en iGPU AMD Radeon 780M.
- GPU recomendadas: no se enumeran modelos concretos; el repositorio reporta pruebas sobre una iGPU AMD Radeon 780M. Cualquier GPU con soporte en llama-voice.cpp debería ser suficiente dado el tamaño reducido.
- Cabe en GPU de consumo: sí, prácticamente en cualquier GPU de consumo actual y en muchas iGPU, dado que el fichero completo ocupa menos de 220 MiB.
- Opciones de despliegue: llama-voice.cpp v0.7.3 (runtime nativo C++20 con binario llama-voice-cli), mediante el subcomando `--download kokoro-82m` y la opción `--kokoro <fichero.gguf>`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 159,9 ms por cada 3,65 s de audio en GPU (22,8x tiempo real) sobre AMD Radeon 780M iGPU; 13,5x tiempo real en la referencia F16 según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M-GGUF (este repo) | 97,3M según Hub (82M nominal) | no disponible | 22,8x RT en llama-voice.cpp v0.7.3 (iGPU 780M) | Apache-2.0 (runtime MITNC-1.0) | Hugging Face, llama-voice.cpp |
| hexgrad/Kokoro-82M (original) | 82M | no disponible | no disponible en la información | Apache-2.0 | Hugging Face, requiere Python/PyTorch/espeak-ng |
| OmniVoice-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (citado por los autores para clonación de voz) |
| Breeze-TTS-2-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (citado por los autores para clonación de voz) |

## Limitaciones y advertencias

- Aviso de deprecación: los autores indican que llama-voice.cpp será sustituido por Sada, un motor Vulkan; los ficheros Q8_0 y Q5_0 quedarán deprecados cuando se publique, y el repositorio se mantendrá como archivo histórico.
- Solo se ofrecen dos cuantizaciones (F16 y Q8_0); no hay Q5_0 en este repositorio pese a mencionarse en el aviso de deprecación.
- No soporta clonación de voz zero-shot; los autores remiten a modelos hermanos (OmniVoice-GGUF, Breeze-TTS-2-GGUF).
- No es un LLM: no realiza generación de texto, razonamiento, tool calling ni tareas de agentes.
- No se documentan datos sobre sesgos, tasa de alucinación o fidelidad fonética en los idiomas no ingleses; la calidad en español, hindi, japonés, etc. no está respaldada por métricas objetivas en la información disponible.
- La licencia Apache-2.0 se aplica a los pesos; el runtime y los scripts de conversión de Arifi Labs usan una licencia MITNC-1.0 con términos propios que deben revisarse para uso comercial.
- El modelo base Kokoro-82M no detalla en esta información su longitud de contexto ni su volumen de entrenamiento, lo que limita el análisis de robustez.
- El repositorio tiene 0 likes en el momento de la consulta, lo que indica poca validación comunitaria hasta la fecha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF
- Modelo original: https://huggingface.co/hexgrad/Kokoro-82M
- Runtime llama-voice.cpp v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space interactivo: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección de voces GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
