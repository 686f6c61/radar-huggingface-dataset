# Allinsama/handy-computer__parakeet-ultra-gguf

## Resumen

Parakeet Ultra en formato GGUF es la conversion para transcribe.cpp de `moondream/parakeet-ultra`, un modelo de reconocimiento automatico del habla (ASR) offline desarrollado por Moondream como version post-entrenada de `nvidia/parakeet-tdt-0.6b-v3`. Mantiene la misma arquitectura FastConformer con decodificador transductor TDT, el mismo tokenizador y aproximadamente 627 millones de parametros en el repositorio, pero mejora las tasas de error respecto a v3 en ingles y en todos los idiomas FLEURS medidos.

El modelo resuelve transcripcion multilingue de audio de 16 kHz mono WAV a texto con puntuacion y mayusculas, en 25 idiomas europeos, e incorpora una cabeza de deteccion de actividad vocal que segmenta grabaciones largas en fragmentos de hasta 30 segundos. Es relevante ahora porque la cuantizacion GGUF reduce el peso de 2,51 GB (F32) a 486 MB (Q4_K_M) con una degradacion de WER inferior a 0,02 puntos porcentuales en LibriSpeech test-clean, lo que permite ejecutar ASR de calidad en hardware modesto mediante CPU, Metal o Vulkan.

No es un modelo de streaming ni traduce: trabaja por lotes sobre audio completo, aunque admite deteccion de idioma y timestamps a nivel de token. La ficha describe la variante cuantizada publicada por el usuario Allinsama bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + decodificador transductor TDT + cabeza de actividad vocal |
| Parametros totales | 627.265.543 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (segmentacion en tramos de hasta 30 s mediante VAD) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 25: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (libreria transcribe.cpp) |

## Arquitectura y entrenamiento

Se trata de un modelo de reconocimiento del habla con encoder FastConformer y decodificador transductor TDT (Token-and-Duration Transducer). Sobre esa base, Moondream aplico un post-entrenamiento al checkpoint `parakeet-tdt-0.6b-v3` de NVIDIA, conservando arquitectura, tokenizador y numero de parametros. El modelo incorpora ademas una cabeza ligera de deteccion de actividad vocal que utiliza para cortar grabaciones largas en pausas y producir segmentos de como maximo 30 segundos, replicando el comportamiento del motor kestrel 0.9.1 de Moondream.

La entrada es audio WAV mono a 16 kHz y la salida es transcripcion con puntuacion, mayusculas y, opcionalmente, timestamps a nivel de token. La decodificacion es greedy del transductor sin modelo de lenguaje externo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La validacion numerica de la conversion GGUF se realizo frente a la referencia kestrel 0.9.1 (Photon) en el commit `08f9e6f0` de transcribe.cpp, fijada el 5 de octubre de 2026, a partir del commit upstream `73175eb` del modelo base (4 de octubre de 2026).

## Capacidades

- Transcripcion de voz a texto offline en 25 idiomas europeos, incluyendo espanol, ingles, aleman, frances, italiano, portugues, ruso, ucraniano, neerlandes, polaco y griego.
- Salida con puntuacion y mayusculas.
- Timestamps a nivel de token (campo `timestamps: token`).
- Deteccion automatica de idioma (`lang_detect: true`), con opcion de indicar pista de idioma.
- Segmentacion de audio largo mediante cabeza de actividad vocal en fragmentos de hasta 30 segundos.
- Decodificacion por lotes; no soporta streaming (`streaming: false`).
- No traduce (`translate: false`): la salida permanece en el idioma hablado.
- No incluye tool calling, function calling, razonamiento multi-paso ni capacidades de agentes, al ser un modelo puramente ASR.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo procesa grabaciones largas segmentandolas automaticamente por pausas en tramos de hasta 30 segundos, con timestamps por token que facilitan la alineacion con notas o subtitulos.
- Subtitulado y transcripcion de contenido audiovisual: entrada en 16 kHz mono WAV convertida con ffmpeg y salida con puntuacion y marcas temporales por token utilizable para generar archivos de subtitulos.
- Atencion al cliente y analisis de llamadas: transcripcion por lotes de grabaciones telefonicas en espanol, italiano, frances o aleman con WER en FLEURS entre 2,34 y 4,66 en Q8_0, suficiente para alimentar analisis de calidad y deteccion de temas.
- Archivado y busqueda de audio historico: ejecucion en CPU con cuantizaciones Q4_K_M (486 MB) o Q5_K_M (550 MB) permite transcribir grandes volumenes en servidores sin GPU.
- Asistentes de voz y dictado en local: integracion en aplicaciones de escritorio mediante transcribe.cpp con aceleracion Metal en Apple Silicon (RTF 189,12 en M4 Max) o Vulkan en equipos AMD (RTF 23,0 en Ryzen 4750U).
- Investigacion en linguistica y analisis multilingue: cobertura de 25 idiomas con un unico modelo de 627 M de parametros simplifica la comparacion de corpus en varias lenguas, aunque los idiomas balticos, eslavos del sur y griego presentan WER sensiblemente mayores.
- Pipelines de transcripcion en entornos con privacidad estricta: al ser offline y con licencia CC-BY-4.0, los datos de audio no salen del sistema donde se ejecuta.

## Benchmarks y rendimiento

WER en LibriSpeech test-clean (2.620 enunciados, batch 8, timestamps none, pista de idioma `en`, decodificado en CUDA, transcribe.cpp commit `021aa17d`):

| Cuantizacion | Tamano | WER LibriSpeech test-clean |
|---|---:|---:|
| F32 | 2,51 GB | 1,80 % |
| F16 | 1,26 GB | 1,80 % |
| Q8_0 | 740 MB | 1,80 % |
| Q6_K | 611 MB | 1,81 % |
| Q5_K_M | 550 MB | 1,81 % |
| Q4_K_M | 486 MB | 1,82 % |

