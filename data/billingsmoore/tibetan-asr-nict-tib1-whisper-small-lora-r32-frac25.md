# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r32-frac25

## Resumen

`tibetan-asr-nict-tib1-whisper-small-lora-r32-frac25` es un adaptador LoRA de rango 32 sobre `openai/whisper-small`, desarrollado por Jacob Moore (usuario `billingsmoore`) para reconocimiento automatico del habla (ASR) en tibetano de Lhasa (dialecto u-tsang). El adaptador se entreno sobre un subconjunto del 25 % del corpus NICT-Tib1, un corpus publico de habla tibetana de Lhasa distribuido en OpenSLR SLR158, con una ventana de contexto de audio estandar de Whisper Small (hasta 30 segundos por segmento) y una arquitectura encoder-decoder transformer.

El modelo forma parte de un estudio de evaluacion y benchmarking sobre ASR tibetano publicado como preprint (arXiv:2610.27002) y articulo en IEEE Access, centrado en metricas mas alla del caracter (SER, BoTok-SWER, BERT-SWER, PER) y en una ablacion de rango LoRA frente a fraccion de datos. No es un modelo de produccion: es un checkpoint de investigacion liberado para reproducibilidad, con un CER de 0,1301 y un SER de 0,2065 en el conjunto de test de NICT-Tib1 (1.547 enunciados).

