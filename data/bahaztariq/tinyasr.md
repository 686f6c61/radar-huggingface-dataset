# bahaztariq/TinyASR

## Resumen

TinyASR es un conjunto de modelos de reconocimiento automático del habla (ASR) y una biblioteca de inferencia ligera, publicados por el usuario bahaztariq en Hugging Face a partir del proyecto tinyasr de dkaraush. Los modelos emplean arquitectura Zipformer/Zapformer (tipo transformer con bloques convolucionales) y se distribuyen en formato de peso cuantizado INT4 (`.tzf.gz`) junto con checkpoints en float32 (`.safetensors`).

El principal valor diferencial es su huella mínima: los modelos cuantizados INT4 ocupan entre 30 y 38 MiB comprimidos y requieren alrededor de 100 MiB de RAM, lo que permite ejecutar ASR multilingüe en dispositivos móviles, escritorio y navegador (WebAssembly) sin dependencias externas. Cubre 75 idiomas y variantes de escritura, con soporte de streaming en tiempo real, segunda pasada de mayor precisión, puntuación, capitalización, timestamps por palabra y detección automática de voz (Silero VAD).

Es relevante para desarrolladores que necesitan ASR on-device de bajo coste: la biblioteca es interoperable desde Rust, API C y WebAssembly, y ofrece paquetes de idioma separados para descargar solo lo necesario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 (modelos de runtime) y float32 (checkpoints) |
| Idiomas soportados | 75 idiomas y variantes de escritura (incluye af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (float32 y dequantized) y `.tzf.gz` (runtime cuantizado INT4) |

## Arquitectura y entrenamiento

La información disponible indica que los modelos emplean una arquitectura Zipformer/Zapformer, una variante de transformer con bloques convolucionales orientada a ASR. No se detallan el número de parámetros totales, las capas ni la configuración exacta. El repositorio sí incluye scripts de entrenamiento desde cero, fine-tuning de checkpoints float32, promediado de checkpoints, quantización-aware training (QAT) y exportación a `.tzf.gz`, lo que sugiere un pipeline de entrenamiento reproducible y abierto.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO, que en el caso de ASR no resultan especialmente pertinentes. Las innovaciones destacables documentadas son el formato de cuantización INT4 para reducir el tamaño a ~30–38 MiB, los kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128), y un componente auxiliar `tinypar` para segmentación de párrafos en textos largos.

## Capacidades

- Reconocimiento automático del habla multilingüe en 75 idiomas y variantes de escritura.
- Streaming en tiempo real con actualizaciones parciales de la frase.
- Segunda pasada de mayor precisión sobre grabaciones completas (modo full-context con `beam=4`).
- Puntuación, capitalización y timestamps por palabra.
- División automática de párrafos para textos largos (>300 caracteres) mediante `tinypar` (~700 KB).
- Detección de actividad de voz integrada (Silero VAD).
- Detección de fin de turno (end-of-turn detection).
- Identificación automática del idioma hablado (`tinylid`, 78 idiomas, ~4 MiB, encoder de Whisper-tiny en 4 bit).
- Ejecución sin dependencias externas en Rust, API C y WebAssembly.
- Inferencia optimizada con kernels SIMD en ARM, x86_64 y WebAssembly.

## Casos de uso

- **Transcripción en dispositivos móviles**: los modelos INT4 de ~30–38 MiB y ~100 MiB de RAM permiten transcribir notas de voz y reuniones directamente en el teléfono sin enviar audio a la nube, gracias a su alto factor de tiempo real (~39× en Samsung Galaxy Z Fold7).
- **Subtitulado en tiempo real en el navegador**: el modo streaming y la compilación WebAssembly permiten generar subtítulos en directo desde una web sin backend, con ~60× tiempo real en Chrome (M5 Pro, 4 hilos).
- **Asistentes de voz con detección de fin de turno**: la integración de Silero VAD y la detección de end-of-turn facilitan la construcción de asistentes conversacionales que saben cuándo el usuario ha terminado de hablar.
- **Aplicaciones multilingües de dictado**: cubre 75 idiomas y el modelo auxiliar `tinylid` identifica el idioma hablado en ~4 MiB, lo que permite cambiar el idioma activo automáticamente en apps de dictado.
- **Transcripción de reuniones con marcas temporales**: los timestamps por palabra y la segunda pasada full-context mejoran la precisión de actas y transcripciones largas; `tinypar` divide automáticamente el texto en párrafos para textos de más de 300 caracteres.
- **Procesado local de audio por privacidad**: sectores como salud, legal o finanzas pueden transcribir audio sensible en local aprovechando la licencia Apache 2.0 y la ausencia de llamadas a servicios externos.
- **Integración en pipelines en C o Rust**: la API C y la biblioteca Rust permiten incrustar ASR en aplicaciones de escritorio o embebidos con dependencias mínimas y rendimiento predecible.

