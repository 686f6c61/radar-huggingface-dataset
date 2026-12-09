# handy-computer/cohere-transcribe-2.0-gguf

## Resumen

cohere-transcribe-2.0-gguf es la conversión a formato GGUF del modelo CohereLabs/cohere-transcribe-2.0, desarrollada por handy-computer para su uso con transcribe.cpp, un motor de inferencia de reconocimiento automático del habla (ASR). Se trata de un modelo encoder-decoder de arquitectura FastConformer (encoder de 48 capas y 1280 de anchura) más un decoder Transformer GQA de 8 capas, con un total de 2.147.302.279 parámetros. Está pensado para transcripción offline multilingüe en 14 idiomas con marcas de tiempo a nivel de palabra.

El modelo resuelve el problema de la transcripción de voz precisa y con timestamps finos (resolución de 10 ms) sin dependencia de servicios en la nube, manteniendo una calidad casi idéntica entre cuantizaciones (todas las variantes quedan a menos de 0,03 puntos porcentuales del BF16 en LibriSpeech test-clean). Es relevante porque ofrece una alternativa Apache 2.0, ejecutable en CPU y GPU consumer, con soporte para estilos de transcripción verbatim o clean y detección automática de idioma.

Esta ficha se centra en la variante GGUF publicada por handy-computer, que empaqueta el modelo base en seis cuantizaciones (BF16, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) con tamaños que van de 4,34 GB a 1,40 GB. El repo acumula 275.995 descargas y 12 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder-decoder (encoder de 48 capas, 1280 de anchura; decoder Transformer GQA de 8 capas; cabezas CTC y de límites de palabra) |
| Parametros totales | 2.147.302.279 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | audio de entrada sin límite explícito (chunking interno cada 35 s); ventana de audio por chunk 35 s |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder de tipo FastConformer. El encoder consta de 48 capas con anchura 1280, y el decoder es un Transformer con atención GQA (grouped-query attention) de 8 capas. La decodificación es autorregresiva. Sobre capas intermedias del encoder se sitúan una cabeza CTC y una cabeza de límites de palabra que permiten generar marcas de tiempo a nivel de palabra con resolución de 10 ms. La entrada es audio WAV mono a 16 kHz; los audios largos se trocean internamente en puntos de baja energía y se recomponen, de modo que no hay límite de duración.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF/DPO. La model card del port menciona que el modelo base fue portado desde el commit upstream 2562dea y validado contra la referencia de Transformers en el commit 4a4e08f9 de transcribe.cpp el 2026-12-07. El port reproduce fielmente el comportamiento del modelo original: en la ruta de paridad CPU (BF16 promovido a F32, batch 1) las hipótesis coinciden con la referencia fp32 en las 2.620 utterances de LibriSpeech test-clean, y en CUDA BF16 difieren en solo 6.

## Capacidades

- Transcripción de voz a texto offline en 14 idiomas: inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, chino, japonés, coreano, vietnamita y árabe.
- Marcas de tiempo a nivel de palabra con resolución de 10 ms, útiles para subtitulado y alineación.
- Dos estilos de transcripción: verbatim (conserva muletillas, repeticiones y falsos arranques) y clean (los elimina; es el predeterminado).
- Detección automática de idioma (lang_detect: true), aunque en modo auto no se reporta el idioma detectado.
- Entrada de audio mono a 16 kHz; troceado interno de audios largos cada 35 s con reensamblado, sin límite de duración.
- Sin streaming (streaming: false) y sin traducción (translate: false).
- Diseñado para inferencia en CPU y GPU (ruta validada en CPU; soporte nativo en Metal y Vulkan).

## Casos de uso

- Subtitulado y generación de ficheros de subtítulos: las marcas de tiempo a nivel de palabra con resolución de 10 ms permiten generar archivos SRT/VTT alineados, y el estilo clean elimina muletillas para un texto más legible.
- Transcripción de reuniones y entrevistas: el troceado interno de audio largo (cada 35 s con reensamblado) permite procesar grabaciones de horas sin límite de duración, en CPU o GPU.
- Atención al cliente y análisis de llamadas: la transcripción verbatim conserva el contenido literal de la conversación, útil para auditoría y análisis de calidad, con soporte multilingüe para centros de contacto internacionales.
- Archivado y búsqueda de contenido audiovisual: la transcripción con timestamps permite indexar y buscar dentro de podcasts, vídeos y archivos de audio en 14 idiomas.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva, con despliegue local que evita enviar audio sensible a la nube.
- Procesamiento por lotes en servidores sin GPU: las cuantizaciones Q4_K_M (1,40 GB) y Q5_K_M (1,66 GB) permiten ejecutar la transcripción en CPU con un WER en LibriSpeech test-clean de 1,38 % y 1,36 % respectivamente, apenas 0,03 pp por encima del BF16.
- Investigación en ASR multilingüe: el modelo sirve como referencia reproducible con cuantizaciones documentadas y métricas FLEURS por idioma.

