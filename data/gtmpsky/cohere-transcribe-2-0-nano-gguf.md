# gtmpsky/cohere-transcribe-2.0-nano-gguf

## Resumen

`gtmpsky/cohere-transcribe-2.0-nano-gguf` es la conversion a formato GGUF del modelo de reconocimiento automatico del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, preparada para su uso con el runtime [transcribe.cpp](https://github.com/handy-computer/transcribe.cpp). El modelo original lo desarrolla CohereLabs y resuelve transcripcion multilinguie offline: convierte audio de 16 kHz mono en texto con marcas de tiempo a nivel de palabra en 14 idiomas, sin necesidad de conexion a red ni de servicios externos.

El repositorio pesa 0,5 GB y los metadatos del Hub declaran 456.018.823 parametros en los pesos. La arquitectura es un encoder tipo FastConformer de 24 capas y 768 de anchura acoplado a un decoder Transformer autoregresivo de 4 capas con atencion GQA; una cabeza CTC y una cabeza de fronteras de palabra sobre capas intermedias del encoder proporcionan los timestamps. Su relevancia actual esta en que permite ejecutar un ASR multilingue competitivo en CPU o en GPUs de consumo, con cuantizaciones de 335 MB (Q4_K_M) a 942 MB (BF16/F16) y una degradacion de WER practicamente nula respecto a BF16.

Esta ficha describe la version GGUF de `gtmpsky`, que replica la conversion publicada por `handy-computer`, portada desde el commit `f99c597` del modelo base (fijado el 2026-12-07) y validada contra la referencia de Transformers en el commit `4a4e08f9` de transcribe.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer (24 capas, 768 de anchura) + decoder Transformer autoregresivo (4 capas, GQA); cabezas CTC y de fronteras de palabra |
| Parametros totales | 456.018.823 (segun metadatos del Hub) |
| Parametros activos | No es MoE (no aplica) |
| Longitud de contexto | No disponible (el audio se trocea internamente a partir de 35 s, sin limite de duracion total) |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 14: ingles (en), frances (fr), aleman (de), italiano (it), espanol (es), portugues (pt), griego (el), neerlandes (nl), polaco (pl), chino (zh), japones (ja), coreano (ko), vietnamita (vi), arabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Entrada de audio | WAV 16 kHz mono (ficheros largos troceados internamente) |
| Resolucion de timestamps | 10 ms, a nivel de palabra |
| Libreria / runtime | transcribe.cpp (schema_version 2) |
| Tamano del repositorio | 0,5 GB (cuantizaciones de 335 MB a 942 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder hifrido orientado a ASR: el encoder es un FastConformer de 24 capas con anchura 768, y el decoder es un Transformer autoregresivo de 4 capas con atencion GQA. La decodificacion es autoregresiva. Ademas, el modelo incorpora una cabeza CTC y una cabeza de fronteras de palabra en capas intermedias del encoder, encargadas de producir las marcas de tiempo de palabra a intervalos de 10 ms. El tratamiento de audio es offline: no hay modo streaming (`streaming: false`). Los audios de mas de 35 s se dividen en puntos de baja energia y se concatenan, por lo que no existe limite practico de duracion.

No hay informacion disponible en la ficha sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni del esquema de datos del modelo original. El port a GGUF se realizo desde el commit `f99c597` de `CohereLabs/cohere-transcribe-2.0-nano` (fijado el 2026-12-07) y se valido contra la referencia de Transformers en transcribe.cpp `4a4e08f9` el 2026-12-07. La ficha reporta comprobaciones de paridad: en la ruta de CPU (BF16 promovido a F32, batch 1), las hipotesis del port coinciden con la referencia fp32 en las 2.620 emisiones del split LibriSpeech test-clean; en CUDA con BF16 difieren en 7. La cuantizacion Q8_0 en FLEURS queda a menos de 0,13 pp de la ejecucion de referencia fp32 en todos los idiomas (split de test completo, 9.911 emisiones).

## Capacidades

- Reconocimiento automatico del habla offline en 14 idiomas: en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi y ar.
- Deteccion de idioma automatica (`lang_detect: true`), aunque en modo automatico no se informa del idioma detectado.
- Estilo de transcripcion configurable: `verbatim` (por defecto, conserva muletillas y repeticiones) y `clean` (elimina muletillas, repeticiones y falsos inicios).
- Marcas de tiempo a nivel de palabra con resolucion de 10 ms, generadas mediante cabeza CTC y cabeza de fronteras de palabra.
- Audio largo sin limite de duracion: fragmentacion interna a partir de 35 s en puntos de baja energia y re-ensamblado posterior.
- Entrada exclusivamente WAV 16 kHz mono; la conversion desde otros formatos debe hacerse externamente (por ejemplo, con ffmpeg).
- No soporta streaming (`streaming: false`) ni traduccion (`translate: false`).
- No es un modelo de texto generativo ni de chat: no dispone de capacidades de razonamiento, codigo ni tool calling. La decodificacion es autoregresiva pero restringida a la transcripcion.

## Casos de uso

- Transcripcion de reuniones y entrevistas largas: al trocear automaticamente los audios de mas de 35 s en puntos de baja energia y concatenar los resultados, se pueden procesar grabaciones de cualquier duracion sin segmentacion manual. Los timestamps de 10 ms permiten alinear cada palabra con su instante de audio.
- Subtitulacion y alineacion forzada: las marcas de tiempo a nivel de palabra y el estilo `clean` permiten generar transcripciones listas para subtitulos o para sincronizar con edicion de video, idioma por idioma en los 14 soportados.
- Atencion al cliente y transcripcion de llamadas: procesamiento offline en el propio servidor, sin fuga de datos a servicios externos, con soporte multilingue (por ejemplo, espanol, ingles, frances y portugues) y salida verbatim que conserva el lenguaje real del usuario.
- Analisis cualitativo de investigacion: transcripcion de entrevistas y corpus orales en ciencias sociales, con eleccion entre estilo verbatim (fidelidad al habla) y clean (legibilidad) y exportacion de timestamps para analisis con herramientas de alineamiento.
- Accesibilidad y actas: generacion de transcripciones en tiempo casi real o por lotes en portatiles y equipos de escritorio sin GPU, gracias a cuantizaciones de 335-528 MB y al soporte de CPU.
- Archivado y busqueda de contenido audiovisual: transcripcion masiva de un archivo de audio en multiples idiomas con deteccion automatica de idioma y timestamps para indexar y buscar por palabras clave.
- Asistencia en entornos sin conectividad: transcripcion local (por ejemplo, en campo, en vehiculos o en instalaciones con red restringida) usando wgpu/CPU o un portatil con grafica de consumo.

## Benchmarks y rendimiento

WER sobre el split completo de LibriSpeech test-clean (2.620 emisiones), batch size 8, sin timestamps, pista de idioma `en`, decodificacion greedy sin LM externo, estilo verbatim y normalizador EnglishTextNormalizer de Whisper. Medido en transcribe.cpp `4a4e08f9` sobre CUDA con pesos BF16 nativos.

| Formato | Tamano | WER LibriSpeech test-clean |
|---|---|---:|
| BF16 | 942 MB | 1,60 % |
| F16 | 942 MB | 1,60 % |
| Q8_0 | 528 MB | 1,59 % |
| Q6_K | 421 MB | 1,59 % |
| Q5_K_M | 386 MB | 1,59 % |
| Q4_K_M | 335 MB | 1,59 % |

Cada cuantizacion queda a menos de 0,03 pp de la ejecucion BF16. Cohere no publica cifra de LibriSpeech test-clean para el modelo base.

WER/CER sobre FLEURS con Q8_0 (split de test completo, 9.911 emisiones; dentro de 0,13 pp de la referencia fp32 en cada idioma):

| Idioma | Metrica | Valor Q8_0 |
|---|---|---:|
| Ingles (en) | WER | 4,05 % |
| Frances (fr) | WER | 4,86 % |
| Aleman (de) | WER | 4,40 % |
| Italiano (it) | WER | 2,25 % |
| Espanol (es) | WER | 3,31 % |
| Portugues (pt) | WER | 4,16 % |
| Griego (el) | WER | 8,07 % |
| Neerlandes (nl) | WER | 5,38 % |
| Polaco (pl) | WER | 6,34 % |
| Chino (zh) | CER | 10,04 % |
| Japones (ja) | CER | 4,57 % |
| Coreano (ko) | CER | 4,77 % |
| Vietnamita (vi) | WER | 6,71 % |
| Arabe (ar) | WER | 10,42 % |

Media de 14 idiomas en FLEURS: 5,67 %, por encima del 4,53 % que Cohere reporta en su datasheet (validacion externa previa, normalizacion no publicada). Parte de la diferencia se atribuye a las diacriticas del arabe, que por si solas suman aproximadamente 0,4 pp de la media.

Rendimiento RTF (factor de tiempo real) en Ryzen 7 4750U:

| Backend | RTF |
|---|---:|
| CPU | 18,93 |
| Vulkan | 31,34 |

## Requisitos de hardware

- Huella de memoria de los pesos: 335 MB (Q4_K_M), 386 MB (Q5_K_M), 421 MB (Q6_K), 528 MB (Q8_0) y 942 MB (BF16/F16). La VRAM/RAM necesaria para inferencia es similar al tamano del fichero mas el espacio de activaciones y buffers de audio, ya que el modelo no usa KV cache extensa de un LLM.
- Cabe en cualquier GPU de consumo: incluso la version BF16 de 942 MB es despreciable para GTX/RTX o iGPU modernas; las cuantizaciones de 335-528 MB caben tambien en memoria compartida.
- Funciona en CPU: Ruta de paridad validada en CPU (BF16 promovido a F32, batch 1). El RTF medido en Ryzen 7 4750U es 18,93, es decir, procesamiento por debajo del tiempo real.
- Backends con soporte de aceleracion: CUDA (BF16 nativo, con diferencias minimas respecto a la paridad de CPU), Vulkan (RTF 31,34 en Ryzen 7 4750U) y Metal (los ficheros BF16/F16 se ejecutan en BF16, y las matmuls usan tiles f16, por lo que los timestamps pueden diferir ligeramente respecto a CPU).
- Opciones de despliegue: transcribe.cpp (compilacion con `cmake -B build && cmake --build build`), y el CLI `transcribe-cli` con los flags `-m`, `-l`, `--timestamps word` y `--style clean|verbatim`. La entrada debe ser WAV 16 kHz mono; convertir con `ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav`.
- No hay informacion sobre throughput en GPU de datacenter (A100, H100) ni sobre latencias por segmento; los unicos datos de rendimiento disponibles son los RTF de CPU y Vulkan anteriores.

## Comparativa con modelos similares

No hay datos de comparativa directa con otros modelos ASR en la informacion disponible. La ficha solo expone la comparativa interna entre cuantizaciones del propio modelo y la referencia de Transformers, no cifras frente a Whisper, Parakeet u otras alternativas. No disponible.

## Limitaciones y advertencias

- No soporta streaming (`streaming: false`): el audio debe procesarse por segmentos completos, con troceado interno a partir de 35 s.
- No soporta traduccion (`translate: false`): el modelo transcribe, no traduce.
- Con deteccion automatica de idioma (`-l` omitido), el modo automatico no informa del idioma detectado.
- Bug conocido heredado del modelo base: en modo de idioma automatico, los timestamps de palabra en chino y japones se emiten por palabra en lugar de por token. Para evitarlo, indicar explicitamente `-l zh` o `-l ja`. Cohere lo corrigio en su version publica; el port reproduce el comportamiento anterior.
- Los timestamps de palabra son mas sensibles a la cuantizacion que el texto: para trabajo critico en sincronizacion, preferir Q8_0 o superior (BF16/F16).
- En Metal y Vulkan los ficheros BF16/F16 corren nativamente en BF16 y los timestamps pueden diferir ligeramente respecto a la paridad validada en CPU.
- Requiere entrada estricta de WAV 16 kHz mono; no hay soporte nativo de otros formatos.
- Riesgo de alucinacion inherente a un encoder-decoder autoregresivo en audio ruidoso o con silencios; la ficha no reporta tasas de alucinacion.
- Sesgos conocidos: no disponible. La ficha no documenta analisis de sesgo linguistico, dialectos o acentos.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantia; el fichero de licencia y el modelo base comparten la misma licencia.
- Los datos de benchmarks provienen de evaluacion propia del port (LibriSpeech test-clean y FLEURS) con decodificacion greedy y sin LM externo; son comparables dentro de este esquema, no con cifras de terceros que usen otros decodificadores o normalizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/gtmpsky/cohere-transcribe-2.0-nano-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Commit del modelo base fijado por el port: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/commit/f99c597
- transcribe.cpp (repositorio): https://github.com/handy-computer/transcribe.cpp
- transcribe.cpp, commit de validacion: https://github.com/handy-computer/transcribe.cpp/tree/4a4e08f9
- Pagina del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/cohere-transcribe-2.0-nano.md
- Conversion de referencia (handy-computer, BF16/F16/Q8_0/Q6_K/Q5_K_M/Q4_K_M):
  - https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf/resolve/main/cohere-transcribe-2.0-nano-BF16.gguf
  - https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf/resolve/main/cohere-transcribe-2.0-nano-F16.gguf
  - https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf/resolve/main/cohere-transcribe-2.0-nano-Q8_0.gguf
  - https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf/resolve/main/cohere-transcribe-2.0-nano-Q6_K.gguf
  - https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf/resolve/main/cohere-transcribe-2.0-nano-Q5_K_M.gguf
  - https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf/resolve/main/cohere-transcribe-2.0-nano-Q4_K_M.gguf
