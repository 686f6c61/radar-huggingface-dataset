# eightb/tinyasr-spqt-pq

## Resumen

`eightb/tinyasr-spqt-pq` es un modelo de reconocimiento automatico del habla (ASR) multilingue derivado de `TelegramMessenger/TinyASR`, una arquitectura Zipformer entrenada por Telegram Messenger (autor original: dkaraush). El modelo ha sido sometido a cuantizacion post-entrenamiento (PTQ) por el autor `eightb` mediante una pila de runtime en Rust sin operaciones en punto flotante (`FP_OPS = 0`) y un esquema de compresion ternaria denominado Base-243 SPQT / Phoenix-2.

El objetivo es ejecutar ASR multilingue (ingles, espanol, italiano y portugues) en dispositivos con recursos muy limitados, reduciendo los pesos de 247,78 MB en FP32 a 33-36 MB comprimidos, con un overhead minimo y sin necesidad de instrucciones de coma flotante. El checkpoint incluye ademas una puerta VAD previa (`PQ-VAD`) y un canal de prosodia y emocion (`QuantTern`) que emite etiquetas ternarias de valencia, activacion y dominancia junto con la transcripcion.

Es relevante ahora porque demuestra que la cuantizacion ternaria empaquetada en base 243 puede acercarse al QAT INT4 oficial del modelo original en italiano y espanol, manteniendo un tamano reducido y una portabilidad alta a entornos `no_std` (Rust embebido).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder + decoder + joiner, tipo transducer), derivada de `TelegramMessenger/TinyASR` |
| Parametros totales | 61,94 millones (runtime params) |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible (modelo ASR de ventana acustica; sin contexto textual especificado) |
| Tipos de cuantizacion | Ternaria Base-243 (`{-1,0,+1}`, 5 trits/byte, 1,60 bpw por plano; 3,20 bpw en `Phoenix-2` 2-planos), `Int8PerRowQ24`, Q24 integer scales |
| Idiomas soportados | en, es, it, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor propio `PQTA01` (`.pqta` / `.pqta.gz`); el checkpoint base es `.safetensors` |

## Arquitectura y entrenamiento

El modelo base `TelegramMessenger/TinyASR` es un Zipformer (familia de transformers con atencion de longitud variable y convoluciones downsampleadas) en configuracion transducer de ASR, con encoder, decoder y joiner. El autor no publica el numero exacto de tokens de entrenamiento, pero la model card indica que el modelo base fue entrenado principalmente con YODAS v3 (CC BY 3.0).

La adaptacion de `eightb` es una cuantizacion post-entrenamiento en varios esquemas: `Phoenix-2 GPTQ` (2 planos residuales, 3,20 bpw, con grupos `g=64` y `g=128`) aplicado a las 270 lineares del encoder, y `1P-SPQT` (1,60 bpw) aplicado a las 90 lineares de feed-forward; el resto de tensores (embedding, decoder, joiner, eou) emplean `Int8PerRowQ24`. Todos los contenedores `PQTA01` incluyen verificacion CRC32 por tensor y decodificacion de IEEE-754 en enteros puros (`FP_OPS = 0`). No hubo reentrenamiento: la calibracion de la cuantizacion se hizo sobre 100 clips de `PolyAI/minds14` `[0..24]` (split de Hessian).

## Capacidades

- Reconocimiento automatico del habla multilingue en 4 idiomas: ingles, espanol, italiano y portugues.
- Transcripcion con marcas de tiempo por palabra.
- Deteccion de actividad de voz (VAD) previa de bajo coste (`PQ-VAD`, `baye-ear-core` + `NoiseDetector` + `MarineSalience`) con estado inferior a 256 bytes, que omite el 66,97% de los chunks en flujos con habla dispersa.
- Canal de prosodia y emocion `QuantTern`: etiquetas ternarias de valencia, activacion y dominancia expresadas como fracciones `p/q` exactas, pitch AMDF (75-320 Hz), centroide espectral, `Q12` warmth y `Q15` RMS.
- Decodificacion con beam search (beam 4 en los benchmarks publicados) y soporte de eou (end of utterance).
- Asi como runtime Rust `no_std`, `forbid(unsafe_code)` y `deny(clippy::float_arithmetic)`, orientado a ejecucion sin sistema operativo.
- No dispone de tool calling, generacion de texto libre ni razonamiento multietapa (es un modelo exclusivamente acustico).

## Casos de uso

- Reconocimiento de voz en dispositivos embebidos y microcontroladores: el contenedor comprimido de 33,27 MB y la ausencia de operaciones en punto flotante permiten ejecutar el modelo en entornos Rust `no_std` donde no hay FPU.
- Aplicaciones Android o iOS con transcripcion sin conexion: los 33-36 MB comprimidos caben en el almacenamiento de una app movil ligera y el VAD previo reduce el consumo en escucha continua.
- Dictado en tiempo real: la puerta `PQ-VAD` es 2,13 veces mas rapida que Silero VAD (4.152x en tiempo real) y el canal prosodico consume alrededor de 3 ms por clip de 5,86 s, factible para streaming.
- Transcripcion de llamadas en espanol o italiano con deteccion de emocion: `QuantTern` emite valencia, activacion y dominancia por palabra, util para analitica de calidad en centros de atencion.
- Subtitulado multilingue de contenidos en ingles, italiano o portugues: los WER medidos son 10,35% en LibriSpeech (`dev-clean`) y 9,77% en Minds14 italiano, aceptables para subtitulos asistidos por revisor humano.
- Sistemas de dictado o busqueda en aplicaciones de correo y mensajeria: la incorporacion del vocabulario de eou y transcripciones con marcas de tiempo facilita segmentar y buscar audios.
- Pipelines de evaluacion de modelos ASR en produccion: la verificacion CRC32 integrada en `PQTA01` permite validar la integridad de los pesos en despliegue.

