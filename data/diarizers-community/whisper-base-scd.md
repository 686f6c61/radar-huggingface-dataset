# diarizers-community/whisper-base-scd

## Resumen

Whisper-Base-SCD es un checkpoint de `openai/whisper-base` (74,6 millones de parametros) afinado conjuntamente para reconocimiento automatico del habla (ASR) y deteccion de cambio de hablante (SCD, *speaker change detection*), desarrollado por la comunidad `diarizers-community` como parte de `diarizers` v2.0. Resuelve el problema de segmentar una grabacion en turnos de hablante mientras se transcribe, marcando cada cambio de hablante con un token reservado `<st>` dentro de la propia salida de Whisper.

Para ello reutiliza el token `<|startoflm|>` (ID 50360) de Whisper, que queda por debajo de `timestamp_begin` y permanece sin suprimir en `generation_config.json`, lo que mantiene la compatibilidad total con `WhisperTimeStampLogitsProcessor` de Hugging Face. El modelo se entrena con una funcion de perdida especifica, `ScdLoss` (perdida a nivel de token FA/FR mas riesgo esperado EMBR), sobre 349,5 horas de audio multihablante completamente abierto (AMI, LibriSpeech sintetico y Multilingual LibriSpeech en 8 idiomas).

Es relevante porque permite disponer de diarizacion y transcripcion en un unico modelo de 74 M de parametros, ejecutable en CPU y con licencia Apache-2.0, sin depender de pipelines de diarizacion separadas ni de modelos con licencias restrictivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) con token `<st>` para cambio de hablante |
| Parametros totales | 72.593.920 (aproximadamente 74 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en fp32/bf16 safetensors cuantificables a int8/fp16 con herramientas estandar |
| Idiomas soportados | en, de, es, fr, it, nl, pl, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-base`, un transformer encoder-decoder de 74 M de parametros con encoder convolucional de dos capas y 6 bloques de atencion en cada lado. El ajuste fino se realiza con `ScdLoss`, que combina una perdida a nivel de token para falsos positivos y falsos negativos en la prediccion de cambios de hablante y un termino de riesgo esperado (EMBR, *expected minimum Bayes risk*). El etiquetado de cambios de hablante se inserta como el token `<st>` reutilizando el ID `50360` (`<|startoflm|>`), de modo que la salida sigue siendo un unico flujo de tokens interpretable por Whisper: el texto de la transcripcion y los eventos de cambio de hablante conviven en la misma secuencia sin aumento del vocabulario ni necesidad de modificar el procesador de logits de timestamps.

El conjunto de entrenamiento comprende 349,5 horas de voz multihablante de fuentes abiertas: corpus AMI (reuniones reales), LibriSpeech sintetizado con multiples hablantes y Multilingual LibriSpeech en los 8 idiomas listados. La model card no detalla fases de RLHF o DPO; el ajuste fino se realiza de extremo a extremo con `ScdLoss`. Los resultados se evaluan sobre 600 clips estratificados de retencion, incluyendo 200 clips reales de AMI y 200 clips sinteticos en 8 idiomas.

## Capacidades

- Reconocimiento automatico del habla multilingue en 8 idiomas (en, de, es, fr, it, nl, pl, pt) en una unica pasada.
- Deteccion de cambio de hablante dentro de la salida de tokens, mediante el token `<st>` insertado entre palabras.
- Diarizacion completa de turnos cuando se integra en `diarizers` v2.0 (`Turn-to-Diarize` o `Hybrid-SCD`), que combina el SCD del modelo con `FlaxSegment` y `DiarizationLM`.
- Compatibilidad con el procesador de timestamps de Hugging Face (`WhisperTimeStampLogitsProcessor`), garantizando timestamps fiables junto a los eventos de hablante.
- Exportacion de eventos de cambio de hablante directamente desde el objeto `WhisperSCDASR` (`last_scd_events`).
- Uso en CPU o GPU; el repositorio pesa 0,3 GB, lo que permite distribucion y ejecucion local sin infraestructura dedicada.
- Soporte de transcripcion alineada a palabra (el quickstart devuelve `words`), util para pipelines de post-procesado.

## Casos de uso

- **Transcripcion con marcas de hablante de reuniones AMI o corporativas**: el modelo inserta `<st>` en los cambios de turno dentro de la misma transcripcion, por lo que se obtiene un texto con anotaciones de hablante sin ejecutar un diarizador separado. La evaluacion en AMI (recall `[noTS]` de 79,07%) lo hace adecuado para actas automaticas.
- **Generacion de subtitulos o subtitulado con cambio de interlocutor**: al integrarse con el procesador de timestamps y mostrar 0 de 600 utterances sin timestamp, es util en pipelines que necesitan sincronia palabra-tiempo entre hablantes en contenido multimedia.
- **Analisis de llamadas de atencion al cliente en varios idiomas**: con soporte para es, fr, de, it, nl, pl, pt y en, el modelo transcribe y separa agente y cliente en la misma pasada; su tamano permite desplegarlo en vCPU para lotes grandes.
- **Diario hablado / asistentes de notas en dispositivos de borde**: con 74 M de parametros y ejecucion en CPU, puede empaquetarse en un portatil o dispositivos ARM para aplicaciones de grabacion con deteccion de turnos.
- **Post-procesado DiarizationLM**: el evento de cambio de hablante emitido por el modelo sirve como entrada a un LLM que refine la asignacion de hablantes (DiarizationLM), disponible directamente en `diarizers` v2.0 (`profile="hybrid-scd"`).
- **Evaluacion e investigacion de speaker change detection**: el checkpoint sirve como baseline reentrenable bajo Apache-2.0 para investigar nuevas funciones de perdida (ScdLoss, EMBR) sobre un modelo Whisper pequeno.
- **Alineacion de segmentos en archivos historicos o podcast**: la combinacion de timestamps fiables y `<st>` permite trocear audios largos en turnos con marca temporal para catalogo y busqueda posterior.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Whisper-Base-SCD | Base `whisper-base` |
|---|---|---|---|
| AMI test (200 clips reales) | WER | 36,02% (-2,27 pp) | 38,29% |
| AMI test | `[noTS]` Recall | 79,07% (+17,89 pp vs CE) | no disponible |
| AMI test | `[TS]` Token F1 | 60,29% | no disponible |
| AMI test | Precision ±500 ms | 49,16% | no disponible |
| Synth-EN test (200 clips) | `[TS]` Token F1 | 95,12% (+1,00 pp vs CE) | no disponible |
| Synth-MLS-8lang (200 clips) | `[TS]` Token F1 | 95,48% (+0,57 pp vs CE) | no disponible |
| Synth-MLS-8lang | Precision ±500 ms | 93,31% | no disponible |
| Todos (600 clips) | Utterances sin timestamp | 0 | no disponible |

## Requisitos de hardware

- **VRAM para inferencia**: aproximadamente 0,3 GB en fp32; en fp16 cae a unos 150 MB cargando pesos (Whisper base). El repo pesa 0,3 GB, compatible con GPU de 4 GB o incluso ejecucion en CPU.
- **GPU recomendadas**: cualquier GPU NVIDIA con al menos 1 GB de VRAM (T4, L4, A10, RTX 3060) sobra; ejecutable tambien en CPU (el quickstart muestra `device="cpu"`).
- **Consumer GPU**: si, cualquier RTX 20/30/40 series, GTX 1650 o GPU integrada con soporte de PyTorch; tambien en Apple Silicon (MPS).
- **Opciones de despliegue**: `transformers` + `diarizers` v2.0 (recomendado), servidor `transformers`/TGI para ASR, exportable a ONNX Runtime; llama.cpp/Ollama no estan soportados porque no es un modelo de texto.
- **Latencia y throughput**: no disponible en la informacion proporcionada. Con 74 M de parametros y encoder de 6 capas, el cuello de botella en produccion suele ser el procesado de audio mas que el compute.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | SCD integrado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-Base-SCD | 74 M | Ventana 30 s Whisper | Si (`<st>`) | Apache-2.0 | Hugging Face (diarizers-community) |
| openai/whisper-base | 74 M | Ventana 30 s Whisper | No | MIT | Hugging Face (openai) |
| Whisper-Small / Medium | 244 M / 769 M | Ventana 30 s Whisper | No | MIT | Hugging Face (openai) |
| PyAnnote diarizacion | no disponible | no disponible | Diarizacion dedicada (no ASR) | MIT (version 3.1) | PyAnnote / Hugging Face |

## Limitaciones y advertencias

- El modelo es un ajuste fino de `whisper-base`, con 74 M de parametros: la calidad ASR en audio ruidoso o acentos dificiles es inferior a la de Whisper small/medium/large.
- El WER en AMI (36,02%) sigue siendo alto para muchas aplicaciones; conviene validar el modelo sobre el dominio real antes de produccion.
- La precision de localizacion de cambios de hablante a ±500 ms en AMI es 49,16%, insuficiente para tareas que exijan alineacion precisa de hablante.
- El SCD depende del token `<st>`: si se modifica el procesador de logits o la generacion (por ejemplo con *suppress tokens* personalizados) se pierden los eventos de hablante.
- Limitado a 8 idiomas (en, de, es, fr, it, nl, pl, pt); sin cobertura de otros idiomas de Whisper (ru, ja, zh, etc.).
- Licencia Apache-2.0: uso comercial permitido con atribucion; no requiere acuerdo adicional, pero conviene revisar las clausulas de los corpus de entrenamiento (AMI, LibriSpeech, MLS) en caso de redistribucion.
- El modelo puede alucinar texto en silencios o audios muy cortos, como Whisper en general; el contexto de 30 s de audio limita transcripciones muy largas sin segmentar.
- No se han publicado resultados de benchmarks en nuevos dominios (medico, legal, telefonico) ni de evaluacion automatica de sesgos; solo los datos de la model card.
- Datos de descargas y likes a cero en el momento de la consulta: proyecto reciente y con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizers-community/whisper-base-scd
- Modelo base: https://huggingface.co/openai/whisper-base
- Repositorio `diarizers` v2.0: https://github.com/diarizers-community/diarizers
- Paper de referencia USM-SCD (ICASSP 2024): https://arxiv.org/abs/2309.04049 (Guanlong Zhao et al.)
- Paper de token-level training loss para SCD (ICASSP 2023): no disponible como enlace directo en la informacion proporcionada
- Paper Turn-to-Diarize (ICASSP 2022): no disponible como enlace directo en la informacion proporcionada
- Paper DiarizationLM (Interspeech 2024): https://arxiv.org/abs/2402.19302 (Quan Wang et al.)
