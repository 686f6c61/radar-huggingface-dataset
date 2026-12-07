# ghostwriter-app/whisper-medium-gguf

## Resumen

whisper-medium-gguf es una conversion al formato GGUF del modelo openai/whisper-medium para su uso con transcribe.cpp, un runtime de inferencia especializado en reconocimiento automatico del habla. Lo publica el usuario ghostwriter-app (con pesos enlazados al repositorio handy-computer/whisper-medium-gguf) y reproduce fielmente el modelo original de OpenAI, un transformer encoder-decoder de 763.874.400 parametros entrenado para transcripcion multilingue, deteccion de idioma y traduccion de voz a texto en ingles.

El modelo resuelve el problema de transcribir audio en 99 idiomas con un unico checkpoint, procesando ventanas de 30 segundos y decodificando audio largo por fragmentos (chunked long-form decoding). Su relevancia actual radica en que ofrece el rendimiento del Whisper medium original en un formato cuantizado que cabe en menos de 1 GB (Q8_0: 832 MB; Q4_K_M: 504 MB), lo que permite desplegarlo en CPU, GPU consumer y dispositivos Apple Silicon mediante Metal.

La ficha tecnica se apoya en los datos de la model card: conversiones F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M, con WER de 2,59-2,64 % en LibriSpeech test-clean, por debajo del 2,90 % que OpenAI reporta para el mismo split. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 763.874.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 segundos; decodificacion por fragmentos para audio largo |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper medium de OpenAI, un transformer encoder-decoder con atencion completa entrenado sobre pares audio-texto a gran escala y supervisado con tareas multitarea (transcripcion, deteccion de idioma y traduccion a ingles). La model card no detalla el volumen de tokens ni la composicion exacta del dataset; esa informacion corresponde a la publicacion original de OpenAI (arXiv:2212.04356). El checkpoint convertido procede del commit upstream abdf7c3 de openai/whisper-medium, fijado el 2026-04-25, y se valido contra la referencia de transformers en el commit 0a26478 de transcribe.cpp el 2026-09-13.

La innovacion de esta publicacion no esta en el entrenamiento sino en la conversion y el runtime: pesos GGUF optimizados para transcribe.cpp, con soporte de decodificacion por fragmentos para audio de duracion arbitraria, marcas de tiempo a nivel de segmento (timestamps: segment), deteccion de idioma (lang_detect: true) y traduccion a ingles (translate: true). El streaming no esta soportado (streaming: false). La cuantizacion Q4_K_M mantiene practicamente el mismo WER que F32 en LibriSpeech test-clean (2,59 % frente a 2,64 %).

## Capacidades

- Transcripcion automatica de voz multilingue en 99 idiomas con un unico modelo.
- Deteccion automatica del idioma del audio (lang_detect).
- Traduccion de voz a texto en ingles desde cualquier idioma soportado (translate).
- Generacion de marcas de tiempo a nivel de segmento.
- Decodificacion de audio largo mediante fragmentacion en ventanas de 30 segundos.
- Procesamiento por lotes (los resultados de WER se obtuvieron con batch size 1).
- Inferencia en CPU, Vulkan y Metal (Apple Silicon).
- No soporta streaming en tiempo real segun la model card.
- No dispone de tool calling, capacidades de agente ni vision; es exclusivamente ASR.

## Casos de uso

- Subtitulado automatico de video: el modelo genera marcas de tiempo por segmento, lo que permite producir ficheros de subtitulos alineados con el audio en 99 idiomas sin necesidad de un alineador externo.
- Transcripcion de reuniones y actas: con decodificacion por fragmentos puede procesar grabaciones de duracion arbitraria en ventanas de 30 segundos; la cuantizacion Q8_0 (832 MB) permite ejecutarlo en un portatil sin GPU dedicada.
- Traduccion de contenido audiovisual a ingles: la funcion translate convierte directamente audio en cualquier idioma soportado a texto en ingles, util para catalogar archivos multimedia multilingues.
- Indexacion y busqueda de archivos de audio: transcribir un corpus de podcasts o grabaciones y alimentar un motor de busqueda de texto completo; el WER de 3,8 % en espanol (FLEURS) y 4,64 % en ingles lo hace viable para recuperacion de informacion.
- Atencion al cliente con analitica de llamadas: transcribir conversaciones telefonicas para extraer metricas y detectar temas recurrentes; el modelo funciona en CPU (RTF 1,92 en Ryzen 4750U) y abarata el procesamiento por lotes.
- Accesibilidad: generar transcripciones en vivo o diferidas de clases, conferencias y eventos para personas con discapacidad auditiva, desplegando el modelo en un servidor modesto gracias a su tamano reducido.
- Procesamiento en dispositivos Apple: con Metal alcanza un RTF de 33,33 en un M4 Max, lo que permite transcribir audio localmente sin enviar datos a la nube, relevante para sectores con requisitos de privacidad.

## Benchmarks y rendimiento

WER en LibriSpeech test-clean (2.620 enunciados, batch size 1, sin marcas de tiempo):

