# archivartaunik/small_be_asr

## Resumen

`small_be_asr` es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario archivartaunik y publicado en Hugging Face. Se trata de un modelo compacto (aproximadamente 38,3 MB sin comprimir, 33,2 MB en gzip) basado en la arquitectura Zipformer2 con decodificación RNN-T, orientado a la transcripción de bielorruso (`be`), con soporte adicional para ruso (`ru`) e inglés (`en`) heredado del modelo base `en-ru-uk` del proyecto `tinyasr`.

El modelo está pensado para inferencia en dispositivo (on-device) sobre CPU y WASM, con cuantización int4/int8, y soporta tanto decodificación en streaming (causal) como en contexto completo. Se distribuye en el formato propietario `.tzf` del ecosistema `tinyasr` y requiere el modelo Silero VAD en ONNX para su funcionamiento completo dentro del pipeline de transcripción.

Su relevancia radica en cubrir una lengua con pocos recursos como el bielorruso con un modelo de tamaño muy reducido y calidad competitiva (4,33 % WER normalizado en Common Voice 22.0 `test` con beam 4), lo que lo hace viable para aplicaciones web, móviles y embebidas sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 con RNN-T (causal, streaming y contexto completo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; chunk de streaming de 320 ms) |
| Tipos de cuantizacion | int4 / int8 |
| Idiomas soportados | bielorruso (be), ruso (ru), ingles (en) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | `.tzf` (formato nativo de tinyasr), `.tzf.gz` (comprimido), Silero VAD en `.onnx` |
| Tamano del repositorio | 0,1 GB |
| Tamano del modelo | 38,3 MB sin comprimir / 33,2 MB gzip |
| Libreria | tinyasr |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zipformer2, un encoder de tipo transformer convolucional con atención lineal y mecanismos de downsampling por etapas, combinado con un decodificador RNN-T (transducer). Soporta dos modos de operación: causal en streaming (con chunks de 320 ms) y contexto completo (full-context) para decodificación offline. La cuantización a int4/int8 permite la ejecución en CPU y WASM con una paridad de cuantización medida de 0,03 % de diferencia en CER respecto al modelo PyTorch en fp32 sobre `dev_200`.

El modelo se obtiene por fine-tuning del modelo base `en-ru-uk.tzf` del proyecto `tinyasr` sobre el corpus Mozilla Common Voice 22.0 en bielorruso. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de Common Voice, ni sobre el uso de RLHF o DPO. La model card indica que se trata de la época 6 (`model_ep6.tzf`) del entrenamiento.

## Capacidades

- Reconocimiento automático del habla en bielorruso, con soporte adicional para ruso e inglés.
- Transcripción en streaming causal con chunks de 320 ms, adecuada para aplicaciones en tiempo real.
- Transcripción en contexto completo (offline) con decodificación greedy o beam search (beam 4).
- Integración con detección de actividad de voz (VAD) mediante Silero VAD para pipelines de transcripción end-to-end.
- Ejecución en CPU y WASM gracias a la cuantización int4/int8 y al tamaño reducido del modelo.
- Soporte nativo en la librería `tinyasr` (Rust) a través de `DirectAsr::load` o `Models::load`.
- No se ha documentado soporte de tool calling, agentes, visión, audio además del ASR ni modo de razonamiento explícito.

## Casos de uso

- Subtitulado en tiempo real de contenido en bielorruso: el modo streaming con chunks de 320 ms y WER del 6,94 % en Common Voice `dev` permite generar subtítulos en directo con latencia baja en CPU.
- Transcripción de reuniones y entrevistas: el modo full-context con beam 4 (4,33 % WER en CV `test`) ofrece la máxima calidad para transcripciones diferidas.
- Aplicaciones web de dictado: el formato `.tzf.gz` (33,2 MB) y la compatibilidad WASM permiten desplegar el modelo en el navegador sin backend.
- Asistentes de voz embebidos en dispositivos de bajos recursos: el tamaño de 38,3 MB y la cuantización int4/int8 lo hacen viable en móviles y sistemas embebidos.
- Archivado y accesibilidad de contenido audiovisual en bielorruso: transcripción masiva de archivos de audio con el pipeline `Transcription` + Silero VAD (11,69 % WER en FLEURS `test`).
- Investigación en ASR de lenguas de bajos recursos: modelo de referencia ligero para experimentos de fine-tuning y comparación con otras arquitecturas sobre Common Voice y FLEURS.
- Procesamiento de audio multilingüe be/ru/en: el modelo conserva las ranuras de ruso e inglés del modelo base, útil en contextos bilingües bielorruso-ruso.

