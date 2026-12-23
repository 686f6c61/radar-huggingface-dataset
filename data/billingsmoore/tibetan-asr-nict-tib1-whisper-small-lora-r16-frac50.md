# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r16-frac50

## Resumen

El modelo `billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r16-frac50` es un adaptador LoRA de rango 16 entrenado sobre el modelo base `openai/whisper-small` para reconocimiento automático del habla (ASR) en tibetano de Lhasa (བོད་སྐད). Lo publica Jacob Moore (usuario `billingsmoore`) como checkpoint de investigación dentro de un estudio de evaluación y benchmarking sobre ASR tibetano, no como un modelo listo para producción.

El adaptador se ha entrenado sobre el 50 % de los datos de entrenamiento del corpus NICT-Tib1, un corpus público de habla tibetana de Lhasa distribuido en OpenSLR (SLR158) bajo licencia CC BY 4.0. Con solo 0,1 GB de tamaño de repositorio, el adaptador se carga junto al modelo base mediante PEFT y permite transcribir audio tibetano con una tasa de error de caracteres (CER) de 0,1132 y una tasa de error de sílabas (SER) de 0,1750 sobre el conjunto de test oficial de 1.547 enunciados.

Su relevancia actual radica en que el tibetano es un idioma de bajos recursos con escasa cobertura en sistemas ASR comerciales, y este tipo de checkpoints reproducibles —acompañados de métricas granulares como BoTok-SWER, BERT-SWER y PER— sirven de base metodológica para investigaciones posteriores y para desarrolladores que quieran partir de un punto de referencia evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) con adaptador LoRA (rango 16, alpha 32) sobre el modelo base |
| Parametros totales | No disponible (adaptador LoRA; el modelo base `openai/whisper-small` tiene 244 M de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana estándar de Whisper); no disponible el límite exacto en tokens de salida |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors en precisión de entrenamiento; la cuantización depende del modelo base) |
| Idiomas soportados | Tibetano (código ISO `bo`), variedad Lhasa / Ü-Tsang |
| Licencia | Apache 2.0 (heredada del modelo base `openai/whisper-small`) |
| Formato de pesos | Safetensors (adaptador PEFT LoRA; requiere cargar el modelo base por separado) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder de 244 millones de parámetros especializado en reconocimiento y traducción de voz. Sobre él se ha aplicado un adaptador LoRA de rango 16 y alpha 32, que congela los pesos originales y entrena únicamente las matrices de baja dimensión. El adaptador se ha entrenado con una tasa de aprendizaje de 1e-3 (seleccionada sobre dos hablantes de validación de NICT-Tib1) y un presupuesto fijo de 4,24 épocas independientemente de la fracción de datos utilizada.

El entrenamiento se ha realizado sobre el 50 % de los datos de entrenamiento del corpus NICT-Tib1 (tibetano de Lhasa), como parte de un barrido de ablación de rango LoRA frente a tamaño de datos frente a fine-tuning completo. Se publican los pesos finales sin selección de checkpoint. La decodificación utilizada en evaluación es greedy, con un máximo de 444 tokens nuevos por ventana de audio. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Transcripción de voz a texto en tibetano de Lhasa (Ü-Tsang) con salida en caracteres tibetanos.
- Reconocimiento de habla en ventanas de hasta 30 segundos por segmento de audio.
- Evaluación con métricas granulares de error: CER, SER, BoTok-SWER (WER segmentado por sílabas), BERT-SWER y PER (tasa de error fonológica).
- Integración con el ecosistema Hugging Face `transformers` y `peft` mediante `WhisperProcessor` y `WhisperForConditionalGeneration`.
- No incluye tool calling, function calling, capacidades de agente, razonamiento multi-paso ni modalidades adicionales (visión, audio de entrada distinto al ASR estándar de Whisper).

## Casos de uso

