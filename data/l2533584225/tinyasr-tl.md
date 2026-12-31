# l2533584225/TinyASR-tl

## Resumen

TinyASR-tl es un proyecto de ajuste fino (fine-tuning) para reconocimiento automático de voz (ASR) en tagalo/filipino (`tl`), derivado del checkpoint `id-ms` (indonesio/malayo) de `TelegramMessenger/TinyASR`. El modelo base emplea una arquitectura Zipformer con decodificación TDT (Token-and-Duration Transducer) y 62,0 M de parámetros en precisión float32. El autor, `l2533584225`, publica tanto el pipeline de entrenamiento como los artefactos resultantes, incluyendo un export INT4 en formato `.tzf.gz` de aproximadamente 29,8 MiB.

La relevancia de este proyecto radica en que el modelo base no incluía un modelo preentrenado para tagalo, por lo que se inicializa desde un idioma austronesio cercano (`id-ms`) y se ajusta con un tokenizador SentencePiece específico de 1024 piezas entrenado sobre corpus tagalo. El resultado está orientado a inferencia en dispositivo (on-device) y streaming, con soporte de entrenamiento distribuido (DDP en nodo único y multi-nodo), QAT (Quantization-Aware Training) y exportación cuantizada a INT4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer + TDT (Token-and-Duration Transducer), variante `zipformer_v9a` |
| Parámetros totales | 62,0 M (checkpoint base `id-ms` en float32) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Float32 (entrenamiento) e INT4 (export `.tzf.gz`, QAT) |
| Idiomas soportados | Tagalo / filipino (`tl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint base), `.pt` (checkpoints de entrenamiento), `.tzf.gz` (export INT4 runtime) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Zipformer, un encoder de tipo transformer eficiente en parámetros diseñado para ASR, combinado con decodificación TDT (Token-and-Duration Transducer), que predice conjuntamente tokens y duraciones, lo que permite streaming y reduce la latencia en inferencia. El checkpoint base `id-ms` tiene 62,0 M de parámetros en float32 y se inicializa con `--partial-init` para el ajuste fino en tagalo.

El entrenamiento se realiza con Icefall y Lhotse, con soporte de DDP en nodo único (`mp.spawn` y `torchrun`) y multi-nodo. Los datos provienen de corpus tagalo en formato parquet: HandsFree Combined Filipino Speech, Sapin Filipino Speech Corpus y Tagalog Free Speech con marcas de tiempo a nivel de palabra. Se entrena un tokenizador SentencePiece BPE de 1024 piezas específico para tagalo (0 desconocidos sobre el corpus HandsFree). El pipeline incluye promediado de checkpoints de cooldown, una fase corta de QAT en INT4 y exportación a `.tzf.gz` con parámetros de cuantización `all=4g64,join=8,dec=8,embed=8`, resultando en un modelo de ~29,8 MiB.

## Capacidades

- Reconocimiento automático de voz en tagalo/filipino con entrada de audio a 16 kHz mono.
- Decodificación streaming gracias a la arquitectura TDT.
- Inferencia on-device con export INT4 de ~29,8 MiB.
- Soporte de entrenamiento distribuido (DDP en nodo único y multi-nodo con `torchrun`).
- Compatibilidad con Lhotse 2.x para preparación de datos.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de audio en tagalo en dispositivos móviles o embebidos: el export INT4 de ~29,8 MiB cabe en memoria reducida y permite ASR on-device sin conexión, adecuado para aplicaciones de dictado o notas de voz.
- Subtitulado y transcripción de contenido en filipino: el modelo puede procesar audio de 16 kHz mono y generar transcripciones para plataformas de vídeo o podcast en tagalo.
- Atención al cliente en filipino: integración en sistemas de IVR o call centers para transcribir llamadas en tagalo y alimentar pipelines de análisis o enrutamiento.
- Investigación en ASR de bajos recursos: el proyecto sirve como referencia reproducible para ajustar modelos Zipformer-TDT desde un idioma austronesio relacionado hacia tagalo con un tokenizador específico.
- Pipelines de datos para entrenamiento ASR: los scripts `prepare_tagalog.py` y `train_tokenizer.py` permiten construir CutSets de Lhotse y tokenizadores desde corpus parquet tagalo.
- Evaluación comparativa de cuantización: la fase de QAT y el export INT4 permiten medir el impacto de la cuantización en precisión y tamaño para modelos ASR pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 62,0 M de parámetros en float32 el checkpoint ocupa ~248 MB, y el export INT4 ~29,8 MiB, lo que sugiere requisitos muy bajos.
- GPU recomendadas: no disponible; el proyecto menciona entrenamiento cloud con CUDA y `k2`, y pruebas locales en GPU Windows.
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo (62,0 M de parámetros), aunque no se especifican modelos concretos.
- Opciones de despliegue: runtime `.tzf.gz` (export propio del proyecto), Icefall para entrenamiento; no se documentan vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM, no aplicables a ASR Zipformer).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-tl | 62,0 M | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| TelegramMessenger/TinyASR (id-ms) | 62,0 M | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| Otros ASR Zipformer-TDT de Icefall | No disponible | No disponible | No disponible | Apache 2.0 | Repositorio Icefall |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ajustado únicamente para tagalo/filipino; no se garantiza funcionamiento en otros idiomas.
- No se han publicado métricas de precisión (WER/CER) en la información disponible, por lo que el rendimiento real es desconocido.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- El modelo se inicializa desde `id-ms` (indonesio/malayo), por lo que puede heredar sesgos o errores de ese dominio.
- El export INT4 puede degradar la precisión respecto al checkpoint float32; no se documenta la magnitud de la degradación.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El shim `k2_win_shim` es solo para pruebas locales en Windows y no debe usarse en producción Linux.
- Riesgo de alucinación en transcripciones con audio ruidoso o fuera de dominio; no se documentan mecanismos de mitigación.

## Enlaces

- Hugging Face: https://huggingface.co/l2533584225/TinyASR-tl
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Icefall (repositorio de entrenamiento): https://github.com/k2-fsa/icefall
