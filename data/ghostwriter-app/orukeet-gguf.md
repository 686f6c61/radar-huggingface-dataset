# ghostwriter-app/orukeet-gguf

## Resumen

Orukeet es un modelo de reconocimiento automático del habla (ASR) multilingüe desarrollado por Oruk AI, en colaboración con investigadores de Stanford University, University of Cambridge, OpenWhispr y Hoid. Se trata de una versión ajustada (fine-tuned) de NVIDIA Parakeet TDT 0.6B v3, un modelo basado en arquitectura Conformer con decodificación TDT (Token-and-Duration Transducer). El modelo convierte audio en texto en 25 lenguas europeas, funciona totalmente offline y ofrece una precisión superior a la de Parakeet v3 en inglés y en 20 de las 25 lenguas cubiertas.

Este repositorio concreto, `ghostwriter-app/orukeet-gguf`, contiene las conversiones a formato GGUF del modelo original `oruk/orukeet`, empaquetadas para su uso con la librería transcribe.cpp. Incluye seis niveles de cuantización (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que van desde 2,51 GB hasta 485 MB, lo que permite desplegar el modelo en hardware muy diverso, desde servidores con GPU hasta equipos de consumo.

Con 627 millones de parámetros y un rendimiento en tiempo real (RTF) muy alto en hardware Apple Silicon y CPU, el modelo es relevante para aplicaciones de transcripción local, privacidad de datos y despliegue en dispositivos sin conexión. No soporta streaming ni traducción, pero sí detección de idioma y marcas de tiempo a nivel de token.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer con decodificación TDT (Token-and-Duration Transducer) |
| Parámetros totales | 627.052.166 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk (25 lenguas) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (para transcribe.cpp) |
| Tamaño del repo | 6,1 GB (todas las cuantizaciones) |
| Tamaño por cuantización | F32: 2,51 GB; F16: 1,26 GB; Q8_0: 740 MB; Q6_K: 610 MB; Q5_K_M: 549 MB; Q4_K_M: 485 MB |
| Entrada de audio | WAV mono a 16 kHz |
| Detección de idioma | Sí |
| Marcas de tiempo | A nivel de token |
| Streaming | No |
| Traducción | No |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Parakeet TDT 0.6B v3, un modelo de ASR que combina una arquitectura Conformer (que mezcla capas convolucionales y mecanismos de atención) con un decodificador TDT (Token-and-Duration Transducer). Este tipo de decodificador predice conjuntamente el token de salida y su duración, lo que permite un alineamiento eficiente entre audio y texto sin necesidad de un modelo de lenguaje externo. Orukeet es un ajuste fino del modelo base realizado por Oruk AI, portado desde el commit `b59c13a` del repositorio original, fijado el 2026-10-06.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo produce texto con puntuación y mayúsculas. Se ha validado contra la referencia NeMo en el commit `65856fac` de transcribe.cpp. Las conversiones GGUF están optimizadas para inferencia en CPU, GPU y Apple Metal mediante la librería transcribe.cpp, que actúa como motor de ejecución alternativo a NeMo.

## Capacidades

- Transcripción de voz a texto en 25 lenguas europeas: búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, alemán, griego, húngaro, italiano, letón, lituano, maltés, polaco, portugués, rumano, ruso, eslovaco, esloveno, español, sueco y ucraniano.
- Generación de texto con puntuación y mayúsculas automáticas.
- Detección automática de idioma (`lang_detect: true`).
- Marcas de tiempo a nivel de token (`timestamps: token`).
- Funcionamiento totalmente offline, sin dependencia de servicios en la nube.
- Inferencia en CPU, GPU (Vulkan) y Apple Metal.
- No soporta streaming ni traducción entre idiomas.
- No dispone de tool calling ni capacidades de agente (es un modelo puramente ASR).

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo procesa archivos WAV mono a 16 kHz y devuelve texto con puntuación, lo que permite integrarlo en aplicaciones de productividad que requieren privacidad total sin enviar audio a servidores externos.
- Subtitulado automático de vídeo: gracias a las marcas de tiempo a nivel de token, se pueden generar subtítulos sincronizados para contenido en cualquiera de las 25 lenguas soportadas, con detección automática del idioma de entrada.
- Atención al cliente y centros de contacto: transcripción de llamadas grabadas para análisis de calidad, búsqueda de texto completo y generación de actas, con la ventaja de que el procesamiento puede ejecutarse en el propio centro de datos.
- Investigación lingüística y corpus orales: conversión masiva de grabaciones de campo en múltiples lenguas europeas a texto transcribible, con un WER competitivo en lenguas como italiano (3,11 %), español (3,75 %) o inglés (4,43 %) en FLEURS.
- Aplicaciones de accesibilidad: dictado por voz y transcripción en tiempo real (por lotes) para personas con discapacidad motriz, ejecutable en portátiles de consumo gracias a las cuantizaciones Q4_K_M (485 MB) y Q5_K_M (549 MB).
- Despliegue en dispositivos edge y sistemas embebidos: la cuantización Q4_K_M cabe en 485 MB y puede ejecutarse en CPU, lo que permite integrar transcripción offline en dispositivos con recursos limitados, como grabadoras inteligentes o sistemas de automoción.
- Pipeline de análisis de contenido multimedia: integración en flujos de trabajo que procesan archivos de audio de forma batch (por ejemplo, podcasts o archivos históricos) en servidores con GPU, usando la versión F16 o Q8_0 para maximizar la precisión.

## Benchmarks y rendimiento

Resultados de WER (Word Error Rate, menor es mejor) proporcionados en la model card:

| Benchmark | Cuantización | WER (%) |
|---|---|---|
| LibriSpeech test-clean | F32 | 1,86 |
| LibriSpeech test-clean | F16 | 1,86 |
| LibriSpeech test-clean | Q8_0 | 1,86 |
| LibriSpeech test-clean | Q6_K | 1,86 |
| LibriSpeech test-clean | Q5_K_M | 1,83 |
| LibriSpeech test-clean | Q4_K_M | 1,95 |

WER en FLEURS por idioma (cuantización Q8_0):

| Idioma | WER (%) | Idioma | WER (%) |
|---|---|---|---|
| bg | 11,14 | lt | 17,72 |
| hr | 11,26 | mt | 17,18 |
| cs | 10,22 | pl | 7,35 |
| da | 16,58 | pt | 4,56 |
| nl | 6,93 | ro | 10,86 |
| en | 4,43 | ru | 6,70 |
| et | 15,16 | sk | 8,99 |
| fi | 11,88 | sl | 24,00 |
| fr | 6,17 | es | 3,75 |
| de | 5,64 | sv | 13,26 |
| el | 33,12 | uk | 6,53 |
| hu | 13,53 | it | 3,11 |
| lv | 19,53 | | |

Rendimiento en tiempo real (RTF, mayor es mejor):

| Plataforma | Aceleración | RTF |
|---|---|---|
| Apple M4 Max | CPU | 36,31 |
| Apple M4 Max | Metal | 203,70 |
| AMD Ryzen 7 4750U | CPU | 13,62 |
| AMD Ryzen 7 4750U | Vulkan | 25,09 |

Los datos de LibriSpeech se midieron sobre el conjunto completo test-clean (2.620 enunciados), con batch size 8, sin marcas de tiempo, con pista de idioma `en` y decodificación en CUDA, en transcribe.cpp `37273409`.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 627 M de parámetros, los requisitos son modestos. La cuantización Q4_K_M (485 MB) puede ejecutarse en CPU sin GPU dedicada; la F16 (1,26 GB) requiere aproximadamente 1,5-2 GB de memoria; la F32 (2,51 GB) requiere alrededor de 3 GB.
- GPU recomendadas: cualquier GPU con soporte Vulkan (AMD, Intel, NVIDIA) o Apple Silicon con Metal. Para máximo rendimiento, una NVIDIA A100 o H100 no son necesarias; el modelo está pensado para hardware de consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM para las cuantizaciones Q4_K_M a Q8_0. Las GTX 1650, RTX 3050, RTX 4060 o superiores son más que suficientes.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), compilado desde fuente con CMake. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que el modelo no es un LLM sino un modelo ASR con motor propio.
- Latencia y throughput: en Apple M4 Max con Metal se alcanza un RTF de 203,70 (es decir, procesa audio más de 200 veces más rápido que tiempo real); en CPU del mismo equipo, 36,31. En AMD Ryzen 7 4750U, RTF de 13,62 en CPU y 25,09 en Vulkan. La conversión de audio a WAV mono 16 kHz con ffmpeg es un paso previo necesario.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER LibriSpeech test-clean | Licencia | Formato |
|---|---|---|---|---|---|
| Orukeet (este) | 627 M | 25 | 1,86 % (F32/Q8_0) | CC-BY-SA-4.0 | GGUF |
| NVIDIA Parakeet TDT 0.6B v3 | 600 M (aprox.) | 25 | no disponible en la información | no disponible en la información | NeMo |
| Parakeet-ultra | no disponible | no disponible | no disponible en la información | no disponible en la información | no disponible |

