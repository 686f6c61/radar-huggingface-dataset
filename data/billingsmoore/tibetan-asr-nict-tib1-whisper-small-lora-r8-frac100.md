# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac100

## Resumen

`billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac100` es un adaptador LoRA de rango 8 sobre `openai/whisper-small` para reconocimiento automatico del habla (ASR) en tibetano de Lhasa (བོད་སྐད). Lo desarrolla Jacob Moore (con Sheng Li y Paula Lauren como coautores de los trabajos asociados) y se publica como checkpoint de investigacion para reproducir y verificar los resultados de un estudio de evaluacion de ASR tibetano.

El adaptador se entrena sobre el 100 % del conjunto de entrenamiento de NICT-Tib1 (tibetano de Lhasa) y se evalua en el conjunto de test original de 1.547 enunciados, donde obtiene un CER de 0,1057 y un SER de 0,1601. Su relevancia radica en que documenta de forma reproducible una ablacion de rango LoRA frente a fraccion de datos en un idioma de bajos recursos, con metricas mas alla del error a nivel de caracter (SER, BoTok-SWER, BERT-SWER y PER).

No es un modelo de produccion: el propio autor lo describe como punto de partida para trabajo posterior y recomienda evaluarlo en datos propios antes de cualquier uso real. El repo contiene unicamente el adaptador PEFT, no pesos fusionados ni procesador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder para ASR) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (depende del modelo base `openai/whisper-small`; el adaptador LoRA de rango 8 anade una fraccion minima) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 s; el limite de tokens nuevos en evaluacion es de 444) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tibetano (`bo`), variante de Lhasa (U-Tsang) |
| Licencia | Apache 2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | PEFT / safetensors (adaptador LoRA, no modelo fusionado) |

## Arquitectura y entrenamiento

El modelo base es Whisper Small, un transformer encoder-decoder disenado para transcripcion de voz. Sobre el se aplica un adaptador LoRA de rango 8 y alpha 16, entrenado con tasa de aprendizaje 1e-3 (seleccionada sobre dos hablantes de retencion del conjunto de entrenamiento de NICT-Tib1) y un presupuesto fijo de 4,24 epocas independientemente de la fraccion de datos empleada. Se publican los pesos finales sin seleccion de checkpoint.

El entrenamiento usa el 100 % del split de entrenamiento de NICT-Tib1 (tibetano de Lhasa, corpus distribuido en OpenSLR SLR158 bajo CC BY 4.0). Este checkpoint forma parte de una ablacion de rango LoRA por fraccion de datos que compara el ajuste fino con LoRA frente a ajuste fino completo; la rejilla completa y el analisis aparecen en el preprint arXiv:2610.27002. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en tibetano de Lhasa (dialecto U-Tsang).
- Salida en escritura tibetana, evaluada con metricas a nivel de caracter, silaba, palabra segmentada y fonologia.
- Decodificacion greedy con un maximo de 444 tokens nuevos en la evaluacion publicada.
- Integracion con el ecosistema Hugging Face `transformers` y `peft` mediante carga del adaptador sobre el modelo base.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de ASR.
- No dispone de modo de vision, audio generativo ni capacidades multimodales mas alla de la entrada de audio propia de Whisper.
- Soporte multilingue limitado al tibetano; no se documenta comportamiento en otros idiomas.

## Casos de uso

- Transcripcion de grabaciones de campo en tibetano de Lhasa: el adaptador puede aplicarse sobre audio de investigacion linguistica para obtener transcripciones automaticas que sirvan como borrador antes de la revision humana, aprovechando su CER de 0,1057 en el dominio de NICT-Tib1.
- Reproduccion de resultados academicos: investigadores que quieran verificar las cifras del estudio de Moore y Li pueden cargar este checkpoint exacto con el codigo de la model card y reevaluar sobre el split de test de NICT-Tib1.
- Linea base para ablaciones de LoRA: al ser un punto concreto de la rejilla rango 8 / 100 % de datos, sirve como referencia para comparar otras combinaciones de rango y fraccion de datos en tibetano.
- Prototipado de subtitulado en tibetano: en entornos de investigacion se puede encadenar Whisper + adaptador para generar subtitulos preliminares de material audiovisual en Lhasa, siempre con revision humana posterior.
- Evaluacion de metricas mas alla de CER: el checkpoint permite reproducir calculos de SER, BoTok-SWER, BERT-SWER y PER sobre el mismo conjunto de test, util para estudiar la relacion entre metricas en idiomas de bajos recursos.
- Estudio de transferencia entre dialectos: al estar publicado junto a checkpoints de Amdo, Kham, Lhasa y Shigatse en la coleccion Tibetan ASR, permite medir el comportamiento cruzado entre variantes dialectales.
- Docencia y formacion en ASR de bajos recursos: ejemplo practico de ajuste fino con PEFT sobre Whisper en un idioma con pocos datos, reproducible con recursos modestos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados), sobre el split de test de NICT-Tib1 (1.547 enunciados, micro-promediados, decodificacion greedy con maximo 444 tokens nuevos):

