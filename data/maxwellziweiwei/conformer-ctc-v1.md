# maxwellziweiwei/Conformer-CTC-v1

## Resumen

Conformer-CTC-v1 es un modelo de reconocimiento automático del habla (ASR) para mandarín desarrollado por el usuario maxwellziweiwei. Se trata de un encoder Conformer de 12 bloques con 79,50 millones de parámetros, entrenado con el framework CAT y el objetivo de entrenamiento consistency-regularized CTC (CR-CTC), una variante de CTC propuesta en el paper arXiv:2410.05101.

El modelo resuelve la transcripción de voz a texto en chino mandarín a partir de características log-Mel de 80 dimensiones (FBank), y está entrenado exclusivamente sobre AISHELL-1, un corpus de habla leída. Su relevancia radica en que ofrece un checkpoint compacto (1,0 GB de repositorio) con una tasa de error de caracteres (CER) del 4,87 % en el conjunto de test de AISHELL-1 sin modelo de lenguaje externo, lo que lo hace adecuado como línea base reproducible para experimentos de ASR en mandarín.

El modelo se distribuye bajo licencia Apache 2.0 y emplea un tokenizador SentencePiece a nivel de carácter con un vocabulario de 4.232 tokens. No es un modelo de propósito general: su alcance se limita a la transcripción de habla leída en mandarín dentro del dominio de AISHELL-1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (`ConformerNet`, 12 bloques Conformer) con front end `vgg2l` |
| Parámetros totales | 79,50 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (filtro de entrada de 10 a 2.000 frames de características durante entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | mandarín (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), checkpoint `best-30.pt` |

Especificaciones adicionales de arquitectura:

| Parámetro | Valor |
|---|---|
| Dimensión de entrada / oculta | 80 / 512 |
| Cabezas de atención | 4 |
| Tamaño de kernel de convolución Conformer | 15 |
| Dropout / dropout de atención | 0,3 / 0,3 |
| Clases de salida CTC | 4.232 |
| Tokenizador | SentencePiece a nivel de carácter, vocabulario de 4.232 (`add_dummy_prefix=false`, `use_all_vocab=true`) |
| Entrada | características log-Mel FBank de 80 dimensiones |

## Arquitectura y entrenamiento

La arquitectura es un encoder Conformer de 12 bloques con dimensión oculta de 512, 4 cabezas de atención y kernel de convolución de 15, precedido por un front end `vgg2l` que reduce la secuencia temporal. La salida se decodifica mediante una capa CTC con 4.232 clases, correspondientes al vocabulario de un tokenizador SentencePiece a nivel de carácter. El entrenamiento utiliza el objetivo CR-CTC (consistency-regularized CTC), adaptado del repositorio k2-fsa/icefall y descrito en el paper arXiv:2410.05101, que añade una regularización de consistencia entre predicciones CTC para mejorar la convergencia y la calidad de la alineación.

Los datos de entrenamiento proceden de AISHELL-1 con características FBank precalculadas (80 dimensiones log-Mel). El split de entrenamiento `train-3sp` contiene 360.294 enunciados: 120.098 enunciados originales replicados a tres velocidades (0,9×, 1,0× y 1,1×). El split de desarrollo tiene 14.323 enunciados y el de test 7.174, ambos a velocidad original. El entrenamiento se ejecutó con `cat.ctc.train` en precisión mixta automática, batch de 128, clipping de norma de gradiente de 2,0, optimizador Adam (`lr=3e-4`, betas `(0.9, 0.98)`, weight decay `1e-6`), scheduler Noam con 25.000 pasos de warmup y parada en el paso 500.000, y SpecAugment con 2 máscaras de frecuencia (`freq_mask_width_range=0.34`) y `time_mask_ratio=2.5` sin time warping. Se evaluó el error de desarrollo cada 1.000 pasos y el checkpoint publicado es la media de los 30 mejores checkpoints (`best-30.pt`).

## Capacidades

- Reconocimiento automático del habla en mandarín sobre características log-Mel FBank de 80 dimensiones.
- Decodificación CTC con beam search (se reporta CER con beam size de 16).
- Transcripción a nivel de carácter mediante tokenizador SentencePiece de 4.232 tokens.
- Entrenado con aumento de datos por velocidad (0,9×, 1,0×, 1,1×) y SpecAugment, lo que aporta cierta robustez a variaciones de ritmo.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada directa ni modo de pensamiento.
- Capacidad multilingüe: no disponible; el modelo está entrenado únicamente en mandarín.
- No incluye modelo de lenguaje externo en la evaluación reportada.

## Casos de uso

- Transcripción de habla leída en mandarín: el modelo está entrenado y evaluado sobre AISHELL-1, por lo que es adecuado para transcribir locuciones leídas en mandarín con una CER del 4,87 % en el dominio de test.
- Línea base reproducible para investigación en ASR: al publicar checkpoint, configuración, tokenizador y receta de entrenamiento, permite reproducir el resultado y comparar variantes de arquitectura o de objetivo CTC (por ejemplo, CR-CTC frente a CTC estándar).
- Integración en pipelines de evaluación de ASR: el checkpoint se decodifica con `cat.ctc.decode` y se puntúa con `cat.utils.wer --cer`, lo que facilita su uso como referencia en experimentos comparativos.
- Extracción de transcripciones para corpus de habla leída: puede emplearse para generar transcripciones automáticas de grabaciones de lectura en mandarín y acelerar la anotación de nuevos datos.
- Experimentos de adaptación de dominio: al ser un modelo pequeño (79,50 M de parámetros) y con receta abierta, sirve como punto de partida para fine-tuning sobre dominios específicos de habla leída en mandarín.
- Prototipado de sistemas de voz a texto en entornos de investigación: su tamaño reducido (repositorio de 1,0 GB) permite desplegarlo en máquinas con recursos limitados para pruebas de concepto.
- Evaluación de técnicas de decodificación CTC: permite medir el efecto de distintos tamaños de beam o de modelos de lenguaje externos sobre la CER, partiendo de la referencia sin LM reportada.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre AISHELL-1 `test` con `best-30.pt`, beam size de 16 y sin modelo de lenguaje externo:

| Dataset split | CER ↓ | SER ↓ | Errores de carácter / caracteres de referencia | Inserciones | Borrados | Sustituciones |
|---|---:|---:|---:|---:|---:|---:|
| AISHELL-1 `test` | 4,87 % | 38,22 % | 5.101 / 104.730 | 102 | 326 | 4.673 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la información disponible, ya que el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 79,50 M de parámetros en precisión de 32 bits el peso ocupa aproximadamente 0,3 GB, y en 16 bits aproximadamente 0,16 GB, aunque la model card no publica cifras de VRAM.
- GPU recomendadas: no disponible. La receta de entrenamiento (`hyper-p.json`) configura `CUDA_VISIBLE_DEVICES=4,5,6,7`, lo que indica entrenamiento en 4 GPU, pero no se especifica el modelo de GPU.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño del modelo es previsible que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: decodificación mediante `cat.ctc.decode` del framework CAT, con los ficheros `best-30.pt`, `config.json`, `tokenizer.tknz` y `data/src/test/feats.scp`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El único punto de referencia cuantitativo es el resultado propio sobre AISHELL-1 `test` (CER 4,87 %, SER 38,22 %), sin datos de modelos alternativos en la model card.

| Modelo | Parámetros | Contexto | CER AISHELL-1 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conformer-CTC-v1 | 79,50 M | no disponible | 4,87 % | Apache 2.0 | Hugging Face (maxwellziweiwei/Conformer-CTC-v1) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio limitado: el modelo está entrenado y evaluado únicamente sobre AISHELL-1, que es habla leída; la model card advierte explícitamente de que no se ha reportado rendimiento en habla conversacional, con ruido o fuera de dominio.
- Idioma único: solo mandarín; no se ha entrenado ni evaluado en otros idiomas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de generación libre, pero la decodificación CTC sin modelo de lenguaje externo puede producir sustituciones (4.673 en el test) y borrados (326), según las cifras reportadas.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con las obligaciones de atribución y aviso de licencia correspondientes.
- Caveats para producción: el checkpoint publicado es una media de 30 checkpoints (`best-30.pt`) y la evaluación usa beam size de 16 sin LM externo; los resultados no cubren condiciones acústicas distintas de las de AISHELL-1. El repositorio pesa 1,0 GB y el dataset asociado ocupa aproximadamente 14,2 GB, lo que debe tenerse en cuenta en el despliegue.
- No se proporcionan datos de cuantización, latencia ni requisitos de VRAM, por lo que el dimensionamiento en producción debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxwellziweiwei/Conformer-CTC-v1
- Checkpoint `best-30.pt`: https://huggingface.co/maxwellziweiwei/Conformer-CTC-v1/blob/main/best-30.pt
- Configuración `config.json`: https://huggingface.co/maxwellziweiwei/Conformer-CTC-v1/blob/main/config.json
- Hiperparámetros `hyper-p.json`: https://huggingface.co/maxwellziweiwei/Conformer-CTC-v1/blob/main/hyper-p.json
- Tokenizador `tokenizer.tknz`: https://huggingface.co/maxwellziweiwei/Conformer-CTC-v1/blob/main/tokenizer.tknz
- Dataset de características FBank: https://huggingface.co/datasets/maxwellziweiwei/asr_aishell-1_fbank
- Paper CR-CTC: https://arxiv.org/abs/2410.05101
- Framework CAT: https://github.com/thu-spmi/CAT
- Receta AISHELL de CAT: https://github.com/thu-spmi/CAT/tree/master/egs/aishell
- Repositorio k2-fsa/icefall: https://github.com/k2-fsa/icefall/tree/master
- Corpus AISHELL-1: https://www.openslr.org/33/
