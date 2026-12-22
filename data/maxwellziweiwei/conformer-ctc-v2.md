# maxwellziweiwei/Conformer-CTC-v2

## Resumen

Conformer-CTC-v2 es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por el usuario maxwellziweiwei, entrenado con el framework CAT (Community Acoustic Toolkit) del grupo THU-SPMI. Implementa una arquitectura Conformer con 17 bloques y un cabezal CTC sobre características log-Mel de 80 bins precomputadas de LibriSpeech, con un total de aproximadamente 109,57 millones de parámetros. El modelo está orientado a la transcripción de voz a texto sin necesidad de modelo de lenguaje externo.

Su relevancia radica en que alcanza un 3,00 % de WER en test-clean y un 6,89 % de WER en test-other usando únicamente el modelo acústico con decodificación CTC beam search (beam size 16), sin LM externo. Es un modelo pequeño (0,5 GB en el repositorio) y de licencia Apache 2.0, lo que lo hace adecuado como referencia reproducible del recipe de LibriSpeech con CAT y como punto de partida para fine-tuning en dominios específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (ConformerNet) con 17 bloques Conformer y cabezal CTC |
| Parametros totales | Aproximadamente 109,57 M (incluyendo el cabezal CTC) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo acústico; el filtro de entrenamiento acepta entradas de 20 a 3.000 frames de características) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch de CAT (`best-40.pt`) y `config.json` |

## Arquitectura y entrenamiento

La arquitectura es un encoder ConformerNet de 17 bloques Conformer con dimensión oculta de 512 y 8 cabezales de atención, kernel de convolución de tamaño 32, dropout de entrada y de bloque de 0,1. La entrada son características log-Mel de 80 bins (sin normalización CMVN) procesadas por un front-end `vgg2l` con subsampling temporal 4x. El tokenizador es SentencePiece BPE con vocabulario de 1.024 tokens (entrenado con `character_coverage=1.0` y `hard_vocab_limit=false`), y el cabezal CTC produce 1.024 clases.

El entrenamiento se realizó con `cat.ctc.train` en precisión mixta automática sobre LibriSpeech (train-clean-100, train-clean-360 y train-other-500, un total de 281.241 enunciados), con filtro de longitud de entrada 20-3.000 frames. Se usó batch de 128 enunciados con acumulación sobre 16 minibatches (2.048 enunciados por actualización), clipping de norma de gradiente 5.0, optimizador Adam (lr=3e-4, betas 0.9/0.98, weight decay 1e-6) y scheduler Noam (model dimension 512, peak factor 5.0, pico de lr ≈ 2,21e-3 tras 10.000 pasos de warmup, parada en 80.000 pasos). Se aplicó SpecAugment con 2 máscaras de frecuencia (hasta 34 % del eje de frecuencia cada una) y 10 máscaras de tiempo (hasta 5 % del eje temporal cada una), sin time warping. Los resultados publicados corresponden a la media de los 40 mejores checkpoints.

## Capacidades

- Reconocimiento automático del habla en inglés (transcripción de voz a texto).
- Decodificación CTC beam search (beam size 16) sin modelo de lenguaje externo.
- Funciona sobre características log-Mel de 80 bins precomputadas en formato Kaldi (fbank).
- Salida a nivel de subpalabra mediante tokenizador SentencePiece BPE de 1.024 tokens.
- Entrada con subsampling temporal 4x mediante `vgg2l`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio multimodal.
- No dispone de modo thinking ni capacidades multilingües más allá del inglés.

## Casos de uso

