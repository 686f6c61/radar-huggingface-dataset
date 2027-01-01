# diarizers-community/whisper-small-scd-ce

## Resumen

Whisper-Small-SCD-CE es un checkpoint de reconocimiento automático del habla (ASR) multilingüe desarrollado por la comunidad `diarizers-community`, obtenido mediante ajuste fino completo (full fine-tuning) de `openai/whisper-small` (aproximadamente 244 M de parámetros). Su particularidad es que no solo transcribe audio, sino que detecta cambios de hablante (`<st>`) de forma conjunta en la misma pasada de decodificación, lo que permite segmentar locutores en transcripciones sin un pipeline de diarización separado.

El modelo se entrenó con un objetivo de entropía cruzada estándar (vanilla CE) y sirve como checkpoint de control dentro del proyecto `diarizers` v2.0, que implementa estrategias `Turn-to-Diarize` y `Hybrid-SCD`. La innovación clave es el diseño «timestamp-safe» del token `<st>`: reutiliza el ID de vocabulario `50360` (el antiguo `<|startoflm|>`, sin uso en Whisper), de modo que el tamaño del vocabulario no cambia y la decodificación de marcas de tiempo de Hugging Face (`WhisperTimeStampLogitsProcessor`) permanece 100 % compatible.

Es relevante ahora porque ofrece una alternativa completamente Apache-2.0 para diarización basada en ASR, entrenada exclusivamente con 349,5 horas de datos abiertos (AMI, LibriSpeech sintético y MLS en 8 idiomas), y con métricas verificadas sobre 600 clips estratificados que muestran una reducción de WER de 9,47 puntos porcentuales en reuniones reales (AMI) frente al modelo base.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) con token adicional de detección de cambio de hablante (`<st>`) insertado en el vocabulario existente |
| Parámetros totales | 241.734.912 (≈244 M, según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper-small usa ventanas de 30 s de audio por defecto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | en, de, es, fr, it, nl, pl, pt (8 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers); tamaño del repo: 1.0 GB |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder de tipo secuencia a secuencia con encoder de espectrograma log-Mel y decoder autoregresivo. Sobre esta arquitectura se modificó el vocabulario para incorporar un token especial `<st>` de detección de cambio de hablante reutilizando el ID 50360 (`<|startoflm|>`), que quedaba sin uso. Este ID está estrictamente por debajo de `timestamp_begin` y permanece sin suprimir en `generation_config.json`, garantizando compatibilidad con el procesador de logits de marcas de tiempo de Hugging Face. El entrenamiento fue full fine-tuning con objetivo de entropía cruzada estándar (vanilla CE), lo que lo convierte en un control frente a variantes con pérdida específica (`ScdLoss`).

Los datos de entrenamiento consisten en 349,5 horas de habla multihablante 100 % de código abierto: corpus AMI (reuniones reales), LibriSpeech sintetizado con cambios de hablante artificiales y Multilingual LibriSpeech (MLS) en 8 idiomas, también con hablantes sintetizados. No se informa de RLHF ni DPO en la información disponible. La evaluación se realizó sobre 600 clips estratificados de retención (200 AMI, 200 Synth-EN, 200 Synth-MLS-8 lang).

## Capacidades

- Transcripción ASR multilingüe en 8 idiomas europeos (en, de, es, fr, it, nl, pl, pt).
- Detección conjunta de cambios de hablante mediante el token `<st>` decodificado en la misma secuencia que la transcripción.
- Generación de marcas de tiempo fiables: 0 de 600 utterances sin timestamp en la evaluación, gracias al diseño del slot 50360.
- Salida de eventos de cambio de hablante (`asr.last_scd_events` en el wrapper `WhisperSCDASR`).
- Integración en el ecosistema `diarizers` v2.0 con perfiles `hybrid-scd` y `turn-to-diarize` (fusión con FlaxSegment powerset + DiarizationLM).
- Compatible con la pipeline `automatic-speech-recognition` de Transformers y con `endpoints_compatible`.
- No se documentan capacidades de tool calling, agentes, visión ni audio multimodal más allá de ASR.

## Casos de uso

- Diarización de reuniones grabadas (AMI u otras): transcripción de audio de varios locutores con segmentación por hablante en una sola pasada, sin pipeline de separación de voz independiente; adecuado por su entrenamiento directo sobre AMI con reuniones reales.
- Actas y transcripciones de reuniones corporativas: el modelo genera texto con marcas de cambio de hablante que posteriormente se pueden asignar a nombres con `DiarizationLM` u otros postprocesos.
- Subtitulado multilingüe con identificación de interlocutor: al soportar 8 idiomas en un único checkpoint, se puede usar en contenido divulgativo o entrevistas con cambios de idioma/locutor.
- Análisis de llamadas de atención al cliente: el token `<st>` permite separar agente y cliente en la transcripción para calcular métricas como tiempos de habla o intervenciones por turno.
- Generación de datos etiquetados de diarización: al ser Apache-2.0 y entrenado con datos abiertos, se puede usar como generador de pseudoetiquetas para ajustar modelos de diarización propios.
- Investigación en detección de cambio de hablante: sirve como baseline/control de CE frente a variantes con `ScdLoss` en experimentos comparativos de `diarizers`.
- Pipelines de transcripción con postprocesado LLM: los tokens `<st>` y las marcas de tiempo sirven como entrada estructurada a modelos de lenguaje para resúmenes y extracción de acuerdos.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Comparativa |
|---|---|---|---|
| AMI Test (200 clips reales) | WER | 24,26 % | -9,47 pp vs `whisper-small` base; 23,38 % en modo `[noTS]` |
| AMI Test | `[TS]` Token F1 | 70,27 % | No disponible frente a otras variantes |
| AMI Test | Precisión ±250 ms / ±500 ms | 41,25 % / 51,26 % | No disponible frente a otras variantes |
| Synth-EN Test (200 clips) | WER | 5,51 % | No disponible frente a otras variantes |
| Synth-EN Test | `[TS]` Token F1 | 97,49 % | No disponible frente a otras variantes |
| Synth-EN Test | Precisión ±500 ms | 96,67 % | No disponible frente a otras variantes |
| Synth-MLS-8lang (200 clips) | `[TS]` Token F1 | 98,37 % | No disponible frente a otras variantes |
| Synth-MLS-8lang | Precisión ±500 ms | 97,64 % | No disponible frente a otras variantes |
| Fiabilidad de timestamps | Utterances sin timestamp | 0 / 600 | Slot 50360 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.), ya que el modelo es exclusivamente de ASR + SCD.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,9–1,0 GB en fp16 en el daemon de pesos (≈244 M × 2 bytes), más overhead de activaciones y buffers de audio; históricamente Whisper-small cabe holgadamente en GPUs consumer de 4 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090), A100/H100 para carga por lotes, o incluso CPU para clips cortos (el `Quickstart` del autor muestra `device="cpu"`).
- Cabe en consumer GPU: sí, prácticamente en cualquier GPU con ≥4 GB de VRAM; también en Apple Silicon y CPU.
- Opciones de despliegue: Transformers (pipeline `automatic-speech-recognition` y wrapper `WhisperSCDASR`), `diarizers` v2.0, endpoints compatibles; no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI porque el modelo es de audio.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Licencia | Diarización integrada | Tamaño repo |
|---|---|---|---|---|---|
| Whisper-Small-SCD-CE (este) | 244 M | 30 s por ventana (Whisper) | Apache-2.0 | Sí, vía token `<st>` | 1.0 GB |
| openai/whisper-small (base) | 244 M | 30 s por ventana | Apache-2.0 | No | ~1 GB |
| pyannote/segmentation (referencia de diarización) | No disponible | No disponible | No disponible (uso condicionado) | Sí, diarización pura sin ASR | No disponible |

