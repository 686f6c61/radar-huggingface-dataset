# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r16-frac75

## Resumen

`tibetan-asr-nict-tib1-whisper-small-lora-r16-frac75` es un adaptador LoRA de rango 16 sobre `openai/whisper-small`, entrenado por Jacob Moore (usuario `billingsmoore`) para reconocimiento automatico del habla (ASR) en tibetano de Lhasa. El adaptador se ha afinado sobre el 75 % de los datos de entrenamiento del corpus NICT-Tib1, un conjunto de voz en dialecto de Lhasa distribuido en OpenSLR (SLR158) bajo licencia CC BY 4.0.

El modelo resuelve un problema de baja disponibilidad de recursos: el tibetano es una lengua de bajos recursos con pocos corpus publicos y metricas de evaluacion poco estandarizadas. Este checkpoint forma parte de un estudio de ablacion de rango LoRA y fraccion de datos, y se publica para permitir la reproduccion de los resultados del preprint arXiv:2610.27002 y del articulo en IEEE Access sobre Segmented Word Error Rate (SWER).

Es relevante ahora porque propone metricas mas alla del caracter (SER, BoTok-SWER, BERT-SWER y PER) para evaluar ASR en lenguas de escritura no latina, y porque demuestra que un adaptador LoRA de bajo coste (0,1 GB de repositorio) puede alcanzar un CER de 0,1049 sobre el conjunto de test estandar de 1.547 enunciados. No obstante, el propio autor lo califica explicitamente como checkpoint de investigacion, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) con adaptador LoRA (PEFT) |
| Parametros totales | no disponible (adaptador LoRA r=16, alpha=32; el modelo base `openai/whisper-small` tiene 244 M de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper Small procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos PEFT en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | tibetano (`bo`), dialecto de Lhasa |
| Licencia | Apache 2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere cargar el modelo base por separado) |

## Arquitectura y entrenamiento

El modelo base es Whisper Small de OpenAI, un transformer encoder-decoder de 244 M de parametros disenado para transcripcion de audio en ventanas de 30 segundos. Sobre el se ha aplicado un adaptador LoRA de rango 16 y alpha 32 mediante la libreria PEFT, dejando congelados los pesos originales. El repositorio contiene unicamente el adaptador (0,1 GB), no un modelo fusionado ni el procesador; el feature extractor y el tokenizer se cargan desde `openai/whisper-small` con `language="bo"` y `task="transcribe"`.

El entrenamiento se realizo sobre un submuestreo del 75 % de NICT-Tib1 (tibetano de Lhasa), con tasa de aprendizaje 1e-3 seleccionada sobre dos hablantes de entrenamiento reservados, y un presupuesto fijo de 4,24 epocas independientemente de la fraccion de datos. Se publican los pesos finales sin seleccion de checkpoint. El adaptador forma parte de una rejilla de ablacion de rango LoRA frente a fraccion de datos que compara con fine-tuning completo; los detalles completos de la rejilla y el analisis estan en el preprint arXiv:2610.27002. No se indica en la informacion disponible el numero total de tokens de audio ni si hubo etapas de RLHF o DPO (no aplica en un modelo ASR).

## Capacidades

- Transcripcion de voz a texto en tibetano de Lhasa (`bo`), con salida en escritura tibetana.
- Reconocimiento de habla sobre ventanas de audio de hasta 30 segundos (limitacion heredada de Whisper).
- Decodificacion greedy con un maximo de 444 tokens nuevos, segun la evaluacion del autor.
- Evaluacion multi-granularidad: el modelo se ha disenado para medirse con CER, SER, BoTok-SWER, BERT-SWER y PER, lo que permite analisis por caracter, silaba, palabra segmentada y fonologia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo ASR puro.
- No dispone de modo thinking, vision ni audio mas alla de la transcripcion estandar de Whisper.
- Capacidad multilingue limitada al tibetano; el autor advierte que el rendimiento caera en otros dialectos (Amdo, Kham, Shigatse) y condiciones de grabacion distintas.

## Casos de uso

