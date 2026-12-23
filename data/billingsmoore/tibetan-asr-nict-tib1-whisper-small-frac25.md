# billingsmoore/tibetan-asr-nict-tib1-whisper-small-frac25

## Resumen

`tibetan-asr-nict-tib1-whisper-small-frac25` es un ajuste fino completo de `openai/whisper-small` para reconocimiento automático del habla (ASR) en tibetano de Lhasa (བོད་སྐད). Lo publica el investigador Jacob Moore (usuario `billingsmoore`) como checkpoint de investigación asociado a un estudio de evaluación de ASR tibetano publicado en arXiv (2610.27002) y en IEEE Access.

El modelo se entrenó sobre el 25 % del conjunto de entrenamiento de NICT-Tib1, un corpus público de habla de Lhasa distribuido en OpenSLR SLR158, y se evaluó sobre el conjunto de test original de 1.547 enunciados. Con 241,7 millones de parámetros y la arquitectura encoder-decoder transformer propia de Whisper, sirve como referencia reproducible para medir el impacto del ajuste fino completo frente a alternativas como LoRA en un escenario de bajos recursos.

Su relevancia es metodológica: el autor lo publica explícitamente como checkpoint de investigación para reproducir resultados y como punto de partida, no como el mejor modelo disponible de ASR tibetano. La licencia Apache 2.0, heredada del modelo base, facilita su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | bo (tibetano, foco en dialecto de Lhasa) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder con 241,7 millones de parámetros diseñado para transcripción de audio en ventanas de 30 segundos. El ajuste fino es completo (todos los parámetros), no LoRA, sobre una submuestra del 25 % de NICT-Tib1 (habla de Lhasa), con tasa de aprendizaje 1,25e-5 y un presupuesto de 4,24 épocas fijado independientemente de la fracción de datos. Se publican los pesos finales sin selección de checkpoint.

El entrenamiento forma parte del brazo de ajuste fino completo de un ablation de rango-por-datos descrito en el preprint. La evaluación se realizó con decodificación greedy y un máximo de 444 tokens nuevos. El checkpoint no incluye procesador (feature extractor ni tokenizer): deben cargarse desde `openai/whisper-small` con `language="bo"` y `task="transcribe"`.

## Capacidades

- Transcripción de voz a texto en tibetano de Lhasa (dialecto u-tsang).
- Reconocimiento automático del habla con la arquitectura Whisper estándar (ventana de audio de 30 s).
- Salida de texto con tokenización a nivel de carácter/sílaba tibetana, evaluable con métricas CER, SER, BoTok-SWER, BERT-SWER y PER.
- Soporte de decodificación greedy; no se documentan modos de decodificación adicionales.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada más allá de la transcripción ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al tibetano (`bo`); no se ha validado en otros idiomas.

## Casos de uso

- Investigación reproducible en ASR de bajos recursos: el checkpoint permite verificar los resultados del estudio de Moore y Li sobre el impacto del ajuste fino completo frente a LoRA con distintas fracciones de datos.
- Línea base para experimentos de ASR tibetano: sirve como referencia (CER 0,2166; SER 0,3539) contra la que comparar nuevos modelos o técnicas de adaptación.
- Transcripción de corpus de habla de Lhasa en pipelines de anotación: puede usarse para pre-anotar grabaciones del corpus NICT-Tib1 o similares antes de revisión humana.
- Estudio de métricas más allá del carácter: al estar evaluado con BoTok-SWER, BERT-SWER y PER, es útil para investigaciones sobre evaluación de ASR en lenguas sin segmentación de palabras estándar.
- Prototipado de aplicaciones de dictado o transcripción en tibetano: como punto de partida para desarrolladores que necesiten un modelo base ajustable, siempre con evaluación previa en sus propios datos.
- Análisis comparativo de dialectos: el modelo forma parte de una colección que cubre Amdo, Kham, Lhasa y Shigatse, útil para estudios comparativos de variación dialectal.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test original de NICT-Tib1 (1.547 enunciados, Lhasa Tibetan), micro-promediada, decodificación greedy con máximo 444 tokens nuevos. Datos declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| CER | 0,2166 |
| SER | 0,3539 |
| BoTok-SWER | 0,4564 |
| BERT-SWER | 0,5908 |
| PER | 0,1808 |

No se han publicado en la información disponible resultados comparativos con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1-2 GB en fp16 para 241,7 M de parámetros, más overhead de activaciones y audio; cómodo en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM (RTX 3060, RTX 4090, A100, H100); no requiere GPU de datacenter.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas.
- Opciones de despliegue: `transformers` (documentado por el autor); compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/SER en NICT-Tib1 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-asr-nict-tib1-whisper-small-frac25 | 241,7 M | no disponible (Whisper 30 s) | CER 0,2166 / SER 0,3539 | Apache 2.0 | Hugging Face |
| openai/whisper-small (base, sin ajuste tibetano) | 241,7 M | no disponible (Whisper 30 s) | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros checkpoints de la colección Tibetan ASR (LoRA, otras fracciones) | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face (colección del autor) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparación cuantitativa queda pendiente de consultar la colección y el preprint.

## Limitaciones y advertencias

- Checkpoint de investigación, no modelo de producción: el autor advierte explícitamente que no es el mejor modelo disponible de ASR tibetano y que debe evaluarse en datos propios antes de usarlo.
- Rendimiento dependiente de condiciones: se esperan más errores con otros hablantes, dialectos (Amdo, Kham, Shigatse) o condiciones de grabación distintas a las del test de Lhasa.
- Entrenado solo con el 25 % de los datos de entrenamiento de NICT-Tib1, lo que limita su cobertura frente a un ajuste con el corpus completo.
- Sesgos conocidos: no documentados en la información disponible; el corpus es de habla de Lhasa, por lo que el modelo puede estar sesgado hacia ese dialecto y registro.
- Riesgo de alucinación en transcripción: no cuantificado en la información disponible; los modelos Whisper pueden generar texto plausible en segmentos de silencio o ruido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset NICT-Tib1 tiene licencia CC BY 4.0 y requiere atribución.
- El checkpoint no incluye procesador; hay que cargarlo desde `openai/whisper-small` con `language="bo"`.
- No se documentan cuantizaciones ni recetas de despliegue fuera de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-frac25
- Colección Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Dataset NICT-Tib1 (repackaging): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Corpus original OpenSLR SLR158: https://www.openslr.org/158/
- Preprint arXiv: https://arxiv.org/abs/2610.27002
- Paper IEEE Access: https://doi.org/10.1109/ACCESS.2026.3709206
- Paper NICT-Tib1 (O-COCOSDA 2022): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
- Modelo base: https://huggingface.co/openai/whisper-small
