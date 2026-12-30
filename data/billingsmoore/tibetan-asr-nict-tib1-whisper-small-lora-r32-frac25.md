# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r32-frac25

## Resumen

El modelo `billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r32-frac25` es un adaptador LoRA de rango 32 sobre `openai/whisper-small` para reconocimiento automático del habla (ASR) en tibetano de Lhasa (བོད་སྐད). Lo publica el investigador Jacob Moore (usuario `billingsmoore`) como parte de un estudio de evaluación sobre ASR tibetano, y no como un modelo listo para producción.

El adaptador se ha entrenado sobre el 25 % del subconjunto de entrenamiento del corpus NICT-Tib1 (dialecto de Lhasa), con el objetivo de medir el efecto de la combinación de rango LoRA y fracción de datos dentro de un análisis de ablación. Es un checkpoint de investigación: existe para verificar y reproducir los resultados del preprint arXiv:2610.27002 y de un artículo asociado en IEEE Access sobre evaluación con Segmented Word Error Rate.

Su relevancia radica en que el tibetano es un idioma de bajos recursos con muy pocos recursos públicos de ASR; el modelo ofrece una línea base reproducible con métricas detalladas (CER, SER, BoTok-SWER, BERT-SWER y PER) y un punto de partida para investigaciones posteriores, siempre validándolo antes sobre datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 32, alpha 64) sobre un transformer encoder-decoder Whisper Small |
| Parametros totales | No disponible (el adaptador LoRA se publica como pesos PEFT; el repo ocupa aproximadamente 0,1 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (Whisper Small procesa ventanas de audio de 30 s, pero la model card no declara una longitud de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tibetano (código `bo`) |
| Licencia | Apache 2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | Safetensors (adaptador PEFT LoRA; no es un modelo fusionado ni incluye processor) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT LoRA incremental sobre el modelo base `openai/whisper-small`. Whisper Small es un transformer encoder-decoder de reconocimiento de voz entrenado por OpenAI sobre gran cantidad de audio multilingüe; el adaptador añade matrices de bajo rango (rank 32, alpha 64) sobre las proyecciones correspondientes, con un learning rate de 1e-3 seleccionado sobre dos hablantes de entrenamiento de NICT-Tib1 mantenidos fuera.

El entrenamiento se hizo sobre el 25 % del subconjunto de entrenamiento de NICT-Tib1 con un presupuesto fijo de 4,24 épocas, independiente de la fracción de datos. Es uno de los puntos de la ablación rango-LoRA por fracción de datos del estudio, comparado contra fine-tuning completo. No se aplicó selección de checkpoint: se publican los pesos finales. El corpus NICT-Tib1 es audio de habla tibetana de Lhasa distribuido en OpenSLR SLR158 y reempaquetado como `billingsmoore/nict-tib1` (CC BY 4.0).

## Capacidades

- Transcripción automática de voz (ASR) de audio tibetano de Lhasa a texto en tibetano (bo).
- Evaluación multigranular del error: la model card reporta CER, SER (syllable error rate), BoTok-SWER, BERT-SWER y PER (phonological error rate).
- Funciona como adaptador PEFT cargado sobre el modelo base, sin requerir un modelo fusionado.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio aparte de ASR ni modo de razonamiento.
- Soporte multilingüe limitado al tibetano (se hereda el comportamiento multilingüe del base Whisper Small, pero el adaptador está entrenado solo para tibetano de Lhasa).

## Casos de uso

- Reproducción y verificación de resultados del estudio de evaluación sobre ASR tibetano: el checkpoint existe para que terceros reproduzcan las métricas reportadas (CER 0,1301; SER 0,2065; BoTok-SWER 0,2579) sobre el conjunto de test de NICT-Tib1.
- Línea base en investigaciones de ASR de bajos recursos: sirve como referencia comparativa al evaluar otras técnicas (fine-tuning completo, adaptadores de otro rango, datos adicionales) en un mismo corpus y bajo métricas definidas.
- Prototipado de transcripción de audio tibetano en entornos de investigación: para pilotos internos de transcripción de grabaciones de Lhasa, sabiendo que hay que validar con datos propios antes de dar por buenos los resultados.
- Estudio del efecto del rango LoRA y la fracción de datos: útil para investigadores que quieren comparar cómo varía la calidad de transcripción al cambiar rank y tamaño de entrenamiento sin partir de cero.
- Evaluación de métricas más allá del CER/SER: al reportar BoTok-SWER, BERT-SWER y PER, el modelo permite comparar métricas a nivel de token/sílaba/fonema en un mismo modelo.
- Educación y recursos para idiomas minoritarios: como ejemplo reproducible de aplicación de LoRA sobre Whisper para una lengua de bajos recursos, con paper y código accesibles.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verificado: no`) sobre test split de NICT-Tib1 (1.547 enunciados), micro-promediados, decodificación greedy con máximo de 444 tokens nuevos:

| Conjunto de evaluación | Metrica | Valor |
|---|---|---|
| NICT-Tib1 (Lhasa Tibetan), test | CER | 0,1301 |
| NICT-Tib1 (Lhasa Tibetan), test | SER | 0,2065 |
| NICT-Tib1 (Lhasa Tibetan), test | BoTok-SWER (Segmented WER) | 0,2579 |
| NICT-Tib1 (Lhasa Tibetan), test | BERT-SWER | 0,4075 |
| NICT-Tib1 (Lhasa Tibetan), test | PER (Phonological Error Rate) | 0,1136 |

No se han publicado en la información disponible resultados de benchmarks frente a otros modelos comparables (como MMLU o HumanEval, que no aplican a un modelo de ASR). Para comparar con otros checkpoints tibetanos, consultar la colección Tibetan ASR del autor.

## Requisitos de hardware

- El adaptador LoRA es de tamaño reducido (repo de ~0,1 GB) y se carga encima de `openai/whisper-small` (~244 M de parámetros), por lo que el requisito real de memoria es el del modelo base más el adaptador.
- VRAM estimada: no disponible explícitamente en la información; el modelo base Whisper Small en fp32 ronda ~1 GB de pesos. Para la mayoría de GPUs consumer modernas es holgado; en CPU es posible pero lento.
- GPUs recomendadas: no hay recomendaciones publicadas; por el tamaño del modelo base, cabrá en RTX 3060, RTX 4090, A100, H100 y similares, con margen de sobra.
- Opciones de despliegue: por la naturaleza PEFT, la vía documentada es `transformers` + `peft` (`PeftModel.from_pretrained` sobre `WhisperForConditionalGeneration`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama, TGI ni herramientas de cuantización en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Whisper Small + LoRA r32, 25 % datos) | Adaptador sobre ~244 M (base Whisper Small) | No disponible | CER 0,1301; SER 0,2065 en NICT-Tib1 test | Apache 2.0 | Hugging Face, parte de la colección Tibetan ASR |
| `openai/whisper-small` (base) | ~244 M | No disponible | Resultado "Standard" en el paper original (valores no incluidos aquí) | Apache 2.0 | Hugging Face |
| Otros checkpoints de la colección Tibetan ASR de `billingsmoore` | Varios (algunos con fine-tuning completo, otros LoRA) | No disponible | Reportados en los papers asociados | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de valores numéricos comparativos de otros modelos. Se recomienda consultar la colección Tibetan ASR del autor para la comparativa completa de ablaciones (rango LoRA, fracción de datos, fine-tuning completo, dialectos Amdo, Kham, Lhasa y Shigatse).

## Limitaciones y advertencias

- Checkpoint de investigación, no de producción: no está entrenado para ser el mejor modelo de ASR tibetano, sino para verificar y reproducir un estudio. Debe evaluarse sobre datos propios antes de usarlo.
- Rendimiento específico de dialecto: entrenado solo con habla de Lhasa (U-Tsang). Es previsible más error en otros hablantes, dialectos (Amdo, Kham, Shigatse) o condiciones de grabación diferentes.
- Sin selección de checkpoint: se publican los pesos finales; no se garantiza el mejor estado intermedio.
- Riesgo de alucinación del modelo base: Whisper puede generar texto plausible que no corresponde al audio, especialmente en segmentos ruidosos o silenciosos; conviene auditar salidas.
- Sesgos: hereda sesgos de Whisper Small y del corpus NICT-Tib1; el dataset es de un dominio controlado de hablantes de Lhasa.
- Licencia: Apache 2.0 para el adaptador (heredada del base), pero los datos de entrenamiento NICT-Tib1 están bajo CC BY 4.0, con obligación de atribución. Verificar términos de uso antes de fines comerciales.
- Repositorio sin processor: al ser PEFT, no incluye feature extractor ni tokenizer; hay que cargarlos desde `openai/whisper-small` con `language="bo"` y `task="transcribe"`.
- No hay compatibilidad documentada con cuantización, GGUF ni despliegue en motores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r32-frac25
- Dataset NICT-Tib1 repaquetado: https://huggingface.co/datasets/billingsmoore/nict-tib1
- Corpus NICT-Tib1 en OpenSLR SLR158: https://www.openslr.org/158/
- Colección Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- DOI del preprint: https://doi.org/10.48550/arXiv.2610.27002
- Paper IEEE Access: https://doi.org/10.1109/ACCESS.2026.3709206
- Paper original de NICT-Tib1: https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
- Modelo base: https://huggingface.co/openai/whisper-small
