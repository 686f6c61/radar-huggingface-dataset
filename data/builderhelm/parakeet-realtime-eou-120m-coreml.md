# BuilderHelm/parakeet-realtime-eou-120m-coreml

## Resumen

Parakeet Realtime EOU 120M — Core ML es una conversión a Core ML del modelo `nvidia/parakeet_realtime_eou_120m-v1` de NVIDIA, empaquetada por BuilderHelm para su uso en BuilderHelmAudio. Se trata de un sistema de reconocimiento automático del habla (ASR) en inglés, en tiempo real y con detección explícita de fin de turno (end-of-utterance, `<EOU>`), pensado para agentes de voz que necesitan saber cuándo el usuario ha terminado de hablar sin depender de temporizadores de silencio.

El modelo es un RNN-T (Recurrent Neural Network Transducer) de 120 millones de parámetros con un encoder FastConformer de 17 capas cache-aware, un decoder LSTM de una capa y una red conjunta con 1.027 clases de salida. La conversión divide el pipeline en tres bundles Core ML (`streaming_encoder`, `decoder`, `joint_decision`) más el vocabulario SentencePiece de 1.024 piezas, y ofrece tres perfiles de fragmentación (160 ms, 320 ms y 1280 ms) optimizados para ejecutarse en la Neural Engine de Apple Silicon (macOS 14+ / iOS 17+).

Su relevancia actual radica en que permite desplegar un ASR en streaming de baja latencia con detección de fin de turno directamente en dispositivos Apple, sin servidor y sin GPU dedicada, lo que facilita agentes de voz locales y subtitulado en vivo con privacidad de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T con encoder FastConformer cache-aware (17 capas), decoder LSTM (1 capa, 640 unidades) y joint network lineal |
| Parametros totales | 120 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming con estado de loopback; ventana de atención `att_context_size = [70, ...]`) |
| Tipos de cuantizacion | no disponible (se distribuyen bundles Core ML compilados `.mlmodelc`; no se documentan variantes de cuantización) |
| Idiomas soportados | inglés (`en`) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | Core ML (`.mlmodelc`) + `vocab.json` (SentencePiece) |

## Arquitectura y entrenamiento

El modelo es un RNN-T de 120 M de parámetros. El encoder es un FastConformer de 17 capas con `d_model = 512` y atención cache-aware con ventana de contexto `[70, ...]`, lo que permite procesar audio en streaming manteniendo un estado de loopback entre fragmentos. El decoder es una LSTM de una capa con 640 unidades ocultas y la red conjunta proyecta a 1.027 clases: 1.024 tokens SentencePiece, `<EOU>` (índice 1024), `<EOB>` (1025) y blank (1026).

El estado de streaming se compone de `pre_cache` `[1, 128, N]` (contexto de lookback a nivel de mel, con N=16 para 160 ms/1280 ms y N=9 para 320 ms), `cache_last_channel` `[17, 1, 70, 512]` (caché K/V por capa), `cache_last_time` `[17, 1, 512, 8]` (caché temporal de convolución depthwise) y `cache_last_channel_len` `[1]` int32. Los espectrogramas mel se calculan en el host mediante `Accelerate` (`AudioMelSpectrogram`) para mantener paridad exacta con NeMo sin un grafo de preprocesado separado.

La información disponible no detalla el volumen ni la composición del dataset de entrenamiento original, ni si hubo RLHF/DPO. La conversión se realizó desde `nvidia/parakeet_realtime_eou_120m-v1@a7e2b462` (SHA-256 `6603a22a...`) con `torch==2.7.0`, `nemo_toolkit==2.3.1`, `coremltools==9.0` y Xcode 27.2, y se verificó con una diferencia máxima de tensores de 0.00000000 en los tres bundles frente a las salidas de referencia PyTorch/Core ML.

## Capacidades

- Reconocimiento de voz en streaming en inglés con salida parcial y final por segmentos temporales.
- Detección explícita de fin de turno (`<EOU>`) y de fin de bloque (`<EOB>`), útil para gestionar turnos en agentes de voz.
- Tres perfiles de fragmentación intercambiables (160 ms, 320 ms, 1280 ms) que ajustan latencia, precisión y throughput.
- Ejecución en Neural Engine de Apple Silicon (macOS 14+ / iOS 17+), con cálculo mel nativo en host.
- API Swift (`BuilderHelmAudio`) con `LiveCaptioner`, sesiones de micrófono y debounce de EOU configurable.
- No soporta tool calling, function calling, agentes multi-step ni otras modalidades (visión, audio generativo); es exclusivamente ASR.

## Casos de uso

