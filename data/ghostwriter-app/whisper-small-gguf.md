# ghostwriter-app/whisper-small-gguf

## Resumen

whisper-small-gguf es una conversión a formato GGUF del modelo OpenAI Whisper small, publicada por el usuario ghostwriter-app para su uso con el runtime transcribe.cpp (derivado de whisper.cpp). Se trata de un modelo de reconocimiento automático del habla (ASR) de arquitectura transformer encoder-decoder con 241.751.392 parámetros, diseñado originalmente por OpenAI para transcripción multilingüe, detección de idioma y traducción de voz a texto en inglés.

El modelo resuelve el problema de transcribir audio en 99 idiomas y traducirlo al inglés, operando sobre ventanas de 30 segundos con decodificación por trozos para audio de larga duración. Su relevancia actual radica en que la conversión a GGUF permite ejecutarlo en hardware de consumo con cuantizaciones que van desde 172 MB (Q4_K_M) hasta 969 MB (F32), manteniendo una tasa de error de palabra (WER) prácticamente idéntica a la del modelo original en LibriSpeech test-clean (3,33 % en Q8_0 frente al 3,432 % reportado por OpenAI).

La ficha describe una conversión, no un modelo nuevo: la arquitectura, los pesos y el comportamiento subyacente son los de openai/whisper-small, fijado en el commit 973afd2 del repositorio original y validado contra la referencia de transformers en el commit 0a26478 de transcribe.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.751.392 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos con decodificacion por trozos para audio largo |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Tamano del repositorio | 2,3 GB |
| Libreria de inferencia | transcribe.cpp |
| Modelo base | openai/whisper-small (commit 973afd2, fijado el 2026-04-25) |
| Validacion | transcribe.cpp commit 0a26478, 2026-09-13 |
| Streaming | No |
| Traduccion | Si (cualquier idioma soportado a ingles) |
| Deteccion de idioma | Si |
| Marcas de tiempo | Por segmento |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper small de OpenAI: un transformer encoder-decoder con 241,7 millones de parámetros que procesa espectrogramas de audio en ventanas de 30 segundos. El encoder transforma el audio en representaciones latentes y el decoder genera tokens de texto de forma autorregresiva, con tokens especiales para detección de idioma, transcripción y traducción. Para audio de más de 30 segundos, el runtime aplica decodificación por trozos (chunked long-form decoding).

Esta publicación no entrena ni ajusta el modelo: es una conversión de pesos a GGUF realizada a partir del commit 973afd2 de openai/whisper-small, fijado el 2026-04-25, y validada contra la implementación de referencia de transformers en el commit 0a26478 de transcribe.cpp el 2026-09-13. No se dispone de información sobre los datos de entrenamiento originales en la documentación proporcionada; se remite al paper de Whisper (arXiv 2212.04356) para los detalles del corpus de 680.000 horas utilizado por OpenAI. El autor no documenta procesos de RLHF ni DPO, que no forman parte del pipeline de Whisper.

La innovación práctica de esta conversión es la disponibilidad de seis niveles de cuantización GGUF con degradación mínima: en LibriSpeech test-clean, F32 obtiene 3,34 % de WER, F16 y Q8_0 y Q6_K obtienen 3,33 %, Q5_K_M 3,37 % y Q4_K_M 3,40 %, lo que permite reducir el tamaño de 969 MB a 172 MB sin pérdida apreciable de precisión.

## Capacidades

- Transcripción automática de voz a texto en 99 idiomas, con ventanas de 30 segundos y decodificación por trozos para audio de larga duración.
- Detección automática del idioma del audio (lang_detect: true).
- Traducción de voz a texto en inglés desde cualquiera de los idiomas soportados (translate: true).
- Generación de marcas de tiempo a nivel de segmento (timestamps: segment).
- Procesamiento de audio por lotes con tamaño de batch 1 en la validación reportada.
- No soporta streaming (streaming: false).
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo puramente ASR.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- No procesa visión ni audio más allá de la transcripción; no genera audio.