## Benchmarks y rendimiento

Los datos de benchmarks publicados en la model card comparan tinyasr frente a MLKit, Apple Speech y Apple Dict en FLEURS y Common Voice 17, en al menos inglés y ruso. Los resultados completos están disponibles en la página de benchmarks del proyecto.

| Tamaño | Idioma | Dataset | tinyasr (WER / CER) | MLKit (WER / CER) | Apple Speech (WER / CER) | Apple Dict (WER / CER) |
|---|---|---|---|---|---|---|
| 31.9 MiB | English | FLEURS | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 |
| 31.9 MiB | English | Common Voice 17 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| 31.9 MiB | Russian | FLEURS | 5.1 / 1.4 | 11.6 / 3.4 | — | 10.8 |

No se han publicado resultados para otros benchmarks estándar como MMLU o HumanEval en la información disponible, ya que no son aplicables a un modelo ASR. Los datos mostrados corresponden a WER y CER por idioma y dataset.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~100 MiB de RAM con los modelos INT4 de ~30–38 MiB.
- GPU recomendadas: no aplica de forma estricta; el modelo está orientado a CPU y dispositivos móviles con kernels SIMD. No se documentan requisitos específicos de GPU.
- Compatibilidad con GPU de consumo: no se especifica, pero el rendimiento documentado en CPU (móvil y Apple Silicon) cubre los casos previstos.
- Rendimiento documentado: ~39× tiempo real en Samsung Galaxy Z Fold7; ~120× tiempo real en Apple Silicon (M5 Pro, 4 hilos); ~60× tiempo real en Chrome con WebAssembly (M5 Pro, 4 hilos) en modo segunda pasada full-context con `beam=4`.
- Opciones de despliegue: biblioteca Rust (`tinyasr`), API C (`tinyasr.h`, `tinylid.h`) y compilación a WebAssembly. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no se publican cifras absolutas de latencia o throughput; las cifras de tiempo real anteriores son la referencia disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento (WER/CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR | ~30–38 MiB INT4 | no disponible | Ver tabla de benchmarks (p. ej. 7.8/3.4 en FLEURS English) | Apache 2.0 | Hugging Face y GitHub |
| MLKit | no disponible | no disponible | Inferior en los casos publicados (p. ej. 11.6/5.6 en FLEURS English) | propietaria | SDK de Google |
| Apple Speech | no disponible | no disponible | Similar en FLEURS English (7.4/3.2), mejor en Common Voice 17 English (11.7/5.8) | propietaria | SDK de Apple |
| Apple Dict | no disponible | no disponible | Inferior en los casos publicados (12.1/5.6 en FLEURS English) | propietaria | SDK de Apple |

La comparativa se limita a los sistemas de ASR frente a los que el proyecto publica benchmarks; no se dispone de datos comparativos con otros modelos open source como Whisper o Parakeet en la información disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos, pero, como todo modelo ASR entrenado con datasets multilingües, puede mostrar peor rendimiento en variantes dialectales, acentos poco representados o音频 ruidoso.
- Alucinación y errores: existe riesgo de transcripciones erróneas en audio de baja calidad, solapamiento de voces o idiomas no cubiertos; se recomienda validar en el dominio de producción.
- Limitaciones de contexto: la ventana de contexto no está especificada; el modo streaming y la segunda pasada full-context sobre grabaciones completas sugieren un rendimiento dependiente de la longitud del audio.
- Idiomas: cubre 75 idiomas, pero la disponibilidad de paquetes de idioma es de 38 packs; algunos idiomas pueden no tener modelo dedicado o tener cobertura menor.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del proyecto original y de los componentes auxiliares (Silero VAD tiene su propia licencia).
- Advertencias de producción: los modelos se empaquetan en un formato propietario (`.tzf.gz`) y la librería `tinyasr` no está en el ecosistema Python estándar; la integración requiere compilar la biblioteca Rust/C o usar WebAssembly. El número de descargas registrado en Hugging Face es 0, lo que sugiere un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bahaztariq/TinyASR
- Repositorio GitHub: https://github.com/dkaraush/tinyasr
- Demo web: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Guía de integración: INTEGRATION.md (en el repositorio)
- Checkpoints float32: checkpoints/README.md (en el repositorio)
- Scripts de entrenamiento: train/README.md (en el repositorio)