- Transcripción de audio en inglés en entornos de investigación: el modelo sirve como línea base reproducible del recipe de LibriSpeech con CAT, con WER de 3,00 % en test-clean y 6,89 % en test-other sin LM externo.
- Fine-tuning para dominios específicos: al tener solo ~110 M de parámetros y licencia Apache 2.0, se puede reentrenar sobre corpus propios (por ejemplo, grabaciones de call center o dictado técnico) partiendo del checkpoint `best-40.pt`.
- Evaluación comparativa de recetas de entrenamiento: permite medir el efecto de cambios en SpecAugment, scheduler o tamaño de vocabulario manteniendo fija la arquitectura Conformer.
- Prototipado de pipelines ASR en CPU/GPU modesta: con 0,5 GB de pesos es viable ejecutar inferencia en GPUs de gama media o incluso en CPU para volúmenes bajos.
- Generación de transcripciones para construir datasets de texto a partir de audio en inglés (por ejemplo, para entrenar modelos de lenguaje o sistemas de subtitulado).
- Validación de front-ends de características: al usar fbank de 80 bins sin CMVN, es útil para comprobar la compatibilidad de extractores de características con el formato Kaldi/CAT antes de escalar a modelos mayores.
- Subtitulado offline de contenido en inglés: el modelo puede generar transcripciones de grabaciones pregrabadas con una precisión razonable en audio limpio (test-clean) y aceptable en audio más difícil (test-other).

## Benchmarks y rendimiento

| Split de LibriSpeech | WER ↓ | SER ↓ | Errores de palabra / palabras de referencia | Inserciones | Deleciones | Sustituciones |
|---|---:|---:|---:|---:|---:|---:|
| `test-clean` | 3,00 % | 35,50 % | 1.578 / 52.576 | 162 | 119 | 1.297 |
| `test-other` | 6,89 % | 55,12 % | 3.605 / 52.343 | 362 | 266 | 2.977 |

Los resultados corresponden a la media de los 40 mejores checkpoints con CTC beam search de beam size 16, evaluando el modelo acústico en GPU y minusculizando referencias e hipótesis antes de puntuar (`force_cased=true`). No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~109,57 M de parámetros en FP32 los pesos ocupan aproximadamente 0,44 GB, y en FP16 aproximadamente 0,22 GB, más el overhead de activaciones y del front-end.
- GPU recomendadas: no disponible en la información proporcionada; el recipe de entrenamiento usa `CUDA_VISIBLE_DEVICES=4,5,6,7` (4 GPUs) con precisión mixta automática.
- Cabe en GPU de consumo: sí, por tamaño de parámetros es viable en GPUs de gama media y alta (por ejemplo, RTX 3090 o RTX 4090), aunque no se especifican requisitos oficiales.
- Opciones de despliegue: el modelo se distribuye como checkpoint de CAT (`best-40.pt` + `config.json`); no se mencionan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER test-clean / test-other | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conformer-CTC-v2 (este modelo) | ~109,57 M | No disponible | 3,00 % / 6,89 % (sin LM) | Apache 2.0 | Hugging Face (maxwellziweiwei/Conformer-CTC-v2) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han proporcionado datos de modelos comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse solo con LibriSpeech, el modelo está sesgado hacia el dominio de audiolibros en inglés.
- Riesgo de alucinación: como todo modelo CTC, puede producir sustituciones, inserciones y deleciones; el SER es del 35,50 % en test-clean y del 55,12 % en test-other, lo que indica que una fracción significativa de enunciados contiene al menos un error.
- Limitaciones de contexto o idioma: solo inglés; no se especifica longitud máxima de audio en inferencia más allá del filtro de entrenamiento de 20-3.000 frames. No soporta otros idiomas ni cambios de dominio sin fine-tuning.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se indican restricciones adicionales.
- Caveats para producción: el modelo se distribuye como checkpoint de CAT, no como artefacto listo para servir; requiere el framework CAT y características fbank de 80 bins sin CMVN en formato Kaldi. El repositorio tiene 2 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad. No se han publicado datos de cuantización ni de despliegue en entornos de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxwellziweiwei/Conformer-CTC-v2
- Dataset de características fbank: https://huggingface.co/datasets/maxwellziweiwei/asr_librispeech_fbank
- Repositorio CAT: https://github.com/thu-spmi/CAT
- Recipe de LibriSpeech en CAT: https://github.com/thu-spmi/CAT/tree/master/egs/libri
- Scheduler Noam en CAT: https://github.com/thu-spmi/CAT/blob/master/cat/shared/scheduler.py
- LibriSpeech (OpenSLR): https://www.openslr.org/12/