## Casos de uso

- Transcripción de reuniones y videoconferencias: el modelo procesa audio de 30 segundos por ventana con decodificación por trozos, lo que permite transcribir grabaciones completas de forma local en un portátil con la cuantización Q4_K_M (172 MB) y marcas de tiempo por segmento para generar actas indexadas.
- Subtitulado automático de vídeo: la generación de marcas de tiempo por segmento y el soporte de 99 idiomas permiten crear pistas de subtítulos en el idioma original y, mediante la función de traducción, en inglés, integrándose en pipelines de postproducción sin depender de servicios en la nube.
- Atención al cliente y análisis de llamadas: la transcripción local con Q8_0 (270 MB, WER 3,33 % en LibriSpeech) permite procesar grabaciones de call centers en hardware de consumo, manteniendo los datos de los clientes dentro de la infraestructura propia y cumpliendo requisitos de privacidad.
- Dictado y accesibilidad: integrado en aplicaciones de escritorio mediante transcribe.cpp, el modelo ofrece dictado por voz en tiempo casi real (RTF de 20,63 en CPU de M4 Max y 5,86 en Ryzen 4750U) para usuarios con discapacidades motoras o en entornos manos libres.
- Investigación lingüística y creación de corpus: la cobertura de 99 idiomas y las métricas WER/CER publicadas por idioma en FLEURS permiten seleccionar el modelo para lenguas con buen rendimiento (español 5,92 %, italiano 7,97 %, portugués 7,65 %, alemán 9,86 %) y descartar las de alto error (mongol 142,37 %, georgiano 130,64 %, sn 132,9 %).
- Traducción de contenido audiovisual a inglés: la función de traducción integrada convierte audio en cualquier idioma soportado a texto en inglés, útil para la localización de pódcast y material formativo sin un pipeline separado de ASR y traducción.
- Procesamiento por lotes en servidores sin GPU: con Q4_K_M (172 MB) y el backend Vulkan o CPU de transcribe.cpp, el modelo puede transcribir colas de archivos de audio en servidores modestos, con un RTF de 5,86 en CPU Ryzen 4750U y 11,7 con Vulkan.

## Benchmarks y rendimiento

WER en LibriSpeech test-clean (2.620 enunciados, batch 1, sin marcas de tiempo), según la model card:

| Cuantizacion | Tamano | WER LibriSpeech test-clean |
|---|---:|---:|
| F32 | 969 MB | 3,34 % |
| F16 | 493 MB | 3,33 % |
| Q8_0 | 270 MB | 3,33 % |
| Q6_K | 212 MB | 3,33 % |
| Q5_K_M | 194 MB | 3,37 % |
| Q4_K_M | 172 MB | 3,40 % |
| Referencia OpenAI (whisper-small) | no disponible | 3,432 % |

WER/CER en FLEURS por idioma con Q8_0 (seleccion de los idiomas con mejor y peor resultado; la model card incluye la tabla completa):

| Idioma | Metrica | Q8_0 |
|---|---|---:|
| Espanol (es) | WER | 5,92 |
| Ingles (en) | WER | 6,51 |
| Portugues (pt) | WER | 7,65 |
| Italiano (it) | WER | 7,97 |
| Aleman (de) | WER | 9,86 |
| Ruso (ru) | WER | 11,90 |
| Frances (fr) | WER | 13,30 |
| Catalan (ca) | WER | 14,19 |
| Japones (ja) | CER | 12,81 |
| Coreano (ko) | CER | 7,70 |
| Chino (zh) | CER | 23,06 |
| Tailandes (th) | CER | 22,55 |
| Georgiano (ka) | WER | 130,64 |
| Mongol (mn) | WER | 142,37 |

