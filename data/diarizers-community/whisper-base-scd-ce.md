# diarizers-community/whisper-base-scd-ce

## Resumen

Whisper-Base-SCD-CE es un punto de control derivado de `openai/whisper-base` (74 M de parámetros) que combina reconocimiento automático del habla (ASR) y detección de cambio de hablante (speaker change detection, SCD) en un único modelo multilingüe. Lo desarrolla la comunidad `diarizers-community` como parte del ecosistema `diarizers` v2.0, orientado a pipelines de diarización de hablantes (`Turn-to-Diarize` y `Hybrid-SCD`).

La innovación principal es la reutilización del token `<|startoflm|>` de Whisper (ID 50360) como marca de cambio de hablante (`<st>`), sin ampliar el vocabulario y sin suprimirlo en `generation_config.json`, lo que mantiene compatibilidad total con el `WhisperTimeStampLogitsProcessor` de Hugging Face. Se ha entrenado con entropía cruzada estándar (CE) sobre 349,5 horas de audio público con múltiples hablantes (AMI, LibriSpeech sintético y Multilingual LibriSpeech en 8 idiomas).

Su relevancia radica en que permite obtener transcripciones con marcas de cambio de hablante fiables (0 de 600 utrerancias sin marca de tiempo en la evaluación reportada) usando un modelo de solo 74 M de parámetros y licencia Apache-2.0, lo que facilita el despliegue en entornos con recursos limitados y uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (base), adaptado para ASR + deteccion de cambio de hablante |
| Parametros totales | 72.593.920 (~74 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite las cuantizaciones habituales de transformers/GGUF si se convierte) |
| Idiomas soportados | en, de, es, fr, it, nl, pl, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-base`, un transformer encoder-decoder con 74 M de parámetros y ventana de audio de 30 segundos. Sobre esa base se realiza un ajuste completo (full fine-tuning) con un objetivo de entropía cruzada estándar (CE) para predecir, además del texto transcrito, el token especial `<st>` en cada cambio de hablante. Para ello se reutiliza el ID 50360 (`<|startoflm|>`), que queda por debajo de `timestamp_begin` y no se suprime durante la generación, garantizando que los procesadores de marcas de tiempo de Whisper sigan funcionando sin modificaciones.

El entrenamiento utiliza 349,5 horas de audio público con múltiples hablantes: reuniones reales de AMI, LibriSpeech sintético y Multilingual LibriSpeech en 8 idiomas. No se emplea RLHF ni DPO; el objetivo es exclusivamente supervisado con CE. La combinación con el pipeline `diarizers` v2.0 permite fusionar las marcas `<st>` del modelo con componentes externos (FlaxSegment powerset y DiarizationLM) para producir diarizaciones completas.

## Capacidades

- Reconocimiento automático del habla multilingüe en 8 idiomas (inglés, alemán, español, francés, italiano, neerlandés, polaco y portugués).
- Detección de cambio de hablante mediante el token `<st>` insertado en la transcripción.
- Generación de marcas de tiempo compatibles con `WhisperTimeStampLogitsProcessor` (0/600 utrerancias sin marca en la evaluación reportada).
- Integración con pipelines de diarización (`Turn-to-Diarize`, `Hybrid-SCD`) a través de la librería `diarizers` v2.0.
- Uso independiente mediante la clase `WhisperSCDASR`, que expone los eventos de cambio de hablante (`last_scd_events`).
- Compatibilidad con la librería `transformers` y con el pipeline `automatic-speech-recognition`.
- No se documentan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones con atribución de hablantes: el modelo inserta `<st>` en cada cambio de turno, lo que permite segmentar automáticamente reuniones de AMI y similares sin un diarizador separado.
- Generación de subtítulos para vídeo multilingüe: al soportar 8 idiomas y marcas de tiempo, puede alimentar pipelines de subtitulado que necesiten distinguir interlocutores.
- Análisis de llamadas de atención al cliente: la detección de cambio de hablante facilita separar agente y cliente en grabaciones, con un modelo de 74 M apto para despliegue en CPU.
- Investigación en diarización: sirve como línea base controlada (CE vanilla) para comparar con variantes entrenadas con `ScdLoss` dentro del ecosistema `diarizers`.
- Sistemas de transcripción en el borde (edge): su tamaño reducido permite ejecutarlo en dispositivos con poca memoria o en CPU, manteniendo la funcionalidad de SCD.
- Preprocesado para pipelines de resumen o análisis de conversaciones: las transcripciones segmentadas por hablante alimentan modelos posteriores de resumen o extracción de acciones.
- Evaluación de robustez de ASR en entornos multihablante: el modelo reporta WER de 33,78 % en AMI Test, lo que lo hace útil como referencia en pruebas de calidad.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| AMI Test (200 clips, reuniones reales) | WER | 33,78 % (-4,51 pp frente a `whisper-base`) |
| AMI Test | Recall `[noTS]` | 61,18 % |
| AMI Test | Token F1 `[TS]` | 61,12 % |
| AMI Test | Precision ±500 ms | 49,91 % |
| Synth-EN Test (200 clips) | Token F1 `[TS]` | 94,12 % |
| Synth-MLS-8lang Test (200 clips, 8 idiomas) | Token F1 `[TS]` | 94,91 % |
| Synth-MLS-8lang Test | Precision ±500 ms | 93,82 % |
| Fiabilidad de marcas de tiempo | Utrerancias sin marca | 0 / 600 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3 GB en fp32 para los pesos (72,6 M de parámetros); menos de 0,2 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona sin problema en RTX 4090, A100, H100 y GPUs de gama baja.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer actual e incluso en CPU (el ejemplo de la model card usa `device="cpu"`).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), `diarizers` v2.0 (`DiarizersPipeline` y `WhisperSCDASR`); no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | SCD integrado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-base-scd-ce (este) | 74 M | Ventana de 30 s (Whisper) | Si (`<st>`) | Apache-2.0 | Hugging Face (`diarizers-community`) |
| openai/whisper-base | 74 M | Ventana de 30 s | No | MIT | Hugging Face |
| openai/whisper-small | 244 M | Ventana de 30 s | No | MIT | Hugging Face |
| pyannote/speaker-diarization | No disponible | No disponible | Diarizacion dedicada | No disponible | Hugging Face (con condiciones) |

El modelo mantiene el tamaño de `whisper-base` y añade detección de cambio de hablante con una licencia Apache-2.0 permisiva, frente a soluciones de diarización dedicadas con licencias más restrictivas.

## Limitaciones y advertencias

- El WER en reuniones reales (AMI Test) es del 33,78 %, elevado para producción de transcripción de alta calidad; conviene combinarlo con modelos mayores si la precisión textual es crítica.
- La precisión de las marcas de cambio de hablante en AMI Test es moderada (Token F1 ~61 %, ±500 ms ~50 %), sensiblemente inferior a la obtenida en datos sintéticos (>93 %).
- No se documentan sesgos específicos, pero al entrenarse con AMI y LibriSpeech/MLS hereda los sesgos de esos corpus (dominio de reuniones y lectura, acentos limitados).
- Riesgo de alucinación propio de Whisper en segmentos con silencio o ruido; no se han publicado medidas específicas para este checkpoint.
- Cobertura lingüística limitada a 8 idiomas; no se garantiza rendimiento fuera de ellos.
- La reutilización del ID 50360 requiere que no se modifique `generation_config.json` para suprimir ese token; hacerlo rompería la detección de cambio de hablante.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo base `openai/whisper-base` tiene licencia MIT, compatible con Apache-2.0, pero conviene verificar la cadena de licencias en despliegues comerciales.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizers-community/whisper-base-scd-ce
- Modelo base: https://huggingface.co/openai/whisper-base
- Repositorio `diarizers` v2.0: https://github.com/diarizers-community/diarizers
- USM-SCD: Multilingual Speaker Change Detection Based on Large Pretrained Foundation Models (ICASSP 2024), Guanlong Zhao et al.
- Augmenting Transformer-Transducer Based Speaker Change Detection with Token-Level Training Loss (ICASSP 2023), Guanlong Zhao et al.
- Turn-to-Diarize: Online Speaker Diarization Constrained by Transformer Transducer Speaker Turn Detection (ICASSP 2022), Wei Xia et al.
- DiarizationLM: Speaker Diarization Post-Processing with Large Language Models (Interspeech 2024), Quan Wang et al.
