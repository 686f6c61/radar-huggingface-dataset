# minpeter/koasr-nano-450m

## Resumen

KoASR-Nano-450M es un modelo de reconocimiento automático del habla (ASR) de 456 millones de parámetros, desarrollado por el usuario minpeter y afinado a partir de `CohereLabs/cohere-transcribe-2.0-nano`. Está especializado en coreano e inglés, con soporte adicional para japonés, alemán, francés y chino, y se distribuye bajo licencia Apache-2.0, lo que lo hace apto para uso comercial sin restricciones de datasets no comerciales. La versión actual es V5.1.3.

El modelo destaca por su rendimiento en code-switching coreano-inglés (CER de 16,26% en el benchmark HiKE), su sistema nativo de sesgo por vocabulario o hotwords con la etiqueta de contexto `startofcontext`, y su robustez frente a alucinaciones en silencios (0 de 290 casos). Con 456M de parámetros y arquitectura de 24 capas con 4 capas de decodificación, se posiciona en la frontera de Pareto entre tamaño y precisión dentro de los modelos ASR comerciales.

Su relevancia actual radica en ofrecer una alternativa ligera y comercialmente segura a modelos ASR más grandes como Whisper large-v3 o Qwen3-ASR-1.7B, con un rendimiento compuesto de 89,11% en siete benchmarks, cercano al 89,57% de su modelo profesor de 2.0B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (24L/4L), basada en Cohere Transcribe 2.0 Nano |
| Parametros totales | 455.985.527 (456M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q5_K_M (via GGUF) |
| Idiomas soportados | Coreano, ingles, japones, aleman, frances, chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `cohere_asr_v2` de CohereLabs, con 24 capas en el encoder y 4 en el decoder, totalizando 456M de parámetros. El punto de partida es `CohereLabs/cohere-transcribe-2.0-nano`, sobre el que se ha realizado un ajuste fino orientado a ASR coreano con capacidades de code-switching coreano-inglés, eliminación de disfluencias y sesgo por vocabulario.

El entrenamiento de la versión V5.1.3 incorpora un corpus sintetizado de 7.937 clips (13,32 horas) de code-switching bilingüe KO-EN generado con tres motores Qwen3-TTS-1.7B y 80 voces, todo bajo licencia Apache-2.0. Se aplicó un model soup seleccionado en el conjunto de desarrollo (J_dev = 4,2073%). El modelo declara 0% de datos procedentes de AI Hub, 0% CC-BY-NC, 0% de fuga de Google SVQ y 0% de APIs cerradas de terceros. No se especifica el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica más destacable es el soporte nativo de la etiqueta de contexto `startofcontext` para hotword biasing, que permite sesgar el reconocimiento hacia nombres propios o vocabulario específico sin reentrenamiento, con una tasa de falsos positivos del 1,0%.

## Capacidades

- Transcripción automática de voz en coreano e inglés, con soporte multilingüe en japonés, alemán, francés y chino.
- Code-switching coreano-inglés dentro de una misma locución.
- Sesgo por vocabulario (hotword biasing) mediante la etiqueta de contexto `startofcontext`, con mejora de recall del 20,8 puntos porcentuales en nombres propios no vistos.
- Eliminación de disfluencias y muletillas en dictado espontáneo (74,21% de eliminación de fillers, 98,17% de limpieza por LCS de palabras).
- Robusta frente a alucinaciones en silencios (0 de 290 casos) y sin bucles de repetición (0 de 481 en el test de disfluencias).
- Compatible con endpoints de Hugging Face y con despliegue en C++ mediante GGUF y `transcribe.cpp`.
- Soporte de cuantización Q8_0 y Q5_K_M para inferencia en dispositivo.

## Casos de uso

- **Dictado por voz en coreano**: el modelo está optimizado para dictado espontáneo con eliminación de disfluencias y muletillas, lo que lo hace adecuado para aplicaciones de escritura por voz en coreano con transcripción limpia y sin bucles de repetición.
- **Transcripción de reuniones bilingües coreano-inglés**: su CER de 16,26% en el benchmark HiKE de code-switching lo posiciona como una opción sólida para reuniones donde los hablantes alternan entre coreano e inglés dentro de la misma frase.
- **Reconocimiento de nombres propios en atención al cliente**: mediante el sesgo por vocabulario con la etiqueta `startofcontext`, se pueden cargar listas de nombres de clientes para mejorar el recall del 69,17% al 90,00% con solo un 1,0% de falsos positivos, útil en sistemas de atención telefónica que necesitan identificar nombres correctamente.
- **Despliegue en dispositivo (on-device)**: con pesos GGUF Q8_0 de 503,4 MiB y Q5_K_M de menor tamaño, el modelo puede ejecutarse en dispositivos con recursos limitados mediante `transcribe.cpp`, adecuado para aplicaciones móviles o embebidas de transcripción en tiempo real.
- **Transcripción multilingüe de contenido audiovisual**: con un error medio de 5,77% en FLEURS para seis idiomas (coreano 4,33%, inglés 4,64%, japonés 4,69%, alemán 5,07%, francés 5,42%, chino 10,49%), es apto para subtitulado automático de vídeos en estos idiomas.
- **Integración en pipelines de transcripción comercial**: al estar bajo licencia Apache-2.0 y sin datos de entrenamiento con restricciones no comerciales, puede integrarse en productos comerciales sin las limitaciones de licencia de modelos como Whisper (MIT pero con datasets asociados) o Kanana (licencia propietaria).
- **Sistemas de voz a texto con vocabulario de dominio específico**: en entornos médicos, legales o técnicos, el sesgo por vocabulario permite adaptar el reconocimiento a terminología especializada sin reentrenar el modelo.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a una evaluación con el mismo harness de preprocesamiento y puntuación (`suppress_tokens = null`):

| Modelo | Licencia | Parametros | Compuesto 7-Bench ↑ | TeamUNIVA 16k/8k ↓ | HiKE 1.121 CS CER ↓ | AirPods-53 CER ↓ | X1C KO/EN ↓ | Nombres no vistos (sin sesgo → con sesgo) ↑ | Silence-290 alucinaciones ↓ | FLEURS 6 idiomas medio ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| KoASR-Nano-450M (V5.1.3) | Apache-2.0 | 456M | 89,11% | 3,33% / 3,70% | 16,26% | 11,20% (Q8_0) | 8,25% / 13,58% | 69,17% → 90,00% | 0 / 290 | 5,77% |
| KoASR-Pico-300M (V5.1.3) | Apache-2.0 | 308M | 84,16% | 6,21% / 7,29% | 24,70% | 19,13% (Q8_0) | 12,00% / 25,93% | 65,42% → 86,25% | 0 / 290 | 19,90% |
| Cohere-Transcribe-2.0-Nano (base) | Apache-2.0 | 456M | 86,69% | 3,33% / 3,66% | 18,51% | 10,94% (BF16) | 6,94% / 14,82% | 54,17% | 0 / 290 | 5,20% |
| Cohere-Transcribe-2.0 (2.0B) | Apache-2.0 | 2.0B | 89,57% | 2,29% / 2,41% | 17,61% | 7,15% (BF16) | 5,48% / 4,94% | 61,67% | 0 / 290 | 3,95% |
| Qwen3-ASR-0.6B | Apache-2.0 | 600M | 79,22% | 4,88% / 5,43% | 27,82% | 17,69% | 12,41% / 13,58% | 53,33% | 87 / 290 | No disponible |
| whisper-large-v3-turbo | MIT | 809M | 73,03% | 3,49% / 3,80% | 33,79% | 14,86% | 10,89% / 18,52% | 60,83% | 229 / 290 | No disponible |
| whisper-large-v3 | MIT | 1.55B | 69,44% | 3,19% / 3,47% | 55,73% | 15,34% | 9,85% / 11,11% | 62,92% | 257 / 290 | 5,26% |
| Qwen3-ASR-1.7B | Apache-2.0 | 1.7B | 81,80% | 3,35% / 3,66% | 28,59% | 12,85% | 8,53% / 12,35% | 62,50% | 90 / 290 | No disponible |
| kanana-2-o-1.3b* | Kanana* | 1.53B | 68,72% | 2,93% / 3,61% | 32,80% | 14,51% | 9,71% / 27,16% | 53,33% → 87,92% | 290 / 290 | Solo KO+EN |

Los resultados de FLEURS por idioma para KoASR-Nano-450M son: coreano 4,33%, inglés 4,64%, japonés 4,69%, alemán 5,07%, francés 5,42%, chino 10,49%. En el benchmark de disfluencias Gate 6B, el modelo obtiene un CER de contenido limpio del 12,48% con 74,21% de eliminación de fillers.

## Requisitos de hardware

- **VRAM estimada**: en BF16, aproximadamente 0,9 GB para los pesos (898,3 MiB en GGUF BF16); en Q8_0, 503,4 MiB; en Q5_K_M, 263,6 MiB (para el modelo companion de 300M).
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM para BF16, o menos de 1 GB para cuantizaciones GGUF. No se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- **Consumer GPU**: sí, cabe en cualquier GPU de consumo actual e incluso en dispositivos embebidos gracias a los tamaños GGUF reducidos.
- **Opciones de despliegue**: `transformers` (safetensors), `transcribe.cpp` con GGUF (Q8_0, BF16), endpoints compatibles de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento compuesto | Disponibilidad |
|---|---|---|---|---|---|
| KoASR-Nano-450M | 456M | No disponible | Apache-2.0 | 89,11% | Hugging Face (safetensors, GGUF) |
| Cohere-Transcribe-2.0-Nano | 456M | No disponible | Apache-2.0 | 86,69% | Hugging Face |
| Qwen3-ASR-0.6B | 600M | No disponible | Apache-2.0 | 79,22% | Hugging Face |
| Whisper large-v3-turbo | 809M | No disponible | MIT | 73,03% | Hugging Face, OpenAI |
| Qwen3-ASR-1.7B | 1.7B | No disponible | Apache-2.0 | 81,80% | Hugging Face |

KoASR-Nano-450M supera en rendimiento compuesto a modelos de mayor tamaño como Qwen3-ASR-1.7B (81,80%) y Whisper large-v3-turbo (73,03%), y se acerca al modelo profesor Cohere-Transcribe-2.0 de 2.0B (89,57%) con 4,4 veces menos parámetros. Su principal ventaja diferencial es el mejor CER en code-switching coreano-inglés (16,26% frente a 17,61% del modelo de 2.0B) y el sesgo por vocabulario nativo.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos en la información disponible, aunque al estar entrenado principalmente en coreano e inglés, el rendimiento en los otros cuatro idiomas es inferior (especialmente chino, con 10,49% de error en FLEURS).
- **Riesgo de alucinación**: el modelo declara 0 alucinaciones en 290 clips de silencio, pero no se han publicado evaluaciones exhaustivas en condiciones de ruido extremo o audio de baja calidad.
- **Limitaciones de contexto e idioma**: la longitud de contexto no está especificada. El soporte multilingüe se limita a seis idiomas y el rendimiento en chino es notablemente inferior al de coreano e inglés.
- **Restricciones de licencia**: Apache-2.0 permite uso comercial sin restricciones, y el autor declara explícitamente 0% de datos con licencias no comerciales. No obstante, las evaluaciones se han realizado con harness propios del autor, por lo que la reproducibilidad independiente está pendiente.
- **Caveats para producción**: las métricas de benchmarks son autoinformadas por el autor y no han sido verificadas por terceros. El modelo está en versión V5.1.3 con actualizaciones frecuentes, lo que puede implicar cambios de comportamiento entre revisiones. La arquitectura `cohere_asr_v2` puede no ser compatible con todos los frameworks de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minpeter/koasr-nano-450m
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Pesos GGUF: https://huggingface.co/minpeter/koasr-nano-450m-gguf
- Modelo companion Pico-300M: https://huggingface.co/minpeter/koasr-pico-300m
- Pesos GGUF del companion: https://huggingface.co/minpeter/koasr-pico-300m-gguf
- Colección KoASR Commercial-Safe Korean ASR Suite: https://huggingface.co/collections/minpeter/koasr-commercial-safe-korean-asr-suite-6b1130d82680527dad7389bd
- Releases archivadas: https://huggingface.co/minpeter/koasr-nano-450m/tree/v4.0 y https://huggingface.co/minpeter/koasr-nano-450m/tree/v3.5