Rendimiento de inferencia (factor de tiempo real, RTF):

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 20,63 |
| Apple M4 Max | Metal | 88,77 |
| AMD Ryzen 4750U | CPU | 5,86 |
| AMD Ryzen 4750U | Vulkan | 11,70 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 172 MB (Q4_K_M) y 969 MB (F32); el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte Metal o Vulkan; no requiere A100 ni H100. En Apple M4 Max el backend Metal alcanza un RTF de 88,77 y el backend CPU 20,63.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones, incluidas GTX 1050, RTX 3050 o inferiores; también funciona en CPU pura (RTF 5,86 en Ryzen 4750U).
- Opciones de despliegue: transcribe.cpp (runtime oficial de esta conversión, con backends CPU, Metal y Vulkan). No se documentan otros runtimes en la información disponible.
- Latencia y throughput: RTF de 5,86 con CPU Ryzen 4750U y 11,70 con Vulkan; 20,63 con CPU de M4 Max y 88,77 con Metal. Un RTF superior a 1 indica procesamiento más rápido que tiempo real.
- Almacenamiento: el repositorio completo ocupa 2,3 GB, pero basta descargar un único archivo GGUF de entre 172 MB y 969 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | WER LibriSpeech test-clean | Licencia | Formato |
|---|---|---:|---|---:|---|---|
| whisper-small-gguf (esta ficha) | 241,7 M | 30 s por ventana, decodificacion por trozos | 99 | 3,33 % (Q8_0) | Apache 2.0 | GGUF |
| openai/whisper-small | 241,7 M | 30 s por ventana, decodificacion por trozos | 99 | 3,432 % (reportado por OpenAI) | Apache 2.0 | Safetensors |
| openai/whisper-base | 74 M | 30 s por ventana | 99 | no disponible en la informacion | Apache 2.0 | Safetensors |
| openai/whisper-medium | 769 M | 30 s por ventana | 99 | no disponible en la informacion | Apache 2.0 | Safetensors |

La comparación con whisper-base y whisper-medium se ofrece por categoría (misma familia y tarea), pero no se dispone de sus cifras de WER ni de sus requisitos de hardware en la información proporcionada. Frente a openai/whisper-small, la conversión GGUF mantiene la precisión (3,33 % frente a 3,432 %) con un tamaño hasta 5,6 veces menor en Q4_K_M (172 MB frente a 969 MB en F32).

## Limitaciones y advertencias

- El modelo es una conversión del original; cualquier sesgo presente en openai/whisper-small se hereda sin cambios. No se documentan evaluaciones de sesgo en la información disponible.
- Riesgo de alucinación: Whisper puede generar texto plausible en segmentos con silencio, ruido o audio musical; no se documentan mitigaciones específicas en esta conversión.
- Rendimiento muy desigual por idioma: el WER en FLEURS supera el 100 % en varios idiomas (mongol 142,37 %, georgiano 130,64 %, sn 132,9 %, am 128,3 %, uz 114,92 %, sd 112,24 %), lo que hace inviable su uso en producción para esas lenguas.
- El CER en escrituras no latinas es elevado en algunos casos (japonés 12,81 %, chino 23,06 %, tailandés 22,55 %), aunque mejor que el WER de los idiomas con peor resultado.
- No soporta streaming: la transcripción se realiza sobre ventanas de 30 segundos, lo que introduce latencia en aplicaciones de tiempo real estricto.
- Ventana de audio limitada a 30 segundos por chunk; el audio largo depende de la decodificación por trozos del runtime y puede degradarse en fronteras entre chunks.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar el aviso de licencia y la atribución a OpenAI y al autor de la conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor (ghostwriter-app) no es el mismo que el del repositorio de referencia de transcribe.cpp (handy-computer); conviene verificar la integridad de los pesos antes de usarlos en producción.
- La fecha de creación del repositorio (2026-12-06) es posterior a la de validación declarada (2026-09-13); se recomienda contrastar los hashes de los archivos con el repositorio de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/ghostwriter-app/whisper-small-gguf
- Modelo base: https://huggingface.co/openai/whisper-small
- Commit del modelo base: https://huggingface.co/openai/whisper-small/commit/973afd2
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/0a26478
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio de referencia de la conversion (handy-computer): https://huggingface.co/handy-computer/whisper-small-gguf
