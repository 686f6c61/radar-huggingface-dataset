# ghostwriter-app/whisper-base-gguf

## Resumen

whisper-base-gguf es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) openai/whisper-base, publicada por el usuario ghostwriter-app para su uso con el runtime transcribe.cpp. El modelo original lo desarrolló OpenAI y se presentó en el artículo Whisper (arXiv:2212.04356); esta versión empaqueta los pesos en distintos niveles de cuantización para ejecución local eficiente, sin necesidad de GPU dedicada. Con 72,6 millones de parámetros totales, es la variante "base" de la familia Whisper, pensada para transcripción rápida en entornos con recursos limitados.

El modelo resuelve tres tareas fundamentales: transcripción multilingüe (audio en cualquiera de los ~99 idiomas soportados a texto en el mismo idioma), detección automática del idioma y traducción de voz a texto en inglés (audio en cualquier idioma → texto en inglés). Su arquitectura es un transformer encoder-decoder que procesa ventanas de 30 segundos y permite decodificación por trozos para audio de larga duración. Es relevante para desarrolladores que necesitan un motor ASR ligero, desplegable en CPU, con licencia Apache 2.0 y un tamaño de repositorio de solo 0,7 GB.

La ficha se basa exclusivamente en la información de la model card y los metadatos de Hugging Face; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 72.610.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos; decodificación por trozos para audio largo |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ~99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transcribe.cpp) |
| Tamano del repositorio | 0,7 GB |
| Modelo base | openai/whisper-base (commit e37978b, fijado el 2026-04-25) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder con la arquitectura estándar de Whisper: el encoder procesa espectrogramas mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. La variante "base" emplea 72,6 millones de parámetros, lo que la sitúa en el escalón más ligero de la familia Whisper (por debajo de small, medium y large). El modelo original fue entrenado por OpenAI con 680.000 horas de audio supervisado multilingüe y multitarea, según el artículo arXiv:2212.04356; la model card de esta conversión no detalla la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

La innovación principal de esta publicación es la conversión a GGUF para el runtime transcribe.cpp, con validación frente a la referencia de transformers en el commit 0a26478 (2026-09-13). La model card incluye parámetros específicos del runtime: `streaming: false` (sin transcripción en tiempo real), `translate: true` (traducción a inglés), `lang_detect: true` (detección de idioma) y `timestamps: segment` (marcas temporales a nivel de segmento). Se ofrecen seis niveles de cuantización con degradación mínima en WER sobre LibriSpeech test-clean (5,11 % en F32 frente a 5,36 % en Q4_K_M).

## Capacidades

- Transcripción multilingüe de audio a texto en aproximadamente 99 idiomas, con detección automática del idioma de entrada.
- Traducción de voz a texto en inglés desde cualquier idioma soportado (`translate: true`).
- Marcas temporales a nivel de segmento (`timestamps: segment`), útiles para subtitulado y alineación.
- Procesamiento de audio de larga duración mediante decodificación por trozos sobre ventanas de 30 segundos.
- No soporta streaming en tiempo real (`streaming: false`): requiere audio completo o troceado manual.
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo puramente ASR.
- No soporta visión, audio generation ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado automático de vídeo: el modelo genera marcas temporales por segmento, lo que permite producir archivos SRT o VTT directamente a partir del audio, con la ventaja de un tamaño de 59-85 MB en cuantizaciones Q4_K_M/Q8_0 que cabe en cualquier máquina.
- Transcripción de reuniones y notas de voz: con ventanas de 30 segundos y decodificación por trozos, puede procesar grabaciones largas en CPU; el WER de 9,88 % en inglés (FLEURS) lo hace adecuado para actas internas no críticas.
- Traducción de contenido audiovisual al inglés: la capacidad `translate: true` permite convertir entrevistas o podcasts en otros idiomas a texto inglés sin pipeline separado, útil para equipos internacionales.
- Indexación y búsqueda de archivos de audio: transcribir un archivo histórico de grabaciones para hacerlo buscable, aprovechando el bajo coste de ejecución en CPU (RTF de 19,33 en Ryzen 4750U con CPU).
- Prototipado y aplicaciones embebidas: el modelo Q4_K_M (59 MB) puede integrarse en aplicaciones de escritorio o dispositivos con recursos limitados, usando el runtime transcribe.cpp sin dependencias de Python.
- Detección de idioma en pipelines de enrutamiento: la capacidad `lang_detect: true` permite clasificar el idioma de un audio entrante antes de derivarlo a un transcriptor especializado o a un traductor.
- Accesibilidad: generación de transcripciones para contenido educativo o institucional en español (WER 11,15 % en FLEURS) y otras lenguas europeas con WER moderado (italiano 17,26 %, alemán 19,69 %, francés 27,91 %).