- Agentes de voz en dispositivos Apple: el perfil `320ms` ofrece un equilibrio entre latencia y precisión (WER 0,00 % en `speech.wav`) y la señal `<EOU>` permite cerrar el turno del usuario sin temporizadores de silencio heurísticos.
- Subtitulado en vivo y captions de baja latencia: el perfil `160ms` (RTFx 19,5×) está pensado para voz en tiempo real y live captions donde prima la latencia mínima.
- Transcripción de alta velocidad en local: el perfil `1280ms` alcanza RTFx 172,3× (0,42 s para 72 s de audio), adecuado para procesar lotes de audio o near-live captions en Mac.
- Asistentes de voz con privacidad por diseño: al ejecutarse en la Neural Engine del dispositivo, el audio no sale del terminal, lo que encaja en entornos con requisitos de confidencialidad.
- Dictado y notas de voz en apps iOS/macOS: la API Swift permite integrar `LiveCaptioner` con sesiones de micrófono y obtener actualizaciones parciales y finales.
- Automatización de reuniones y actas: transcripción en streaming con marcas temporales (`startSeconds`/`endSeconds`) para segmentar intervenciones y generar resúmenes posteriores.
- Kioscos y terminales de atención presencial: ASR local con detección de fin de turno para flujos conversacionales sin conexión a la nube.

## Benchmarks y rendimiento

Datos publicados en la model card para Apple M5 ANE (build Release), sobre `long.wav` (72 s) y `speech.wav`:

| Variante | Ventana / desplazamiento | Frames mel | Pre-caché | Longitud de salida válida | RTFx (`long.wav`) | WER (`speech.wav`) |
|---|---|---|---|---|---|---|
| `160ms/` | 160 ms / 80 ms | 17 | 16 | 2 | 19,5× (3,68 s) | 5,26 % |
| `320ms/` | 630 ms / 320 ms | 64 | 9 | 4 | 68,6× (1,05 s) | 0,00 % |
| `1280ms/` | 1.280 ms / 1.280 ms | 129 | 16 | 16 | 172,3× (0,42 s) | 0,00 % |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LibriSpeech, etc.) más allá de los WER y RTFx indicados.

## Requisitos de hardware

- Ejecución en Apple Silicon con Neural Engine: macOS 14+ o iOS 17+.
- Los benchmarks de la model card se midieron en un Apple M5 (ANE, build Release); no se documentan cifras para otros chips.
- No requiere GPU dedicada ni VRAM de tipo NVIDIA; el cómputo recae en la Neural Engine y el cálculo mel en `Accelerate` del host.
- Tamaño del repositorio: 0,6 GB, lo que permite distribución en apps móviles.
- Despliegue mediante Core ML y la librería Swift `BuilderHelmAudio` (`LiveCaptioner.load(profile:computeUnits:)` con `.neuralEngine`).
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI (no aplicables a este formato).
- Latencia y throughput: RTFx de 19,5×, 68,6× y 172,3× según perfil en M5 ANE; no se publican cifras de latencia absoluta por fragmento.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Streaming / EOU | Licencia |
|---|---|---|---|---|---|
| Parakeet Realtime EOU 120M — Core ML (este) | 120 M | en | Core ML | Sí / sí (`<EOU>`) | NVIDIA Open Model License |
| `nvidia/parakeet_realtime_eou_120m-v1` (original) | 120 M | en | NeMo (`.nemo`) | Sí / sí (`<EOU>`) | NVIDIA Open Model License |
| Whisper (variantes pequeñas) | no disponible en la información | multilingüe | múltiples | No nativo / no | MIT (según versión) |
| Otros ASR en Core ML | no disponible en la información | no disponible | Core ML | no disponible | no disponible |

La información disponible solo permite comparar con el modelo base original de NVIDIA; no se aportan datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Solo admite inglés (`en`); no es multilingüe.
- Es exclusivamente ASR: no genera texto libre, no razona, no soporta tool calling ni agentes.
- El WER del perfil `160ms` es 5,26 % en `speech.wav`, frente a 0,00 % en `320ms` y `1280ms`; el perfil de menor latencia sacrifica precisión.
- Los benchmarks se midieron únicamente en Apple M5 ANE; el rendimiento en otros chips Apple Silicon no está documentado.
- La licencia NVIDIA Open Model License impone condiciones para uso comercial; es necesario revisar los términos y el `NOTICE.md` antes de producción.
- No se documentan sesgos, tasas de alucinación ni comportamiento en dominios acústicos adversos (ruido, acentos, audio telefónico).
- La conversión fija los pesos en bundles Core ML compilados; no se ofrecen variantes cuantizadas ni GGUF, lo que limita el despliegue fuera del ecosistema Apple.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; se trata de una conversión reciente sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/parakeet-realtime-eou-120m-coreml
- Modelo base: https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1
- Revisión del modelo base usada en la conversión: https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1/tree/a7e2b4629593dce0ec19f600e00e9904353fda2d
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Autor de la conversión: https://huggingface.co/BuilderHelm
- Fichero de procedencia: https://huggingface.co/BuilderHelm/parakeet-realtime-eou-120m-coreml/blob/main/provenance.json
- Aviso de atribución: https://huggingface.co/BuilderHelm/parakeet-realtime-eou-120m-coreml/blob/main/NOTICE.md
