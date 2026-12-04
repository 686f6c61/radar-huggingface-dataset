# cudabenchmarktest/Inkling-2-Mini-Omni-GGUF

## Resumen

Inkling 2 Mini Omni es una variante multimodal del modelo de lenguaje y visión Inkling 2 Mini, desarrollado por thinkingmachines. Esta release, publicada por el usuario cudabenchmarktest, añade comprensión de voz y salida de voz en streaming al modelo base combinando los pesos originales de lenguaje y visión con un puente de audio entrenado de dos capas y el sintetizador de voz Qwen3-TTS. El resultado es un sistema que procesa texto, imágenes y audio de forma conjunta en un único runtime.

El modelo parte de un backbone de aproximadamente 2.691 millones de parámetros en safetensors y se distribuye en formato GGUF con cuantización IQ4_XS, pensado para ejecutarse en Ollama y en hardware con recursos limitados, incluido Jetson. La release es una preview centrada en inglés, con métricas de reconocimiento de voz publicadas por el autor: 8,9 % de WER en 147 clips de voz y 0 % de transcripciones falsas en 408 clips sin voz.

Su relevancia actual radica en que empaqueta un pipeline omni (texto, imagen, audio de entrada y salida de voz en streaming) en un bundle de unos 17,93 GB con licencia Apache 2.0, algo poco habitual en modelos de este tamaño. La integración con Ollama requiere un adaptador externo (qwen-omni-adapters) para audio y salida de voz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + visión) con puente de audio de dos capas y Qwen3-TTS para síntesis de voz; pesos en GGUF |
| Parámetros totales | 2.691.041.665 (backbone); el sidecar de audio añade tensores adicionales no cuantificados en el dato de safetensors |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8.192 tokens (probado en benchmark con caché KV q8_0) |
| Tipos de cuantización | IQ4_XS (lenguaje), BF16 (proyector de visión), IQ3_XS disponible en bundle Omni de 15,46 GiB |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors solo para el recuento de parámetros del backbone) |

## Arquitectura y entrenamiento

El modelo combina tres componentes: los pesos de lenguaje en IQ4_XS (procedentes de una subida fijada de bartowski), el proyector de visión estándar en BF16 (de ggml-org) y un sidecar GGUF que contiene un proyector de audio Qwen3A entrenado más el modelo y códec Qwen3-TTS. El puente de audio es una red de dos capas entrenada para alinear representaciones acústicas con el espacio del modelo de lenguaje, mientras que la síntesis de voz se delega a Qwen3-TTS para salida en streaming.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en esta release. La model card indica que el sidecar de audio fue entrenado y que se conservan los tensores de audio y voz originales entre las variantes IQ4_XS e IQ3_XS. La integración con Ollama estándar cubre texto, imágenes, modo thinking y tool calling estructurado; el audio y la salida de voz requieren el adaptador externo, que combina el proyector de imagen original con el proyector de audio entrenado al preparar el runtime.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think gestionadas por el runtime).
- Comprensión de imágenes mediante el proyector de visión BF16.
- Comprensión de voz (transcripción y comprensión de audio) mediante el puente de audio entrenado.
- Salida de voz en streaming mediante Qwen3-TTS.
- Turnos mixtos de audio e imagen en una misma conversación (requiere el adaptador Omni).
- Tool calling y function calling estructurado en Ollama estándar.
- Razonamiento multi-paso y uso como agente dentro de pipelines con herramientas.
- Capacidades multilingües limitadas al inglés en esta preview.

## Casos de uso

- Transcripción y comprensión de reuniones: el modelo procesa audio de entrada y genera resúmenes o respuestas en texto, con 8,9 % de WER en clips de voz y 0 % de transcripciones falsas en clips sin voz, lo que reduce las alucinaciones en silencios.
- Asistentes de voz en streaming: la integración con Qwen3-TTS permite respuestas habladas en tiempo real, adecuada para interfaces conversacionales de baja latencia en inglés.
- Análisis conjunto de audio e imagen: en escenarios como revisión de vídeos o presentaciones, el adaptador Omni permite alternar turnos con imagen y audio en la misma sesión.
- Despliegue en dispositivos edge: el bundle IQ4_XS cabe en una Jetson AGX Orin de 32 GB y completó transcripción autenticada, turno mixto audio-imagen, voz en streaming y seguimiento a 8.192 tokens.
- Automatización con herramientas: el soporte de tool calling estructurado en Ollama permite integrar el modelo en flujos de agentes que consultan APIs o bases de datos.
- Procesamiento por lotes de audio en servidor: con una A100 se ejecutó el benchmark de 8.192 tokens con caché KV q8_0, apto para pipelines de transcripción y etiquetado de audio a escala media.
- Prototipado de asistentes multimodales en local: la licencia Apache 2.0 y el formato GGUF facilitan pruebas en estaciones de trabajo sin infraestructura dedicada.