La comparación es necesariamente parcial: el checkpoint está pensado para reemplazar a `whisper-small` en transcripción, añadiendo detección de cambio de hablante y manteniendo la licencia Apache-2.0. No se dispone de datos comparativos frente a modelos de diarización como pyannote o NeMo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento con LibriSpeech sintético y MLS puede sobrerrepresentar condiciones de estudio y habla limpia frente a reuniones reales (el WER en AMI, 24,26 %, es notablemente peor que en Synth-EN, 5,51 %).
- Riesgo de alucinación en ASR: como todo modelo Whisper, puede inventar texto en pasajes con silencio, música o ruido; no se aporta evaluación específica de alucinaciones.
- El `[TS]` Token F1 en AMI (70,27 %) indica que la detección de cambio de hablante en reuniones reales es sensiblemente más baja que en audio sintetizado (>96 %), por lo que la asignación de turnos en producción requiere postprocesado o validación humana.
- Limitación de idioma: solo 8 idiomas europeos; no hay cobertura documentada de español rioplatense, dialectos regionales, ni de lenguas fuera de la lista.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación; aun así, el corpus AMI y MLS tienen sus propias condiciones de uso y, si se reentrena, deben respetarse.
- Dependencia de diseño no estándar: el uso del token `<|startoflm|>` como `<st>` es una convención del proyecto `diarizers`; los usuarios que decodifiquen sin `generation_config.json` o sin las utilidades del repo pueden obtener resultados degradados (`admin` del token).
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta: disponibilidad y madurez de ecosistema aún limitadas.

## Enlaces

- Hugging Face: https://huggingface.co/diarizers-community/whisper-small-scd-ce
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio `diarizers` v2.0: https://github.com/diarizers-community/diarizers
- USM-SCD: Multilingual Speaker Change Detection Based on Large Pretrained Foundation Models (ICASSP 2024)
- Augmenting Transformer-Transducer Based Speaker Change Detection with Token-Level Training Loss (ICASSP 2023)
- Turn-to-Diarize: Online Speaker Diarization Constrained by Transformer Transducer Speaker Turn Detection (ICASSP 2022)
- DiarizationLM: Speaker Diarization Post-Processing with Large Language Models (Interspeech 2024)
