# diarizers-community/whisper-large-v3-turbo-scd-lora

## Resumen

Whisper-large-v3-turbo-scd-lora es un checkpoint derivado de `openai/whisper-large-v3-turbo` (809M parametros) publicado por la comunidad `diarizers-community`. Su proposito es realizar reconocimiento automatico del habla (ASR) y deteccion de cambio de hablante (speaker change detection, SCD) de forma conjunta en un unico modelo: ademas de transcribir, inserta un token especial `<st>` (mapeado sobre el ID `50361`, el slot `<|startoflm|>` de Whisper) en los puntos donde cambia el hablante, sin alterar el tamano del vocabulario ni el procesador de timestamps de Hugging Face.

El modelo se ha obtenido mediante LoRA (r=32, alpha=64, fusionada en los pesos finales) entrenada con una funcion de perdida especifica para SCD (`ScdLoss`) sobre 349,5 horas de audio multihablante de fuentes abiertas (AMI, LibriSpeech sintetico y Multilingual LibriSpeech en 8 idiomas). Su relevancia radica en que permite un pipeline de diarizacion y transcripcion sin modelos separados de segmentacion, integrandose con las herramientas `diarizers` v2.0 (Turn-to-Diarize y Hybrid-SCD) y con DiarizationLM.

Es importante senalar que la propia model card lo describe como un "Ablation Control": un ejercicio de control (LoRA con 4 decoders podados frente a un ajuste completo de 12 decoders) que, para produccion, recomienda sustituir por `diarizers-community/whisper-small-scd`. Por tanto, su valor es experimental y comparativo, no de despliegue recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), con decodificadores podados a 4 (ablacion) |
| Parametros totales | 808.878.080 (~809M, segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en FP16 fusionado; no se listan cuantizaciones GGUF/INT8) |
| Idiomas soportados | en, de, es, fr, it, nl, pl, pt (8 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; repo de 1,6 GB) |
| Modelo base | openai/whisper-large-v3-turbo |
| Metodo de ajuste | LoRA r=32, alpha=64, fusionada en los pesos |
| Objetivo de entrenamiento | LoRA + ScdLoss |
| Token de cambio de hablante | `<st>` sobre el ID 50361 (`<|startoflm|>`) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder de tipo Whisper con 4 decoders podados (frente a los 12 del large-v3 original), que reduce el coste de decodificacion manteniendo el encoder grande. Sobre esa base se aplico un ajuste fino con LoRA (rango 32, alpha 64) que posteriormente se fusiono en los pesos del modelo, de modo que el checkpoint resultante tiene el mismo numero de parametros que el modelo base (809M) y es directamente cargable con `transformers`.

La innovacion tecnica clave es el diseno "timestamp-safe" del token `<st>`: se reutiliza el ID de vocabulario `50361` (correspondiente a `<|startoflm|>`), que queda por debajo de `timestamp_begin` y no esta suprimido en `generation_config.json`. De este modo, la insercion del token de cambio de hablante no rompe el `WhisperTimeStampLogitsProcessor` de Hugging Face ni modifica el vocabulario. El entrenamiento uso 349,5 horas de audio multihablante 100% abierto (AMI, LibriSpeech sintetico y Multilingual LibriSpeech en 8 idiomas) optimizando conjuntamente la transcripcion y la deteccion de cambio de hablante mediante `ScdLoss`. No consta en la model card el uso de RLHF o DPO; el alineamiento proviene del modelo base.

## Capacidades

- Reconocimiento automatico del habla multilingue en 8 idiomas (en, de, es, fr, it, nl, pl, pt).
- Deteccion de cambio de hablante (speaker change detection) emitiendo el token `<st>` de forma conjunta con la transcripcion.
- Integracion nativa con `diarizers` v2.0 a traves de la clase `WhisperSCDASR`, que expone eventos de cambio de hablante (`asr.last_scd_events`).
- Soporte de pipelines de diarizacion: Hybrid-SCD (FlaxSegment powerset + fusion con `<st>` + DiarizationLM) y Turn-to-Diarize.
- Generacion de timestamps compatible con `WhisperTimeStampLogitsProcessor` (garantia "timestamp-safe" del token `<st>`).
- Salida de texto diarizado mediante `transcript.to_diarized_text()` en el pipeline de diarizers.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio-modality adicional mas alla de ASR + SCD.

## Casos de uso

- Transcripcion de reuniones con identificacion de turnos: integrar el modelo en el pipeline `hybrid-scd` de `diarizers` v2.0 para obtener directamente texto diarizado de grabaciones de reunion, aprovechando la emision conjunta de `<st>` para segmentar intervenciones sin un modelo SCD independiente.
- Diarizacion online (Turn-to-Diarize): usar `WhisperSCDASR` en streaming de audio para detectar cambios de hablante en tiempo real y alimentar un sistema de atribucion de voces.
- Sistemas de subtitulado y transcripcion con marcas de cambio de turno: generar subtitulos en los 8 idiomas soportados incluyendo marcas de cambio de hablante para accesibilidad en contenido de video.
- Prototipado de pipelines de habla multilingue: cubrir 8 idiomas europeos con un unico checkpoint Apache-2.0 para pruebas de ASR+segmentacion, evitando modelos propietarios.
- Investigacion en deteccion de cambio de hablante: usar este checkpoint de "Ablation Control" como linea base reproducible (LoRA + 4 decoders) para comparar con `whisper-small-scd` (full-FT + 12 decoders) bajo las mismas metricas.
- Post-procesado con DiarizationLM: encadenar la salida diarizada del modelo con DiarizationLM para refinar la atribucion de hablantes en transcripciones de reuniones.
- Analitica de llamadas y atencion al cliente (en fase experimental): segmentar turnos en grabaciones de centros de contacto para medir tiempos de intervencion, dado que el modelo emite eventos de cambio de hablante junto con la transcripcion.

