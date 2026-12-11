# espnet/spgispeech_asr_train_asr_conformer6_n_fft512_hop_length256

## Resumen

El modelo `spgispeech_asr_train_asr_conformer6_n_fft512_hop_length256` es un sistema de reconocimiento automático del habla (ASR) entrenado con el corpus SPGISpeech y empaquetado como bundle de ESPnet3. Lo desarrolla el equipo de ESPnet (autor del paquete: `sjin2`) y se distribuye a través del Hub de Hugging Face bajo la organización `espnet`. Su función es transcribir audio en inglés financiero (llamadas corporativas transcritas por S&P Global) a texto con puntuación y mayúsculas, un dominio con vocabulario muy específico.

Arquitectura híbrida CTC/attention: un encoder Conformer de 12 bloques y 512 dimensiones con atención relativa, más un decoder Transformer de 6 bloques. El modelo completo tiene 116.146.960 parámetros (todos entrenables, en float32), lo que ocupa aproximadamente 464,59 MB en el repositorio. Usa un tokenizador BPE unigram de 5000 tokens y un frontend con `n_fft=512` y `hop_length=256` sobre audio a 16 kHz.

Es relevante para quien necesite un baseline ASR ligero y reproducible en dominio financiero, integrable en el ecosistema ESPnet3 mediante la API `InferenceModel`. No es un modelo generativo de propósito general: es un sistema ASR acústico-a-texto con un alcance de uso muy acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer (12 bloques, 512 dim, 8 cabezas, atención relativa, macaron, CNN kernel 31) + decoder Transformer (6 bloques, 8 cabezas) con entrenamiento híbrido CTC/attention (ctc_weight 0.3) |
| Parametros totales | 116.146.960 (100% entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR por utterance; no se especifica límite explícito de frames) |
| Tipos de cuantizacion | No disponible (pesos en float32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | No disponible en la model card; el corpus SPGISpeech es en inglés |
| Licencia | No disponible |
| Formato de pesos | Bundle ESPnet3 (`model_pack`), pesos PyTorch float32; tamaño del repo 0,5 GB |

## Arquitectura y entrenamiento

El sistema sigue el esquema ESPnet híbrido CTC/attention. El encoder es un Conformer con `output_size=512`, 8 cabezas de atención, `linear_units=2048`, 12 bloques, `pos_enc_layer_type=rel_pos`, `selfattention_layer_type=rel_selfattn`, activación Swish, módulo convolucional con kernel 31 y `normalize_before=true`. La entrada pasa por un `input_layer=conv2d` sobre features con `n_fft=512` y `hop_length=256`, normalizadas con `global_mvn` usando estadísticas calculadas en entrenamiento (`feats_stats.npz`). El decoder es un Transformer de 6 bloques con atención a la fuente y dropout de 0,1. La pérdida combina CTC con peso 0,3 y atención con label smoothing de 0,1.

El entrenamiento se realizó sobre el split `train_nodev` del corpus SPGISpeech con 4 dispositivos, Adam con `lr=0.0015`, `weight_decay=0.0`, scheduler WarmupLR con 25.000 pasos de calentamiento y `accumulate_grad_batches=4`. Se aplicó SpecAugment (time warp, 2 máscaras de frecuencia de hasta 30 bins y 2 máscaras de tiempo de hasta 40 frames). El tokenizador es un BPE unigram de 5000 tokens (`character_coverage=1.0`). No se documenta el número total de tokens de audio ni si hubo etapas de fine-tuning adicionales; el criterio de mejor modelo es `valid/acc` (top 10, máximo). El bundle se generó desde la rama `egs3/must-c-st` del repositorio.

## Capacidades

- Transcripción de voz a texto en inglés sobre audio de 16 kHz, con salida tokenizada BPE unigram de 5000 unidades.
- Reconocimiento en dominio financiero (llamadas y presentaciones de resultados de empresas) gracias al corpus SPGISpeech.
- Puntuación y mayúsculas implícitas en la salida, ya que SPGISpeech está transcrito con esas convenciones.
- Decodificación híbrida CTC/attention, con la posibilidad de usar el peso CTC configurado (0,3) para decodificación conjunta.
- No soporta tool calling ni function calling: es un modelo ASR, no un LLM.
- No dispone de modo de razonamiento, visión, audio generativo ni capacidades de agente multi-paso.
- Capacidad multilingüe: no disponible; no se documentan idiomas distintos del inglés.

## Casos de uso

- Transcripción de llamadas de resultados trimestrales: el modelo está entrenado sobre SPGISpeech, por lo que maneja terminología financiera (márgenes, EBITDA, guidance) y nombres de directivos con mejor precisión que un ASR genérico.
- Generación de actas de juntas de accionistas: se puede procesar el audio de una reunión y obtener un texto con puntuación listo para revisión humana, usando el decoder Transformer para una salida más fluida que la decodificación CTC pura.
- Indexación y búsqueda de archivos de audio corporativos: transcribir un archivo histórico de llamadas y almacenar el texto para búsqueda por palabras clave o sistemas RAG sobre documentación financiera.
- Subtitulado de webcasts de inversores: el modelo produce transcripciones con mayúsculas y puntuación, adecuadas para generar subtítulos en directo o diferido con latencia moderada.
- Análisis de sentimiento y cumplimiento normativo: transcribir llamadas de atención al cliente o de brokers para aplicar después un modelo de NLP que detecte riesgos o incumplimientos.
- Evaluación comparativa de sistemas ASR: sirve como baseline reproducible en ESPnet3 para medir CER/WER en dev_4k antes de probar modelos más grandes o comerciales.
- Prototipado de pipelines ASR en investigación: al ser un bundle ligero (464 MB en float32), se puede cargar en una GPU de gama media para experimentar con decodificación, tokenizadores o ajuste fino.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son los del split de validación `dev_4k`:

| Dataset | CER | WER |
|---|---|---|
| dev_4k | 0,93 | 2,25 |

No se han publicado resultados de benchmarks adicionales (como test-clean de LibriSpeech, Common Voice u otros) en la información disponible, por lo que no se puede comparar numéricamente con otros modelos ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: con 116 M de parámetros en float32 (≈465 MB de pesos), la inferencia requiere aproximadamente 1-2 GB de VRAM incluyendo activaciones y buffers de decodificación; en float16 bajaría a menos de 1 GB, aunque no se documentan pesos en esa precisión.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una NVIDIA T4, RTX 3060 o superior permite procesar audio en tiempo real o más rápido.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650, RTX 2060, RTX 4090) e incluso en CPU para inferencia offline.
- Opciones de despliegue: la vía documentada es la API de ESPnet3 (`InferenceModel.from_pretrained`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos ASR de este tipo.
- Latencia y throughput: no disponibles; el modelo procesa utterances completas y no se publican medidas de RTF (real-time factor) ni de throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la información proporcionada para establecer una comparativa numérica con otros modelos ASR. Como referencia cualitativa de la misma categoría:

| Modelo | Parametros | Contexto | WER (dev_4k) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ESPnet3, SPGISpeech) | 116,1 M | No disponible | 2,25 | No disponible | Hugging Face (espnet) |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s de audio | No disponible en esta ficha | MIT | Hugging Face / OpenAI |
| Wav2Vec 2.0 large (Meta) | 317 M | No disponible | No disponible en esta ficha | MIT/Apache-2.0 | Hugging Face |
| Conformer-CTC de NVIDIA NeMo | Variable | No disponible | No disponible en esta ficha | Apache-2.0 | NGC / Hugging Face |

