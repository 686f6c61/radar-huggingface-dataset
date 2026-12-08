# darrenxyli/insane-stt-cohere-transcribe-2.0-nano

## Resumen

`insane-stt-cohere-transcribe-2.0-nano` es una coleccion de paquetes de modelo preconvertidos y cuantizados para el motor de inferencia [`insane-stt`](https://github.com/insane-studio/insane-stt), derivados del modelo ASR [`CohereLabs/cohere-transcribe-2.0-nano`](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) de Cohere Labs. No se trata de un modelo entrenado desde cero, sino de una distribucion empaquetada en formato propietario `.istt` (`ISTT0001`) que permite ejecutar reconocimiento automatico del habla en dispositivos de consumo sin dependencias de frameworks pesados como PyTorch o NeMo.

El modelo base es un FastConformer de 456 millones de parametros, con licencia Apache-2.0, que cubre 14 idiomas con deteccion automatica de idioma (LID), dos modos de transcripcion (`verbatim` y `clean`), marcas de tiempo a nivel de palabra con resolucion nativa de 10 ms y alineamiento forzado. La contribucion de esta ficha es la conversion a un formato de un solo archivo, alineado a paginas de 16 KB, con cuantizacion en formato Affine Group-64 y kernels especificos para Metal 3.1 (Apple), Vulkan 1.3 (Android) y SIMD ARMv8.6 (`i8mm`/`sdot`) y x86_64.

La relevancia practica esta en el rendimiento en dispositivo: con el perfil Q4 de 261 MB se alcanzan 109,4x RTFx en un Apple M1 Pro via Metal y 53,0x RTFx en un Adreno 830 via Vulkan, con un footprint de memoria de 21,6 MiB en el caso de Apple. Esto lo sitúa como una opcion realista para transcripcion en tiempo real en movil y escritorio sin conexion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder convolucional + atencion) con cabezas CTC y decoder; 24 bloques Conv1d + BatchNorm1d plegados offline |
| Parametros totales | 456 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio no especificada en la informacion) |
| Tipos de cuantizacion | Q4_G64 (lineales Q4 + Conv/Norm/Embed FP16), mixed (encoder Q4_G64 + decoder/bridge/align Q8_G64), Q8_G64, FP16 completo |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas, con deteccion automatica de idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.istt` (`ISTT0001`), archivo unico alineado a paginas de 16 KB; formato Affine Group-64 |

## Arquitectura y entrenamiento

El modelo base es un FastConformer de Cohere Labs con 456 M de parametros. La version distribuida aqui conserva la topologia pero reorganiza los pesos: los 24 pares `Conv1d + BatchNorm1d` del encoder se pliegan offline (fusion de convolucion y normalizacion en un solo operador), lo que reduce el numero de kernels en tiempo de ejecucion. Se incrustan en el propio archivo el banco de filtros mel y la ventana de Hann en FP32 exactos de NeMo/Cohere, dos tokenizadores SentencePiece-BPE (16.384 para el decoder y 14.965 para el alineamiento CTC) y dos cabezas de alineamiento: una CTC en la capa 8 y una de convolucion dilatada de frontera de palabra en la capa 18. Todo ello permite marcas de tiempo a nivel de palabra y alineamiento forzado sin pasos externos.

No se detalla en la informacion proporcionada el volumen de datos de entrenamiento, la composicion del corpus ni si hubo etapas de RLHF o DPO; estos datos corresponden al modelo base y no se reproducen aqui. La innovacion tecnica de esta distribucion es el formato comun Affine Group-64 (grupos de 64 pesos con escala compartida) compartido de forma identica entre macOS, iOS, iPadOS, Android y Linux, junto con verificacion SHA-256 integrada (`--validate-sha256`) y perfiles de cuantizacion con objetivos declarados de precision: el perfil Q8 se anuncia como bit-exacto 28/28 frente a FP16 en los 14 idiomas.

## Capacidades

- Transcripcion de voz a texto (ASR) en 14 idiomas con deteccion automatica de idioma.
- Dos modos de salida: `verbatim` (transcripcion literal con muletillas y repeticiones) y `clean` (texto normalizado).
- Marcas de tiempo a nivel de palabra con resolucion nativa de 10 ms.
- Alineamiento forzado (forced alignment) mediante cabezas CTC y de frontera de palabra dedicadas.
- Ejecucion en dispositivo sin conexion en macOS, iOS, iPadOS, Android y Linux.
- Verificacion de integridad de los pesos mediante SHA-256.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido; se trata de un modelo puramente ASR.

## Casos de uso

- **Transcripcion en tiempo real en movil**: con el perfil Q4 (261 MB) y 53,0x RTFx en un Adreno 830 via Vulkan, el modelo puede transcribir audio en directo en un telefono Android de gama alta sin conexion, manteniendo el consumo de memoria contenido (16,9 MiB `RssAnon` en CPU).
- **Subtitulado y actas de reunion en escritorio macOS**: el perfil Q8 (488 MB) con 109,4x RTFx en un M1 Pro permite generar subtitulos con marcas de tiempo de 10 ms casi en tiempo real, util para actas automaticas de reuniones o clases.
- **Dictado offline en aplicaciones iOS/iPadOS**: el perfil Q4 con 141,8 ms por cada 10 s de audio en el simulador de iPhone 17 y un `phys_footprint` de 8,3 MB hace viable integrar dictado en apps sin enviar audio a la nube.
- **Alineamiento forzado de corpus de audio**: las cabezas CTC de la capa 8 y de frontera de palabra de la capa 18 permiten alinear transcripciones existentes con el audio para construir datasets de entrenamiento o auditar subtitulos.
- **Transcripcion multilingue en centros de contacto**: con 14 idiomas y LID automatico, el modelo puede procesar llamadas en arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino, generando transcripciones limpias (`clean`) para analitica.
- **Procesamiento por lotes en Linux**: el perfil Q8, declarado bit-exacto frente a FP16 en los 14 idiomas, sirve como referencia de precision para pipelines de transcripcion masiva en servidores x86_64 o aarch64 sin GPU.
- **Aplicaciones de accesibilidad**: transcripcion en dispositivo para personas con discapacidad auditiva en entornos sin conectividad, con latencia de decenas de milisegundos por segmento de 10 s.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de latencia y memoria del perfil Q4 sobre audio de 10,02 s, no resultados de benchmarks academicos (WER, MMLU, etc.). No se han publicado resultados de benchmarks en la informacion disponible.

| Dispositivo y backend | Carga en frio | 10 s en caliente (sin TS) | 10 s en caliente (con TS 10 ms) | Memoria pico |
|---|---|---|---|---|
| Apple M1 Pro - Metal 3.1 | 12,8 ms | 91,6 ms (109,4x RTFx) | 107,7 ms (93,1x RTFx) | 21,6 MiB footprint |
| Apple M1 Pro - CPU SIMD (`sdot`, 10 hilos) | 3,7 ms | 274,6 ms (36,5x RTFx) | no disponible | no disponible |
| Simulador iOS (iPhone 17) - Metal 3.1 | ~26 ms | 141,8 ms (70,7x RTFx) | no disponible | 8,3 MB `phys_footprint` |
| Android OPPO PKH110 (Adreno 830) - Vulkan 1.3 | 122 ms (cacheado) | 189,1 ms (53,0x RTFx) | 310,5 ms (32,3x RTFx) | 543 MiB `VmHWM` |
| Android OPPO PKH110 (SD 8 Elite) - CPU (`i8mm`, 7 hilos) | 13,8 ms | 263,8 ms (38,0x RTFx) | 344,8 ms (29,1x RTFx) | 16,9 MiB `RssAnon` |

## Requisitos de hardware

- **VRAM / memoria**: el perfil Q4 ocupa 261,49 MB en disco y reporta un footprint de 21,6 MiB en Metal y 16,9 MiB `RssAnon` en CPU Android; el perfil Q8 ocupa 488,09 MB y el FP16 completo 912,97 MB.
- **GPU recomendadas**: Apple Silicon (M1 Pro o superior) con Metal 3.1; Adreno 830 u otras GPU moviles compatibles con Vulkan 1.3; CPU ARMv8.6 con `i8mm`/`sdot`; x86_64 y aarch64 en Linux.
- **GPU de consumo**: el modelo cabe sobradamente en cualquier GPU de consumo actual; no requiere A100 ni H100. En Apple Silicon se ejecuta via Metal; en Android via Vulkan; en escritorio Linux se apoya en CPU o GPU compatible.
- **Opciones de despliegue**: exclusivamente el motor `insane-stt` (CLI `insane-stt transcribe`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.istt` es propietario.
- **Latencia y throughput**: 109,4x RTFx en M1 Pro con Metal; 53,0x RTFx en Adreno 830 con Vulkan; 38,0x RTFx en CPU ARM con `i8mm`. La carga en frio es de 12,8 ms en M1 Pro y 122 ms (cacheada) en Android.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base frente a alternativas como Whisper large-v3, Parakeet o Canary en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Idiomas | Formato / despliegue | Licencia |
|---|---|---|---|---|
| `insane-stt-cohere-transcribe-2.0-nano` (esta ficha) | 456 M | 14 | `.istt` unico, motor `insane-stt`, on-device | Apache-2.0 |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 456 M | 14 | NeMo / PyTorch | Apache-2.0 |
| Whisper large-v3 | ~1.550 M | ~99 | PyTorch, GGML/GGUF, ONNX | MIT |
| Parakeet / Canary (NVIDIA) | no disponible | no disponible | NeMo | no disponible |

