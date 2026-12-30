# billingsmoore/tibetan-asr-xbmu-amdo31-wav2vec2-base

## Resumen

`tibetan-asr-xbmu-amdo31-wav2vec2-base` es un checkpoint de reconocimiento automático del habla (ASR) para tibetano amdo (བོད་སྐད), obtenido mediante fine-tuning de `facebook/wav2vec2-base` sobre el corpus XBMU-AMDO31. Lo publica el investigador Jacob Moore (usuario `billingsmoore`) como parte de un estudio de evaluación comparativa sobre ASR tibetano entre dialectos y regímenes de adaptación.

El modelo resuelve la transcripción de voz a texto en un idioma de bajos recursos (etiqueta `bo`), un escenario donde los modelos multilingües genéricos rinden de forma muy degradada. Con 94,4 millones de parámetros y una arquitectura wav2vec2 estándar (transformer convolucional + encoder de atención), el checkpoint está pensado explícitamente como artefacto de investigación reproducible, no como modelo de producción.

Su relevancia actual es metodológica: el autor lo publica junto a un preprint (arXiv:2610.27002) y un artículo en IEEE Access sobre métricas segmentadas (BoTok-SWER, BERT-SWER) para evaluar ASR en tibetano más allá del error por carácter. Los pesos se distribuyen en safetensors (0,4 GB) bajo licencia Apache 2.0, con 57 descargas y sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (encoder transformer con extractor convolucional de características, fine-tuning de `facebook/wav2vec2-base`) |
| Parametros totales | 94.419.390 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; wav2vec2-base opera sobre ventanas de audio de ~10 s en su configuración habitual, dato no declarado en la model card) |
| Tipos de cuantizacion | no disponible (solo se declaran pesos safetensors en fp32; el repo ocupa 0,4 GB) |
| Idiomas soportados | tibetano (`bo`), variante amdo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de `facebook/wav2vec2-base`: un extractor convolucional de características de audio seguido de un encoder transformer de 12 capas y dimensión oculta 768, con 94,4 M de parámetros. La cabeza de clasificación CTC se adaptó al vocabulario del corpus tibetano amdo.

El entrenamiento se realizó en dominio sobre XBMU-AMDO31 (tibetano amdo), corpus construido por el grupo de investigación de Li Guanyu en la Northwest Minzu University, distribuido en OpenSLR SLR133 y en el Hub como `syzym/xbmu_amdo31` bajo CC BY-SA 4.0. Según la model card, el fine-tuning se ejecutó con un presupuesto fijo de entrenamiento y se publicaron los pesos finales sin selección de checkpoint. No se declaran el número de tokens de audio, la composición exacta del dataset ni si hubo fases de RLHF o DPO (no aplicables en un modelo CTC de ASR). La innovación técnica del trabajo no está en la arquitectura, sino en la metodología de evaluación: métricas segmentadas (BoTok-SWER, BERT-SWER) y error fonológico (PER) para dialectos tibetanos.

## Capacidades