| Metrica | Valor |
|---|---|
| CER | 0,1057 |
| SER | 0,1601 |
| BoTok-SWER (Segmented WER) | 0,1903 |
| BERT-SWER | 0,3148 |
| PER (Phonological Error Rate) | 0,0964 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la model card; las cifras corresponden unicamente a este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de Whisper Small con un adaptador LoRA de rango 8, el consumo es el del modelo base mas una sobrecarga minima del adaptador.
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano del modelo base (Whisper Small), es esperable que quepa en GPU de consumo, aunque el autor no lo documenta.
- Cabe en GPU de consumo: no confirmado en la model card; el modelo base Whisper Small es de tamano reducido, pero no hay datos oficiales de VRAM en la documentacion proporcionada.
- Opciones de despliegue: carga via `transformers` + `peft` (`PeftModel.from_pretrained` sobre `WhisperForConditionalGeneration`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento en tibetano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac100` | Adaptador LoRA r8 sobre Whisper Small | Ventanas de 30 s (Whisper); max. 444 tokens nuevos en evaluacion | CER 0,1057; SER 0,1601; BoTok-SWER 0,1903 en NICT-Tib1 test | Apache 2.0 | Hugging Face (repo PEFT) |
| `openai/whisper-small` (base) | Whisper Small | Ventanas de 30 s | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Otros checkpoints de la coleccion Tibetan ASR de `billingsmoore` (Amdo, Kham, Lhasa, Shigatse) | Variantes LoRA sobre Whisper | Ventanas de 30 s | No disponible en la informacion proporcionada | Apache 2.0 (heredada) | Hugging Face (coleccion Tibetan ASR) |

No se dispone de datos comparativos detallados frente a modelos alternativos de ASR tibetano en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion, no modelo de produccion: el autor indica explicitamente que no es el mejor modelo disponible para ASR tibetano y que se publica para verificar y reproducir el estudio.
- Rendimiento dependiente del dominio: las metricas se obtienen en el test de NICT-Tib1 (Lhasa); se esperan mas errores con otros hablantes, dialectos o condiciones de grabacion.
- Cobertura dialectal limitada: entrenado solo con tibetano de Lhasa (U-Tsang); no se documenta rendimiento en Amdo, Kham u otras variantes.
- Riesgo de alucinacion y errores de transcripcion: como todo modelo ASR, puede generar texto incorrecto o inventado, especialmente con audio ruidoso o fuera de dominio; no se reportan tasas de alucinacion.
- Requiere el modelo base: el repo contiene solo el adaptador PEFT, no pesos fusionados ni procesador; es necesario cargar `openai/whisper-small` y su `WhisperProcessor` con `language="bo"` y `task="transcribe"`.
- Licencia: Apache 2.0 heredada del modelo base, lo que permite uso comercial del adaptador; el dataset NICT-Tib1 subyacente esta bajo CC BY 4.0, con obligacion de atribucion.
- Sin verificacion externa de metricas: los resultados del `model-index` figuran como `verified: false`.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac100
- Dataset NICT-Tib1 (repackaging): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Dataset original OpenSLR SLR158: https://www.openslr.org/158/
- Coleccion Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- Paper IEEE Access (doi): https://doi.org/10.1109/ACCESS.2026.3709206
- Paper NICT-Tib1 (doi): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
- Modelo base: https://huggingface.co/openai/whisper-small