## Benchmarks y rendimiento

Resultados de WER sobre LibriSpeech test-clean (2.620 enunciados, batch size 1, sin timestamps) según la model card:

| Cuantizacion | WER LibriSpeech test-clean |
|---|---|
| F32 | 5,11 % |
| F16 | 5,10 % |
| Q8_0 | 5,12 % |
| Q6_K | 5,11 % |
| Q5_K_M | 5,19 % |
| Q4_K_M | 5,36 % |

El dato autodeclarado por OpenAI para el mismo split es 5,009 %. La model card advierte que ambas cifras son WER de formato corto.

Resultados de WER/CER sobre FLEURS (cuantización Q8_0) para una selección de idiomas:

| Idioma | Metrica | Valor |
|---|---|---|
| en | WER | 9,88 % |
| es | WER | 11,15 % |
| pt | WER | 13,91 % |
| it | WER | 17,26 % |
| de | WER | 19,69 % |
| ru | WER | 22,92 % |
| fr | WER | 27,91 % |
| ca | WER | 29,48 % |
| tr | WER | 31,09 % |
| pl | WER | 35,68 % |
| nl | WER | 36,75 % |
| id | WER | 38,02 % |
| sv | WER | 42,40 % |
| uk | WER | 42,03 % |
| vi | WER | 42,60 % |
| fi | WER | 49,46 % |
| nb | WER | 49,26 % |
| fil | WER | 49,32 % |
| gl | WER | 50,06 % |
| ar | WER | 52,74 % |
| ur | WER | 55,42 % |
| ta | WER | 58,84 % |
| el | WER | 59,14 % |
| ro | WER | 62,16 % |
| da | WER | 63,85 % |
| hr | WER | 64,23 % |
| he | WER | 65,56 % |
| sk | WER | 65,77 % |
| sr | WER | 69,25 % |
| bg | WER | 70,53 % |
| cs | WER | 70,14 % |
| bs | WER | 71,53 % |
| hu | WER | 72,26 % |
| sl | WER | 77,90 % |
| az | WER | 81,22 % |
| et | WER | 81,71 % |
| mi | WER | 81,65 % |
| af | WER | 83,05 % |
| lv | WER | 84,60 % |
| fa | WER | 87,72 % |
| oc | WER | 88,62 % |
| lt | WER | 91,78 % |
| be | WER | 92,72 % |
| jv | WER | 93,07 % |
| cy | WER | 98,19 % |
| is | WER | 99,32 % |
| kk | WER | 99,79 % |
| hi | WER | 100,01 % |
| as | WER | 100,60 % |
| gu | WER | 100,40 % |
| mr | WER | 100,42 % |
| sw | WER | 100,69 % |
| bn | WER | 100,73 % |
| ne | WER | 101,15 % |
| pa | WER | 101,13 % |
| ps | WER | 101,19 % |
| te | WER | 101,77 % |
| kn | WER | 102,88 % |
| ml | WER | 102,84 % |
| ln | WER | 102,73 % |
| sd | WER | 103,23 % |
| mt | WER | 103,46 % |
| yo | WER | 103,28 % |
| so | WER | 107,06 % |
| lb | WER | 107,78 % |
| tg | WER | 108,30 % |
| ha | WER | 108,15 % |
| uz | WER | 111,42 % |
| ka | WER | 117,78 % |
| mn | WER | 124,42 % |
| hy | WER | 127,56 % |
| sn | WER | 134,76 % |
| ja | CER | 25,28 % |
| ko | CER | 12,98 % |
| zh | CER | 36,21 % |
| th | CER | 38,10 % |
| km | CER | 134,48 % |
| lo | CER | 104,35 % |
| my | CER | 130,63 % |

Rendimiento de velocidad (RTF, menor es mejor):