## Benchmarks y rendimiento

Evaluacion verificada sobre 600 clips estratificados retenidos:

| Conjunto | Metrica | Valor |
|---|---|---|
| AMI Test (200 clips, reuniones reales) | WER | 39,59% |
| AMI Test | `[noTS]` Recall | 82,04% |
| AMI Test | `[TS]` Token F1 | 57,95% |
| AMI Test | `[TS]` ±500 ms | 44,72% |
| Synth-EN Test (200 clips) | `[TS]` Token F1 | 79,67% |
| Synth-EN Test | `[TS]` ±500 ms | 77,76% |
| Synth-MLS-8lang Test (200 clips, 8 idiomas) | `[TS]` Token F1 | 80,62% |
| Synth-MLS-8lang Test | `[TS]` ±500 ms | 80,00% |
| Fiabilidad de timestamps (600 clips) | Uteraciones sin timestamp | 0 / 600 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos (no hay tabla de comparacion con `whisper-small-scd` ni con lineas base de diarizacion en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,6-2 GB para los pesos (809M) mas margen para activaciones, KV-cache y audio; alrededor de 3-4 GB totales en la practica.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; cabe en GPUs de consumo como RTX 3050/3060/4060/4090. Tambien es viable en CPU (la model card muestra ejemplo con `device="cpu"`).
- GPUs de datacenter (A100, H100) sobre-dimensionadas para este modelo, utiles solo si se procesa en lote masivo.
- Opciones de despliegue: `transformers` (carga directa, `WhisperSCDASR`, pipeline de `diarizers` v2.0). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (modelo de audio, normalmente no cubierto por estos motores).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Rendimiento SCD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diarizers-community/whisper-large-v3-turbo-scd-lora | 809M (4 decoders, LoRA fusionada) | no disponible (30 s Whisper) | AMI `[TS]` Token F1 57,95%; Synth-MLS F1 80,62% | Apache-2.0 | Hugging Face |
| diarizers-community/whisper-small-scd | no disponible | no disponible | no disponible | no disponible | Hugging Face (recomendado para produccion por el autor) |
| openai/whisper-large-v3-turbo (base, sin SCD) | 809M | 30 s | no realiza SCD | Apache-2.0 | Hugging Face |

Nota: ficha comparativa limitada por datos escasos en la informacion proporcionada; no se dispone de cifras de `whisper-small-scd` ni de modelos diarizadores de terceros para esta comparativa.

## Limitaciones y advertencias

- El propio autor lo etiqueta como "Ablation Control": es un checkpoint experimental de control; para produccion recomienda `diarizers-community/whisper-small-scd`.
- WER elevado en reuniones reales (39,59% en AMI Test), lo que limita su uso directo en transcripciones de calidad sobre audio real y ruidoso.
- Rendimiento de SCD considerablemente peor en audio real (AMI, `[TS]` Token F1 57,95%) que en datos sinteticos (cercano al 80%), lo que implica un sesgo hacia las condiciones del entrenamiento sintetico.
- Riesgo de alucinacion inherente a Whisper en audio silencioso, ruidoso o de baja calidad; no se han documentado mitigaciones especificas para este checkpoint.
- Solo se soportan 8 idiomas (en, de, es, fr, it, nl, pl, pt); sin cobertura documentada de otros idiomas de Whisper large-v3.
- El token `<st>` reutiliza el ID `50361` (`<|startoflm|>`): cualquier herramienta que dependa de ese token original debe revisarse para evitar conflictos.
- Descargas y likes en el Hub: 0 en el momento de la consulta, lo que indica madurez baja y escasa validacion por la comunidad.
- Licencia Apache-2.0: permisiva para uso comercial, pero sin garantias del autor.
- No se documentan requisitos de hardware, latencias ni cuantizaciones; las estimaciones de VRAM son aproximadas.

## Enlaces

- Hugging Face: https://huggingface.co/diarizers-community/whisper-large-v3-turbo-scd-lora
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Checkpoint recomendado para produccion: https://huggingface.co/diarizers-community/whisper-small-scd
- Repositorio diarizers v2.0: https://github.com/diarizers-community/diarizers
- Referencia (citada en model card): Guanlong Zhao et al., "USM-SCD: Multilingual Speaker Change Detection Based on Large Pretrained Foundation Models", ICASSP 2024 (URL no disponible)
- Referencia (citada en model card): Guanlong Zhao et al., "Augmenting Transformer-Transducer Based Speaker Change Detection with Token-Level Training Loss", ICASSP 2023 (URL no disponible)
- Referencia (citada en model card): Wei Xia et al., "Turn-to-Diarize: Online Speaker Diarization Constrained by Transformer Transducer Speaker Turn Detection", ICASSP 2022 (URL no disponible)
- Referencia (citada en model card): Quan Wang et al., "DiarizationLM: Speaker Diarization Post-Processing with Large Language Models", Interspeech 2024 (URL no disponible)
