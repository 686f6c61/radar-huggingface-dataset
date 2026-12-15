# lycs-selling-doors/cohere-transcribe-2.0-nano-ja-galgame-asmr

## Resumen

Cohere Transcribe 2.0 Nano Japanese Galgame & ASMR es un checkpoint de reconocimiento automático del habla (ASR) en japonés, obtenido mediante fine-tuning de `CohereLabs/cohere-transcribe-2.0-nano` (~460 millones de parámetros). Lo publica el usuario `lycs-selling-doors` y está especializado en diálogo expresivo de personajes de galgame y anime, susurros de micrófono cercano, ASMR binaural con baja relación señal-ruido y actuación de voz para contenido R18.

El modelo parte de una arquitectura `cohere_asr_v2` y se ha ajustado sobre el dataset `litagin/Galgame_Speech_ASR_16kHz`. Su relevancia radica en que ofrece un rendimiento competitivo con modelos de 1,5B a 1,7B parámetros en dominios de voz japonesa muy específicos, con un coste computacional mucho menor. Incluye exportaciones ONNX cuantizadas en W8A32 (623 MiB) y W4A32 (432 MiB) pensadas para inferencia offline en tiempo real sobre CPU de escritorio y dispositivos móviles.

La licencia es GPL-3.0, lo que condiciona su uso comercial, y el modelo está orientado exclusivamente al idioma japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cohere_asr_v2 (modelo de reconocimiento automático del habla) |
| Parametros totales | 455.985.527 (~460M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, ONNX W8A32 (623 MiB), ONNX W4A32 (432 MiB) |
| Idiomas soportados | japonés (ja) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `cohere_asr_v2` del checkpoint base `CohereLabs/cohere-transcribe-2.0-nano`, con aproximadamente 460 millones de parámetros. Se trata de un modelo de transcripción de voz a texto ajustado (fine-tune) sobre el dataset `litagin/Galgame_Speech_ASR_16kHz`, orientado a diálogo de personajes de galgame, anime y ASMR.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Sí describe el protocolo de evaluación: decodificación voraz determinista (`do_sample=False`, `beam_size=1`) en japonés, con un colapso de bucles n-grama aplicado de forma uniforme a todos los modelos comparados para evitar repeticiones en vocalizaciones no verbales rítmicas de contenido R18. La puntuación se realiza mediante CER normalizada (NFKC y conversión de katakana a hiragana) y Kana CER con `pykakasi`. Se menciona un frontend VAD V3 CRNN para segmentar el audio en clips.

## Capacidades

- Transcripción de voz a texto en japonés para diálogo expresivo de personajes de anime y galgame.
- Reconocimiento de susurros de micrófono cercano y ASMR binaural con baja relación señal-ruido.
- Transcripción de actuación de voz R18 y vocalizaciones no verbales rítmicas.
- Inferencia offline en tiempo real sobre CPU mediante exportaciones ONNX cuantizadas (W8A32 y W4A32).
- Ejecución en GPU con BF16 (RTF de 0,0295 en una RTX 5060 Laptop GPU de 8 GB).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión ni de audio más allá de la transcripción.

## Casos de uso

- Transcripción de galgames y novelas visuales: el modelo está ajustado específicamente sobre diálogo de personajes de galgame, por lo que resulta adecuado para generar subtítulos o guiones a partir de pistas de voz de estos títulos, con un CER de 9,21% en el benchmark out-of-domain de galgame y voces de juego.
- Subtitulado de contenido ASMR: con un CER de 10,82% en 5,01 horas de ASMR real (incluyendo 1,03 horas de contenido R18), el modelo puede transcribir pistas binaurales de micrófono cercano y susurros, escenario donde los modelos generalistas rinden peor.
- Transcripción de voces de juegos gacha y anime: el benchmark incluye 2.330 enunciados de 574 hablantes de Genshin, Starrail, Arknights, Nekopara y Zenless Zone Zero, lo que lo hace apto para pipelines de extracción de diálogo de estos títulos.
- Inferencia offline en escritorio y móvil: las exportaciones ONNX W8A32 (623 MiB) y W4A32 (432 MiB) permiten transcripción en tiempo real sobre CPU de 8 hilos, con RTF de 0,0882 y 0,0573 respectivamente, útil para aplicaciones locales sin conexión.
- Procesamiento por lotes de archivos de audio en servidor: con BF16 y un RTF de 0,0295 en GPU, el modelo puede transcribir grandes volúmenes de audio japonés con un coste computacional reducido frente a modelos de 1,5B–1,7B.
- Evaluación comparativa de ASR japonés especializado: sirve como referencia sub-1B para medir el impacto de fine-tunes en dominios de voz expresiva, dado que supera al modelo base en 2,21 puntos porcentuales en ASMR y 1,05 en galgame.

## Benchmarks y rendimiento

Los datos proceden de los benchmarks publicados en la model card: 10,01 horas de audio japonés con cero solapamiento con el dataset de entrenamiento, divididas en 5,01 horas de ASMR real (3,98 h SFW y 1,03 h R18) y 5,00 horas de voces de galgame y juego (2.330 clips, 574 hablantes).

### ASMR real (5,01 h)

| Modelo | Parametros / Tamano | CER total ↓ | Kana CER ↓ | CER SFW ↓ | CER R18 ↓ | Recall ↑ | RTF ↓ |
|---|---|---:|---:|---:|---:|---:|---:|
| `TransWithAI/whisper-ja-1.5B-ct2` | 1,55B / 3,09 GB | 10,08% | 7,03% | 8,78% | 13,38% | 94,78% | 0,1220 (GPU) |
| Este modelo (BF16) | 0,46B / 895 MiB | 10,82% | 7,40% | 9,28% | 14,71% | 94,84% | 0,0295 (GPU) |
| Este modelo (ONNX W8A32) | 0,46B / 623 MiB | 10,87% | 7,44% | 9,34% | 14,74% | 94,90% | 0,0882 (CPU) |
| Este modelo (ONNX W4A32) | 0,46B / 432 MiB | 10,94% | 7,49% | 9,36% | 14,94% | 95,13% | 0,0573 (CPU) |
| `jaykwok/Qwen3-ASR-1.7B-JA-Anime-Galgame` | 1,7B / 4,70 GB | 10,95% | 7,27% | 9,89% | 13,63% | 95,22% | 0,2631 (GPU) |
| `jaykwok/Qwen3-ASR-0.6B-JA-Anime-Galgame` | 0,6B / 1,88 GB | 11,98% | 8,11% | 10,89% | 14,73% | 95,14% | 0,0702 (GPU) |
| `Qwen/Qwen3-ASR-1.7B` | 1,7B / 4,70 GB | 12,92% | 8,91% | 11,30% | 16,99% | 93,88% | 0,0936 (GPU) |
| `CohereLabs/cohere-transcribe-2.0-nano` (base) | 0,46B / 895 MiB | 13,03% | 8,77% | 11,61% | 16,61% | 93,03% | 0,0478 (GPU) |
| `Qwen/Qwen3-ASR-0.6B` | 0,6B / 1,88 GB | 14,69% | 10,25% | 13,02% | 18,89% | 93,49% | 0,0690 (GPU) |

### Voces de galgame y juego out-of-domain (5,00 h / 2.330 clips)

| Modelo | Parametros / Tamano | CER total ↓ | Kana CER ↓ | Excl. Arknights ↓ | Genshin (1,5 h) | Starrail (1,5 h) | Arknights (1,0 h) | Nekopara R18 (0,5 h) | ZZZ (0,5 h) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `TransWithAI/whisper-ja-1.5B-ct2` | 1,55B / 3,09 GB | 7,66% | 4,38% | 8,38% | 5,29% | 5,13% | 4,56% | 33,03% | 8,76% |
| `jaykwok/Qwen3-ASR-1.7B-JA-Anime-Galgame` | 1,7B / 4,70 GB | 9,06% | 5,54% | 9,88% | 7,19% | 7,30% | 5,57% | 30,61% | 10,00% |
| Este modelo (BF16) | 0,46B / 895 MiB | 9,21% | 5,53% | 10,09% | 6,68% | 6,72% | 5,45% | 38,34% | 9,15% |
| Este modelo (ONNX W8A32) | 0,46B / 623 MiB | 9,23% | 5,52% | 10,11% | 6,69% | 6,72% | 5,47% | 38,27% | 9,26% |
| Este modelo (ONNX W4A32) | 0,46B / 432 MiB | 9,88% | 6,07% | 10,91% | 7,12% | 6,90% | 5,48% | 43,82% | 9,47% |
| `jaykwok/Qwen3-ASR-0.6B-JA-Anime-Galgame` | 0,6B / 1,88 GB | 10,19% | 6,23% | 11,07% | 8,37% | 8,43% | 6,42% | 32,45% | 10,96% |
| `CohereLabs/cohere-transcribe-2.0-nano` (base) | 0,46B / 895 MiB | 10,26% | 6,23% | 11,28% | 7,27% | 7,04% | 5,89% | 46,62% | 9,39% |
| `Qwen/Qwen3-ASR-1.7B` | 1,7B / 4,70 GB | 11,63% | 7,16% | 12,75% | 8,85% | 8,68% | 6,82% | 46,73% | 11,04% |
| `Qwen/Qwen3-ASR-0.6B` | 0,6B / 1,88 GB | 13,49% | 8,55% | 14,66% | 10,64% | 10,54% | 8,52% | 48,66% | 13,40% |

Nota de la model card: `efwkjn/whisper-ja-1.5B` incluye `deepghs` entre sus fuentes de entrenamiento; la columna "Excl. Arknights" agrega el CER sobre las 4,00 horas restantes estrictamente out-of-domain.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 895 MiB de pesos, con overhead adicional de activaciones y runtime; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada para ONNX W8A32: 623 MiB de pesos.
- VRAM estimada para ONNX W4A32: 432 MiB de pesos.
- GPU recomendadas: la model card mide el RTF en GPU sobre una NVIDIA RTX 5060 Laptop GPU de 8 GB (RTF 0,0295 en BF16). No se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM libre; el modelo es de 460M parámetros.
- Opciones de despliegue: exportaciones ONNX con `onnxruntime` para CPU (8 hilos, RTF 0,0882 en W8A32 y 0,0573 en W4A32); BF16 para GPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,0295 en GPU (BF16), 0,0882 en CPU (ONNX W8A32) y 0,0573 en CPU (ONNX W4A32). No se publican valores de latencia absoluta ni throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER ASMR ↓ | CER galgame ↓ | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Este modelo (BF16) | 0,46B | no disponible | 10,82% | 9,21% | GPL-3.0 | Hugging Face |
| `CohereLabs/cohere-transcribe-2.0-nano` (base) | 0,46B | no disponible | 13,03% | 10,26% | no disponible en la informacion | Hugging Face |
| `Qwen/Qwen3-ASR-0.6B` | 0,6B | no disponible | 14,69% | 13,49% | no disponible en la informacion | Hugging Face |
| `Qwen/Qwen3-ASR-1.7B` | 1,7B | no disponible | 12,92% | 11,63% | no disponible en la informacion | Hugging Face |
| `jaykwok/Qwen3-ASR-0.6B-JA-Anime-Galgame` | 0,6B | no disponible | 11,98% | 10,19% | no disponible en la informacion | Hugging Face |
| `TransWithAI/whisper-ja-1.5B-ct2` | 1,55B | no disponible | 10,08% | 7,66% | no disponible en la informacion | Hugging Face |

El modelo supera al checkpoint base de Cohere en 2,21 puntos porcentuales en ASMR y 1,05 en galgame, y supera a `Qwen/Qwen3-ASR-0.6B` en 3,87 y 4,28 puntos respectivamente. Frente a `TransWithAI/whisper-ja-1.5B-ct2`, queda 0,74 puntos por detrás en ASMR y 1,55 en galgame, pero con un tamaño 3,4 veces menor y un RTF aproximadamente 4 veces más bajo en GPU.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft que pueden restringir el uso comercial propietario; conviene revisar las implicaciones antes de integrarlo en productos cerrados.
- Sesgo de dominio: el modelo está ajustado a voces de galgame, anime y ASMR japoneses; su rendimiento fuera de esos dominios no está documentado y probablemente sea inferior.
- Riesgo de alucinación y bucles: la model card advierte de que los decodificadores autorregresivos sin protección pueden entrar en bucles con vocalizaciones no verbales rítmicas de contenido R18; la evaluación aplica un colapso de bucles n-grama, por lo que en producción conviene implementar salvaguardas similares.
- Rendimiento en R18: el CER en Nekopara R18 es de 38,34% en BF16, notablemente peor que en el resto de dominios; el modelo no es fiable en escenas adultas de ese tipo.
- Idioma único: solo soporta japonés; no se documenta multilingüismo.
- Contexto no disponible: la longitud de contexto no se especifica en la información proporcionada.
- Métricas limitadas: no se publican resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, al ser un modelo ASR.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lycs-selling-doors/cohere-transcribe-2.0-nano-ja-galgame-asmr
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Dataset de entrenamiento: https://huggingface.co/datasets/litagin/Galgame_Speech_ASR_16kHz
- Modelo comparable `jaykwok/Qwen3-ASR-1.7B-JA-Anime-Galgame`: https://huggingface.co/jaykwok/Qwen3-ASR-1.7B-JA-Anime-Galgame
- Modelo comparable `jaykwok/Qwen3-ASR-0.6B-JA-Anime-Galgame`: https://huggingface.co/jaykwok/Qwen3-ASR-0.6B-JA-Anime-Galgame
- Modelo comparable `Qwen/Qwen3-ASR-0.6B`: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo comparable `Qwen/Qwen3-ASR-1.7B`: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Modelo comparable `TransWithAI/whisper-ja-1.5B-ct2`: https://huggingface.co/TransWithAI/whisper-ja-1.5B-ct2
