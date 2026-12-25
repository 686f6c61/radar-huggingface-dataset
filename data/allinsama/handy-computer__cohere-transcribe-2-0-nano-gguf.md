# Allinsama/handy-computer__cohere-transcribe-2.0-nano-gguf

## Resumen

`Allinsama/handy-computer__cohere-transcribe-2.0-nano-gguf` es una conversión a GGUF del modelo de reconocimiento automático de voz `CohereLabs/cohere-transcribe-2.0-nano` de Cohere Labs, preparada para su uso con el runtime transcribe.cpp de handy-computer. El modelo original es el miembro pequeño de la familia Cohere Transcribe 2 y resuelve transcripción de voz multilingüe offline en 14 idiomas, con marcas de tiempo a nivel de palabra (resolución de 10 ms) y dos estilos de transcripción: literal (verbatim) o limpio (clean).

La arquitectura combina un codificador estilo FastConformer de 24 capas y 768 dimensiones con un decodificador Transformer autoregresivo de 4 capas con atención GQA (grouped query attention). Una cabeza CTC y una cabeza de fronteras de palabra sobre capas intermedias del codificador alinean las marcas temporales. Acepta WAV mono a 16 kHz y trocea internamente el audio de más de 35 s en puntos de baja energía, de modo que no hay límite de duración.

Es relevante ahora porque ofrece un pipeline ASR multilingüe de calidad competitiva (WER de 1,59 % en LibriSpeech test-clean con Q8_0) en ficheros GGUF de entre 335 MB y 942 MB que se ejecutan en CPU o GPU de consumo, validado contra la referencia de Transformers en las 2.620 emisiones de LibriSpeech test-clean.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida con codificador FastConformer de 24 capas (768 de ancho) y decodificador Transformer autoregresivo de 4 capas con GQA; cabezas CTC y de fronteras de palabra |
| Parámetros totales | no disponible (no se publica el recuento; el repositorio ocupa 3,6 GB e incluye todas las cuantizaciones) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en tokens; en audio, fragmentación interna en ventanas de 35 s sin límite total de duración |
| Tipos de cuantización | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 14: inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, chino, japonés, coreano, vietnamita y árabe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runtime transcribe.cpp) |
| Tamaños por cuantización | BF16 y F16: 942 MB; Q8_0: 528 MB; Q6_K: 421 MB; Q5_K_M: 386 MB; Q4_K_M: 335 MB |
| Entrada | WAV mono a 16 kHz (convertir con ffmpeg antes) |
| Detección de idioma | sí (modo automático, aunque no informa del idioma detectado) |
| Traducción integrada | no (solo transcripción) |
| Streaming | no (procesamiento offline) |

## Arquitectura y entrenamiento

El modelo emplea un esquema encoder-decoder clásico de ASR adaptado al diseñado de FastConformer: un codificador convolucional-aumentado de 24 capas con ancho 768 que procesa spectrogramas de entrada, y un decodificador Transformer autoregresivo de 4 capas con atención GQA que genera tokens de texto. La alineación temporal no depende de postprocesado: el propio modelo incorpora una cabeza CTC y una cabeza de fronteras de palabra sobre capas intermedias del codificador que producen marcas de tiempo con precisión de 10 ms. La decodificación es autoregresiva y voraz (greedy) en los benchmarks publicados, sin LM externo.

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La conversión a GGUF se realizó a partir del commit upstream f99c597 de CohereLabs, fijado el 7 de diciembre de 2026, y se validó contra la referencia de Transformers en el commit 4a4e08f9 de transcribe.cpp el mismo día. En el camino de paridad en CPU (BF16 promovido a F32, batch 1), las hipótesis del port coinciden con las de la referencia en las 2.620 emisiones de LibriSpeech; en CUDA con BF16 difieren en 7.

## Capacidades

