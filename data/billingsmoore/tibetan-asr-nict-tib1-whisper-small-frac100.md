# billingsmoore/tibetan-asr-nict-tib1-whisper-small-frac100

## Resumen

El modelo `billingsmoore/tibetan-asr-nict-tib1-whisper-small-frac100` es un ajuste fino completo (*full fine-tune*) de `openai/whisper-small` para reconocimiento automático del habla (ASR) en tibetano de Lhasa. Lo publica el investigador Jacob Moore (usuario `billingsmoore`) como parte de un estudio de evaluación y benchmarking dentro de una colección de checkpoints de ASR tibetano.

Se entrenó sobre el 100 % del conjunto de entrenamiento de NICT-Tib1, un corpus de habla en dialecto de Lhasa distribuido vía OpenSLR (SLR158). Con 241,7 millones de parámetros, es un modelo de tamaño *small* pensado para entornos con recursos limitados y para reproducir resultados académicos.

Su relevancia radica en cubrir una lengua de muy bajos recursos como el tibetano (`bo`), donde pocos modelos públicos ofrecen transcripción funcional. El autor advierte explícitamente de que se trata de un *checkpoint de investigación* publicado para verificar y reproducir el estudio (arXiv:2610.27002), no de un modelo de producción. Sobre el conjunto de test de 1.547 enunciados obtiene un CER de 0,1116 y un SER de 0,1701.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | 241.734.912 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (ventana de audio de Whisper Small; el autor no indica el valor en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | Tibetano (`bo`), con evaluación en dialecto de Lhasa |
| Licencia | Apache 2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper de OpenAI en su variante *small*, un transformer encoder-decoder diseñado originalmente para transcripción y traducción de voz (tipo encoder-decoder audio-a-texto con tokenización a nivel de subpalabra/token y segmentos de audio). Se hizo un *full fine-tune* de todos los parámetros (la rama de ajuste completo dentro de una ablación de rango LoRA vs. fracción de datos del artículo), con tasa de aprendizaje 1,25e-5.

El entrenamiento usó el 100 % del conjunto de entrenamiento del corpus NICT-Tib1 (tibetano de Lhasa), con un presupuesto de épocas fijado en 4,24 épocas, independiente de la fracción de datos. Se publican los pesos finales sin selección de checkpoint. No se indica el número total de tokens de voz ni detalles de RLHF/DPO (Whisper se entrena de forma supervisada). El checkpoint **no incluye procesador** (feature extractor/tokenizer no cambian con el fine-tuning), por lo que debe cargarse el `WhisperProcessor` de `openai/whisper-small`.

La innovación relevante no es arquitectónica sino metodológica: el estudio introduce métricas multigranulares para el tibetano (CER, SER, BoTok-SWER, BERT-SWER, PER) y evalúa el efecto de dialectos (Amdo, Kham, Lhasa, Shigatse) y de estrategias de adaptación.

## Capacidades

- Transcripción de voz tibetana (dialecto de Lhasa) a texto en `bo`.
- Reconocimiento automático del habla (pipeline `automatic-speech-recognition`).
- Evaluación multigranular: el autor reporta CER, SER, BoTok-SWER, BERT-SWER y PER, lo que permite medir errores a nivel de carácter, sílaba/token y fonología.
- Generación de texto speech-to-text con decodificación greedy (límite de 444 tokens nuevos en la evaluación).
- Soporte de *tool calling* / agentes: no disponible (es un modelo ASR, no un asistente conversacional).
- Capacidades multilingües: no disponible; el ajuste está orientado únicamente al tibetano (`bo`).
- Traducción o generación de lenguaje general: no disponible; no es el objetivo de este checkpoint.

## Casos de uso

- Reproducción de resultados académicos: permite verificar las cifras del CER (0,1116) y SER (0,1701) del estudio arXiv:2610.27002 sobre el test set de NICT-Tib1.
- Punto de partida para modelos ASR tibetanos: sirve como base para nuevos ajustes (LoRA o full fine-tune) en dialectos como Amdo o Kham o en nuevos corpus.
- Investigación en métricas ASR multigranulares: al reportar BoTok-SWER y BERT-SWER, el checkpoint es útil para validar cómo se comportan estas métricas frente a CER/SER en lenguas segmentadas de forma distinta al alfabeto latino.
- Evaluación comparativa de paralelización y cuantización: al ser un modelo de 241 M de parámetros, sirve para medir latencia y precisión en distintos entornos (GPU del consumidor vs. servidor) antes de desplegar modelos mayores.
- Prototipado de transcripción de audio de archivo: para digitalizar grabaciones en tibetano de Lhasa en proyectos de patrimonio oral, siempre que se valide con datos propios.
- Generación de pares audio-texto para ampliar corpora de habla tibetana de baja densidad (con revisión humana posterior, dado el CER de ~11 %).

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (dataset NICT-Tib1, split de test, 1.547 enunciados, micro-promediado, decodificación greedy con un máximo de 444 tokens nuevos; métricas no verificadas por el Hub):

| Metrica | Valor |
|---|---|
| CER | 0.1116 |
| SER | 0.1701 |
| BoTok-SWER (Segmented WER) | 0.2075 |
| BERT-SWER | 0.3453 |
| PER (Phonological Error Rate) | 0.1007 |

En la información disponible no se comparan estos valores con otros modelos mediante tabla, aunque el autor indica que son comparables a la cifra "Standard" de Whisper Small del paper base. El resto de resultados comparativos del estudio remitido al preprint arXiv:2610.27002.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente. Como referencia, un modelo Whisper Small de 241,7 M de parámetros en fp32 ocupa alrededor de 1 GB de pesos (el repositorio pesa 1,0 GB); en fp16, aproximadamente la mitad.
- GPU recomendadas: no disponibles en la model card; cualquier GPU con un par de GB de VRAM libre es suficiente para inferencia en fp16 o cuantizado.
- GPU de consumidor: por el tamaño del modelo cabe previsiblemente en cualquier GPU moderna de gama media/alta y en alternativas de baja VRAM, aunque el autor no publica mediciones.
- Opciones de despliegue: `transformers` (probado, según la model card); vLLM, llama.cpp, Ollama, TGI y otras no están documentadas para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible en la información proporcionada. No se facilitan datos de otros modelos de ASR tibetano ni de Whisper Small estándar para construir una comparativa numérica; el autor remite al preprint para la comparación.

## Limitaciones y advertencias

- El autor la califica explícitamente como *checkpoint de investigación*, no como modelo de producción.
- Rendimiento degradado fuera del dominio: debe esperarse un aumento de errores con otros hablantes, dialectos (Amdo, Kham, Shigatse) o condiciones de grabación distintas a las de NICT-Tib1.
- Riesgo de alucinación/transcripción inventada: inherente a los modelos Whispers; con CER ~11 % puede producir texto plausible pero incorrecto.
- No incluye procesador: hay que cargar `WhisperProcessor` desde `openai/whisper-small` con `language="bo"` y `task="transcribe"`; no se debe asumir que el checkpoint contiene tokenizer/feature extractor.
- Sesgos de datos: el entrenamiento se limita al dialecto de Lhasa y a los hablantes del corpus NICT-Tib1; puede haber sesgo de género, edad o condiciones de micrófono.
- Restricciones de licencia: Apache 2.0 para el modelo; el dataset NICT-Tib1 está bajo CC BY 4.0, por lo que conviene atribuirlo si se redistribuye.
- Los resultados de benchmark del Hub están marcados como no verificados por el autor.
- Uso comercial: la licencia Apache 2.0 lo permite, pero debe validarse el modelo con datos propios dados los avisos del autor.

## Enlaces

- Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-frac100
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset (split): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Repositorio del modelo: no disponible
- Preprint del estudio: https://arxiv.org/abs/2610.27002
- Paper relacionado (IEEE Access): https://doi.org/10.1109/ACCESS.2026.3709206
- Corpus NICT-Tib1: https://www.openslr.org/158/
- Paper NICT-Tib1: https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
- Colección Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Demo: no disponible
