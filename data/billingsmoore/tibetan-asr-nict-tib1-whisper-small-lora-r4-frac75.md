# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r4-frac75

## Resumen

`tibetan-asr-nict-tib1-whisper-small-lora-r4-frac75` es un adaptador LoRA de rango 4 sobre `openai/whisper-small` para reconocimiento automatico del habla (ASR) en tibetano de Lhasa (bo). Lo publica billingsmoore como artefacto de investigacion para reproducir un estudio de evaluacion sobre ASR tibetano, no como modelo listo para produccion.

El adaptador se entrena sobre el 75 % del conjunto de entrenamiento de NICT-Tib1 (Lhasa Tibetan), una particion del corpus publico NICT-Tib1 distribuido en OpenSLR SLR158, con un presupuesto fijo de 4,24 epocas y tasa de aprendizaje 1e-3, seleccionada con dos hablantes reservados. Se libera con los pesos finales, sin seleccion de checkpoint.

Su interes radica en que forma parte de un ablation de rango LoRA por fraccion de datos dentro de un estudio mas amplio sobre cinco subconjuntos dialectales (Amdo, Kham, Lhasa y Shigatse) y metricas de granularidad segmental (BoTok-SWER, BERT-SWER). Sobre el conjunto de test original de 1.547 enunciados, declara un CER de 0,1225 y un SER de 0,1921.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) con adaptador LoRA de rango 4 (PEFT) |
| Parametros totales | No disponible de forma explicita (base Whisper Small, ~244 M); el adaptador LoRA r=4 es una fraccion pequena de los pesos |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (Whisper Small usa ventanas de 30 s de audio; no se declara longitud adicional) |
| Tipos de cuantizacion | No disponible (el repo contiene unicamente el adaptador PEFT en safetensors; las opciones de cuantizacion dependen de la carga del modelo base) |
| Idiomas soportados | Tibetano (bo), variante de Lhasa |
| Licencia | Apache 2.0 (heredada del modelo base `openai/whisper-small`) |
| Formato de pesos | Adaptador PEFT LoRA en safetensors (requiere cargar el base `openai/whisper-small`) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT LoRA de rango 4 y alpha 8 aplicado sobre `openai/whisper-small`, el encoder-decoder de Whisper de aproximadamente 244 millones de parametros. El procesador (feature extractor y tokenizer) no se modifica, por lo que la carga requiere instanciar `WhisperProcessor` y `WhisperForConditionalGeneration` desde el modelo base y superponer despues el adaptador con `PeftModel`.

El entrenamiento usa un 75 % del split de entrenamiento de NICT-Tib1 (tibetano de Lhasa) con una tasa de aprendizaje de 1e-3 elegida mediante dos hablantes de validacion, y un presupuesto fijo de 4,24 epocas independiente de la fraccion de datos. Se liberan los pesos finales sin seleccion de checkpoint. No se documenta en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion. Este checkpoint pertenece a una rejilla de ablacion de rango LoRA frente a fraccion de datos que compara tambien contra fine-tuning completo en el estudio de referencia.

## Capacidades

- Transcripcion de voz a texto en tibetano de Lhasa, en tareas de reconocimiento automatico del habla con salida de texto.
- Decodificacion greedy con un maximo de 444 tokens nuevos, segun la evaluacion declarada.
- Se ejecuta dentro del ecosistema Hugging Face Transformers y PEFT, lo que permite integrarlo en pipelines estandar de audio.
- No se declara soporte de tool calling, function calling ni razonamiento multi-paso.
- No se declara soporte multilingue: el adaptador esta especializado en `bo` (tibetano de Lhasa).
- No se declaran capacidades de vision, audio generativo, thinking mode ni agentes.

## Casos de uso

- Transcripcion de archivo de audio en tibetano de Lhasa: el modelo convierte grabaciones en texto tibetano con CER de 0,1225 sobre test NICT-Tib1, util en proyectos de documentacion y archivo linguistico donde se trabaja sobre el dominio de evaluacion.
- Reproduccion de estudios de ASR de bajos recursos: cargar este adaptador junto con el base permite replicar el punto de la rejilla rank-4, fraccion 75 %, del ablation del paper arXiv:2610.27002.
- Linea base de comparacion en investigacion: sirve como referencia para medir el efecto de variar el rango LoRA o la fraccion de datos sobre el mismo conjunto de test.
- Evaluacion de metricas segmentales: es util para probar metricas como BoTok-SWER (0,2370) y BERT-SWER (0,3858) frente a CER y SER sobre un checkpoint real de bajo rango.
- Generacion de subtitulos en contenido en tibetano de Lhasa: puede integrarse en un pipeline de subtitulado si se acepta que el autor advierte mayores errores fuera del conjunto de evaluacion.
- Investigacion sobre adaptacion eficiente de parametros: el checkpoint permite estudiar como un adaptador r=4 con 4,24 epocas de entrenamiento se compara con fine-tuning completo en un dominio de bajos recursos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card, sobre el conjunto de test original de NICT-Tib1 (Lhasa Tibetan) de 1.547 enunciados, micro-promediado, con decodificacion greedy (maximo 444 tokens nuevos). `verified: false`.

