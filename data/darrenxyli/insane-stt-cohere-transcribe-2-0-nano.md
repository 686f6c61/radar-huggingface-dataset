# darrenxyli/insane-stt-cohere-transcribe-2.0-nano

## Resumen

`darrenxyli/insane-stt-cohere-transcribe-2.0-nano` es un paquete de pesos preconvertidos del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, empaquetados en el formato propietario `.istt` (`ISTT0001`) para el motor de inferencia `insane-stt`. No es un modelo nuevo: es una redistribucion optimizada del modelo base de Cohere, con 456 M de parametros, licencia Apache-2.0 y soporte para 14 idiomas con deteccion automatica de idioma (LID).

La aportacion principal es la ingenieria de despliegue: todos los pares `Conv1d + BatchNorm1d` del encoder FastConformer se pliegan offline, se incrustan el filtro mel y la ventana Hann en FP32 exactos, dos tokenizadores SentencePiece-BPE (16.384 para el decoder y 14.965 para la alineacion CTC), las cabezas de alineacion CTC de capa 8 y de convolucion dilatada de capa 18, y los pesos de Silero VAD v6 y del denoiser GTCRN. El resultado son ficheros unicos alineados a paginas de 16 KB, con cuantizacion de grupo afin `Q4_G64`/`Q8_G64` y ejecucion nativa en Metal 3.1, Vulkan 1.3 y CPU ARMv8.6 con instrucciones `i8mm`/`sdot`.

Es relevante porque demuestra ASR de calidad en dispositivo con latencias del orden de 90-190 ms para 10 s de audio (hasta 109x RTFx en Apple M1 Pro con Metal) y huellas de memoria de entre 8 y 22 MiB, lo que habilita transcripcion en movil y escritorio sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder convolucional aumentado) con decoder autorregresivo y cabezas de alineacion CTC |
| Parametros totales | 456 M (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; segmentacion de audio de mas de 35 s mediante Silero VAD |
| Tipos de cuantizacion | `Q4_G64`, `Q8_G64` (grupo afin de 64), mezclas encoder/decoder, FP16 completo |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14) |
| Licencia | Apache-2.0 (Silero VAD v6 incrustado bajo MIT) |
| Formato de pesos | `.istt` (`ISTT0001`), fichero unico alineado a 16 KB; no se distribuyen safetensors ni GGUF |

Variantes disponibles en el repositorio:

| Fichero | Tamano | Perfil de cuantizacion | Destino recomendado |
|---|---|---|---|
| `cohere_nano_q4.istt` | 262,93 MB | Lineales `Q4_G64` + Conv/Norm/Embed `FP16` | iOS, iPadOS, Android y macOS rapido |
| `cohere_nano_mixed.istt` | 312,57 MB | Encoder `Q4_G64` + Decoder/Bridge/Align `Q8_G64` | Movil y escritorio equilibrado |
| `cohere_nano_enc8dec4.istt` | 447,58 MB | Encoder/Bridge/CTC `Q8_G64` + Decoder y embedding atado `Q4_G64` | macOS y Linux escritorio |
| `cohere_nano_q8.istt` | 489,52 MB | Lineales `Q8_G64` + Conv/Norm/Embed `FP16` | Referencia sin perdida (28/28 bit-exact frente a FP16) |
| `cohere_nano_fp16.istt` | 914,41 MB | FP16 completo | Referencia de precision |

## Arquitectura y entrenamiento

El modelo base es un FastConformer, un transformer con bloques convolucionales que reducen la secuencia de audio antes de la atencion, combinado con un decoder autorregresivo y dos cabezas de alineacion: una CTC en la capa 8 y una cabeza de convolucion dilatada de frontera de palabra en la capa 18. Esa combinacion permite marcas de tiempo nativas a nivel de palabra con resolucion de 10 ms y alineacion forzada, ademas de dos modos de transcripcion (`verbatim` y `clean`) y deteccion automatica de idioma.