La referencia kestrel 0.9.1 obtiene 1,80 % en el mismo manifiesto; la model card de Moondream informa de 1,41 % en el mismo split con el normalizador del Open ASR Leaderboard. En 11 charlas completas de TED-LIUM 3 segmentadas con la cabeza VAD, F32 obtiene 2,22 % (identico a kestrel) y todas las cuantizaciones quedan dentro de 0,05 puntos porcentuales.

WER en FLEURS con Q8_0:

| Idioma | WER |
|---|---:|
| it | 2,34 |
| es | 3,06 |
| pt | 4,16 |
| en | 4,26 |
| de | 4,58 |
| fr | 4,66 |
| ru | 5,63 |
| uk | 5,71 |
| pl | 6,16 |
| nl | 6,70 |
| sk | 7,83 |
| ro | 10,12 |
| cs | 11,04 |
| bg | 11,04 |
| fi | 11,14 |
| hr | 11,30 |
| sv | 12,83 |
| hu | 13,09 |
| et | 14,44 |
| da | 15,98 |
| mt | 17,01 |
| lt | 17,06 |
| lv | 18,04 |
| sl | 18,98 |
| el | 32,25 |

Throughput medido en transcribe.cpp (RTF, mayor es mejor): M4 Max 35,03 en CPU y 189,12 en Metal; Ryzen 4750U 13,29 en CPU y 23,0 en Vulkan.

## Requisitos de hardware

- VRAM estimada: 486 MB a Q4_K_M, 550 MB a Q5_K_M, 611 MB a Q6_K, 740 MB a Q8_0, 1,26 GB a F16 y 2,51 GB a F32, sin contar buffers de activacion.
- GPU recomendadas: no se especifican modelos concretos de GPU de datacenter en la informacion disponible; si se documentan aceleracion Metal en Apple Silicon (M4 Max) y Vulkan en GPUs AMD integradas o de escritorio (Ryzen 4750U).
- Cabe en GPU de consumo: si; con menos de 1 GB de VRAM en cuantizaciones Q4_K_M a Q8_0 y en cualquier GPU moderna, y tambien en CPU sin GPU dedicada.
- Opciones de despliegue: transcribe.cpp (compilacion con CMake, binario `transcribe-cli`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 35,03 (CPU) y 189,12 (Metal) en M4 Max; 13,29 (CPU) y 23,0 (Vulkan) en Ryzen 4750U. En el M4 Max con Metal el procesado es aproximadamente 189 veces mas rapido que tiempo real.
- Requisito de entrada: audio WAV mono a 16 kHz; conversiones desde otros formatos con `ffmpeg -ar 16000 -ac 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Parakeet Ultra GGUF (este) | 627 M | 25 | 1,80 % (transcribe.cpp, F32/Q8_0) | CC-BY-4.0 | GGUF en Hugging Face |
| parakeet-tdt-0.6b-v3 (NVIDIA) | ~600 M | 25 | no disponible en esta informacion | no disponible | Hugging Face (nvidia) |
| moondream/parakeet-ultra (original) | ~600 M | 25 | 1,41 % (Open ASR Leaderboard normalizer) | CC-BY-4.0 | Hugging Face |

La model card indica que Parakeet Ultra mejora a v3 en ingles y en todos los idiomas FLEURS medidos, con el mismo tamano, idiomas y API. No se aportan datos de benchmarks de otros modelos ASR comparables (por ejemplo Whisper), por lo que no se incluyen cifras adicionales.

## Limitaciones y advertencias

- No es un modelo de streaming: no puede transcribir audio en tiempo real por bloques, solo archivos completos.
- No traduce: la salida mantiene el idioma de entrada.
- El rendimiento cae drasticamente en varios idiomas: WER de 32,25 en griego, 18,98 en esloveno, 18,04 en leton y 17,06 en lituano en FLEURS (Q8_0), frente a 2,34 en italiano o 3,06 en espanol. Para esos idiomas el uso en produccion requiere revision humana.
- La deteccion automatica de idioma puede confundirse en audios cortos o con cambio de idioma dentro de la grabacion.
- Como todo modelo ASR, puede alucinar texto en segmentos con ruido, silencios o musica; la cabeza VAD mitiga el problema en grabaciones largas pero no lo elimina.
- Requiere audio en WAV mono a 16 kHz; no realiza remuestreo ni conversion de formato internamente.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero obliga a citar la fuente; ademas, el rastreo de responsabilidad para modelos derivados debe revisarse en el NOTICE del repositorio.
- El repositorio es una conversion de terceros (usuario Allinsama) y la model card enlaza rutas del repositorio `handy-computer/parakeet-ultra-gguf`, no del espacio donde se aloja esta copia; conviene verificar la procedencia de los pesos descargados.
- El numero de descargas y likes es cero y la fecha de creacion es reciente, por lo que la comunidad de validacion es practicamente inexistente.
- No se documentan sesgos linguIsticos especificos ni composicion del dataset de entrenamiento, lo que dificulta evaluar su comportamiento en acentos no estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Allinsama/handy-computer__parakeet-ultra-gguf
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Commit upstream fijado: https://huggingface.co/moondream/parakeet-ultra/commit/73175eb
- Modelo original NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion: https://github.com/handy-computer/transcribe.cpp/tree/08f9e6f0
- Documentacion del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/parakeet-ultra.md
- Licencia en el repositorio: https://huggingface.co/handy-computer/parakeet-ultra-gguf/blob/main/LICENSE
- NOTICE de derivacion: https://huggingface.co/handy-computer/parakeet-ultra-gguf/blob/main/NOTICE
