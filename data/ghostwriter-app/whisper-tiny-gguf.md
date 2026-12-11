# ghostwriter-app/whisper-tiny-gguf

## Resumen

whisper-tiny-gguf es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) openai/whisper-tiny, publicada por el usuario ghostwriter-app para su uso con el runtime transcribe.cpp. El modelo original, desarrollado por OpenAI, es un transformer encoder-decoder especializado en transcripción de audio, detección de idioma y traducción de voz a texto en inglés. Esta versión cuantizada conserva la arquitectura y los pesos del modelo base, pero los empaqueta en GGUF para permitir inferencia eficiente en CPU y GPU a través de transcribe.cpp.

El modelo cuenta con 37.777.120 parámetros y procesa audio en ventanas de 30 segundos con decodificación por fragmentos para audio de mayor duración. Soporta más de 90 idiomas, incluyendo el castellano, y ofrece detección automática de idioma y traducción al inglés. Su reducido tamaño (entre 44 MB y 153 MB según cuantización) lo hace adecuado para despliegues en dispositivos con recursos limitados, aplicaciones de escritorio y entornos embebidos.

La relevancia de esta ficha radica en que permite evaluar rápidamente una alternativa ligera y de licencia Apache 2.0 para transcripción multilingüe, con métricas de WER publicadas por idioma y por cuantización, lo que facilita decisiones de despliegue informadas sin necesidad de ejecutar pruebas preliminares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 37.777.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos; decodificación por fragmentos para audio largo |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Más de 90 idiomas, incluyendo es, en, de, fr, it, pt, ru, zh, ja, ko, ar, hi y otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 0.4 GB |
| Libreria | transcribe.cpp |
| Modelo base | openai/whisper-tiny (commit 169d4a4, fijado el 2026-04-25) |
| Version validada | transcribe.cpp commit 0a26478 (2026-09-13) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper original: un transformer encoder-decoder con atención multi-cabeza estándar. El encoder procesa espectrogramas Mel de 80 canales extraídos de ventanas de audio de 30 segundos, y el decoder genera tokens de texto de forma autorregresiva. No se trata de un modelo MoE ni de una arquitectura híbrida SSM; es un transformer denso convencional. El modelo base fue entrenado por OpenAI con 680.000 horas de audio etiquetado y no etiquetado, según el paper original (arXiv:2212.04356). Esta conversión no introduce cambios arquitectónicos ni reentrenamiento: únicamente aplica cuantización sobre los pesos originales.

La innovación principal de esta publicación es el empaquetado GGUF para transcribe.cpp, un runtime ligero que permite ejecutar el modelo en CPU y GPU con soporte para Metal y Vulkan. El proceso de conversión se validó contra la implementación de referencia de transformers en el commit 0a26478 de transcribe.cpp. No se dispone de información sobre el dataset exacto de entrenamiento ni sobre si se aplicaron técnicas de RLHF o DPO, ya que el modelo base es un sistema ASR supervisado y no un modelo generativo de propósito general.

## Capacidades

- Transcripción automática de voz a texto en más de 90 idiomas, incluyendo castellano, inglés, alemán, francés, italiano, portugués, ruso, chino, japonés, coreano y árabe.
- Detección automática de idioma (lang_detect: true) para audio sin etiqueta previa.
- Traducción de voz a texto en inglés desde cualquier idioma soportado (translate: true).
- Generación de marcas de tiempo a nivel de segmento (timestamps: segment).
- Procesamiento de audio de larga duración mediante decodificación por fragmentos sobre ventanas de 30 segundos.
- No soporta streaming en tiempo real (streaming: false).
- No dispone de tool calling, function calling ni capacidades de agente multi-paso.
- No dispone de modo de razonamiento extendido ni capacidades de visión.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo puede procesar audio de larga duración mediante decodificación por fragmentos, generando texto con marcas de tiempo por segmento, lo que facilita la revisión y el alineado posterior con notas.
- Subtitulado automático de vídeos: gracias a la generación de timestamps a nivel de segmento y al soporte de más de 90 idiomas, se puede integrar en pipelines de creación de subtítulos para plataformas de contenido, con la ventaja de su reducido tamaño (44 MB en Q4_K_M).
- Aplicaciones de escritorio con transcripción local: al ejecutarse mediante transcribe.cpp con soporte para CPU, Metal y Vulkan, el modelo puede integrarse en aplicaciones de escritorio que requieran transcripción sin conexión y sin enviar audio a servidores externos.
- Dictado por voz en castellano: con un WER de 18,95% en FLEURS para español (cuantización Q8_0), es adecuado para aplicaciones de dictado en entornos controlados con audio de calidad razonable, aunque no para transcripción crítica sin revisión.
- Traducción de audio a inglés: el modelo puede recibir audio en cualquier idioma soportado y generar texto en inglés, útil para sistemas de subtitulado multilingüe o para la indexación de contenido audiovisual en inglés.
- Detección de idioma en grabaciones: la capacidad de lang_detect permite clasificar automáticamente el idioma de un audio antes de enrutarlo a un transcriptor especializado o a un sistema de atención al cliente multilingüe.
- Prototipado rápido de sistemas ASR: su reducido tamaño y su licencia Apache 2.0 permiten usarlo como baseline en experimentos de investigación o como componente de pruebas en pipelines de procesamiento de audio antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados de WER en LibriSpeech test-clean (2.620 enunciados, batch size 1, sin timestamps) por cuantización:

| Cuantizacion | WER LibriSpeech test-clean |
|---|---|
| F32 | 7,49% |
| F16 | 7,48% |
| Q8_0 | 7,52% |
| Q6_K | 7,54% |
| Q5_K_M | 7,82% |
| Q4_K_M | 7,78% |