- Transcripción de voz a texto offline en 14 idiomas con detección automática de idioma.
- Marcas de tiempo a nivel de palabra con resolución de 10 ms; fiables especialmente en cuantizaciones Q8_0 o superiores.
- Dos estilos de transcripción: verbatim (predeterminado, conserva muletillas, repeticiones y arranques falsos) y clean (elimina muletillas, repeticiones y arranques falsos).
- Procesamiento de audio largo: fragmentación automática en ventanas de 35 s en puntos de baja energía y ensamblaje interno, sin límite de duración.
- Entrada de audio WAV mono a 16 kHz (conversión previa con ffmpeg si viene de otro formato).
- Modo de idioma explícito (`-l`) o automático; el modo automático no reporta el idioma detectado.
- No soporta streaming ni traducción integrada.

## Casos de uso

- Transcripción de reuniones y entrevistas: el troceado interno en ventanas de 35 s permite procesar grabaciones de cualquier duración sin límite artificial; con Q8_0 (528 MB) se obtiene un equilibrio razonable entre tamaño y precisión de las marcas temporales.
- Subtitulado y anotación temporal: la salida de marcas de palabra a 10 ms permite generar subtítulos alineados palabra a palabra, útil en pipelines de edición de vídeo; conviene usar Q8_0 o superior para trabajo crítico con tiempos.
- Análisis en bandeja (batch) de archivos de audio extensos: al ser offline con carpetas GGUF pequeñas, puede ejecutarse en CPU en máquinas sin GPU, integrándose en jobs nocturnos de transcripción masiva.
- Transcripción en dispositivos con recursos limitados: la versión Q4_K_M de 335 MB permite ejecutar ASR multilingüe en portátiles o mini-PC sin GPU dedicada.
- Limpieza de transcripciones para actas y documentos: el estilo clean elimina muletillas, repeticiones y arranques falsos, adecuado para generar actas o resúmenes legibles sin postprocesado manual.
- Aplicaciones multilingües de atención al cliente: el conjunto de 14 idiomas (entre ellos español, catalán no incluido pero francés, alemán, árabe, chino, etc.) cubre muchas de las combinaciones de idioma habituales en soporte internacional.
- Conversión de contenidos educativos o podcast a texto indexable: la detección automática de idioma simplifica el procesamiento de grabaciones sin etiquetar el idioma.

## Benchmarks y rendimiento

WER en LibriSpeech test-clean (2.620 emisiones, batch size 8, sin timestamps, hint `en`, CUDA):

| Cuantización | Tamaño | WER LibriSpeech test-clean |
|---|---:|---:|
| BF16 | 942 MB | 1,60 % |
| F16 | 942 MB | 1,60 % |
| Q8_0 | 528 MB | 1,59 % |
| Q6_K | 421 MB | 1,59 % |
| Q5_K_M | 386 MB | 1,59 % |
| Q4_K_M | 335 MB | 1,59 % |

WER/CER en FLEURS por idioma con Q8_0:

| Idioma | Métrica | Valor |
|---|---|---:|
| Inglés | WER | 4,05 % |
| Francés | WER | 4,86 % |
| Alemán | WER | 4,40 % |
| Italiano | WER | 2,25 % |
| Español | WER | 3,31 % |
| Portugués | WER | 4,16 % |
| Griego | WER | 8,07 % |
| Neerlandés | WER | 5,38 % |
| Polaco | WER | 6,34 % |
| Chino | CER | 10,04 % |
| Japonés | CER | 4,57 % |
| Coreano | CER | 4,77 % |
| Vietnamita | WER | 6,71 % |
| Árabe | WER | 10,42 % |
| Media de 14 idiomas | WER | 5,67 % |

Notas de los benchmarks: todas las cuantizaciones están dentro de 0,03 puntos porcentuales de BF16 en LibriSpeech. En FLEURS, Q8_0 está dentro de 0,13 pp de la referencia en fp32 en cada idioma (split completo de test, 9.911 emisiones). La media de 5,67 % supera la media publicada por Cohere en su datasheet (4,53 %, sin normalización publicada); solo los diacríticos del árabe explican unos 0,4 pp. Cohere no publica cifra de LibriSpeech test-clean.

Rendimiento relativo (RTF) en Ryzen 4750U:

