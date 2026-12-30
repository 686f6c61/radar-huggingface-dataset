# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac75

## Resumen

`billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac75` es un adaptador LoRA de rango 8 sobre `openai/whisper-small` para reconocimiento automatico del habla (ASR) en tibetano de Lhasa (བོད་སྐད). Lo publica Jacob Moore (usuario `billingsmoore`) como checkpoint de investigacion asociado al preprint arXiv:2610.27002 y a un articulo previo en *IEEE Access* sobre evaluacion de ASR tibetano con metricas segmentadas.

El modelo resuelve la transcripcion de voz a texto en un idioma de bajos recursos: se ha entrenado sobre el 75 % del conjunto de entrenamiento de NICT-Tib1, un corpus publico de dialecto de Lhasa distribuido en OpenSLR SLR158. Sobre el conjunto de test oficial de 1.547 enunciados declara una tasa de error de caracteres (CER) de 0.1116 y una tasa de error de silabas (SER) de 0.1707.

Es relevante ahora porque forma parte de una ablacion sistematica de rango LoRA frente a volumen de datos que compara adaptacion parametro-eficiente con ajuste fino completo en tibetano, un escenario donde casi no existen checkpoints publicos evaluados con metricas mas alla del nivel de caracter. El autor lo etiqueta explicitamente como checkpoint de investigacion, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible de forma explicita en la model card; el modelo base es `openai/whisper-small` (~244 M de parametros), mas el adaptador LoRA de rango 8 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos por ventana de audio (ventana estandar de Whisper); no disponible un valor explicito en la model card |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Tibetano (`bo`), concretamente dialecto de Lhasa |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors, como adaptador PEFT LoRA (no es un modelo fusionado) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un encoder-decoder transformer para ASR con ventanas de audio de 30 segundos, y aplica un adaptador LoRA de rango 8 y alpha 16 sobre los pesos del modelo base. No incluye procesador ni tokenizer: el feature extractor y el tokenizer de Whisper no cambian con el ajuste fino y deben cargarse desde el modelo base.

El ajuste se realizo sobre el 75 % del conjunto de entrenamiento de NICT-Tib1, con tasa de aprendizaje 1e-3 elegida sobre dos hablantes de entrenamiento reservados, y un presupuesto de 4.24 epocas fijo independientemente de la fraccion de datos. Se publica con los pesos finales, sin seleccion de checkpoint. Es una de las ejecuciones de la ablacion rango-de-LoRA por tamano-de-datos que compara adaptacion LoRA frente a ajuste fino completo; la model card no detalla la composicion interna del dataset mas alla de citar NICT-Tib1 y su licencia CC BY 4.0.

## Capacidades

- Transcripcion de voz a texto en tibetano de Lhasa (`bo`), con decodificacion greedy y hasta 444 tokens nuevos segun la configuracion de evaluacion del autor.
- Reconocimiento de habla en un escenario de bajos recursos, entrenado sobre 75 % de NICT-Tib1.
- Generacion de transcripciones alineadas con el esquema de tokens del tibetano usado en el estudio, evaluable con CER, SER, BoTok-SWER, BERT-SWER y PER.
- No soporta tool calling ni function calling: es una tarea pura de ASR, no un modelo de chat ni de agentes.
- No dispone de modo de razonamiento extendido, vision ni audio generativo.
- No se declara multilingue mas alla del tibetano; el procesador se configura con `language="bo"`, `task="transcribe"`.
- Uso como componente base para extraer caracteristicas acusticas y para experimentos de adaptacion parametro-eficiente comparados con ajuste fino completo.

## Casos de uso

- Transcripcion de grabaciones etnograficas y de campo en tibetano de Lhasa: permite convertir entrevistas y relatos orales con el dialecto de Lhasa en texto, aprovechando un adaptador ligero que no exige reentrenar Whisper Small.
- Investigacion comparativa de metodos de adaptacion: sirve como punto de referencia para replicar la ablacion rango-de-LoRA frente a volumen de datos del preprint arXiv:2610.27002 sin necesitar la GPU que exige el ajuste fino completo del modelo base.
- Construccion de corpus anotados en tibetano: la salida del modelo puede usarse como preanotacion para transcripcion semi-automatica, con revision humana posterior, dado su CER de 0.1116 en el test del estudio.
- Evaluacion de metricas mas alla del caracter: al estar publicado junto a BoTok-SWER, BERT-SWER y PER, permite probar nuevos esquemas de evaluacion de ASR en lenguas de bajos recursos.
- Pruebas de concepto de accesibilidad y servicios de dictado en tibetano: integrable con `transformers` y un servidor de inferencia Whisper en una GPU consumer, para validar viabilidad antes de entrenar un modelo mayor.
- Docencia y experimentacion en PEFT y LoRA: es un ejemplo pequeno y reproducible de adaptador PEFT sobre un modelo de ASR con dataset publico de licencia CC BY 4.0 y metricas declaradas en el `model-index`.
- Punto de partida para adaptar a otros dialectos tibetanos (Amdo, Kham, Shigatse): el autor lo plantea como base inicial, siempre con evaluacion previa en datos propios.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y en la model card, evaluados sobre el conjunto de test original de 1.547 enunciados de NICT-Tib1 (Lhasa), micro-promediados, decodificacion greedy con hasta 444 tokens nuevos. Ninguno de los valores esta verificado (`verified: false`).