## Benchmarks y rendimiento

WER en LibriSpeech test-clean (split completo, 2.620 utterances, batch 8, sin timestamps, hint de idioma `en`, decodificado en CUDA, decodificación greedy, sin LM externo, estilo verbatim, normalizador EnglishTextNormalizer de Whisper):

| Cuantizacion | Tamano | WER LibriSpeech test-clean |
|---|---:|---:|
| BF16 | 4,34 GB | 1,35 % |
| F16 | 4,34 GB | 1,36 % |
| Q8_0 | 2,35 GB | 1,37 % |
| Q6_K | 1,84 GB | 1,37 % |
| Q5_K_M | 1,66 GB | 1,36 % |
| Q4_K_M | 1,40 GB | 1,38 % |

WER/CER en FLEURS con Q8_0 (split de test completo, 9.911 utterances):

| Idioma | Metrica | Valor |
|---|---|---|
| en | WER | 3,27 % |
| fr | WER | 3,68 % |
| de | WER | 3,31 % |
| it | WER | 1,99 % |
| es | WER | 2,92 % |
| pt | WER | 3,54 % |
| el | WER | 5,32 % |
| nl | WER | 4,48 % |
| pl | WER | 3,72 % |
| zh | CER | 7,63 % |
| ja | CER | 3,14 % |
| ko | CER | 4,05 % |
| vi | WER | 4,15 % |
| ar | WER | 9,19 % |

La media de 14 idiomas en FLEURS con Q8_0 es 4,31 %, por encima del 3,00 % de media FLEURS que Cohere publica en su datasheet (validación externa previa, normalización no publicada; los diacríticos del árabe por sí solos explican unos 0,4 pp de esa media). Cohere no publica cifra de LibriSpeech test-clean.

Rendimiento (RTF, real-time factor) en Ryzen 4750U:

| Ruta | RTF |
|---|---:|
| CPU | 5,08 |
| Vulkan | 9,41 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 1,5 GB (Q4_K_M) y 4,5 GB (BF16/F16), más overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; para BF16 se recomienda una GPU que soporte bf16 nativo (A100, H100, RTX 4090, etc.). La ruta validada de paridad es CPU.
- Cabe en GPU consumer: sí; las cuantizaciones Q4_K_M (1,40 GB) y Q5_K_M (1,66 GB) caben en cualquier GPU consumer moderna e incluso en iGPU.
- Opciones de despliegue: transcribe.cpp (compilado desde fuente); soporte nativo en Metal y Vulkan además de CPU. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTF de 5,08 en CPU (Ryzen 4750U) y 9,41 en Vulkan sobre el mismo equipo; es decir, en CPU se procesa aproximadamente 5 veces más rápido que tiempo real en ese hardware.
- Conversión de audio previa: es necesario convertir a WAV mono 16 kHz con ffmpeg si la entrada no tiene ese formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-gguf | 2.147 M | audio sin límite (chunks 35 s) | 14 | Apache 2.0 | GGUF |
| Whisper large-v3 | no disponible en la informacion | ventana de 30 s | ~99 | MIT (modelo original) | safetensors, GGUF |
| Whisper large-v3-turbo | no disponible en la informacion | ventana de 30 s | ~99 | MIT (modelo original) | safetensors, GGUF |

No se dispone en la información proporcionada de datos de benchmarks comparativos directos con Whisper u otros modelos ASR de la misma categoría, por lo que la comparación se limita a parámetros, idiomas, licencia y formato.

## Limitaciones y advertencias

- En modo de detección automática de idioma, las marcas de tiempo de chino y japonés se generan por palabra en lugar de por token; es un bug upstream que el port reproduce. Se recomienda pasar `-l zh` o `-l ja` explícitamente.
- En Metal y Vulkan los ficheros BF16/F16 se ejecutan nativamente en BF16 (y en Metal los matmuls usan tiles f16), por lo que las marcas de tiempo pueden diferir ligeramente de la CPU, que es el régimen de paridad validado.
- Las marcas de tiempo son más sensibles a la cuantización que el texto: para trabajo crítico de timing se recomienda Q8_0 o superior.
- No soporta streaming ni traducción; solo transcripción de audio ya grabado.
- El árabe presenta un WER notablemente superior (9,19 % en FLEURS con Q8_0), en parte por los diacríticos.
- La media FLEURS del port (4,31 %) está por encima de la media publicada por Cohere (3,00 %); las cifras no son directamente comparables por diferencias de normalización y validación.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0 y del runtime transcribe.cpp.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Commit upstream del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/commit/2562dea
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit validado de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/4a4e08f9
- Página de modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/cohere-transcribe-