- Reproduccion de resultados de investigacion: cargar el adaptador con `PeftModel.from_pretrained` sobre `openai/whisper-small` y evaluar sobre el split de test de 1.547 enunciados de `billingsmoore/nict-tib1` para verificar CER 0,1049 y SER 0,1587.
- Punto de partida para fine-tuning adicional: al ser un adaptador LoRA de 0,1 GB, sirve como inicializacion barata para experimentar con otros corpus tibetanos o con dialectos como Amdo o Kham.
- Estudio de metricas alternativas: utilizar el checkpoint para comparar CER frente a BoTok-SWER (0,1881) y BERT-SWER (0,3157) en tareas de evaluacion de ASR en lenguas de escritura no latina.
- Ablacion de hiperparametros: replicar la rejilla de rango LoRA (r=16, alpha=32) y fraccion de datos (75 %) frente a fine-tuning completo, tal como describe el preprint.
- Transcripcion asistida de grabaciones en tibetano de Lhasa en entornos de investigacion linguistica, siempre que se validen manualmente las salidas por el riesgo de errores en hablantes no vistos.
- Prototipado de pipelines ASR de bajos recursos: integrar el adaptador en un script de `transformers` con `WhisperProcessor` para medir latencia y calidad antes de decidir si se escala a un modelo mayor o a un fine-tuning completo.
- Docencia y formacion: ejemplo reproducible de aplicacion de PEFT/LoRA sobre un modelo Whisper para lenguas de bajos recursos, con codigo de carga de tres lineas incluido en la model card.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card, sobre el conjunto de test original de NICT-Tib1 (1.547 enunciados, micro-promediado, decodificacion greedy con maximo 444 tokens nuevos). Los valores no estan verificados por un tercero (`verified: false`).

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1049 |
| SER (Syllable Error Rate) | 0,1587 |
| BoTok-SWER (Segmented WER) | 0,1881 |
| BERT-SWER | 0,3157 |
| PER (Phonological Error Rate) | 0,0956 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la misma tabla de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Whisper Small (244 M de parametros) en fp16 ocupa aproximadamente 0,5 GB de pesos, mas el adaptador LoRA (0,1 GB en disco) y el overhead de activaciones para ventanas de 30 s.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente para Whisper Small en fp16; tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado por el autor); el adaptador puede fusionarse con `merge_and_unload` para exportar a otros formatos, aunque no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r16-frac75` | Adaptador LoRA r=16 sobre Whisper Small (244 M) | Ventanas de 30 s | CER 0,1049; SER 0,1587 (NICT-Tib1 test) | Apache 2.0 | Hugging Face, 19 descargas |
| `openai/whisper-small` (base sin adaptar) | 244 M | Ventanas de 30 s | No disponible en la informacion proporcionada para tibetano | Apache 2.0 | Hugging Face |
| Otros checkpoints de la coleccion Tibetan ASR de `billingsmoore` | Varios (LoRA y fine-tuning completo) | Ventanas de 30 s | No disponibles en la informacion proporcionada | Apache 2.0 (heredada) | Hugging Face (coleccion enlazada) |

No se dispone de datos de benchmarks de modelos alternativos de ASR en tibetano en la informacion proporcionada, por lo que la comparativa cuantitativa con terceros queda como no disponible.

## Limitaciones y advertencias

- Checkpoint de investigacion, no de produccion: el autor lo declara explicitamente; se publica para reproducir el estudio, no para ser el mejor modelo disponible de ASR en tibetano.
- Sesgo de dominio: entrenado solo con tibetano de Lhasa (NICT-Tib1); el rendimiento caera en otros dialectos (Amdo, Kham, Shigatse), hablantes no vistos y condiciones de grabacion distintas.
- Riesgo de alucinacion y errores de transcripcion: CER 0,1049 y SER 0,1587 en el conjunto de test propio; se esperan tasas mayores fuera de ese dominio.
- Requiere cargar el modelo base: el repositorio solo contiene el adaptador PEFT, no el procesador ni los pesos fusionados; hay que usar `openai/whisper-small` con `language="bo"` y `task="transcribe"`.
- Licencia: Apache 2.0 heredada del modelo base, permisiva para uso comercial, pero el corpus de entrenamiento NICT-Tib1 se distribuye bajo CC BY 4.0, lo que exige atribucion.
- Sin seleccion de checkpoint: se publican los pesos finales tras 4,24 epocas fijas, sin elegir el mejor checkpoint por validacion.
- Limitacion de contexto de audio: ventanas de 30 s heredadas de Whisper; audios mas largos requieren segmentacion previa.
- Solo tibetano (`bo`): no es un modelo multilingue; no se ha evaluado en otras lenguas.
- Metricas no verificadas: los valores del `model-index` figuran con `verified: false`.
- Sin soporte documentado de tool calling, agentes ni modo thinking: es un modelo ASR puro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r16-frac75
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset NICT-Tib1 (repackaged): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Dataset original NICT-Tib1 en OpenSLR (SLR158): https://www.openslr.org/158/
- Coleccion Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- DOI del preprint: https://doi.org/10.48550/arXiv.2610.27002
- Articulo IEEE Access (SWER): https://doi.org/10.1109/ACCESS.2026.3709206
- Articulo NICT-Tib1 (O-COCOSDA 2022): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
