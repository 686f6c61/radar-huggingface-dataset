# JustACluelessKidAtSchool/TinyASR-en-sherpa-onnx

## Resumen
TinyASR-en-sherpa-onnx es una conversión cuantizada a INT8 del modelo de reconocimiento automático de habla TinyASR (rama inglesa) en formato `sherpa-onnx`, empaquetada como un conjunto de grafos ONNX de aproximadamente 75 MB. Lo publica el usuario JustACluelessKidAtSchool a partir del modelo base TelegramMessenger/TinyASR y está pensada como sustituto directo del backend Whisper en la integración oficial de Home Assistant (`wyoming-faster-whisper`).

El modelo resuelve un problema muy concreto: ejecutar ASR en inglés en hardware modesto (Raspberry Pi 4/Pi 5, CPU x86-64 sin GPU ni PyTorch) dentro de pipelines de voz de Home Assistant, donde alternativas como Fluid Speech Pro (~800 MB) o Canary (~1 GB) resultan demasiado pesadas. La arquitectura es un transductor Zipformer2 con decodificador híbrido Conv1d + LSTM y joiner TDT de cinco duraciones.

Su relevancia actual es de nicho pero práctica: demuestra que un ASR de ~75 MB en INT8 puede mantener exactitud equivalente a FP32 en clips de referencia y alcanzar velocidades de 88×–129× tiempo real en CPU de escritorio, con un tiempo de carga de 1,03 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor Zipformer2 (encoder full-context, `causal=True`) + decodificador híbrido `Conv1d(k=2) + LSTM(512)` + joiner TDT de 5 duraciones |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo offline, no streaming) |
| Tipos de cuantizacion | INT8 dinámica `QUInt8` per-channel solo en `MatMul` de pesos lineales; LSTM del decodificador mantenida en FP32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx` 63,1 MB, `decoder.int8.onnx` 10,9 MB, `joiner.int8.onnx` 1,1 MB) + `tokens.txt` (vocabulario SentencePiece de 1056 entradas) |

## Arquitectura y entrenamiento
El modelo es una conversión, no un entrenamiento nuevo, del checkpoint `TelegramMessenger/TinyASR` (ruta `checkpoints/float32/en-ru-uk`, revisión `7a22af6ecb5b28aab96afb92be6b528b079a4d7d`). El encoder es un Zipformer2 de contexto completo con capas convolucionales causales sin máscara de atención, seguido de un decodificador híbrido `Conv1d(k=2) + LSTM(512)` (con `lstm_gate=0.1548`) y un joiner TDT de cinco duraciones (0 a 4). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

La conversión incorpora varias adaptaciones técnicas para que `sherpa-onnx` cargue el modelo correctamente: remapeo del vocabulario para colocar `<blk>` en el último índice (1055); inserción de una matriz no negativa `[80, 80]` resuelta por `scipy.optimize.nnls` dentro del grafo del encoder para alinear las características log-mel de Slaney/librosa con las de Kaldi HTK; cuantización selectiva INT8 que excluye 75 operaciones `MatMul` de activación-activación y la proyección mel; y enmascarado a `-1e4` de tokens de control no usados en el sesgo del joiner. El script `export_sherpa_onnx.py` está incluido en el repositorio y admite `--lang en|ru|uk`.

## Capacidades
- Reconocimiento automático de habla en inglés, en modo offline (no streaming).
- Modelo TDT con predicción de duración (5 duraciones), pensado para decodificación greedy.
- Ejecución completamente en CPU con `onnxruntime`, sin dependencia de PyTorch.
- Integración nativa con `sherpa-onnx` como `model_type="nemo_transducer"`.
- Compatibilidad con el backend `sherpa` de `wyoming-faster-whisper` y la app Whisper de Home Assistant.
- Manejo de entradas cortas mediante guardas de padding y una llamada de priming de 128 muestras en silencio.
- No soporta tool calling, agentes, visión, audio clásico ni capacidades multilingües más allá del inglés.

## Casos de uso
- Asistente de voz en Home Assistant sobre Raspberry Pi 4/Pi 5: el modelo se instala como backend `sherpa` en la app Whisper y procesa comandos de voz cortos enteramente en CPU con un footprint de ~75 MB, evitando modelos de 800 MB–1 GB.
- Automatización doméstica por voz ("Turn on the living room light"): clips de 2 segundos se transcriben en decenas de milisegundos en CPU de escritorio, adecuados para latencias de respuesta percibidas como inmediatas en un hogar.
- Despliegue offline en dispositivos embebidos ARM64: la ausencia de PyTorch y la carga completa en memoria hacen viable la ejecución en hardware sin GPU con `local_files_only: true`.
- Servicio de transcripción local con el CLI de `wyoming-faster-whisper`: el ejemplo `--stt-library sherpa --model JustACluelessKidAtSchool/TinyASR-en-sherpa-onnx --language en` permite levantar un endpoint TCP en el puerto 10300.
- Prototipado de pipelines de voz en entornos de investigación con pocos recursos: al ser un único paquete ONNX autocontenido, se integra con `sherpa-onnx==2.0.4` y `onnxruntime==1.32.0` sin dependencias pesadas.
- Transcripción de notas o dictado de comandos cortos en escritorio: con una velocidad medida de 88,9× en un clip de 2,09 s, resulta útil para utilidades ligeras integradas en escritorio x86-64.
- Evaluación comparativa de cuantización INT8 frente a FP32: el autor incluye verificaciones donde las salidas INT8 y FP32 coinciden, lo que sirve como referencia metodológica para otros modelos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER en datasets públicos) en la información disponible. El autor sí publica mediciones de latencia y exactitud sobre clips concretos con `sherpa-onnx==2.0.4` y `onnxruntime==1.32.0`, decodificación greedy y 4 hilos en CPU x86-64:

| Clip | Duración | Latencia (INT8) | Velocidad | Salida (INT8 y FP32 idénticas salvo indicación) |
|---|---:|---:|---:|---|
| `jfk.wav` | 11,00 s | 88 ms | 125,3× RT | "And so, my fellow Americans ask not what your country can do for you, ask what you can do for your country." |
| `mlk.wav` | 13,00 s | 101 ms | 128,9× RT | "I have a dream that one day this nation will rise up and live out the true meaning of its creed." |
| `cmd1.wav` (espeak-ng) | 2,09 s | 24 ms | 88,9× RT | "Turn on the living room light." (FP32: "lights.") |

Otras mediciones: tiempo de carga de 1,03 s (frente a 1,61 s en FP32); priming con 128 muestras en silencio en 8,2 ms devolviendo cadena vacía; 1,0 s de silencio devuelve cadena vacía. RTF de escritorio entre 0,008 y 0,011. No hay datos de WER ni mediciones en Raspberry Pi.

## Requisitos de hardware
- VRAM/RAM estimada: no aplica GPU; el paquete completo ocupa ~75,0 MB en disco y se carga en memoria en CPU (repositorio de 0,1 GB).
- GPU recomendadas: no disponibles; el modelo está diseñado para CPU con `provider="cpu"`.
- Compatibilidad con consumer GPU: no relevante; se ejecuta en CPU x86-64 y ARM64.
- Hardware objetivo declarado: Raspberry Pi 4 y Pi 5 (`aarch64`); el autor advierte de que la latencia en ARM64 será mayor que en escritorio x86-64.
- Opciones de despliegue: `sherpa-onnx` (2.0.4), `onnxruntime` (1.32.0), app oficial Whisper de Home Assistant, `wyoming-faster-whisper` (CLI y handler), y cualquier runtime ONNX que cargue grafos con `QUInt8` per-channel.
- Latencia y throughput conocidos: 88–129× tiempo real en CPU de escritorio con 4 hilos; 24 ms para un clip de 2,09 s; 88 ms para uno de 11 s. No hay cifras publicadas para Raspberry Pi.
- No requiere `initial_prompt` (ignorado por el backend `sherpa`) y debe configurarse `sherpa_streaming: false`.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto/streaming | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-en-sherpa-onnx | ~75 MB (INT8 ONNX) | Offline, no streaming | 88–129× RT en CPU x86-64; sin WER publicado | GPL-3.0 | Hugging Face, repo 0,1 GB |
| Fluid Speech Pro (mencionado por el autor) | ~800 MB | No disponible | No disponible | No disponible | No disponible |
| Canary (mencionado por el autor) | ~1 GB | No disponible | No disponible | No disponible | No disponible |
| Whisper (base) | No disponible en la información | Offline | No disponible | No disponible | No disponible |

La comparativa se limita a las referencias citadas en la model card; no hay datos suficientes para comparar en parámetros, WER ni contexto.

## Limitaciones y advertencias
- Licencia GPL-3.0: impone obligaciones de copyleft que pueden afectar a la distribución de productos que integren el modelo; revisar antes de uso comercial.
- Solo inglés: aunque el checkpoint base cubre en-ru-uk, esta conversión expone únicamente la rama `en`.
- No es streaming: la integración `sherpa-onnx` es offline, por lo que no sirve para transcripción en tiempo real palabra a palabra.
- El carácter de comilla doble literal (`"`) no se emite: el token 12 se reinterpreta como `EOU_TOKEN` y los slots de control no usados se enmascaran en el joiner.
- Posibles discrepancias menores entre INT8 y FP32 en entradas ambiguas (ejemplo: "light." frente a "lights.").
- Riesgo de alucinación no cuantificado: no se han publicado métricas de WER ni evaluación en datasets ruidosos o con acentos.
- `initial_prompt` se ignora en el backend `sherpa`, lo que limita el sesgo de vocabulario en dominios técnicos.
- La latencia en Raspberry Pi no está medida; el rendimiento real puede degradarse en ARM64 con 4 hilos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario no demostrados.

## Enlaces
- Hugging Face: https://huggingface.co/JustACluelessKidAtSchool/TinyASR-en-sherpa-onnx
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio de la app Whisper de Home Assistant citado en la model card: `home-assistant/app-whisper`
- Librería de inferencia: `sherpa-onnx` (versión probada 2.0.4) y `onnxruntime` (1.32.0)
- Script de exportación incluido en el repo: `export_sherpa_onnx.py`
- Referencia de código citada en la model card: `tinyasr/src/model.rs` y `tinyasr/src/text.rs`
- No se han encontrado en la búsqueda web papers, blogs ni demos adicionales para este modelo.