| Metrica | Valor | Dataset | Verificado |
|---|---|---|---|
| CER | 0.1116 | NICT-Tib1 (Lhasa), test | No |
| SER | 0.1707 | NICT-Tib1 (Lhasa), test | No |
| BoTok-SWER (Segmented WER) | 0.2064 | NICT-Tib1 (Lhasa), test | No |
| BERT-SWER | 0.3477 | NICT-Tib1 (Lhasa), test | No |
| PER (Phonological Error Rate) | 0.1004 | NICT-Tib1 (Lhasa), test | No |

No se publican en la informacion disponible resultados de benchmark frente a otros modelos en este repositorio; la comparativa de la ablacion completa esta en los articulos citados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia arquitectonica, `openai/whisper-small` (~244 M de parametros) en float32 ocupa alrededor de 1 GB de pesos; en float16 aproximadamente 0.5 GB, mas el adaptador LoRA de rango 8, que es despreciable. Con overhead de activaciones y procesamiento de audio, el espacio necesario es de baja magnitud (el calculo anterior es una estimacion arquitectonica, no un dato publicado).
- GPU recomendadas: no disponibles en la model card. Cualquier GPU consumer moderna con al menos unos pocos GB de VRAM deberia bastar por el tamano del modelo base; el autor no especifica modelo de GPU usado.
- Cabida en GPU consumer: si, en funcion de la estimacion anterior sobre Whisper Small; el autentico cuello de botella de VRAM en Whisper es la longitud de la ventana de audio (30 s), no los parametros.
- Opciones de despliegue: `transformers` con `peft` (`PeftModel.from_pretrained`) cargando primero `WhisperProcessor` y `WhisperForConditionalGeneration` desde `openai/whisper-small`. La model card no menciona exportacion a GGUF, vLLM, Ollama ni TGI; al ser un adaptador PEFT sin fusionar, hay que cargar el base y el adaptador, o fusionarlo previamente a `merge_and_unload`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de modelos comparables en el mismo conjunto de test. Las comparaciones de la ablacion (otras configuraciones de rango LoRA, otras fracciones de datos y ajuste fino completo) estan en el preprint arXiv:2610.27002 y en el articulo IEEE Access, no en esta ficha.

| Modelo | Parametros | Contexto de audio | Rendimiento en NICT-Tib1 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-asr-nict-tib1-whisper-small-lora-r8-frac75 | Whisper Small (~244 M) + LoRA r8 | 30 s (ventana estandar) | CER 0.1116, SER 0.1707 | Apache 2.0 | HF (`billingsmoore`) |
| `openai/whisper-small` sin adaptar | ~244 M | 30 s | No disponible en esta informacion | Apache 2.0 | HF (`openai`) |
| Otros checkpoints de la coleccion Tibetan ASR | No disponible | 30 s | No disponible en esta informacion | Apache 2.0 segun la model card | HF (coleccion `billingsmoore/tibetan-asr`) |

## Limitaciones y advertencias

- Checkpoint de investigacion, no de produccion: el propio autor advierte que no es el mejor modelo disponible y que se publica para verificar y reproducir el estudio.
- Rendimiento fuera del dominio: entrenado y evaluado solo en NICT-Tib1 (dialecto de Lhasa); se esperan mas errores con otros hablantes, dialectos y condiciones de grabacion.
- Sin validacion en otros dominios: no se ofrece evaluacion en Amdo, Kham ni Shigatse para este checkpoint concreto, aunque el preprint los cubra en otras ejecuciones.
- Requiere cargar el modelo base: es un adaptador PEFT, no un modelo fusionado, y no incluye procesador; hay que usar `openai/whisper-small` como base con `WhisperProcessor` y `WhisperForConditionalGeneration`.
- Metricas no verificadas: los valores de CER, SER, BoTok-SWER, BERT-SWER y PER constan con `verified: false` en el `model-index`.
- Riesgo de alucinacion: Whisper puede producir transcripciones plausibles y repetitivas en segmentos de silencio o audio ruidoso; con un modelo afinado en un corpus pequeno y de un solo domino, este riesgo es relevante pese a no haber medida especifica publicada.
- Sesgos de dominio y de hablantes: el entrenamiento usa un 75 % de NICT-Tib1 con presupuesto fijo de 4.24 epocas y sin seleccion de checkpoint, por lo que no hay garantia de generalizacion a voces fuera del corpus.
- Licencia: Apache 2.0 heredada del modelo base; el conjunto de datos NICT-Tib1 es CC BY 4.0 y su atribucion debe mantenerse al citar o redistribuir el uso.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero la model card no lo recomienda para produccion sin evaluacion previa en datos propios.
- No dispone de tool calling, modo de razonamiento, vision ni soporte multilingue declarado; solo tibetano `bo`.

## Enlaces

- Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac75
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/billingsmoore/nict-tib1
- Coleccion Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint: https://arxiv.org/abs/2610.27002 (doi:10.48550/arXiv.2610.27002)
- Articulo IEEE Access: doi:10.1109/ACCESS.2026.3709206
- Corpus original NICT-Tib1 en OpenSLR: https://www.openslr.org/158/
- Paper de NICT-Tib1: doi:10.1109/O-COCOSDA202257103.2022.9997917
