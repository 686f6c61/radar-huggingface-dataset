# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r16-frac100

## Resumen

`billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r16-frac100` es un adaptador LoRA de rango 16 sobre `openai/whisper-small` para reconocimiento automatico del habla (ASR) en tibetano de Lhasa (བོད་སྐད), desarrollado por Jacob Moore (billingsmoore) en el marco de un estudio academico sobre evaluacion de ASR tibetano. El adaptador se entrena sobre el 100 % del conjunto de entrenamiento de NICT-Tib1, un corpus publico de habla de Lhasa distribuido en OpenSLR SLR158.

El modelo no pretende ser un checkpoint de produccion, sino un punto de control de investigacion publicado para permitir la reproduccion y verificacion de los resultados del articulo arXiv:2610.27002. Forma parte de una ablacion de rango LoRA por fraccion de datos que compara el ajuste fino con LoRA frente al ajuste completo en cinco subconjuntos dialectales (Amdo, Kham, Lhasa y Shigatse).

Es relevante porque el tibetano es un idioma de bajos recursos con escasez de modelos ASR publicos y con metricas de evaluacion poco estandarizadas. El trabajo propone y reporta metricas mas alla del CER clasico, como BoTok-SWER (WER segmentado por silabas) y BERT-SWER, lo que permite evaluar de forma mas fiel la calidad de transcripcion en una lengua de escritura no segmentada por espacios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible en la informacion (base `openai/whisper-small`, ~244 M) |
| Parametros activos | No aplica (no es MoE); LoRA r=16, alpha=32 |
| Longitud de contexto | No disponible (ventana de audio estandar de Whisper small: 30 s) |
| Tipos de cuantizacion | No disponible (adaptador PEFT en safetensors; cuantizacion del modelo fusionado no documentada) |
| Idiomas soportados | Tibetano (`bo`), variante de Lhasa |
| Licencia | Apache 2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | PEFT LoRA en safetensors (adaptador, no modelo fusionado) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder con encoder de audio y decoder autoregresivo de texto, y anade un adaptador LoRA de rango 16 y alpha 32 sobre las capas del modelo base. El adaptador se entrena sobre el 100 % del split de entrenamiento de NICT-Tib1 (tibetano de Lhasa), con una tasa de aprendizaje de 1e-3 seleccionada sobre dos hablantes de validacion del propio corpus y un presupuesto fijo de 4,24 epocas independientemente de la fraccion de datos usada. Se publica con los pesos finales, sin seleccion de checkpoint.

El entrenamiento no incluye RLHF ni DPO; es un ajuste supervisado estandar de ASR (cross-entropy sobre transcripciones). La innovacion metodologica principal no reside en la arquitectura, sino en el protocolo de evaluacion: el estudio introduce metricas como BoTok-SWER (WER segmentado por silabas) y BERT-SWER para lenguas sin delimitadores de palabra, junto con PER (Phonological Error Rate). El adaptador se carga con `peft.PeftModel` sobre el modelo base; el processor (feature extractor y tokenizer) no se modifica y debe cargarse desde `openai/whisper-small`.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en tibetano de Lhasa.
- Generacion autoregresiva de transcripciones con decodificacion greedy.
- Soporte de decodificacion con hasta 444 tokens nuevos por segmento de audio.
- Integracion con el ecosistema Hugging Face `transformers` + `peft` (carga del adaptador sobre el modelo base).
- Capacidades multilingues: limitadas al idioma `bo`; el modelo base Whisper small soporta multitud de idiomas, pero el adaptador esta especializado en tibetano.
- No dispone de tool calling, function calling, modo thinking, vision ni audio mas alla del ASR estandar.

## Casos de uso

