# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac50

## Resumen

`tibetan-asr-nict-tib1-whisper-small-lora-r8-frac50` es un adaptador LoRA (rango 8, alpha 16) sobre `openai/whisper-small` para reconocimiento automatico del habla (ASR) en tibetano de Lhasa (བོད་སྐད), desarrollado por Jacob Moore (usuario `billingsmoore`) en el marco de un estudio academico sobre ASR tibetano. El adaptador se entreno sobre el 50 % del conjunto de entrenamiento de NICT-Tib1, un corpus publico de habla tibetana de Lhasa, y se publica junto al preprint arXiv:2610.27002.

El modelo resuelve la transcripcion de audio tibetano a texto en un escenario de bajos recursos, un idioma con escasa representacion en los modelos ASR multilingues actuales. Su relevancia radica en que sirve como punto de partida reproducible y como referencia de evaluacion multi-granular (CER, SER, BoTok-SWER, BERT-SWER y PER) para investigacion en ASR tibetano.

El autor lo declara explicitamente como checkpoint de investigacion y no como modelo de produccion: fue entrenado para un estudio de evaluacion y benchmarking, con el objetivo de que sus resultados puedan comprobarse y reproducirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) con adaptador LoRA (rango 8, alpha 16) sobre `openai/whisper-small` |
| Parametros totales | No disponible (adaptador PEFT; el modelo base Whisper Small tiene 244 M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper Small procesa ventanas de audio de 30 segundos por defecto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tibetano (`bo`), dialecto de Lhasa (u-tsang) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere cargar el modelo base por separado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 y alpha 16 aplicado sobre el encoder-decoder de `openai/whisper-small`. No se publican pesos fusionados ni procesador: el feature extractor y el tokenizer son los originales de Whisper Small, y el adaptador debe cargarse con `peft.PeftModel` sobre el modelo base.

El entrenamiento se realizo sobre una submuestra del 50 % de NICT-Tib1 (tibetano de Lhasa), con tasa de aprendizaje 1e-3 (seleccionada sobre dos hablantes de entrenamiento reservados) y un presupuesto fijo de 4,24 epocas independientemente de la fraccion de datos. Se liberan los pesos finales sin seleccion de checkpoint. Forma parte de una ablacion de rango LoRA por tamano de datos que compara distintas combinaciones de rango y volumen de entrenamiento frente a ajuste completo; el articulo describe la rejilla completa y el analisis.

## Capacidades

- Transcripcion de voz a texto en tibetano de Lhasa (dialecto u-tsang).
- Reconocimiento automatico del habla en un escenario de bajos recursos, con adaptacion especifica al dominio tibetano.
- Evaluacion multi-granular: el autor reporta CER, SER, BoTok-SWER (WER segmentado por silabas), BERT-SWER y PER (tasa de error fonologico).
- Decodificacion greedy con un maximo de 444 tokens nuevos.
- No se documentan capacidades de traduccion, tool calling, agentes, vision, audio mas alla de ASR ni modo de razonamiento.

## Casos de uso

- Investigacion y reproducibilidad en ASR tibetano: el checkpoint permite verificar los resultados del estudio arXiv:2610.27002 y de la ablacion rango-datos, cargando el adaptador sobre Whisper Small con PEFT.
- Linea base de referencia (baseline) para nuevos modelos ASR tibetanos: sirve para comparar CER/SER/BoTok-SWER en el conjunto de test de NICT-Tib1 (1.547 enunciados) antes de invertir en ajuste completo o modelos mayores.
- Prototipado de transcripcion de audio en tibetano de Lhasa: para demos academicas o herramientas internas de exploracion de habla tibetana, siempre con evaluacion previa en datos propios.
- Estudio de metodos de adaptacion eficiente: el adaptador LoRA de rango 8 sobre el 50 % de los datos es un punto concreto de la rejilla rango-datos que puede reutilizarse para comparar con otras configuraciones.
- Generacion de corpus anotados asistida: transcripcion inicial de grabaciones en tibetano de Lhasa para revision humana posterior, teniendo en cuenta el CER de 0,1228 en el conjunto de test del estudio.
- Analisis linguistico con metricas a nivel de silaba: el BoTok-SWER y el PER permiten estudiar errores a granularidades mas finas que el caracter, util en fonologia tibetana.
- Punto de partida para ajuste adicional: al ser un adaptador PEFT ligero, puede continuarse el entrenamiento con datos propios de otros hablantes o dominios.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de test original de NICT-Tib1 (1.547 enunciados, micro-promediados, decodificacion greedy con maximo 444 tokens nuevos):

| Metrica | Valor |
|---|---|
| CER | 0,1228 |
| SER | 0,1926 |
| BoTok-SWER | 0,2375 |
| BERT-SWER | 0,3720 |
| PER | 0,1083 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de Whisper Small (244 M de parametros) mas un adaptador LoRA de rango 8, el requisito es bajo y cabe con holgura en GPUs de consumo.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: si, por el tamano del modelo base (Whisper Small).
- Opciones de despliegue: carga via `transformers` + `peft` (`WhisperProcessor`, `WhisperForConditionalGeneration`, `PeftModel`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Notas |
|---|---|---|---|---|
| `billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac50` | Adaptador LoRA sobre Whisper Small (244 M base) | Ventana Whisper de 30 s (por defecto) | Apache 2.0 | Checkpoint de investigacion, CER 0,1228 en NICT-Tib1 test |
| `openai/whisper-small` (base) | 244 M | Ventana Whisper de 30 s | Apache 2.0 | Modelo base sin adaptacion al tibetano; referencia del estudio |
| Otros checkpoints de la coleccion Tibetan ASR de `billingsmoore` | Varios (adaptadores sobre Whisper) | No disponible | Apache 2.0 | Coleccion del mismo autor con otros dialectos y regimenes de adaptacion |

No se dispone de datos numericos de los modelos alternativos en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- Checkpoint de investigacion, no de produccion: el autor advierte explicitamente que no es el mejor modelo disponible de ASR tibetano y que debe evaluarse en datos propios antes de usarlo.
- Rendimiento dependiente del dominio: los resultados (CER 0,1228; SER 0,1926) corresponden al conjunto de test de NICT-Tib1; se esperan mas errores con otros hablantes, dialectos (Amdo, Kham, Shigatse) o condiciones de grabacion.
- Solo dialecto de Lhasa: el adaptador se entreno unicamente con habla de Lhasa (u-tsang); no cubre otros dialectos tibetanos.
- Requiere el modelo base: el repositorio contiene solo el adaptador LoRA, no pesos fusionados ni procesador; hay que cargar `openai/whisper-small` por separado.
- Sin seleccion de checkpoint: se liberan los pesos finales del entrenamiento, sin escoger el mejor checkpoint por validacion.
- Datos de entrenamiento con licencia CC BY 4.0 (NICT-Tib1): conviene revisar las obligaciones de atribucion si se redistribuyen derivados.
- Riesgo de alucinacion en ASR: como cualquier modelo Whisper, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o fuera de dominio.
- Sesgos: no se documentan analisis de sesgo por hablante, genero o edad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac50
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset NICT-Tib1 (repackaged): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Corpus original NICT-Tib1 en OpenSLR (SLR158): https://www.openslr.org/158/
- Coleccion Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- Paper IEEE Access (doi): https://doi.org/10.1109/ACCESS.2026.3709206
- Paper NICT-Tib1 (doi): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