La model card indica que Orukeet es «un poco más preciso que v3 en inglés y en 20 de las 25 lenguas», y que «parakeet-ultra es más preciso que ambos en casi todo». No se proporcionan cifras concretas de v3 ni de parakeet-ultra en la información disponible.

## Limitaciones y advertencias

- El modelo no soporta streaming: debe procesarse audio completo o por segmentos, no en tiempo real continuo.
- No realiza traducción: solo transcribe en el idioma de entrada.
- Requiere audio en formato WAV mono a 16 kHz; es necesario convertir otros formatos con ffmpeg u otra herramienta antes de la inferencia.
- El rendimiento es desigual entre idiomas: el WER en FLEURS varía desde el 3,11 % en italiano hasta el 33,12 % en griego, pasando por el 24,00 % en esloveno. Los idiomas con WER superior al 15 % (griego, esloveno, letón, lituano, maltés, danés, estonio) pueden no ser adecuados para producción sin revisión humana.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribución y compartir las obras derivadas bajo la misma licencia. Es importante revisar los términos completos en la model card original.
- Riesgo de alucinación: como todo modelo ASR, puede generar texto incorrecto o inventado en segmentos de audio con ruido, silencios largos o habla solapada.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; sin embargo, al estar entrenado principalmente con datos de lenguas europeas, puede tener un rendimiento inferior con acentos no nativos o variedades dialectales.
- Es un modelo ajustado sobre Parakeet TDT 0.6B v3; los datos de entrenamiento y la composición del dataset no están disponibles en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/orukeet-gguf
- Modelo base: https://huggingface.co/oruk/orukeet
- Commit del modelo base: https://huggingface.co/oruk/orukeet/commit/b59c13a
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación: https://github.com/handy-computer/transcribe.cpp/tree/65856fac
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/orukeet.md
- Licencia: https://huggingface.co/handy-computer/orukeet-gguf/blob/main/LICENSE
- NOTICE: https://huggingface.co/handy-computer/orukeet-gguf/blob/main/NOTICE
- Web de Oruk AI: https://oruk.ai
- Paper de referencia: arXiv:2609.10054