## Benchmarks y rendimiento

Resultados de WER sobre bielorruso (`be`) con `tinyasr_runner` (WER normalizado; WER bruto entre paréntesis):

| Benchmark | Full context (beam 4) | Full context (greedy) | Streaming (greedy, 320 ms) | End-to-end + Silero VAD (beam 4) |
|---|---:|---:|---:|---:|
| Common Voice 22.0 `dev` (15.879 clips, 25,24 h) | 3,90 % (5,51 %) | 4,86 % (7,51 %) | 6,94 % (12,75 %) | — |
| Common Voice 22.0 `test` (15.880 clips, 25,61 h) | 4,33 % (6,06 %) | 5,20 % (8,03 %) | 7,30 % (13,46 %) | — |
| FLEURS `test` (967 clips, 4,03 h) | 11,31 % (20,70 %) | 11,64 % (21,95 %) | 14,30 % (24,58 %) | 11,69 % (22,66 %) |

- CER en Common Voice `test`: 1,02 % (full, beam 4) y 2,05 % (streaming, greedy).
- Paridad de cuantización (`dev_200`, PyTorch fp32 frente a Rust int4/int8): 0,03 % de diferencia en CER y 0,17 % en WER normalizado.

No se han publicado resultados de benchmarks para ruso o inglés en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecución en CPU y WASM. El tamaño de pesos es de 38,3 MB, por lo que la huella de memoria es mínima.
- GPU recomendadas: no necesarias; el modelo no requiere GPU. Cualquier GPU podría usarse si la librería `tinyasr` lo soporta, pero no se documenta.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada (móviles, Raspberry Pi, navegadores).
- Opciones de despliegue: librería `tinyasr` (Rust) con `DirectAsr::load` o `Models::load`; soporte WASM mediante el formato `.tzf.gz`; requiere Silero VAD (`silero_vad.onnx`, 2,2 MB) para el pipeline `Transcription`/`Session`.
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput en la información disponible; el chunk de streaming es de 320 ms.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `small_be_asr` (este modelo) | 38,3 MB | streaming 320 ms / full-context | be, ru, en | GPL-3.0-or-later | `.tzf`, `.tzf.gz` |
| Modelo base `tinyasr` `en-ru-uk` | no disponible | streaming / full-context | en, ru, uk | GPL-3.0-or-later | `.tzf` |
| Whisper (OpenAI) | 39 M – 1,55 B (segun variante) | 30 s de audio | multilingue (99 idiomas, sin bielorruso garantizado) | MIT | safetensors, GGUF, etc. |

No se dispone de datos de benchmarks comparativos directos con otros modelos en la información proporcionada; la comparación con Whisper es cualitativa y no se han verificado resultados de Whisper sobre bielorruso en esta ficha.

## Limitaciones y advertencias

- Licencia GPL-3.0-or-later: cualquier uso comercial o distribución derivada debe cumplir las obligaciones copyleft de la GPL, lo que puede ser restrictivo para productos propietarios.
- El modelo está especializado en bielorruso; el rendimiento en ruso e inglés hereda del modelo base y no se ha evaluado en la información disponible.
- Riesgo de alucinación y errores en audio con ruido, acentos no vistos o dominio distinto a Common Voice; el WER en FLEURS `test` (11,31 %) es notablemente superior al de Common Voice, lo que indica sensibilidad al cambio de dominio.
- El modo streaming degrada la calidad frente al full-context (7,30 % frente a 4,33 % de WER normalizado en CV `test`).
- Dependencia del formato propietario `.tzf` y de la librería `tinyasr`, lo que limita la interoperabilidad con ecosistemas estándar (Hugging Face Transformers, ONNX Runtime, etc.).
- Requiere Silero VAD para el pipeline de transcripción completo; sin él, el funcionamiento puede no ser el esperado.
- No se han publicado detalles sobre sesgos demográficos, dialectales o de género en el corpus de entrenamiento.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni reportes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/archivartaunik/small_be_asr
- Repositorio `tinyasr`: https://github.com/dkaraush/tinyasr
- Silero VAD: https://github.com/snakers4/silero-vad
- Mozilla Common Voice: https://commonvoice.mozilla.org/
- FLEURS: https://huggingface.co/datasets/google/fleurs