El paquete `.istt` no modifica los pesos del modelo, pero si su representacion: pliega por completo los 24 pares `Conv1d + BatchNorm1d` del encoder, incrusta el banco de filtros mel y la ventana Hann en FP32 exactos, integra los dos tokenizadores SentencePiece-BPE y anade Silero VAD v6 (1,24 MB en FP32) para trocear audio de mas de 35 s en pausas y alimentar el segmentador en streaming, y GTCRN (0,20 MB en FP32 plegado) para el modo `--denoise vad-only`, que mejora solo la pista del VAD con un suelo dry-wet de -15 dB mientras el ASR recibe audio HPF sin tocar.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens de audio, ni sobre si el modelo base utilizo RLHF o DPO. Tampoco se detalla la innovacion de decodificacion especulativa ni mecanismos de atencion lineal.

## Capacidades

- Reconocimiento automatico del habla en 14 idiomas con deteccion automatica de idioma (`--lang auto`).
- Marcas de tiempo nativas a nivel de palabra con resolucion de 10 ms y alineacion forzada.
- Dos modos de transcripcion: `verbatim` (fiel al audio) y `clean` (texto normalizado).
- Segmentacion de audio largo (mas de 35 s) mediante Silero VAD v6 incrustado.
- Transcripcion en streaming con segmentador en vivo (`insane-stt stream`) y control de ritmo (`--pace realtime`).
- Reduccion de ruido en la pista de VAD mediante GTCRN (`--denoise vad-only`), pensada para captura con microfono o entornos ruidosos.
- Verificacion de integridad SHA-256 integrada (`--validate-sha256`).
- Ejecucion multiplataforma con el mismo fichero: macOS, iOS, iPadOS (Metal 3.1), Android `arm64-v8a` (Vulkan 1.3 y CPU ARMv8.6 con `i8mm`/`sdot`) y Linux `x86_64`/`aarch64`.
- No se mencionan capacidades de tool calling, agentes, vision, audio generativo ni razonamiento multi-paso; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripcion en movil sin conexion: con `cohere_nano_q4.istt` (263 MB) y el backend Metal 3.1 o Vulkan 1.3, una app iOS o Android puede transcribir 10 s de audio en 141-189 ms con huellas de 8-22 MiB, lo que permite dictado y notas de voz sin enviar audio a la nube.
- Actas de reunion en streaming: el modo `stream` con `--pace realtime` y `--denoise vad-only` procesa audio de microfono en vivo, segmentando por pausas con Silero VAD y manteniendo la precision del VAD en entornos ruidosos.
- Subtitulado con marcas de tiempo: las cabezas CTC y de frontera de palabra incrustadas generan timestamps de 10 ms por palabra, adecuados para generar subtitulos SRT/VTT alineados con el audio.
- Atencion al cliente y centros de llamadas: la deteccion automatica de idioma en 14 lenguas permite enrutar llamadas multilingues y transcribir conversaciones largas troceadas por VAD sin configuracion por idioma.
- Indexacion y busqueda de archivos de audio: transcripcion por lotes en Linux de escritorio con `cohere_nano_enc8dec4.istt` (448 MB) para alimentar indices de texto sobre grabaciones, podcasts o archivos de compliance.
- Aplicaciones de accesibilidad: transcripcion en tiempo real en dispositivos iOS con `phys_footprint` de 8,3 MB en simulador, apta para subtitulado en vivo en apps de accesibilidad.
- Pipeline de datos para entrenamiento de ASR: uso de `cohere_nano_q8.istt` (28/28 bit-exact frente a FP16) como referencia reproducible para generar transcripciones pseudo-etiquetadas en 14 idiomas.
- Analisis de llamadas con alineacion forzada: la alineacion forzada nativa permite localizar palabras concretas en el audio para auditoria o extraccion de fragmentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (WER, MMLU u otros) en la informacion disponible. Los unicos datos de rendimiento son medidas de latencia y memoria en dispositivo real con `cohere_nano_q4.istt` y 10,02 s de audio:

| Dispositivo y backend | Carga en frio | 10 s en caliente (sin TS) | 10 s en caliente (con TS de 10 ms) | Memoria pico |
|---|---|---|---|---|
| Apple M1 Pro, Metal 3.1 | 12,8 ms | 91,6 ms (109,4x RTFx) | 107,7 ms (93,1x RTFx) | 21,6 MiB footprint |
| Apple M1 Pro, CPU SIMD (`sdot`, 10 hilos) | 3,7 ms | 274,6 ms (36,5x RTFx) | no disponible | no disponible |
| Simulador iOS (iPhone 17), Metal 3.1 | ~26 ms | 141,8 ms (70,7x RTFx) | no disponible | 8,3 MB `phys_footprint` |
| Android OPPO PKH110 (Adreno 830), Vulkan 1.3 | 122 ms (cacheado) | 189,1 ms (53,0x RTFx) | 310,5 ms (32,3x RTFx) | 543 MiB `VmHWM` |
| Android OPPO PKH110 (SD 8 Elite), CPU (`i8mm`, 7 hilos) | 13,8 ms | 263,8 ms (38,0x RTFx) | 344,8 ms (29,1x RTFx) | 16,9 MiB `RssAnon` |

## Requisitos de hardware

- VRAM/RAM para inferencia: entre 263 MB (`q4`) y 914 MB (`fp16`) de pesos; la memoria pico medida va de 8,3 MB a 21,6 MiB de footprint en Apple y 543 MiB `VmHWM` en Android con Vulkan.
- GPU recomendadas: Apple Silicon (M1 Pro y superiores) con Metal 3.1; Adreno 830 y GPU compatibles con Vulkan 1.3 en Android; CPU ARMv8.6 con `i8mm`/`sdot` como alternativa.
- Cabe en GPU de consumo y en movil: si, con `cohere_nano_q4.istt` (263 MB) en iPhone/iPad/Android y en cualquier Mac con Metal; en escritorio Linux tambien con CPU `x86_64`/`aarch64`.
- Opciones de despliegue: el motor `insane-stt` (binario CLI con subcomandos `transcribe` y `stream`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.istt` es propietario.
- Latencia y throughput: 91,6 ms para 10 s de audio en M1 Pro con Metal (109,4x RTFx) y 189,1 ms en Adreno 830 con Vulkan (53,0x RTFx); la carga en frio es de 12,8 ms en M1 Pro y 122 ms en Android con cache.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el modelo base `CohereLabs/cohere-transcribe-2.0-nano` (456 M, Apache-2.0, 14 idiomas) es la alternativa directa en formato safetensors, mientras que este repositorio anade el empaquetado `.istt` con VAD, denoiser y alineacion incrustados para ejecucion en dispositivo. No se conocen otros modelos comparables con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- El formato `.istt` es propietario de `insane-stt`; no es compatible con ecosistemas estandar como transformers, vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- Los motores anteriores a `v0.3.0` leen los bundles sin cambios (`ISTT0001` v1 ignora bits de flag opcionales y tensores extra), pero las versiones previas a GTCRN y sus checksums quedan fijadas en la etiqueta `v0.2.0`; hay que verificar la version del motor antes de desplegar.
- No se han publicado datos de WER ni de calidad por idioma en la informacion disponible; el rendimiento mostrado es solo de latencia y memoria.
- La cuantizacion `Q4_G64` puede degradar la precision frente a FP16; para casos sensibles se recomienda `q8` (28/28 bit-exact frente a FP16) o `fp16`.
- El modelo esta entrenado para ASR; no soporta tool calling, agentes, vision ni generacion de texto general.
- La licencia Apache-2.0 permite uso comercial, pero los pesos de Silero VAD v6 incrustados estan bajo MIT y requieren atribucion a Silero Team; GTCRN proviene de `Xiaobin-Rong/gtcrn`.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- El audio de mas de 35 s se trocea por pausas detectadas con VAD; en audio sin pausas claras la segmentacion puede no ser optima.
- No se dispone de informacion sobre sesgos linguisticos, riesgo de alucinacion en ASR ni limitaciones especificas por idioma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darrenxyli/insane-stt-cohere-transcribe-2.0-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor `insane-stt`: https://github.com/insane-studio/insane-stt
- Checksums: https://huggingface.co/darrenxyli/insane-stt-cohere-transcribe-2.0-nano/resolve/main/SHA256SUMS.txt
- Etiqueta `v0.2.0` con bundles previos: https://huggingface.co/darrenxyli/insane-stt-cohere-transcribe-2.0-nano/tree/v0.2.0
- Silero VAD: https://github.com/snakers4/silero-vad
- Paquete Silero VAD 6.3: https://pypi.org/project/silero-vad/6.3/
- GTCRN: https://github.com/Xiaobin-Rong/gtcrn
