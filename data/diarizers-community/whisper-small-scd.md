# diarizers-community/whisper-small-scd

## Resumen
`whisper-small-scd` es un checkpoint de Whisper Small (244M de parámetros) ajustado por la comunidad `diarizers-community` para realizar de forma conjunta reconocimiento automático del habla (ASR) y detección de cambios de hablante (SCD, speaker change detection) en ocho idiomas. Partiendo de `openai/whisper-small`, el modelo repurpone el token `<|startoflm|>` de Whisper (ID 50360) como token `<st>` para marcar fronteras de turno de hablante, sin modificar el tamaño del vocabulario ni romper la compatibilidad con el procesador de marcas de tiempo de Hugging Face.

El entrenamiento emplea la función de pérdida `ScdLoss` (pérdida a nivel de token FA/FR más riesgo esperado EMBR) sobre 349,5 horas de voz multi-hablante de código abierto (AMI, LibriSpeech sintético y Multilingual LibriSpeech en ocho idiomas). Su relevancia radica en que integra ASR y segmentación por hablante en un único modelo de 244M, evitando pipelines separados de VAD y diarización, y manteniendo marcas de tiempo fiables (0 de 600 utterances sin timestamp en la evaluación). Se distribuye bajo licencia Apache-2.0 y está pensado para usarse con el ecosistema `diarizers` v2.0 (`Turn-to-Diarize` y `Hybrid-SCD`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small), con token `<st>` añadido mediante repurposing de `<\|startoflm\|>` (ID 50360) |
| Parametros totales | 241.734.912 (metadatos del Hub; model card indica 244M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (Whisper Small: ventana de audio de 30 s por chunk; no se indica en la ficha del autor) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, de, es, fr, it, nl, pl, pt (8 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (también compatible con transformers) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura encoder-decoder de `openai/whisper-small` (244M de parámetros) y añade la detección de cambios de hablante como una tarea de generación token a token. Para ello se reutiliza el token `<|startoflm|>` (ID 50360, estrictamente inferior a `timestamp_begin`) como token `<st>`, sin cambiar el tamaño del vocabulario. El token se mantiene sin suprimir en `generation_config.json`, lo que garantiza compatibilidad total con `WhisperTimeStampLogitsProcessor` de Hugging Face y con las marcas de tiempo nativas de Whisper (verificado con 0 utterances sin timestamp sobre 600 clips).

El ajuste fino emplea `ScdLoss`, que combina una pérdida a nivel de token (FA/FR) con riesgo esperado EMBR, orientada a detectar fronteras de turno de forma precisa. Los datos de entrenamiento suman 349,5 horas de voz multi-hablante de código abierto: AMI (reuniones reales), LibriSpeech sintético y Multilingual LibriSpeech en ocho idiomas. No se menciona uso de RLHF ni DPO en la información disponible; el modelo base es `openai/whisper-small`.

## Capacidades
- Reconocimiento automático del habla (ASR) multilingüe en en, de, es, fr, it, nl, pl y pt.
- Detección de cambios de hablante (SCD) emitiendo el token `<st>` en las fronteras de turno.
- Generación de transcripciones con marcas de tiempo fiables (0/600 utterances sin timestamp en evaluación).
- Integración con pipelines de diarización mediante `diarizers` v2.0 (`Turn-to-Diarize`, `Hybrid-SCD`) y con `DiarizationLM` para post-procesado.
- Uso standalone mediante `WhisperSCDASR`, que expone los eventos de cambio de hablante (`last_scd_events`).
- Compatibilidad con el ecosistema `transformers` y endpoints compatibles.
- No se reportan capacidades de tool calling, agentes, visión ni audio más allá del ASR/SCD.

## Casos de uso
- **Transcripción de reuniones con atribución de turnos**: el modelo genera transcripción y marcas `<st>` en una sola pasada; combinado con `Turn-to-Diarize` de `diarizers`, permite obtener actas con cambios de hablante sin un pipeline de diarización independiente, gracias a sus 349,5 h de entrenamiento sobre AMI (reuniones reales).
- **Subtitulado y transcripción multilingüe**: con soporte para 8 idiomas y marcas de tiempo fiables (0/600 utterances sin timestamp), es adecuado para generar subtítulos sincronizados en español, francés, alemán, italiano, neerlandés, polaco, portugués e inglés.
- **Análisis de llamadas de atención al cliente**: la detección de cambios de hablante permite separar agente y cliente en grabaciones telefónicas y medir tiempos de intervención; el token `<st>` facilita segmentar turnos con precisión de ±500 ms (F1 52,28% en AMI, 98,19% en Synth-MLS-8lang).
- **Pipelines de diarización con post-procesado DiarizationLM**: el modelo se integra en `diarizers.DiarizersPipeline` con perfil `hybrid-scd`, fusionando segmentación tipo powerset y SCD para producir transcripciones diarizadas listas para revisión humana.
- **Indexación y búsqueda de contenido hablado**: las marcas de cambio de hablante y las marcas de tiempo permiten construir índices buscables por hablante y por turno en archivos de audio largos troceados en ventanas de 30 s.
- **Investigación en detección de cambios de hablante**: el checkpoint y `ScdLoss` sirven como referencia reproducible (licencia Apache-2.0, datos 100% abiertos) para comparar experimentos de SCD en ASR conjunto frente a modelos solo ASR como `whisper-small` base.
- **Prototipado en CPU**: el tamaño de 244M y la compatibilidad con `WhisperSCDASR(..., device="cpu")` permiten probar pipelines de diarización sin GPU dedicada.

## Benchmarks y rendimiento

Evaluación sobre 600 clips estratificados retenidos (200 AMI test, 200 Synth-EN, 200 Synth-MLS-8lang):

| Conjunto | Métrica | whisper-small-scd | Referencia (CE / base) |
|---|---|---|---|
| AMI Test (200 clips, reuniones reales) | WER | 25,37% | 33,73% (base whisper-small); -8,36 pp |
| AMI Test | Recall `[noTS]` | 79,01% | +8,92 pp vs CE |
| AMI Test | Token F1 `[TS]` | 70,30% | no disponible |
| AMI Test | Collar F1 ±250 ms | 43,80% | +2,55 pp vs CE |
| AMI Test | Collar F1 ±500 ms | 52,28% | +1,02 pp vs CE |
| Synth-EN Test (200 clips) | WER | 5,74% | no disponible |
| Synth-EN Test | Token F1 `[TS]` | 97,49% (Recall 99,18%) | no disponible |
| Synth-EN Test | Collar F1 ±500 ms | 96,36% | no disponible |
| Synth-MLS-8lang Test (200 clips) | WER | 19,20% | -0,83 pp vs CE |
| Synth-MLS-8lang Test | Token F1 `[TS]` | 97,83% | no disponible |
| Synth-MLS-8lang Test | Collar F1 ±500 ms | 98,19% (100,0% en es, fr, nl, pl) | no disponible |
| Fiabilidad de timestamps (600 clips) | Utterances sin timestamp | 0 / 600 | no disponible |

## Requisitos de hardware
- **VRAM estimada**: no disponible en la ficha del autor. Como referencia de tamaño, el repo pesa 1,0 GB en safetensors con 241,7M de parámetros, por lo que la inferencia en fp32 rondaría los ~1 GB de pesos y en fp16/bf16 ~0,5 GB más overhead de activaciones.
- **GPU recomendadas**: no disponibles en la información proporcionada.
- **Consumer GPU**: no se especifica; el tamaño (244M) sugiere que cabe en GPU de consumo, pero no hay datos oficiales que lo confirmen.
- **Opciones de despliegue**: `transformers` (librería declarada), `diarizers` v2.0 (`DiarizersPipeline` con perfiles `hybrid-scd` y `turn-to-diarize`, o `WhisperSCDASR` standalone, con soporte explícito de `device="cpu"`), y endpoints compatibles.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Tarea | Idiomas | Licencia | Rendimiento clave |
|---|---|---|---|---|---|---|
| diarizers-community/whisper-small-scd | 241,7M (244M) | ventana de audio de 30 s (no detallado) | ASR + SCD conjunto | 8 | Apache-2.0 | WER AMI 25,37%; Collar F1 ±500 ms 52,28% AMI y 98,19% Synth-MLS-8lang |
| openai/whisper-small (base) | 244M | ventana de audio de 30 s | ASR | multilingüe (no listado en la ficha) | Apache-2.0 | WER AMI 33,73% (referencia del autor) |
| Otros modelos de diarización/ASR | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- **Riesgo de alucinación**: como todo modelo de la familia Whisper, puede generar texto plausible no presente en el audio, especialmente en silencios o audio ruidoso; los datos de WER en reuniones reales (25,37% en AMI) indican margen de error apreciable.
- **Rendimiento limitado en reuniones reales**: el Collar F1 ±250 ms en AMI es 43,80% y ±500 ms es 52,28%, muy inferior al rendimiento en datos sintéticos (96,36%–98,19%); en entornos reales con solapamiento de hablantes la detección de cambios de hablante es menos fiable.
- **Token `<st>` no estándar**: el modelo reutiliza `<|startoflm|>` como `<st>`; herramientas que supriman o reinterpreten ese token, o que no usen `diarizers`, pueden romper la detección de fronteras o las marcas de tiempo.
- **Idiomas**: solo se declaran ocho idiomas (en, de, es, fr, it, nl, pl, pt); no se reporta cobertura para el resto.
- **Datos de entrenamiento**: 349,5 horas, con fuerte peso de datos sintéticos (LibriSpeech sintético y Multilingual LibriSpeech); la generalización a dominios acústicos muy distintos (telefonía, audio con ruido industrial) no está verificada en la información disponible.
- **Licencia**: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (AMI, LibriSpeech, Multilingual LibriSpeech) si el uso comercial es crítico.
- **Adopción**: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/diarizers-community/whisper-small-scd
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio `diarizers` v2.0: https://github.com/diarizers-community/diarizers
- Referencias citadas en la model card:
  - Guanlong Zhao et al., *USM-SCD: Multilingual Speaker Change Detection Based on Large Pretrained Foundation Models*, ICASSP 2024.
  - Guanlong Zhao et al., *Augmenting Transformer-Transducer Based Speaker Change Detection with Token-Level Training Loss*, ICASSP 2023.
  - Wei Xia et al., *Turn-to-Diarize: Online Speaker Diarization Constrained by Transformer Transducer Speaker Turn Detection*, ICASSP 2022.
  - Quan Wang et al., *DiarizationLM: Speaker Diarization Post-Processing with Large Language Models*, Interspeech 2024.
