# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r4-frac100

## Resumen

`tibetan-asr-nict-tib1-whisper-small-lora-r4-frac100` es un adaptador LoRA de rango 4 sobre `openai/whisper-small` para reconocimiento automático del habla (ASR) en tibetano de Lhasa (བོད་སྐད), desarrollado por Jacob Moore (usuario `billingsmoore`) como parte de un estudio de evaluación y benchmarking sobre ASR tibetano. El modelo convierte audio en tibetano a texto y está entrenado sobre el conjunto completo de entrenamiento de NICT-Tib1 (1.547 enunciados de test en la evaluación original), un corpus de habla de Lhasa distribuido en OpenSLR SLR158.

Se trata de un checkpoint de investigación, no de un modelo de producción: su propósito es permitir la verificación y reproducción de los resultados del preprint arXiv:2610.27002, que analiza el rendimiento de ASR tibetano entre dialectos y regímenes de adaptación. El adaptador se publica con pesos PEFT (formato safetensors) y requiere cargar el modelo base y el procesador por separado, ya que el fine-tuning no modifica el extractor de características ni el tokenizador.

Su relevancia radica en que el tibetano es un idioma de bajos recursos con muy pocos modelos ASR públicos, y este checkpoint aporta métricas reproducibles (CER 0.1152, SER 0.1756) sobre un test set estandarizado, además de formar parte de una colección más amplia de checkpoints tibetanos del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) con adaptador LoRA (rank=4, alpha=8) |
| Parametros totales | No disponible (el adaptador LoRA es de rango 4; el modelo base `openai/whisper-small` tiene 244M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible (pesos PEFT en safetensors; cuantizacion no especificada) |
| Idiomas soportados | Tibetano (bo), dialecto de Lhasa / U-Tsang |
| Licencia | Apache 2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | safetensors (adaptador PEFT LoRA, no modelo fusionado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/whisper-small`, un transformer encoder-decoder de 244M de parámetros diseñado para ASR y traducción de voz. El fine-tuning emplea LoRA de rango 4 con alpha 8, learning rate 1e-3 (seleccionado sobre dos hablantes de retención del propio NICT-Tib1) y un presupuesto fijo de 4,24 épocas independientemente de la fracción de datos usada. En este checkpoint se usó el 100 % del conjunto de entrenamiento de NICT-Tib1 (Lhasa). Se libera con los pesos finales, sin selección de checkpoint basada en validación.

El entrenamiento forma parte de una ablación de rango LoRA por tamaño de datos del preprint arXiv:2610.27002, que compara rango y cantidad de datos frente a full fine-tuning. La evaluación se realizó sobre el test set original de 1.547 enunciados de NICT-Tib1, con decodificación greedy y un máximo de 444 tokens nuevos, usando métricas micro-promediadas. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa en la información disponible.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en tibetano de Lhasa / U-Tsang.
- Transcripción de audio en ventanas de hasta 30 segundos (limitación estándar de Whisper).
- Evaluación multi-granular: el modelo se reporta con métricas CER, SER, BoTok-SWER, BERT-SWER y PER.
- No soporta tool calling, function calling ni agentes multi-paso (es un modelo ASR puro).
- No incluye capacidades de visión, audio generativo ni modo de razonamiento (thinking).
- Capacidad multilingüe limitada al idioma de entrenamiento (tibetano); el modelo base Whisper-small sí es multilingüe, pero el adaptador está especializado.

## Casos de uso

- Transcripción de grabaciones de campo en tibetano de Lhasa: el modelo convierte audio de hablantes de Lhasa a texto con CER ~11,5 % sobre el test set de referencia, útil para digitalizar corpus lingüísticos o entrevistas.
- Reproducción de resultados de investigación: sirve como referencia para verificar las métricas del preprint arXiv:2610.27002 y comparar ablaciones de rango LoRA y tamaño de datos.
- Punto de partida para fine-tuning adicional: al ser un adaptador LoRA ligero sobre Whisper-small, se puede partir de él para adaptar a nuevos hablantes o dialectos con pocos datos.
- Benchmarking de ASR tibetano: permite comparar sistemas propios frente a un baseline reproducible con métricas estándar (CER, SER, BoTok-SWER).
- Prototipado de aplicaciones de accesibilidad para comunidades tibetanas: transcripción de voz a texto en escenarios controlados, siempre que se valide antes en datos propios.
- Evaluación de métricas segmentadas: útil para estudiar el comportamiento de BoTok-SWER y BERT-SWER frente a CER clásico en lenguas sin segmentación clara.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el test set de NICT-Tib1 (1.547 enunciados, Lhasa), micro-promediados, decodificación greedy con máximo 444 tokens nuevos. No verificados (`verified: false`).

| Metrica | Valor |
|---|---|
| CER | 0.1152 |
| SER | 0.1756 |
| BoTok-SWER | 0.2132 |
| BERT-SWER | 0.3484 |
| PER | 0.1024 |

No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base `whisper-small` (244M) en fp16 requiere aproximadamente 1 GB de VRAM; el adaptador LoRA añade una cantidad despreciable. En cuantización de 8 bits o 4 bits cabría en GPUs con 2-4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para uso puntual.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers + PEFT (procedimiento oficial de la model card); también es posible fusionar el adaptador con el modelo base y desplegar con vLLM, TGI o llama.cpp (tras conversión a GGUF), aunque no está documentado por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (NICT-Tib1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Whisper-small + LoRA r4) | 244M base + LoRA r4 | 30 s audio | 0.1152 | Apache 2.0 | Hugging Face (PEFT) |
| Whisper-small "Standard" (base del paper) | 244M | 30 s audio | No disponible en la ficha | Apache 2.0 | Hugging Face |
| Otros checkpoints de la colección Tibetan ASR del autor | Variable (LoRA sobre Whisper) | 30 s audio | No disponible en la ficha | Apache 2.0 | Hugging Face (colección) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparación cuantitativa con alternativas queda pendiente de consultar la colección Tibetan ASR y el preprint.

## Limitaciones y advertencias

- Checkpoint de investigación, no de producción: el autor advierte explícitamente que no es el mejor modelo disponible y que debe evaluarse en datos propios antes de usarlo.
- Sesgo de dominio: entrenado solo con hablantes de Lhasa / U-Tsang de NICT-Tib1; se esperan más errores con otros hablantes, dialectos (Amdo, Kham, Shigatse) o condiciones de grabación distintas.
- Riesgo de alucinación en ASR: como todo modelo Whisper, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o fuera de dominio.
- Limitación de contexto: ventana de audio de 30 s propia de Whisper; audios más largos requieren segmentación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset de entrenamiento NICT-Tib1 está bajo CC BY 4.0, por lo que conviene revisar obligaciones de atribución si se redistribuye.
- Requiere cargar el modelo base y el procesador por separado; no es un modelo autocontenido.
- Métricas no verificadas (`verified: false`) en el model-index; los resultados son declarados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r4-frac100
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset NICT-Tib1 (repackaging): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Dataset original OpenSLR SLR158: https://www.openslr.org/158/
- Colección Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- Paper IEEE Access (DOI): https://doi.org/10.1109/ACCESS.2026.3709206
- Paper NICT-Tib1 (DOI): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
