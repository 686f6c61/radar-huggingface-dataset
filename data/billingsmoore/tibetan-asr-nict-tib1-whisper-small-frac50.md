# billingsmoore/tibetan-asr-nict-tib1-whisper-small-frac50

## Resumen

`tibetan-asr-nict-tib1-whisper-small-frac50` es un checkpoint de reconocimiento automático del habla (ASR) para tibetano de Lhasa (བོད་སྐད), desarrollado por Jacob Moore (usuario `billingsmoore`) mediante un ajuste fino completo de `openai/whisper-small`. El modelo transcribe audio en tibetano a texto y se publica como artefacto de investigación para reproducir y verificar los resultados de un estudio de evaluación sobre ASR tibetano.

Se trata de un fine-tune de todos los parámetros (241.734.912 pesos) sobre el 50 % del conjunto de entrenamiento de NICT-Tib1, con una tasa de aprendizaje de 1,25e-5 y un presupuesto fijo de 4,24 épocas independientemente de la fracción de datos. Forma parte del brazo de ajuste completo de una ablación de rango LoRA frente a fracción de datos descrita en un preprint de 2026.

Su relevancia radica en que el tibetano es un idioma de bajos recursos con escasa cobertura en sistemas ASR comerciales, y este checkpoint aporta métricas reproducibles (CER, SER, BoTok-SWER, BERT-SWER y PER) sobre un conjunto de test de 1.547 enunciados, además de servir como punto de partida para trabajo posterior en dialectos tibetanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder de speech-to-text) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Tibetano (código `bo`), dialecto de Lhasa / U-Tsang |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `openai/whisper-small`, la arquitectura encoder-decoder de Whisper para reconocimiento automático del habla. Todos los parámetros se actualizaron sobre un subsample del 50 % de NICT-Tib1 (tibetano de Lhasa), con tasa de aprendizaje 1,25e-5 y 4,24 épocas fijas. Se publican los pesos finales sin selección de checkpoint.

El checkpoint no incluye procesador: el extractor de características y el tokenizador no cambian con el ajuste fino, por lo que deben cargarse desde `openai/whisper-small` con `language="bo"` y `task="transcribe"`. La evaluación se realizó con decodificación greedy y un máximo de 444 tokens nuevos sobre el conjunto de test original de 1.547 enunciados de NICT-Tib1, con métricas micro-promediadas. No se mencionan en la información disponible técnicas como RLHF, DPO ni decodificación especulativa.

## Capacidades

- Transcripción de voz a texto en tibetano de Lhasa (dialecto U-Tsang).
- Reconocimiento de habla en un idioma de bajos recursos con salida en escritura tibetana.
- Evaluación multigranular: el checkpoint está pensado para medirse con métricas a nivel de carácter (CER), sílaba (SER), palabra segmentada (BoTok-SWER, BERT-SWER) y fonológica (PER).
- Integración con la librería `transformers` mediante `WhisperProcessor` y `WhisperForConditionalGeneration`.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR, ni modo de razonamiento.

## Casos de uso

- Reproducción de investigación en ASR tibetano: sirve para verificar los resultados del preprint arXiv:2610.27002 y del artículo de IEEE Access sobre SWER segmentado, cargando el modelo con el procesador de `openai/whisper-small` y evaluando sobre el split de test de NICT-Tib1.
- Línea base para experimentos de ajuste fino: al ser un fine-tune completo sobre el 50 % de los datos, permite comparar contra variantes LoRA y contra fracciones de datos distintas dentro de la misma colección de checkpoints tibetanos.
- Transcripción exploratoria de grabaciones en tibetano de Lhasa: útil para prototipos de subtitulado o indexación de audio en este dialecto, siempre que se valide antes sobre datos propios.
- Análisis lingüístico y fonético asistido: las métricas PER y SER disponibles facilitan estudios comparativos de pronunciación y de variación dialectal.
- Evaluación de métricas ASR alternativas: el checkpoint permite probar métricas segmentadas (BoTok-SWER, BERT-SWER) frente a CER/SER clásicas en un idioma sin segmentación trivial.
- Docencia y formación en NLP de bajos recursos: ejemplo reproducible de pipeline completo de fine-tuning de Whisper sobre un corpus público (NICT-Tib1, CC BY 4.0).
- Punto de partida para adaptación a otros dialectos tibetanos (Amdo, Kham, Shigatse): el autor lo plantea explícitamente como base para trabajo posterior, no como sistema listo para producción.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de NICT-Tib1 (1.547 enunciados, tibetano de Lhasa), decodificación greedy con máximo de 444 tokens nuevos, métricas micro-promediadas:

| Metrica | Valor |
|---|---|
| CER | 0.1378 |
| SER | 0.2189 |
| BoTok-SWER (Segmented WER) | 0.2770 |
| BERT-SWER | 0.4187 |
| PER (Phonological Error Rate) | 0.1179 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en la model card; las métricas anteriores son las únicas cifras oficiales declaradas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 241,7 M de parámetros, en fp32 el peso ocupa aproximadamente 1 GB y en fp16 aproximadamente 0,5 GB, más overhead de activaciones y del encoder de audio.
- GPU recomendadas: no especificadas por el autor; por tamaño, el modelo es apto para GPU consumer (por ejemplo, RTX 3060, RTX 4090) y para GPU de datacenter (A100, H100) sin necesidad de ellas.
- Cabe en GPU consumer: sí, por el tamaño de pesos indicado; no se documenta una lista concreta de GPU validadas.
- Opciones de despliegue: `transformers` (librería declarada en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `billingsmoore/tibetan-asr-nict-tib1-whisper-small-frac50` | 241.734.912 | no disponible | CER 0.1378 / SER 0.2189 en NICT-Tib1 test | Apache 2.0 | Hugging Face |
| `openai/whisper-small` (modelo base) | 241.734.912 | no disponible | no disponible en la informacion proporcionada para tibetano | Apache 2.0 | Hugging Face |
| Otros checkpoints de la colección Tibetan ASR de `billingsmoore` | no disponible | no disponible | no disponible | no disponible | Hugging Face (colección enlazada) |

No se dispone en la información proporcionada de cifras de rendimiento de los modelos comparables sobre el mismo conjunto de test, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Checkpoint de investigación, no de producción: el propio autor advierte que no es el mejor modelo tibetano disponible y que se publica para verificar y reproducir el estudio.
- Rendimiento dependiente del dominio: las métricas (CER 0.1378, SER 0.2189) corresponden a NICT-Tib1; se esperan más errores con otros hablantes, dialectos o condiciones de grabación.
- Cobertura dialectal limitada: entrenado y evaluado en tibetano de Lhasa / U-Tsang; no cubre Amdo, Kham ni Shigatse salvo en los estudios comparativos del autor.
- Sin procesador empaquetado: es obligatorio cargar el `WhisperProcessor` desde `openai/whisper-small` con `language="bo"`; de lo contrario la inferencia fallará o producirá salidas incorrectas.
- Sin selección de checkpoint: se publican los pesos finales tras 4,24 épocas, lo que puede no corresponder al mejor punto de validación.
- Riesgo de alucinación: como todo modelo generativo de ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o fuera de dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el conjunto de datos NICT-Tib1 se distribuye bajo CC BY 4.0 y requiere atribución; conviene revisar las obligaciones de atribución de datos en productos derivados.
- Sesgos conocidos: no se documentan análisis de sesgo por hablante, género o edad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-frac50
- Modelo base: https://huggingface.co/openai/whisper-small
- Colección Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Dataset: https://huggingface.co/datasets/billingsmoore/nict-tib1
- Corpus original NICT-Tib1 (OpenSLR SLR158): https://www.openslr.org/158/
- Preprint arXiv: https://arxiv.org/abs/2610.27002
- DOI preprint: https://doi.org/10.48550/arXiv.2610.27002
- Articulo IEEE Access: https://doi.org/10.1109/ACCESS.2026.3709206
- DOI del corpus NICT-Tib1: https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