## Benchmarks y rendimiento

| Comprobación (release completo) | Ornith 1.5 9B Omni | Inkling 2 Mini Omni |
|---|---:|---:|
| WER en 147 clips de voz (conjunto de 555) | 8,3 % | 8,9 % |
| Transcripciones falsas en 408 clips sin voz | 8,8 % | 0,0 % |
| Afirmaciones visuales en 555 clips solo audio | 2 | 0 |
| Recall de vocabulario único en 938 lotes | 76,3 % | 80,5 % |
| Recall de palabras raras (749 palabras) | 74,2 % | 79,4 % |

| Comprobación de desarrollo emparejada | Ornith 1.5 9B Omni | Inkling 2 Mini Omni |
|---|---:|---:|
| WER en 60 clips limpios y con ruido | 16,8 % | 8,8 % |
| WER en 60 clips reverberantes nivelados | 29,2 % | 21,2 % |
| Recall en 120 listas cortas limpias | 81,2 % | 83,7 % |
| Recall en 120 listas cortas con ruido | 77,8 % | 81,6 % |

Pruebas ampliadas de voz: 15,3 % de WER en 630 clips limpios y con ruido de fondo, y 18,6 % en 180 clips reverberantes. No se han publicado resultados de benchmarks de texto estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el bundle IQ4_XS ocupa 16,69 GiB (17,93 GB) e incluye lenguaje, visión y sidecar de audio; el bundle IQ3_XS ocupa 15,46 GiB.
- GPU recomendadas: NVIDIA A100 validada para el benchmark de 8.192 tokens con caché KV q8_0; Jetson AGX Orin de 32 GB validada para transcripción, turno mixto y voz en streaming.
- En Jetson AGX Orin, la memoria unificada disponible bajó a unos 1,0 GiB durante la prueba de voz en GPU y el host recurrió a swap; la prueba de voz en CPU retuvo 3,4 GiB en su punto más bajo y tardó 81 segundos en el turno de streaming probado.
- Despliegue: Ollama (etiqueta `robit/inkling-2-mini-omni:iq4-xs`) para texto, imagen, thinking y tool calling; audio y voz requieren el adaptador qwen-omni-adapters y un runtime llama.cpp con Qwen3-TTS compilado en la revisión indicada.
- Se recomienda margen de memoria adicional para sesiones de voz sostenidas por el uso de swap observado.
- Latencia y throughput no disponibles más allá del dato de 81 segundos en CPU para el turno de streaming probado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (release) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Inkling 2 Mini Omni | ~2,7 B (backbone) | 8.192 | 8,9 % | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Ornith 1.5 9B Omni | 9 B | no disponible | 8,3 % | no disponible | no disponible en la información |
| Inkling 2 Mini (base) | ~2,7 B | no disponible | no aplica (sin audio) | Apache 2.0 | Hugging Face (thinkingmachines) |

## Limitaciones y advertencias

- Preview centrada en inglés: no hay soporte multilingüe declarado más allá del inglés.
- El WER en clips reverberantes sube al 21,2 % en la comprobación emparejada y al 18,6 % en las pruebas ampliadas, lo que limita su uso en entornos con mucha reverberación.
- La salida de voz y la entrada de audio no funcionan con Ollama estándar: requieren aplicar un parche a una revisión concreta del adaptador y compilar un runtime específico, lo que añade fragilidad operativa.
- El uso de swap en Jetson durante pruebas de voz indica riesgo de degradación de latencia en sesiones sostenidas.
- Riesgo de alucinación en texto y razonamiento no cuantificado en la información disponible; las métricas publicadas se centran en audio.
- Los datos de benchmarks de texto estándar no están disponibles, por lo que la comparación con modelos de su tamaño es incompleta.
- La licencia Apache 2.0 permite uso comercial, pero las licencias de los componentes de terceros (Qwen3-TTS, pesos de bartowski y ggml-org) deben verificarse en LICENSES.md antes de producción.
- Sesgos conocidos no documentados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/cudabenchmarktest/Inkling-2-Mini-Omni-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador Omni: https://github.com/robit-man/qwen-omni-adapters
- Parche de runtime: https://huggingface.co/cudabenchmarktest/Inkling-2-Mini-Omni-GGUF/resolve/main/runtime/omni-adapters-inkling.patch
- Cualificación agregada: qualification.json (en el repositorio)
- Atribución y licencias: LICENSES.md (en el repositorio)