| Plataforma | Backend | RTF |
|---|---|---|
| Apple M4 Max | CPU | 70,14 |
| Apple M4 Max | Metal | 193,07 |
| AMD Ryzen 4750U | CPU | 19,33 |
| AMD Ryzen 4750U | Vulkan | 29,02 |

## Requisitos de hardware

- VRAM estimada: el modelo completo en F32 ocupa 292 MB; en Q4_K_M, 59 MB. Cabe en cualquier GPU con más de 1 GB de VRAM, e incluso en iGPU.
- GPU recomendadas: cualquier GPU moderna sirve; para máximo throughput, una RTX 4090 o A100 no aportan ventaja significativa por el reducido tamaño. El backend Metal en Apple M4 Max muestra un RTF de 193,07 (más lento que CPU en este caso concreto, según los datos de la model card).
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo (GTX 1050, RTX 3060, etc.) e incluso en CPU pura.
- Opciones de despliegue: runtime transcribe.cpp (librería nativa); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: RTF de 19,33 en CPU Ryzen 4750U y 70,14 en CPU M4 Max; con Vulkan en Ryzen 4750U, RTF de 29,02. Valores más bajos indican mayor velocidad relativa al audio de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-base-gguf (este) | 72,6 M | Ventanas de 30 s | 5,11 % (F32) | Apache 2.0 | Hugging Face, GGUF |
| openai/whisper-base | 72,6 M | Ventanas de 30 s | 5,009 % (autodeclarado) | Apache 2.0 | Hugging Face |
| whisper-small | ~244 M | Ventanas de 30 s | no disponible en la información | Apache 2.0 | Hugging Face |
| whisper-tiny | ~39 M | Ventanas de 30 s | no disponible en la información | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de whisper-small ni whisper-tiny en la información proporcionada; la comparativa se limita a la familia Whisper y a los datos de la model card.

## Limitaciones y advertencias

- Sin streaming: `streaming: false` impide transcripción en tiempo real; requiere audio completo o troceado manual.
- WER elevado en muchos idiomas: por encima del 100 % en varios idiomas (am, hy, ka, mn, sn, etc.), lo que hace inviable su uso en producción para esas lenguas sin un modelo mayor.
- Riesgo de alucinación: como todo modelo generativo, puede inventar texto en segmentos con ruido, silencios o audio de baja calidad; la model card no documenta mitigaciones específicas.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al ser un modelo entrenado por OpenAI con datos web, es probable que herede sesgos de acento y dominio, pero no se cuantifican.
- Limitación de contexto: ventanas fijas de 30 segundos; la decodificación por trozos puede perder coherencia en fronteras entre segmentos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar la procedencia del modelo base y las condiciones de OpenAI para whisper-base.
- Runtime específico: los pesos GGUF están pensados para transcribe.cpp; no se garantiza compatibilidad con llama.cpp u otros runtimes GGUF.
- Idiomas con CER en lugar de WER (ja, ko, zh, th, km, lo, my): las métricas no son directamente comparables con las de WER.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ghostwriter-app/whisper-base-gguf
- Modelo base: https://huggingface.co/openai/whisper-base
- Commit del modelo base: https://huggingface.co/openai/whisper-base/commit/e37978b
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación: https://github.com/handy-computer/transcribe.cpp/tree/0a26478
- Artículo Whisper: https://arxiv.org/abs/2212.04356
- Descarga F32: https://huggingface.co/handy-computer/whisper-base-gguf/resolve/main/whisper-base-F32.gguf
- Descarga F16: https://huggingface.co/handy-computer/whisper-base-gguf/resolve/main/whisper-base-F16.gguf
- Descarga Q8_0: https://huggingface.co/handy-computer/whisper-base-gguf/resolve/main/whisper-base-Q8_0.gguf
- Descarga Q6_K: https://huggingface.co/handy-computer/whisper-base-gguf/resolve/main/whisper-base-Q6_K.gguf
- Descarga Q5_K_M: https://huggingface.co/handy-computer/whisper-base-gguf/resolve/main/whisper-base-Q5_K_M.gguf
- Descarga Q4_K_M: https://huggingface.co/handy-computer/whisper-base-gguf/resolve/main/whisper-base-Q4_K_M.gguf
