# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r16-frac100

## Resumen

`tibetan-asr-nict-tib1-whisper-small-lora-r16-frac100` es un adaptador LoRA de rango 16 entrenado sobre `openai/whisper-small` para reconocimiento automático del habla (ASR) en tibetano de Lhasa (dialecto u-tsang), desarrollado por Jacob Moore (usuario `billingsmoore`) en el marco de un estudio academico sobre ASR tibetano. Resuelve un problema de muy bajos recursos: la transcripcion de voz tibetana, idioma con escasa representacion en corpus publicos y con metricas de evaluacion mal adaptadas a su escritura silabica.

El adaptador se ha ajustado con el 100 % del conjunto de entrenamiento de NICT-Tib1 (Lhasa Tibetan, repackaging de OpenSLR SLR158) y se publica como checkpoint de investigacion para reproducir los resultados del preprint arXiv:2610.27002 sobre ablacion de rango LoRA y fraccion de datos. Sobre el conjunto de test original de 1.547 enunciados obtiene CER 0.1006, SER 0.1489 y BoTok-SWER 0.1756. El repositorio ocupa 0,1 GB y contiene solo los pesos del adaptador PEFT, no el modelo fusionado ni el procesador.

Su relevancia actual es metodologica: documenta una receta reproducible de adaptacion parametro-eficiente (LoRA r=16, alpha=32, 4,24 epocas) para un idioma de bajos recursos y aporta una metrica segmentada (BoTok-SWER) que complementa CER y WER, insuficientes en tibetano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) con adaptador LoRA PEFT (rank 16, alpha 32) |
| Parametros totales | No disponible (adaptador LoRA de rango 16 sobre `openai/whisper-small`; el modelo base tiene 244 M de parametros, dato no declarado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper; no declarado explicitamente en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tibetano (`bo`), dialecto de Lhasa; el modelo base Whisper Small es multilingue |
| Licencia | Apache 2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | Safetensors (adaptador PEFT); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

Se trata de un fine-tuning parametro-eficiente con LoRA (rank 16, alpha 32) sobre el modelo `openai/whisper-small`, un transformer encoder-decoder de Whisper para transcripcion de audio. El adaptador se entrena sobre el conjunto completo de entrenamiento de NICT-Tib1 (tibetano de Lhasa), con tasa de aprendizaje 1e-3 seleccionada sobre dos hablantes de validacion del propio conjunto de entrenamiento, y un presupuesto fijo de 4,24 epocas independientemente de la fraccion de datos usada. La version publicada usa los pesos finales, sin seleccion de checkpoint.

El adaptador forma parte de una rejilla de ablacion rango-de-LoRA por tamano-de-datos del estudio, que compara distintos rangos y fracciones de datos frente a full fine-tuning. En la inferencia se aplica decodificacion greedy con un maximo de 444 tokens nuevos. La feature extractor y el tokenizer son los de `openai/whisper-small` sin modificar (el repositorio no incluye procesador).

## Capacidades

- Transcripcion de voz a texto en tibetano de Lhasa (dialecto u-tsang).
- Decodificacion greedy con limite de 444 tokens nuevos por segmento.
- Evaluacion multigranular: CER, SER, BoTok-SWER, BERT-SWER y PER (Phonological Error Rate).
- Integracion via PEFT sobre Whisper Small, lo que permite combinarla con cualquier pipeline de Whisper y con el procesador de `openai/whisper-small`.
- No soporta tool calling, agentes, vision, audio mas alla de ASR ni modos de razonamiento extendido: es un adaptador de ASR, no un modelo generativo generalista.
- Capacidad multilingue del modelo base (Whisper Small), pero el adaptador esta entrenado unicamente en tibetano `bo`.

## Casos de uso

- Transcripcion de grabaciones de campo en linguistica tibetana: el adaptador convierte audio de Lhasa Tibetan en texto tibetano con CER ~10 %, util para anotacion asistida y corpus orales.
- Reproduccion de resultados academicos: cargando el adaptador junto a `openai/whisper-small` y evaluando sobre el split `test` de `billingsmoore/nict-tib1`, un investigador verifica CER, SER y BoTok-SWER del preprint.
- Punto de partida para fine-tuning adicional: al ser un adaptador LoRA aislado, permite seguir entrenando con mas datos o cambiar el rango sin tocar los pesos base.
- Evaluacion comparativa de metricas de ASR en idiomas de escritura silabica: el checkpoint sirve para contrastar CER frente a BoTok-SWER (0.1006 frente a 0.1756), mostrando la brecha que introduce la segmentacion.
- Integracion en pipelines de transcripcion offline sobre Whisper: mediante `PeftModel.from_pretrained`, se puede sustituir el Whisper base en un flujo existente para audio tibetano.
- Generacion de datasets de audio etiquetado: transcripcion preliminar de horas de audio tibetano para revision humana, con coste computacional bajo dado el tamano del modelo base.
- Prototipado de interfaces de voz para comunidades tibetanohablantes: experimentacion temprana en aplicaciones de dictado o subtitulado en entornos de investigacion.

## Benchmarks y rendimiento

Datos declarados por el autor (`model-index`, no verificados) sobre el split `test` de `billingsmoore/nict-tib1` (NICT-Tib1, Lhasa Tibetan), 1.547 enunciados originales, micro-promediado, decodificacion greedy con maximo de 444 tokens nuevos.

| Metrica | Valor |
|---|---|
| CER | 0.1006 |
| SER | 0.1489 |
| BoTok-SWER (segmented WER) | 0.1756 |
| BERT-SWER | 0.3071 |
| PER (Phonological Error Rate) | 0.0921 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador sobre Whisper Small (244 M de parametros en el base, dato no declarado en la ficha), el requisito es el del modelo base mas el adaptador.
- GPU recomendadas: no indicadas por el autor; por el tamano del modelo base, no se requiere GPU de centro de datos.
- Cabe en GPU de consumo: si, previsiblemente en GPUs de consumo con pocos GB, ya que el modelo base es Whisper Small; no se ofrecen cifras concretas en la informacion disponible.
- Opciones de despliegue: PEFT/transformers (`PeftModel` + `WhisperForConditionalGeneration`) es la ruta documentada; otros backend (vLLM, llama.cpp, Ollama, TGI) no se mencionan y no aplican de forma directa al formato de adaptador LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r16-frac100` | No disponible (LoRA r16 sobre Whisper Small) | No disponible | CER 0.1006, SER 0.1489 en NICT-Tib1 test | Apache 2.0 | Hugging Face |
| `openai/whisper-small` (base) | 244 M (no declarado en la ficha) | No disponible | Resultado "Standard" sobre el mismo test citado en la model card, valor no incluido en la informacion disponible | Apache 2.0 | Hugging Face |
| Otros checkpoints de la coleccion Tibetan ASR del autor | No disponible | No disponible | No disponible | No disponible | Hugging Face (coleccion) |

Otras alternativas de ASR tibetano no se han incluido en la informacion disponible.

## Limitaciones y advertencias

- Checkpoint de investigacion, no de produccion: el propio autor advierte que no es el mejor modelo disponible de ASR tibetano y que solo debe usarse como punto de partida.
- Rendimiento degradado fuera de las condiciones del test: el autor anticipa mas errores con otros hablantes, dialectos (Amdo, Kham, Shigatse) y condiciones de grabacion.
- Licencia heredada de `openai/whisper-small` (Apache 2.0); los datos de entrenamiento son NICT-Tib1 bajo CC BY 4.0, lo que exige atribucion al uso del dataset.
- Riesgo de alucinacion y errores de sustitucion propios de Whisper en idiomas de bajos recursos; sin verificar por el autor (metricas `verified: false`).
- Dependencia obligatoria del modelo base: no es un modelo autocontenido; requiere `openai/whisper-small` y su procesador.
- Sesgo geografico: entrenado solo con tibetano de Lhasa (u-tsang), no cubre otros dialectos ni registros.
- Sin checkpoint selection: se publican los pesos finales, lo que puede no corresponder al mejor punto de la curva de entrenamiento.
- No se documentan cuantizaciones ni optimizaciones de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r16-frac100
- Dataset: https://huggingface.co/datasets/billingsmoore/nict-tib1
- Corpus original OpenSLR SLR158: https://www.openslr.org/158/
- Articulo O-COCOSDA 2022 sobre NICT-Tib1: doi 10.1109/O-COCOSDA202257103.2022.9997917
- Preprint arXiv: https://arxiv.org/abs/2610.27002 (doi: 10.48550/arXiv.2610.27002)
- Articulo IEEE Access (2026): doi 10.1109/ACCESS.2026.3709206
- Coleccion Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Modelo base: https://huggingface.co/openai/whisper-small