- Transcripción de voz a texto en tibetano amdo (carácter, sílaba y palabra).
- Pipeline `automatic-speech-recognition` de `transformers`, invocable directamente con `pipeline()`.
- Evaluación multigranular: el autor reporta CER, SER, BoTok-SWER, BERT-SWER y PER.
- Compatible con endpoints de inferencia del Hub (tag `endpoints_compatible`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente acústico.
- No tiene visión, audio generativo, modo thinking ni capacidades multimodales más allá de la entrada de audio.
- Multilingüismo: limitado a tibetano (`bo`); no se declara soporte de otros idiomas ni de otras variedades del tibetano.

## Casos de uso

- Reproducción de resultados de investigación: cargar el checkpoint con el pipeline de `transformers` y evaluarlo sobre el split de test de `syzym/xbmu_amdo31` para verificar el CER de 0,1047 y el SER de 0,2281 declarados.
- Línea base en estudios de ASR de bajos recursos: servir como referencia Amdo frente a otros checkpoints de la colección Tibetan ASR del mismo autor (Kham, Lhasa, Shigatse) en comparativas entre dialectos.
- Ablación de adaptación (LoRA vs. fine-tuning completo): el preprint lo usa como uno de los regímenes de adaptación objetivo, de modo que puede reutilizarse como punto de partida para experimentos de rango de LoRA y tamaño de datos.
- Prototipado de transcripción de audio amdo en entornos de investigación: con 0,4 GB de pesos en safetensors cabe en una GPU consumer y permite iterar rápidamente sobre pequeñas muestras de audio.
- Validación de métricas segmentadas: útil para probar implementaciones de BoTok-SWER y BERT-SWER frente a CER/SER clásicos en un corpus con transcripción a nivel de sílaba.
- Filtrado y anotación asistida de corpus tibetanos: transcripción preliminar de grabaciones para revisión humana, siempre con verificación posterior dado el carácter de investigación del checkpoint.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`), evaluados en el split de test de XBMU-AMDO31 (2.041 enunciados, partición disjunta por hablante, micro-promediado):

| Metrica | Valor |
|---|---|
| CER | 0,1047 |
| SER | 0,2281 |
| BoTok-SWER (Segmented WER) | 0,3523 |
| BERT-SWER | 0,4475 |
| PER (Phonological Error Rate) | 0,0898 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros no aplican a un modelo ASR).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,4-0,5 GB de pesos más activaciones; menos de 1 GB en la práctica.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, así como en CPU para audio de duración moderada.
- GPU de datacenter (A100, H100) innecesarias salvo para entrenamiento o evaluación masiva en lote.
- Despliegue: `transformers` (pipeline `automatic-speech-recognition`), servidores compatibles con endpoints del Hub; no se declaran conversiones a GGUF ni soporte verificado en llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `billingsmoore/tibetan-asr-xbmu-amdo31-wav2vec2-base` | 94,4 M | audio wav2vec2 (ventana ~10 s) | CER 0,1047 / SER 0,2281 en XBMU-AMDO31 test | Apache 2.0 | Hugging Face, 57 descargas |
| `facebook/wav2vec2-base` (modelo base) | 94,4 M | audio wav2vec2 | no es ASR tibetano; requiere fine-tuning | Apache 2.0 | Hugging Face |
| Otros checkpoints de la colección Tibetan ASR de `billingsmoore` (Kham, Lhasa, Shigatse) | no disponible | audio wav2vec2 | no disponible en esta ficha | no disponible | colección en Hugging Face |

Los modelos comparables de otras familias (Whisper, MMS) no aparecen en la información proporcionada, por lo que no se dispone de cifras para contrastar.

## Limitaciones y advertencias

- La model card advierte explícitamente de que es un checkpoint de investigación, no un modelo de producción, y que no pretende ser el mejor ASR tibetano disponible.
- Entrenado y evaluado en dominio sobre XBMU-AMDO31: se esperan más errores con otros hablantes, dialectos (Kham, Lhasa, Shigatse) o condiciones de grabación.
- Riesgo de alucinación y de transcripciones plausibles pero incorrectas en audio ruidoso o con solapamiento de voces, inherente a los modelos CTC.
- Sesgos: no se documentan análisis de sesgo por género, edad o acento dentro de la model card.
- Cobertura de idioma restringida a tibetano amdo; no hay garantía de funcionamiento en otras variedades del tibetano ni en code-switching.
- Restricción de licencia relevante: el modelo es Apache 2.0, pero el corpus de entrenamiento XBMU-AMDO31 es CC BY-SA 4.0, lo que puede condicionar la redistribución de derivados y exige atribución.
- Presupuesto de entrenamiento fijo y sin selección de checkpoint: los pesos publicados son los finales de una única ejecución, no necesariamente el mejor punto.
- Métricas declaradas por el autor y marcadas como no verificadas en el `model-index`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-xbmu-amdo31-wav2vec2-base
- Colección Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint (arXiv:2610.27002): https://arxiv.org/abs/2610.27002
- Artículo IEEE Access (DOI: 10.1109/ACCESS.2026.3709206): https://doi.org/10.1109/ACCESS.2026.3709206
- Dataset XBMU-AMDO31 en Hugging Face: https://huggingface.co/datasets/syzym/xbmu_amdo31
- Repositorio del dataset: https://github.com/sendream/xbmu_amdo31
- OpenSLR SLR133: https://openslr.org/133/
- Modelo base: https://huggingface.co/facebook/wav2vec2-base
