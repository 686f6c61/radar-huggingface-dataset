# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r16-frac50

## Resumen

`tibetan-asr-nict-tib1-whisper-small-lora-r16-frac50` es un adaptador LoRA de rango 16 sobre el modelo base `openai/whisper-small`, entrenado por Jacob Moore (billingsmoore) para transcripción automática de voz (ASR) en tibetano de Lhasa (བོད་སྐད). El adaptador se ha ajustado sobre el 50 % de los datos de entrenamiento del corpus NICT-Tib1, un conjunto público de habla tibetana de 1.547 enunciados de test, con el objetivo de servir como checkpoint de investigación reproducible dentro de un estudio de ablación sobre rango de LoRA y tamaño de datos.

El modelo resuelve la transcripción de audio tibetano a texto en un escenario de bajos recursos, donde los modelos multilingües generalistas tienen un rendimiento muy pobre. Es relevante ahora porque aparece junto a un preprint (arXiv:2610.27002) y a un artículo en IEEE Access que introducen métricas de evaluación más allá del error de carácter, como el Segmented Word Error Rate (SWER) calculado sobre tokens segmentados (BoTok-SWER) y el error fonológico (PER).

Se trata de un checkpoint de investigación, no de un modelo de producción: el autor indica explícitamente que debe evaluarse en datos propios antes de usar en producción. El repositorio pesa 0,1 GB y contiene únicamente los pesos del adaptador PEFT, no un modelo fusionado ni un procesador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) con adaptador PEFT LoRA insertado; rango 16, alpha 32 |
| Parametros totales | No disponible (modelo base Whisper Small; el adaptador LoRA es de rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio estándar de Whisper Small; no especificada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `bo` (tibetano), concretamente tibetano de Lhasa / U-Tsang |
| Licencia | Apache 2.0 (heredada del modelo base `openai/whisper-small`) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft (requiere `transformers` y `peft`) |
| Modelo base | `openai/whisper-small` |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 sobre `openai/whisper-small`, un transformer encoder-decoder de ASR. El adaptador se ha entrenado sobre el 50 % de una submuestra de NICT-Tib1 (tibetano de Lhasa), con una tasa de aprendizaje de 1e-3 elegida sobre dos hablantes de retención del conjunto de entrenamiento, y con un presupuesto de épocas fijado en 4,24 épocas independientemente de la fracción de datos. Se publica con los pesos finales, sin selección de checkpoint.

El adaptador forma parte de la rejilla de ablación rango-por-datos del estudio, que compara rango de LoRA y tamaño del conjunto de entrenamiento frente a ajuste completo. La evaluación del modelo se realiza con decodificación greedy y un máximo de 444 tokens nuevos. La model card no detalla la composición del dataset de entrenamiento más allá de indicar que procede de NICT-Tib1, ni menciona el uso de RLHF o DPO (es un modelo de ASR, no de generación de texto instructivo).

## Capacidades

- Reconocimiento automático de voz (speech-to-text) en tibetano de Lhasa.
- Transcripción de audio con decodificación greedy y un límite de 444 tokens nuevos por salida.
- Carga como adaptador PEFT sobre `openai/whisper-small` mediante `PeftModel.from_pretrained`.
- Soporte de evaluación con múltiples métricas: CER, SER, BoTok-SWER (SWER segmentado), BERT-SWER y PER.
- Capacidad multilingüe limitada al tag `bo`; no se documentan otros idiomas.
- No se documenta soporte de tool calling, agentes, visión, audio-texto más allá de transcripción ni modo de razonamiento.

## Casos de uso

- Transcripción de audio de Lhasa Tibetan en investigación lingüística: permite obtener transcripciones anotadas en un corpus de habla tibetana para análisis morfológico o fonético, aprovechando que el adaptador se ha entrenado específicamente sobre NICT-Tib1.
- Evaluación de ASR de bajos recursos: sirve como baseline reproducible para comparar métricas granulares (CER, SER, BoTok-SWER, BERT-SWER, PER) frente a otros adaptadores de la colección Tibetan ASR.
- Reproducción de experimentos de ablación de LoRA: el checkpoint está publicado para verificar los resultados del rango-por-datos del estudio (rango 16, 50 % de datos), lo que permite replicar y contrastar con otras configuraciones.
- Prototipado de aplicaciones de subtitulado en tibetano: integrado en un pipeline de `peech-translation` o de transcripción con `WhisperProcessor`, puede generar texto tibetano a partir de audio para revisión humana.
- Archivado y búsqueda de grabaciones orales: úsalo para transcribir grabaciones de campo en tibetano de Lhasa y alimentar un buscador o índice de texto, siempre con revisión humana por tratarse de un checkpoint de investigación.
- Construcción de datos sintéticos para fine-tuning posterior: las transcripciones generadas pueden filtrarse y usarse como datos débiles en una etapa posterior de entrenamiento de un ASR tibetano, con control de calidad manual.

## Benchmarks y rendimiento

Resultados declarados en el `model-index` de la model card, evaluados sobre el conjunto de test original de NICT-Tib1 (1.547 enunciados, micro-promediado, decodificación greedy, máximo 444 tokens nuevos):

| Metrica | Valor |
|---|---|
| CER | 0,1132 |
| SER | 0,1750 |
| BoTok-SWER (Segmented WER) | 0,2132 |
| BERT-SWER | 0,3576 |
| PER (Phonological Error Rate) | 0,1006 |

Nota: el `model-index` publicado no marca estas métricas como verificadas (`verified: false`). No se han publicado en la información disponible más resultados comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha. Al tratarse de un adaptador LoRA sobre `openai/whisper-small` (arquitectura Whisper Small), la inferencia requiere cargar el modelo base y el adaptador, con un consumo significativamente menor que un Whisper de mayor tamaño.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base (Whisper Small) cabe razonablemente en GPUs consumer, aunque no se especula sobre modelos concretos en la ficha.
- Opciones de despliegue: carga mediante `peft` + `transformers` (`PeftModel.from_pretrained` sobre `WhisperForConditionalGeneration.from_pretrained("openai/whisper-small")`); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El autor referencia otros checkpoints de la colección [Tibetan ASR](https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2), pero sin cifras de comparación en la ficha.

## Limitaciones y advertencias

- Es un checkpoint de investigación y no un modelo de producción; el autor lo indica explícitamente. Debe evaluarse en datos propios antes de cualquier uso en producción.
- El rendimiento cae previsiblemente en hablantes, dialectos o condiciones de grabación distintos de los del test de NICT-Tib1, según advierte la propia model card.
- El modelo se limita al tag `bo` (tibetano), y dentro de este al tibetano de Lhasa / U-Tsang.
- No se documentan sesgos conocidos, pero al estar entrenado sobre una única fuente (NICT-Tib1) y sobre el 50 % de los datos, carece de diversidad de dominio y de hablante comparable a un modelo de propósito general.
- El riesgo de alucinación no está cuantificado en la ficha; como cualquier modelo de ASR generativo, puede producir transcripciones plausibles pero incorrectas.
- Licencia Apache 2.0 (heredada de `openai/whisper-small`); el dataset NICT-Tib1 está bajo CC BY 4.0, por lo que su uso requiere atribución.
- El repositorio contiene únicamente el adaptador PEFT: no incluye el modelo fusionado ni el procesador, y es necesario cargar `WhisperProcessor` y el modelo base por separado.
- La evaluación se ha realizado con decodificación greedy y un máximo de 444 tokens nuevos; otros ajustes de decodificación pueden alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r16-frac50
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset NICT-Tib1 (reempaquetado): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Dataset original NICT-Tib1 en OpenSLR: https://www.openslr.org/158/
- Colección Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- Artículo IEEE Access (doi:10.1109/ACCESS.2026.3709206): https://doi.org/10.1109/ACCESS.2026.3709206
- Paper NICT-Tib1 (doi:10.1109/O-COCOSDA202257103.2022.9997917): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