| Metrica | Valor |
|---|---|
| CER | 0,1225 |
| SER | 0,1921 |
| BoTok-SWER (Segmented WER) | 0,2370 |
| BERT-SWER | 0,3858 |
| PER (Phonological Error Rate) | 0,1079 |

En la informacion disponible no constan resultados comparativos con modelos alternativos en la misma tabla.

## Requisitos de hardware

- VRAM para inferencia: no se declara en la informacion disponible. Como referencia de entorno, el modelo base Whisper Small tiene ~244 M de parametros; la carga en float16 requiere un rango de ~0,5 GB de pesos, mas activaciones y cache de decoder, y el adaptador LoRA anade unos pocos MB.
- GPU recomendadas: no disponible (no se especifica hardware de entrenamiento ni de inferencia).
- Cabe en GPU de consumo: si, segun el tamano del modelo base (~244 M), en tarjetas como RTX 3060, RTX 4070/4090 o similares, siempre que se cargue el base junto al adaptador. Esto es una inferencia a partir del tamano del base, no un dato declarado por el autor.
- Opciones de despliegue: Transformers + PEFT es el camino documentado (`WhisperProcessor` + `WhisperForConditionalGeneration` + `PeftModel`). Opciones como vLLM, llama.cpp, Ollama o TGI no estan declaradas para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay datos comparativos en la informacion proporcionada para este adaptador frente a otros checkpoints tibetanos. El autor referencia una coleccion `billingsmoore/tibetan-asr` con otros checkpoints del estudio, pero no se incluyen sus resultados en el material disponible.

| Modelo | Parametros | Contexto | Rendimiento (NICT-Tib1 test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r4-frac75` | Adaptador LoRA r=4 sobre Whisper Small (~244 M) | No disponible | CER 0,1225; SER 0,1921; BoTok-SWER 0,2370; BERT-SWER 0,3858; PER 0,1079 | Apache 2.0 | Suficiente en HF |
| Otros checkpoints de la coleccion `billingsmoore/tibetan-asr` | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor la califica explicitamente como checkpoint de investigacion, no de produccion: fue entrenado para un estudio de evaluacion y benchmarking, no para ser el mejor modelo tibetano de ASR disponible.
- Se advierte que cabe esperar mas errores en otros hablantes, dialectos o condiciones de grabacion distintas del conjunto de test NICT-Tib1.
- Sesgos conocidos: no disponibles; no se declara un analisis de sesgo demografico o dialectal especifico.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; aplica la restriccion de dominio de Whisper Small.
- Limitacion de idioma: solo tibetano de Lhasa (`bo`); no se declara soporte para Amdo, Kham o Shigatse en este checkpoint, aunque el estudio del que forma parte cubre esos subconjuntos en otros modelos.
- Distribucion: el repo contiene unicamente el adaptador PEFT, no el modelo completo ni el procesador; hay que cargar `openai/whisper-small` aparte.
- Licencia: Apache 2.0 heredada del base. El corpus NICT-Tib1 usado para entrenar se distribuye bajo CC BY 4.0, con lo que puede haber obligaciones de atribucion sobre los datos de entrenamiento.
- Evaluacion no verificada: los resultados del `model-index` aparecen con `verified: false`, por lo que proceden de la declaracion del autor.
- Repositorio de tamano reportado 0,0 GB, coherente con un adaptador LoRA de rango 4; el checkpoint publicado corresponde a los pesos finales sin seleccion de checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r4-frac75
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset NICT-Tib1 (repackaged): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Dataset original NICT-Tib1 en OpenSLR SLR158: https://www.openslr.org/158/
- Coleccion Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint: J. Moore and S. Li, "Evaluating Tibetan Speech Recognition Across Dialects and Adaptation Regimes: A Multi-Granularity Analysis", arXiv:2610.27002, 2026: https://arxiv.org/abs/2610.27002
- Paper extendido: J. Moore, S. Li and P. Lauren, "Evaluating Tibetan ASR With Segmented Word Error Rate: Beyond Character-Level Metrics", IEEE Access, vol. 14, pp. 101790-101805, 2026, doi: 10.1109/ACCESS.2026.3709206
- DOI de NICT-Tib1: https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