## Benchmarks y rendimiento

| Variante | Politica de cuantizacion | Tamano `.gz` | WER EN (LibriSpeech) | WER ES | WER IT | WER PT | Cos. encoder / SNR |
|---|---|---:|---:|---:|---:|---:|---:|
| FP32 Baseline | Float32 runtime | 247,78 MB | 8,17% / 3,16% CER | 13,60% | 9,25% | 13,65% | 1,0000 / ∞ |
| Upstream INT4 QAT | QAT INT4 | 32,20 MB | 8,78% / 3,88% CER | 13,88% | 11,05% | 14,92% | 0,9793 / 13,86 dB |
| `phoenix2-g128.pqta.gz` (flagship) | 2P-Phoenix-2 `g=128` en encoder + Int8 per row | 33,27 MB | 10,35% / 4,90% CER | 14,73% | 9,77% | 18,10% | 0,8880 / 6,78 dB |
| `phoenix2-g64.pqta.gz` | 2P-Phoenix-2 `g=64` + Int8 per row | 36,16 MB | 10,96% / 5,30% CER | 14,16% | 10,03% | 18,10% | 0,9003 / 7,28 dB |
| `spqt1-ff-int8.pqta.gz` | 1P-SPQT en FF + Int8 resto | 36,74 MB | 10,00% / 4,49% CER | 15,58% | 12,60% | 22,54% | 0,8356 / 5,07 dB |

Los datos provienen de LibriSpeech `dev-clean` (73 clips, 481,04 s, 1.150 palabras de referencia) y de Minds14 `[25..44]` (20 clips por idioma). El flagship logra WER competitivo con INT4 QAT en italiano y espanol, pero queda por detras en ingles y portugues.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 0,5 GB con la variante `.pqta.gz` de 33,27 MB; 247,78 MB sin comprimir en FP32.
- El modelo cabe holgadamente en cualquier GPU consumer (GTX, RTX) y en CPU embebidas; se ha verificado en RTX 4090 para el calculo de paridad de encoder.
- Opciones de despliegue: runtime Rust propio (`tinyasr-pq-bench`, `tinyasr-pq-augment`), con soporte `no_std`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: el canal `QuantTern` consume ~3 ms por clip de 5,86 s (~1.946x tiempo real). El VAD `PQ-VAD` es 2,13x mas rapido que Silero VAD. No se publica throughput del ASR completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER EN (LibriSpeech) | WER ES (Minds14) | Licencia | Formato |
|---|---|---|---|---|---|---|
| `eightb/tinyasr-spqt-pq` (phoenix2-g128) | 61,94 M | no disponible | 10,35% | 14,73% | Apache-2.0 | PQTA01 (.pqta.gz) |
| `TelegramMessenger/TinyASR` INT4 QAT | 61,94 M | no disponible | 8,78% | 13,88% | Apache-2.0 | Tensor propio (.tzf) |
| `TelegramMessenger/TinyASR` FP32 | 61,94 M | no disponible | 8,17% | 13,60% | Apache-2.0 | safetensors |

Alternativas externas como Whisper o Zipformer de ESPnet no figuran en la informacion disponible con comparativas mesures; no disponible.

## Limitaciones y advertencias

- Solo cubre cuatro idiomas (en, es, it, pt); otros idiomas no estan soportados.
- El WER en portugues (18,10%) y en LibriSpeech (10,35%) empeora respecto al FP32 original (13,65% y 8,17%), por lo que no es adecuado para usos que exigieron precision FP32.
- No es un modelo generativo: no implementa chat, tool calling ni razonamiento; es estrictamente un modelo acustico-transducer.
- No hay informacion sobre sesgos demograficos o acentuales en el dataset (YODAS v3, CC BY 3.0); el entrenamiento original es de terceros.
- El esquema PQTA01 es un formato propietario del autor: exige el runtime Rust de 8b-is y no es compatible con ecosistemas estandar (Whisper, ONNX).
- El modelo no ha sido reentrenado para PTQ; no se han validado escenarios muy ruidosos, solapamientos de interlocutores o audio de baja calidad mas alla de los splits citados.
- Licencia Apache-2.0 en pesos derivados de `TelegramMessenger/TinyASR`: se deben conservar los avisos de copyright originales (ver `LICENSE` y `NOTICE` del repositorio).

## Enlaces

- Hugging Face: https://huggingface.co/eightb/tinyasr-spqt-pq
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio original TinyASR: https://github.com/dkaraush/tinyasr
- Codigo fuente (canonico): https://git.8s.is/8b-is/tinyasr-spqt-pq
- Espejo en GitHub: https://github.com/8b-is/tinyasr-spqt-pq
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Silero VAD: https://github.com/snakers4/silero-vad
- Dataset PolyAI/minds14: referencia en la model card; no se proporciona URL directa