| Métrica | CPU | Vulkan |
|---|---:|---:|
| RTF (Ryzen 4750U) | 18,93 | 31,34 |

La model card no aclara la interpretación exacta del RTF ni el hardware de GPU, por lo que los valores deben considerarse indicativos y dependientes del entorno.

## Requisitos de hardware

- Tamaño de pesos GGUF: 335 MB (Q4_K_M) a 942 MB (BF16/F16); no requiere VRAM si se ejecuta en CPU.
- Inferencia en CPU: viable en procesadores de portátil; la model card reporta RTF de 18,93 en un Ryzen 4750U con CPU y 31,34 con Vulkan.
- GPU de consumo: cualquiera con salida Vulkan o Metal (la model card menciona ambos backends); con 942 MB de BF16 cabe en cualquier GPU con más de 1-2 GB libres, como GTX 1650, RTX 3050 o superiores.
- Backends: transcribe.cpp con soporte CUDA, Vulkan, Metal y CPU; la model card no documenta vLLM, TGI, llama.cpp ni Ollama para este modelo.
- Latencia y throughput: no se publican valores absolutos además del RTF anterior; no hay datos de tiempo real por GPU concreta (A100, H100, RTX 4090) en la información disponible.
- Detalle de precisión: en Metal y Vulkan los ficheros BF16/F16 se ejecutan de forma nativa en BF16 (Metal también usa tiles f16 en matmuls), por lo que las marcas temporales pueden diferir ligeramente del régimen de paridad en CPU.

## Comparativa con modelos similares

No se han publicado datos comparativos con otros modelos ASR en la información proporcionada. El modelo es el miembro pequeño de la familia Cohere Transcribe 2; el miembro grande (Cohere Transcribe 2, con mayor tamaño y número de parámetros) no aparece documentado en la model card. Tampoco se dispone de datos de Whisper, Canary o Parakeet en esta información para establecer una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto/idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| cohere-transcribe-2.0-nano (este GGUF) | no disponible | 14 idiomas, sin límite de duración | Apache 2.0 | Hugging Face (GGUF para transcribe.cpp) |
| Cohere Transcribe 2 (familia) | no disponible | no disponible | no disponible | no disponible |
| Whisper u otros ASR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Bajo modo de idioma automático, en chino y japonés las marcas temporales se dan por palabra en lugar de por token; es un bug upstream reproducido por el port. Pasar explícitamente `-l zh` o `-l ja` para evitarlo.
- Las marcas temporales son más sensibles a la cuantización que el texto; para trabajo crítico con tiempos se recomienda Q8_0 o superior.
- En Metal y Vulkan los ficheros BF16/F16 se ejecutan en BF16 nativo, lo que puede producir variaciones leves en las marcas temporales respecto al régimen validado en CPU.
- El modo automático de detección de idioma no reporta el idioma detectado; si se necesita esa información hay que usar el modo explícito `-l`.
- La media FLEURS del modelo (5,67 %) es 1,14 pp superior a la de la datasheet de Cohere (4,53 %); parte de la diferencia se debe a los diacríticos del árabe (unos 0,4 pp). Los resultados de terceros pueden diferir según normalización.
- No hay soporte de streaming, por lo que no es adecuado para transcripción en tiempo real de audio continuo.
- No traduce: solo transcribe en el idioma de entrada.
- El repositorio no publica número de parámetros totales ni composición del dataset de entrenamiento; la evaluación independiente detallada en castellano o en otros idiomas no está disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; conviene conservar los avisos de licencia del modelo base CohereLabs.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 25 de diciembre de 2026; es una conversión reciente con poca exposición pública, por lo que convendría validar en el entorno propio antes de producción.

## Enlaces

- Hugging Face (conversión): https://huggingface.co/Allinsama/handy-computer__cohere-transcribe-2.0-nano-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Commit upstream fijado: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/commit/f99c597
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit validado de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/4a4e08f9
- Página de modelo de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/cohere-transcri (enlace truncado en la model card original)
- Ficheros GGUF de referencia (autor handy-computer): https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