Su relevancia radica en que el tibetano es un idioma de bajos recursos con escasez de modelos ASR publicos, y este adaptador ofrece una linea base reproducible y ligera (0,1 GB de repositorio) que se puede cargar sobre Whisper Small con PEFT sin necesidad de reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (encoder-decoder transformer) con adaptador LoRA (rank 32, alpha 64) |
| Parametros totales | No disponible (adaptador LoRA sobre Whisper Small; el modelo base tiene ~244 M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; Whisper Small procesa ventanas de audio de hasta 30 segundos y genera hasta 444 tokens nuevos en la evaluacion |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Tibetano (codigo `bo`), dialecto de Lhasa (u-tsang) |
| Licencia | Apache 2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | safetensors (adaptador PEFT LoRA; requiere cargar el modelo base `openai/whisper-small` por separado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre `openai/whisper-small`, un transformer encoder-decoder disenado para transcripcion de audio. El adaptador se entreno sobre un 25 % del subconjunto de entrenamiento de NICT-Tib1 (tibetano de Lhasa), con una tasa de aprendizaje de 1e-3 seleccionada sobre dos hablantes de validacion, y un presupuesto fijo de 4,24 epocas independientemente de la fraccion de datos. Se publica con los pesos finales, sin seleccion de checkpoint.

El entrenamiento forma parte de una ablacion de rango LoRA frente a tamano de datos dentro del estudio de Moore y Li (arXiv:2610.27002), que compara el ajuste fino con LoRA de distintos rangos y fracciones de datos frente a ajuste fino completo en cinco subconjuntos de corpus (Amdo, Kham, Lhasa y Shigatse). No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; la evaluacion se realizo con decodificacion greedy y un maximo de 444 tokens nuevos.

## Capacidades

- Transcripcion de voz a texto en tibetano de Lhasa (dialecto u-tsang) a partir de audio.
- Reconocimiento automatico del habla con el pipeline `automatic-speech-recognition` de Hugging Face.
- Carga como adaptador PEFT sobre `openai/whisper-small` mediante `PeftModel`.
- Compatible con el procesador y tokenizador originales de Whisper Small (no modificados por el ajuste fino).
- Evaluacion multigranular: el autor reporta CER, SER, BoTok-SWER, BERT-SWER y PER, lo que permite analisis a nivel de caracter, silaba y palabra segmentada.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, vision, audio adicional o modo de pensamiento; es un modelo exclusivamente ASR.

## Casos de uso

- Investigacion y reproduccion de resultados: cargar el adaptador sobre Whisper Small para verificar los valores de CER (0,1301) y SER (0,2065) reportados en el conjunto de test de NICT-Tib1, tal como propone el autor.
- Linea base para experimentos de ASR en bajos recursos: usar este checkpoint como punto de partida para comparar nuevas tecnicas de ajuste fino (LoRA de mayor rango, ajuste completo, destilacion) en tibetano.
- Transcripcion de corpus de habla tibetana de Lhasa: procesar grabaciones de hablantes del dialecto u-tsang para generar transcripciones preliminares que luego se revisan manualmente.
- Estudio de metricas mas alla del caracter: emplear el modelo para calcular SER, BoTok-SWER, BERT-SWER y PER en nuevos conjuntos de datos y comparar con la literatura.
- Prototipado de aplicaciones de dictado o subtitulado en tibetano: integrar el adaptador en un pipeline de Whisper para experimentar con transcripcion en entornos de investigacion, asumiendo errores adicionales fuera del dominio de entrenamiento.
- Analisis dialectal comparativo: combinar este adaptador (Lhasa) con los otros checkpoints de la coleccion Tibetan ASR del autor para estudiar diferencias de rendimiento entre dialectos (Amdo, Kham, Shigatse).
- Evaluacion de robustez: medir la degradacion del modelo en hablantes, condiciones de grabacion o dialectos distintos a los del conjunto de test original.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de NICT-Tib1 (1.547 enunciados, micro-promediados, decodificacion greedy con maximo 444 tokens nuevos). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| CER | 0,1301 |
| SER | 0,2065 |
| BoTok-SWER | 0,2579 |
| BERT-SWER | 0,3985 |
| PER (Phonological Error Rate) | 0,1136 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la model card; el articulo asociado (arXiv:2610.27002) contiene la rejilla completa de ablaciones, pero sus cifras no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre Whisper Small (~244 M de parametros en el modelo base), la huella es la del modelo base mas el adaptador (repo de 0,1 GB), por lo que cabe en GPU de consumo.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, es viable en GPU consumer (por ejemplo, RTX 3060, RTX 4090) y en GPU de datacenter (A100, H100) sin requisitos especiales.
- Cabe en GPU consumer: si, al ser un adaptador sobre Whisper Small.
- Opciones de despliegue: carga mediante `peft` y `transformers` (`PeftModel.from_pretrained` sobre `WhisperForConditionalGeneration`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de modelos comparables (otros adaptadores tibetanos, Whisper Small sin ajustar u otros sistemas ASR en tibetano) mas alla de la referencia al resultado "Standard" de Whisper Small en el articulo base. La coleccion Tibetan ASR del autor incluye otros checkpoints (Amdo, Kham, Lhasa, Shigatse) que podrian servir de comparacion, pero sus metricas no se detallan aqui.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-asr-nict-tib1-whisper-small-lora-r32-frac25 | Adaptador LoRA sobre Whisper Small (~244 M base) | Audio hasta 30 s (estandar Whisper) | CER 0,1301; SER 0,2065 en NICT-Tib1 test | Apache 2.0 | Hugging Face (17 descargas) |
| Otros checkpoints de la coleccion Tibetan ASR | No disponible | No disponible | No disponible | No disponible | Coleccion en Hugging Face |
| Whisper Small sin ajustar (openai/whisper-small) | ~244 M | Audio hasta 30 s | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Checkpoint de investigacion, no modelo de produccion: el propio autor advierte que se entreno para un estudio de evaluacion y benchmarking, no para ser el mejor modelo disponible.
- Rendimiento limitado a Lhasa/u-tsang: se esperan mas errores en otros hablantes, dialectos (Amdo, Kham, Shigatse) o condiciones de grabacion distintas a las del conjunto de test.
- Datos de entrenamiento reducidos: solo el 25 % del subconjunto de entrenamiento de NICT-Tib1, con un presupuesto fijo de 4,24 epocas y sin seleccion de checkpoint.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos Whisper, especialmente en audio ruidoso o fuera de dominio; no se cuantifica en la informacion disponible.
- Sesgos: no se documentan sesgos especificos, pero el corpus NICT-Tib1 esta limitado a hablantes de Lhasa, lo que puede introducir sesgo dialectal y de dominio.
- Licencia Apache 2.0 heredada de Whisper Small: permite uso comercial, pero el modelo se distribuye como adaptador y requiere cargar el modelo base por separado (con su propia licencia).
- Requiere cargar el procesador y el modelo base `openai/whisper-small`; el repositorio no incluye modelo fusionado ni procesador.
- Los resultados de benchmarks no estan verificados de forma independiente (`verified: false` en el model-index).
- No se dispone de informacion sobre cuantizacion, latencia ni throughput para planificacion de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r32-frac25
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset NICT-Tib1 (repackaging): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Corpus original NICT-Tib1 en OpenSLR: https://www.openslr.org/158/
- Coleccion Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- DOI del preprint: https://doi.org/10.48550/arXiv.2610.27002
- Articulo IEEE Access: doi 10.1109/ACCESS.2026.3709206
- Paper NICT-Tib1 (O-COCOSDA 2022): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