El dato autoinformado por OpenAI para el mismo split es 7,54%. Los resultados por idioma en FLEURS (cuantización Q8_0) muestran una gran variabilidad: inglés 13,84% WER, español 18,95%, portugués 24,07%, italiano 31,24%, alemán 31,56%, francés 44,19%, ruso 35,64%, neerlandés 54,86%, polaco 54,22%, turco 47,98%, catalán 46,33%, gallego 59,44%. Para idiomas no latinos se reporta CER en algunos casos: japonés 39,38%, coreano 19,07%, chino 41,91%, tailandés 54,82%. Varios idiomas presentan WER superiores al 100%, lo que indica un rendimiento muy limitado en esas lenguas (por ejemplo, am 122,14%, kk 136,56%, sn 118,33%, cy 116,68%, is 115,88%).

Rendimiento de velocidad (RTF, real-time factor):

| Plataforma | CPU | Metal | Vulkan |
|---|---|---|---|
| Apple M4 Max | 125,58 | 267,80 | no disponible |
| AMD Ryzen 4750U | 39,75 | no disponible | 43,09 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en todas las cuantizaciones. El archivo Q4_K_M ocupa 44 MB, Q8_0 46 MB, F16 80 MB y F32 153 MB.
- GPU recomendadas: cualquier GPU con soporte para Metal (Apple Silicon) o Vulkan (AMD, Intel, NVIDIA). No se requieren GPU de datacenter como A100 o H100.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, así como en iGPU y en CPU exclusivamente.
- Opciones de despliegue: transcribe.cpp (runtime principal para el que se publica este GGUF). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: en Apple M4 Max con Metal, RTF de 267,80 (aproximadamente 268 veces más rápido que tiempo real); en CPU del mismo equipo, RTF de 125,58. En AMD Ryzen 4750U, RTF de 39,75 en CPU y 43,09 en Vulkan. Estos valores implican que el modelo puede transcribir audio en tiempo real con holgura en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech test-clean | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-tiny-gguf (este) | 37,7 M | Ventanas de 30 s | 7,49% (F32) / 7,52% (Q8_0) | Apache 2.0 | GGUF |
| openai/whisper-tiny (original) | 37,7 M | Ventanas de 30 s | 7,54% (autoinformado) | Apache 2.0 | Safetensors |
| openai/whisper-base | 74 M | Ventanas de 30 s | No disponible en la información proporcionada | Apache 2.0 | Safetensors |
| openai/whisper-small | 244 M | Ventanas de 30 s | No disponible en la información proporcionada | Apache 2.0 | Safetensors |

La comparativa se limita al modelo base original y a variantes de mayor tamaño de la familia Whisper, ya que no se dispone de datos de benchmarks de otros modelos ASR en la información proporcionada. El modelo aquí descrito ofrece un WER prácticamente idéntico al original en F32 y una degradación mínima en Q8_0 (0,03 puntos porcentuales), con la ventaja de un formato optimizado para transcribe.cpp.

## Limitaciones y advertencias

- Rendimiento muy desigual entre idiomas: aunque soporta más de 90 idiomas, el WER en FLEURS supera el 100% en numerosas lenguas (am, kk, sn, cy, is, hy, mn, ka, sd, so, ha, ln, tg, ne, uz, yo, etc.), lo que indica que la transcripción es prácticamente inutilizable en esos casos.
- El rendimiento en castellano (WER 18,95% en FLEURS con Q8_0) es aceptable para aplicaciones no críticas, pero requiere revisión humana en entornos de producción con requisitos de precisión alta.
- No soporta streaming en tiempo real (streaming: false), lo que limita su uso en aplicaciones de transcripción en vivo.
- No dispone de tool calling, function calling ni capacidades de agente, por lo que no es adecuado para tareas de razonamiento multi-paso ni para integración en pipelines de agentes.
- Riesgo de alucinación en audio con ruido, silencios prolongados o habla no inteligible; el modelo puede generar texto inventado en segmentos sin voz clara.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base Whisper de OpenAI tiene sus propias condiciones que deben verificarse; esta conversión no añade restricciones adicionales según la model card.
- El modelo está validado contra una versión concreta de transcribe.cpp (commit 0a26478); cambios en el runtime pueden afectar a la compatibilidad.
- No se dispone de información sobre sesgos específicos del modelo más allá de los conocidos en la familia Whisper (sesgo hacia inglés y hacia audio de calidad de estudio).
- El tamaño reducido del modelo (37,7 M de parámetros) implica una capacidad limitada para vocabulario técnico, nombres propios y acentos no estándar en comparación con variantes mayores de Whisper.

## Enlaces

- Hugging Face: https://huggingface.co/ghostwriter-app/whisper-tiny-gguf
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Commit del modelo base: https://huggingface.co/openai/whisper-tiny/commit/169d4a4
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/0a26478
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Descarga F32: https://huggingface.co/handy-computer/whisper-tiny-gguf/resolve/main/whisper-tiny-F32.gguf
- Descarga F16: https://huggingface.co/handy-computer/whisper-tiny-gguf/resolve/main/whisper-tiny-F16.gguf
- Descarga Q8_0: https://huggingface.co/handy-computer/whisper-tiny-gguf/resolve/main/whisper-tiny-Q8_0.gguf
- Descarga Q6_K: https://huggingface.co/handy-computer/whisper-tiny-gguf/resolve/main/whisper-tiny-Q6_K.gguf
- Descarga Q5_K_M: https://huggingface.co/handy-computer/whisper-tiny-gguf/resolve/main/whisper-tiny-Q5_K_M.gguf
- Descarga Q4_K_M: https://huggingface.co/handy-computer/whisper-tiny-gguf/resolve/main/whisper-tiny-Q4_K_M.gguf