| Cuantizacion | Tamano | WER LibriSpeech test-clean |
|---|---:|---:|
| F32 | 3,06 GB | 2,64 % |
| F16 | 1,54 GB | 2,63 % |
| Q8_0 | 832 MB | 2,64 % |
| Q6_K | 648 MB | 2,59 % |
| Q5_K_M | 583 MB | 2,62 % |
| Q4_K_M | 504 MB | 2,59 % |
| Referencia OpenAI (original) | no disponible | 2,90 % |

WER/CER en FLEURS con cuantizacion Q8_0 (seleccion de idiomas; CER en ja, ko, th, zh, km, lo, my):

| Idioma | Metrica | Valor Q8_0 |
|---|---|---:|
| Espanol (es) | WER | 3,80 |
| Ingles (en) | WER | 4,64 |
| Italiano (it) | WER | 4,17 |
| Portugues (pt) | WER | 5,07 |
| Aleman (de) | WER | 6,23 |
| Ruso (ru) | WER | 7,30 |
| Frances (fr) | WER | 8,07 |
| Catalan (ca) | WER | 8,02 |
| Polaco (pl) | WER | 8,59 |
| Japones (ja) | CER | 7,35 |
| Coreano (ko) | CER | 5,46 |
| Chino (zh) | CER | 13,13 |
| Tailandes (th) | CER | 16,08 |
| Hindi (hi) | WER | 26,09 |
| Arabe (ar) | WER | 21,90 |
| Georgiano (ka) | WER | 128,01 |
| Sinhala (sn) | WER | 134,28 |

Rendimiento (RTF, factor de tiempo real; mayor es mejor):

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 7,25 |
| Apple M4 Max | Metal | 33,33 |
| AMD Ryzen 4750U | CPU | 1,92 |
| AMD Ryzen 4750U | Vulkan | 4,08 |

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere aproximadamente 0,5 GB de memoria; Q8_0, unos 0,9 GB; F32, unos 3,1 GB. Cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU con soporte Vulkan (incluidas integradas AMD) o Metal en Apple Silicon; tambien funciona en CPU pura. No necesita A100 ni H100.
- Cabe en GPU consumer: si, desde GTX 1650 o superior, e incluso en iGPU con Vulkan.
- Opciones de despliegue: transcribe.cpp (runtime nativo de este formato); al ser un GGUF estandar de Whisper, tambien puede convertirse o usarse con herramientas compatibles con GGUF, aunque la validacion oficial se hizo contra transcribe.cpp.
- Latencia y throughput: RTF de 33,33 en M4 Max con Metal (unas 33 veces mas rapido que tiempo real) y 4,08 en Ryzen 4750U con Vulkan; en CPU pura, 7,25 en M4 Max y 1,92 en Ryzen 4750U. El streaming no esta soportado.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER LibriSpeech test-clean | Licencia | Formato |
|---|---:|---:|---:|---|---|
| whisper-medium-gguf (este) | 763,9 M | 99 | 2,59-2,64 % (segun cuantizacion) | Apache 2.0 | GGUF |
| openai/whisper-medium (original) | 763,9 M | 99 | 2,90 % (reportado por OpenAI) | Apache 2.0 | PyTorch/safetensors |
| openai/whisper-small | 244 M | 99 | no disponible en la informacion | Apache 2.0 | PyTorch/safetensors |
| openai/whisper-large-v3 | 1.550 M | 99 | no disponible en la informacion | Apache 2.0 | PyTorch/safetensors |

## Limitaciones y advertencias

- El WER se degrada drasticamente en idiomas de bajos recursos: georgiano (128,01), sinhala (134,28), uzbeco (115,02), amharico (116,27) o birmano (CER 117,51) no son utilizables en produccion sin revision humana.
- Riesgo de alucinacion en audio con silencios largos, ruido o musica; Whisper tiende a inventar texto en segmentos sin habla.
- No soporta streaming (streaming: false), por lo que no sirve para transcripcion en tiempo real sin procesar por bloques.
- El modelo solo traduce hacia ingles; no traduce entre dos idiomas distintos del ingles.
- Las marcas de tiempo son a nivel de segmento, no de palabra.
- El rendimiento en CPU sin aceleracion es limitado (RTF 1,92 en Ryzen 4750U, apenas por encima de tiempo real).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y citar la publicacion original de OpenAI.
- Los enlaces de descarga de la model card apuntan al repositorio handy-computer/whisper-medium-gguf, no al repositorio ghostwriter-app/whisper-medium-gguf; conviene confirmar la procedencia antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ghostwriter-app/whisper-medium-gguf
- Modelo base: https://huggingface.co/openai/whisper-medium
- Commit upstream del modelo base: https://huggingface.co/openai/whisper-medium/commit/abdf7c3
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/0a26478
- Repositorio de pesos referenciado: https://huggingface.co/handy-computer/whisper-medium-gguf
- Paper de Whisper: https://arxiv.org/abs/2212.04356