- Investigación en ASR de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudios comparativos de adaptación LoRA, ablaciones de rango y tamaño de datos en tibetano, dado que se publica con métricas y configuración detalladas.
- Benchmarking de métricas segmentadas: permite reproducir y comparar resultados de BoTok-SWER, BERT-SWER y PER frente a otras variantes del mismo corpus NICT-Tib1, algo útil para investigaciones sobre métricas más allá del CER.
- Transcripción de corpus lingüísticos tibetanos: para digitalizar grabaciones de hablantes de Lhasa en condiciones controladas, con la advertencia de que el error aumenta con hablantes y condiciones distintas a las del test.
- Prototipado de aplicaciones de accesibilidad para hablantes de tibetano: base inicial para experimentar con subtitulado o dictado en tibetano antes de invertir en un modelo afinado con datos propios.
- Fine-tuning incremental sobre datos propios: al ser un adaptador LoRA ligero (0,1 GB), se puede continuar el entrenamiento sobre un corpus específico del usuario sin tocar los pesos del modelo base.
- Evaluación comparativa de dialectos: el checkpoint forma parte de una colección que cubre Amdo, Kham, Lhasa y Shigatse, por lo que puede usarse como referencia para medir el impacto del dialecto en el rendimiento del ASR.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test NICT-Tib1 (1.547 enunciados, micro-promediados, decodificación greedy con máximo 444 tokens nuevos). Las métricas no están verificadas de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| CER | 0,1132 |
| SER | 0,1750 |
| BoTok-SWER (Segmented WER) | 0,2132 |
| BERT-SWER | 0,3486 |
| PER (Phonological Error Rate) | 0,1006 |

No se han publicado en la información disponible resultados comparativos con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA pesa aproximadamente 0,1 GB; el modelo base `openai/whisper-small` (244 M de parámetros) ocupa en torno a 1 GB en FP16 y menos de 1 GB en cuantización de 8 bits. El total en inferencia se sitúa típicamente entre 1 y 2 GB de VRAM en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU con latencia mayor. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo.
- Opciones de despliegue: `transformers` + `peft` (flujo oficial documentado en la model card); también es posible fusionar el adaptador con el modelo base y exportar a otros formatos, aunque la información disponible no documenta pipelines específicos como vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables en el mismo conjunto de test. Como referencia estructural, se puede situar frente a otros checkpoints de la misma colección del autor (variantes de rango LoRA y fracción de datos, así como variantes para Amdo, Kham y Shigatse), pero no se han facilitado sus métricas en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento en NICT-Tib1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA r16, 50 % datos) | Base 244 M + adaptador LoRA | 30 s audio | CER 0,1132 / SER 0,1750 | Apache 2.0 | Hugging Face |
| Otras variantes de la colección Tibetan ASR | No disponible | No disponible | No disponible | Apache 2.0 (heredada) | Hugging Face (colección del autor) |
| Whisper Small base (`openai/whisper-small`) | 244 M | 30 s audio | No disponible en esta ficha | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Checkpoint de investigación, no de producción: el propio autor advierte explícitamente que no es el mejor modelo tibetano disponible y que se publica para reproducir y verificar los resultados del estudio.
- Sesgo de dominio y hablantes: entrenado y evaluado sobre NICT-Tib1 (tibetano de Lhasa); se espera un aumento del error con otros hablantes, dialectos (Amdo, Kham, Shigatse) o condiciones de grabación distintas.
- Riesgo de alucinación en ASR: como todo modelo Whisper, puede generar transcripciones plausibles pero incorrectas en segmentos con ruido, silencios o audio fuera de dominio.
- Requiere el modelo base: el repositorio contiene solo el adaptador LoRA, no un modelo fusionado ni el procesador; es obligatorio cargar `openai/whisper-small` y `WhisperProcessor` por separado.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero conviene revisar también las condiciones del corpus de entrenamiento (NICT-Tib1, CC BY 4.0) si se redistribuye el modelo o se documenta su procedencia.
- Métricas no verificadas de forma independiente (`verified: false` en el model-index).
- Sin soporte documentado para otras tareas de Whisper (traducción, detección de idioma) tras el ajuste; el adaptador está especializado en transcripción de tibetano.
- Cobertura limitada a un único idioma (`bo`) y a una única variedad dialectal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r16-frac50
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset NICT-Tib1 (reempaquetado): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Corpus original NICT-Tib1 en OpenSLR (SLR158): https://www.openslr.org/158/
- Colección Tibetan ASR del autor: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- Artículo IEEE Access (doi:10.1109/ACCESS.2026.3709206): https://doi.org/10.1109/ACCESS.2026.3709206
- Artículo NICT-Tib1 (O-COCOSDA 2022, doi:10.1109/O-COCOSDA202257103.2022.9997917): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