- Transcripcion de grabaciones de campo en tibetano de Lhasa: el modelo puede transcribir audio de hablantes del dialecto de Lhasa para digitalizar corpus linguisticos, aprovechando que fue entrenado sobre el corpus NICT-Tib1 y reporta CER de 0,1006 en su conjunto de test.
- Investigacion academica en ASR de bajos recursos: sirve como linea base reproducible para comparar tecnicas de adaptacion (LoRA vs. ajuste completo) y metricas alternativas (BoTok-SWER, BERT-SWER) en tibetano.
- Prototipado de subtitulado o transcripcion para archivos orales tibetanos: al ser un adaptador ligero (~0,1 GB de repo), permite experimentar con un coste de almacenamiento y computo bajo sobre el modelo base Whisper small.
- Evaluacion comparativa de dialectos: al formar parte de una coleccion de checkpoints (Amdo, Kham, Lhasa, Shigatse), permite medir el rendimiento cruzado entre variedades del tibetano.
- Construccion de datasets etiquetados: puede usarse para pre-anotar audio tibetano y acelerar la creacion de corpus corregidos manualmente, siempre con revision humana por el riesgo de errores.
- Docencia y demostraciones de PEFT/LoRA: ejemplo practico de como adaptar un modelo Whisper a un idioma de bajos recursos con un adaptador de rango 16 y un presupuesto de entrenamiento fijo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de NICT-Tib1 (1.547 enunciados, micro-promediados, decodificacion greedy con maximo 444 tokens nuevos):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1006 |
| SER (Syllable Error Rate) | 0,1489 |
| BoTok-SWER (Segmented WER) | 0,1756 |
| BERT-SWER | 0,3002 |
| PER (Phonological Error Rate) | 0,0921 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la model card; las metricas anteriores son las unicas reportadas y no estan verificadas (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa ~0,1 GB; el modelo base `whisper-small` (~244 M de parametros) requiere aproximadamente 1-2 GB en fp16/bf16, y menos de 1 GB en cuantizacion de 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de gama media y en portatiles con GPU integrada de suficiente memoria.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre el modelo base); para produccion se puede fusionar el adaptador con `merge_and_unload()` y servir con vLLM, TGI o `whisper.cpp` tras conversion a GGUF. Ollama y llama.cpp no soportan directamente adaptadores PEFT sin fusion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la duracion del audio (ventana estandar de 30 s por segmento en Whisper).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | CER (NICT-Tib1 test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `billingsmoore/...-whisper-small-lora-r16-frac100` | ~244 M (base) + LoRA r16 | 30 s (Whisper small) | 0,1006 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| `openai/whisper-small` (base, sin ajuste tibetano) | ~244 M | 30 s | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros checkpoints de la coleccion Tibetan ASR de billingsmoore (Amdo, Kham, Lhasa, Shigatse) | ~244 M (base) + LoRA | 30 s | No disponible en la informacion | Apache 2.0 | Hugging Face (coleccion) |
| Whisper Large v3 (multilingue, sin ajuste tibetano especifico) | ~1.550 M | 30 s | No disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa directa con otros modelos tibetanos no esta disponible en la informacion proporcionada; el estudio de referencia (arXiv:2610.27002) contiene la rejilla completa de ablaciones de rango y datos.

## Limitaciones y advertencias

- Checkpoint de investigacion, no de produccion: el propio autor advierte que fue entrenado para un estudio de evaluacion y benchmarking, no para ser el mejor modelo tibetano disponible.
- Sesgo dialectal: entrenado solo con tibetano de Lhasa; el rendimiento sera peor en hablantes de otros dialectos (Amdo, Kham, Shigatse) o en condiciones de grabacion distintas.
- Riesgo de alucinacion y errores de transcripcion: el CER de 0,1006 y el SER de 0,1489 implican errores notables; en dominios fuera del corpus de entrenamiento se esperan tasas mayores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el adaptador heredan las condiciones de `openai/whisper-small`; el dataset NICT-Tib1 tiene licencia CC BY 4.0 y requiere atribucion.
- Dependencia del modelo base: el repositorio solo contiene el adaptador LoRA, no el modelo fusionado ni el processor; es necesario cargar `openai/whisper-small` para usarlo.
- Sin verificacion independiente: las metricas del model-index estan marcadas como `verified: false`.
- Contexto de audio limitado a la ventana estandar de Whisper small (30 s por segmento); audios mas largos requieren segmentacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r16-frac100
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset NICT-Tib1 (repackaged): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Dataset original OpenSLR SLR158: https://www.openslr.org/158/
- Coleccion Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- Articulo IEEE Access (doi): https://doi.org/10.1109/ACCESS.2026.3709206
- Articulo NICT-Tib1 (O-COCOSDA 2022, doi): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
