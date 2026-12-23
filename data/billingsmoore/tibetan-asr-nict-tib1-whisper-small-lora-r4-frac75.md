# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r4-frac75

## Resumen

El modelo `billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r4-frac75` es un adaptador LoRA de rango 4 sobre `openai/whisper-small` para reconocimiento automático del habla (ASR) en tibetano de Lhasa (བོད་སྐད). Lo publica Jacob Moore (usuario `billingsmoore`) como parte de un estudio de evaluación y benchmarking sobre ASR tibetano, y se entrena sobre el 75 % de los datos de entrenamiento del corpus NICT-Tib1 (tibetano de Lhasa).

Es un checkpoint de investigación, no un modelo de producción: el autor lo publica para que los resultados del estudio sean verificables y reproducibles, no para ser el mejor modelo disponible de ASR tibetano. Sobre el conjunto de test original de NICT-Tib1 (1.547 enunciados) obtiene un CER de 0,1225, un SER de 0,1921 y un BoTok-SWER de 0,2370.

Su relevancia radica en que el tibetano es un idioma de bajos recursos y en que este adaptador forma parte de una ablación sistemática de rango LoRA frente a fracción de datos, con métricas a nivel de carácter, sílaba y fonológica, lo que permite reproducir y comparar regímenes de adaptación sobre Whisper Small.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder para ASR) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA de rango 4, alpha 8, sobre `openai/whisper-small`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventana de audio de Whisper Small; no especificada en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tibetano (`bo`), variante de Lhasa |
| Licencia | Apache 2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | Safetensors (adaptador PEFT LoRA; requiere cargar el modelo base `openai/whisper-small`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 4 y alpha 8 acoplado a `openai/whisper-small`, un transformer encoder-decoder de ASR. El adaptador se entrena sobre una submuestra del 75 % de NICT-Tib1 (tibetano de Lhasa) con tasa de aprendizaje 1e-3, elegida sobre dos hablantes de entrenamiento reservados de NICT-Tib1, y un presupuesto fijo de 4,24 épocas independientemente de la fracción de datos. Se publica con los pesos finales, sin selección de checkpoint.

Forma parte de una ablación de rango LoRA frente a tamaño de datos que compara distintos rangos y fracciones de entrenamiento con ajuste completo. El estudio asociado (arXiv:2610.27002) extiende la evaluación a cinco subconjuntos de corpus (Amdo, Kham, Lhasa y Shigatse) y publica todos los checkpoints en una colección de ASR tibetano. La evaluación usa decodificación greedy con un máximo de 444 tokens nuevos y métricas agregadas por micro-promedio.

## Capacidades

- Transcripción de voz a texto en tibetano de Lhasa (variante Ü-Tsang).
- Reconocimiento de habla de bajos recursos mediante adaptación LoRA sobre Whisper Small.
- Evaluación con métricas a nivel de carácter (CER), sílaba (SER), palabra segmentada tibetana (BoTok-SWER y BERT-SWER) y fonológica (PER).
- Soporte de decodificación greedy con límite de 444 tokens nuevos.
- No dispone de tool calling, capacidades de agente, visión, audio de salida ni modo de razonamiento.
- Capacidad multilingüe limitada al tibetano (`bo`); el modelo base Whisper Small es multilingüe, pero el adaptador está especializado en tibetano de Lhasa.

## Casos de uso

- Investigación y reproducción de benchmarks: cargar el adaptador sobre `openai/whisper-small` y evaluarlo en el conjunto de test de NICT-Tib1 para verificar los valores publicados (CER 0,1225, SER 0,1921, BoTok-SWER 0,2370).
- Punto de partida para ajuste adicional: usar el adaptador como inicialización para experimentos de LoRA con mayor rango o más datos en ASR tibetano.
- Estudio de ablaciones de adaptación: comparar regímenes de rango LoRA y fracción de datos frente a ajuste completo dentro de la colección de checkpoints tibetanos del autor.
- Prototipado de transcripción de audio en tibetano de Lhasa en entornos de laboratorio, con evaluación previa sobre datos propios de hablantes y condiciones de grabación.
- Análisis de errores por granularidad: emplear las métricas CER, SER, BoTok-SWER, BERT-SWER y PER para estudiar dónde falla el reconocimiento en sílabas y fonemas.
- Generación de corpus etiquetados de forma asistida: transcribir audio tibetano para revisión humana posterior, siempre que se valide la tasa de error en el dominio objetivo.
- Evaluación comparativa de dialectos: integrar el adaptador en el marco de evaluación del preprint para contrastar Lhasa con Amdo, Kham y Shigatse.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test original de NICT-Tib1 (1.547 enunciados, micro-promedio, decodificación greedy con máximo de 444 tokens nuevos):

| Metrica | Valor |
|---|---|
| CER | 0,1225 |
| SER | 0,1921 |
| BoTok-SWER (Segmented WER) | 0,2370 |
| BERT-SWER | 0,3759 |
| PER (Phonological Error Rate) | 0,1079 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del tamaño de `openai/whisper-small` y de la precisión de carga.
- GPU recomendadas: no disponible; el modelo base Whisper Small es de tamaño reducido y puede ejecutarse en GPU de consumo, aunque la información no especifica modelos concretos.
- Compatibilidad con GPU de consumo: previsiblemente sí, al tratarse de un adaptador sobre Whisper Small, pero no se aportan datos de VRAM ni de latencia.
- Opciones de despliegue: carga mediante `transformers` y `peft` (`PeftModel.from_pretrained` sobre `WhisperForConditionalGeneration`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos alternativos de ASR tibetano. El autor indica que el adaptador forma parte de una colección de checkpoints tibetanos y de una ablación de rango LoRA frente a ajuste completo, pero los valores de los demás checkpoints no se incluyen en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un modelo de producción; el autor recomienda evaluarlo en datos propios antes de cualquier uso.
- Los resultados (CER 0,1225, SER 0,1921) corresponden al conjunto de test de NICT-Tib1; se esperan más errores con otros hablantes, dialectos o condiciones de grabación.
- Especializado en tibetano de Lhasa; no cubre Amdo, Kham ni Shigatse sin reentrenamiento o evaluación adicional.
- El repositorio contiene solo el adaptador PEFT LoRA, no un modelo fusionado ni el procesador; es obligatorio cargar el modelo base `openai/whisper-small` y su `WhisperProcessor`.
- Licencia Apache 2.0 heredada del modelo base; el corpus NICT-Tib1 se distribuye bajo CC BY 4.0, por lo que su atribución debe respetarse.
- No se dispone de datos sobre sesgos, cuantización, latencia ni requisitos de hardware.
- El modelo se publica con los pesos finales sin selección de checkpoint, lo que puede implicar variabilidad respecto a otros puntos del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r4-frac75
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset NICT-Tib1 (repackaged): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Corpus original NICT-Tib1 en OpenSLR SLR158: https://www.openslr.org/158/
- Colección Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- DOI del preprint: https://doi.org/10.48550/arXiv.2610.27002
- Artículo IEEE Access: https://doi.org/10.1109/ACCESS.2026.3709206
- Artículo NICT-Tib1 (O-COCOSDA 2022): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