## Limitaciones y advertencias

- El formato `.istt` es propietario del motor `insane-stt`; no es portable a otros frameworks de inferencia sin reconversion.
- El modelo es exclusivamente ASR: no genera texto libre, no razona, no soporta tool calling ni agentes.
- No se documentan en la informacion disponible sesgos conocidos, tasas de alucinacion ni WER por idioma; deben evaluarse empiricamente antes de produccion.
- La calidad del perfil Q4 puede degradarse frente a Q8 o FP16; el autor solo declara bit-exactitud para Q8 (28/28 frente a FP16 en los 14 idiomas).
- La ventana de audio y el contexto maximo no estan especificados; los benchmarks usan segmentos de 10 s, por lo que el comportamiento en audios largos no esta documentado.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base CohereLabs y del motor `insane-stt` para uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y sin validacion comunitaria amplia.
- El consumo de memoria en Android via Vulkan (543 MiB `VmHWM`) es notablemente superior al de CPU; en dispositivos con poca RAM conviene priorizar el backend CPU o el perfil Q4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darrenxyli/insane-stt-cohere-transcribe-2.0-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor `insane-stt`: https://github.com/insane-studio/insane-stt
- Descarga Q4: https://huggingface.co/darrenxyli/insane-stt-cohere-transcribe-2.0-nano/resolve/main/cohere_nano_q4.istt
- Descarga mixed: https://huggingface.co/darrenxyli/insane-stt-cohere-transcribe-2.0-nano/resolve/main/cohere_nano_mixed.istt
- Descarga Q8: https://huggingface.co/darrenxyli/insane-stt-cohere-transcribe-2.0-nano/resolve/main/cohere_nano_q8.istt
- Descarga FP16: https://huggingface.co/darrenxyli/insane-stt-cohere-transcribe-2.0-nano/resolve/main/cohere_nano_fp16.istt
- Checksums: https://huggingface.co/darrenxyli/insane-stt-cohere-transcribe-2.0-nano/resolve/main/SHA256SUMS.txt