Los datos de los modelos alternativos no provienen de la información proporcionada y deben verificarse en sus respectivas model cards antes de usarse en una comparación formal.

## Limitaciones y advertencias

- Dominio restringido: entrenado sobre SPGISpeech (inglés financiero); el rendimiento fuera de ese dominio (conversación espontánea, acentos no representados, otros idiomas) no está documentado y probablemente degrade.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor o revisar el repositorio antes de desplegarlo en producción.
- Riesgo de alucinación: como todo modelo ASR con decoder autorregresivo, puede generar texto que no corresponde al audio en segmentos con ruido o silencios largos.
- Sesgos: no se documenta la composición demográfica del corpus SPGISpeech ni se han publicado evaluaciones de equidad entre acentos o géneros.
- Contexto: no se especifica la longitud máxima de audio soportada; el modelo procesa utterances y puede fallar en audios muy largos sin segmentación previa.
- Idiomas: la model card no declara idiomas soportados, aunque el corpus es en inglés; no debe asumirse soporte multilingüe.
- Formato propietario de ESPnet3: requiere la librería `espnet3` y no es directamente compatible con pipelines estándar de Hugging Face `transformers`.
- Repositorio con pocas descargas (23) y sin likes: no hay evidencia de validación por parte de la comunidad ni de mantenimiento continuo.
- El bundle se generó desde una rama con estado `dirty` del repositorio, lo que puede dificultar la reproducción exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espnet/spgispeech_asr_train_asr_conformer6_n_fft512_hop_length256
- Repositorio ESPnet: https://github.com/espnet/espnet
- Documentación de ESPnet: https://espnet.github.io/espnet/
- Corpus SPGISpeech (paper): https://arxiv.org/abs/2104.02025
- Repositorio del fork usado en el entrenamiento (según model card): https://github.com/chenehk/espnet
