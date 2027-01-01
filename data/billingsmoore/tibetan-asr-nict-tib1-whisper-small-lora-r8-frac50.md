# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac50

## Resumen

`tibetan-asr-nict-tib1-whisper-small-lora-r8-frac50` es un adaptador LoRA de rango 8 sobre `openai/whisper-small` entrenado para reconocimiento automático de voz (ASR) en tibetano de Lhasa (བོད་སྐད). Lo publica el investigador Jacob Moore (usuario `billingsmoore`) como parte de un estudio de evaluación y benchmarking sobre ASR tibetano, no como un modelo destinado a producción.

El adaptador se ha entrenado sobre un 50 % de la partición de entrenamiento del corpus NICT-Tib1 (tibetano de Lhasa) y forma parte de una ablación sistemática de rango LoRA frente a fracción de datos, junto con ajuste completo. Su relevancia radica en que el tibetano es un idioma de bajos recursos con pocos checkpoints públicos de ASR: este modelo permite reproducir los resultados del artículo y sirve como punto de partida para investigaciones posteriores.

Arquitectura base: transformer encoder-decoder Whisper Small (OpenAI), 244 M parámetros en el modelo base más un adaptador LoRA de rango 8 y alpha 16. Contexto de audio limitado a 30 segundos por ventana, como en el resto de la familia Whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) con adaptador PEFT LoRA (r=8, alpha=16) |
| Parametros totales | ~244 M en el modelo base `openai/whisper-small` + adaptador LoRA de rango 8 (parametros exactos del adaptador: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos (estandar de Whisper); longitud de contexto textual: no disponible |
| Tipos de cuantizacion | No especificados por el autor; al ser un adaptador PEFT sobre Whisper Small, admite las cuantizaciones soportadas por el modelo base (fp16, int8, etc., segun runtime) |
| Idiomas soportados | Tibetano (`bo`), variante Lhasa / U-Tsang |
| Licencia | Apache 2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | Safetensors (adaptador PEFT); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 con alpha 16 aplicado sobre `openai/whisper-small`, un transformer encoder-decoder para ASR. El adaptador se entrena con PEFT y se publica sin fusionar con los pesos base, por lo que el repo contiene únicamente los pesos del adaptador y no incluye processor (feature extractor ni tokenizer).

El entrenamiento se realizó sobre un 50 % de la partición de entrenamiento de NICT-Tib1 (tibetano de Lhasa), con learning rate 1e-3 seleccionado sobre dos hablantes retenidos del propio corpus de entrenamiento, y con un presupuesto de 4,24 épocas fijado independientemente de la fracción de datos. Se publican los pesos finales sin selección de checkpoint. El modelo forma parte de la ablación "rango LoRA × fracción de datos" del preprint arXiv:2610.27002 frente a ajuste completo. No se documenta uso de RLHF, DPO ni innovaciones técnicas adicionales más allá del ajuste LoRA.

## Capacidades

- Transcripción de voz a texto en tibetano de Lhasa (variante U-Tsang), en alfabeto tibetano.
- Reconocimiento automático de voz (ASR) con ventanas de audio de hasta 30 segundos, herencia de Whisper.
- Decodificación greedy (usada en la evaluación declarada, hasta 444 tokens nuevos).
- No se declara soporte de tool calling, agentes, visión, audio→audio ni modo razonamiento.
- Capacidad multilingüe: únicamente `bo` (tibetano); no se documenta transferencia a otros idiomas.
- Capacidad de traducción de voz a texto en otros idiomas: no disponible / no declarada.

## Casos de uso

- Reproducción de investigación: cargar el adaptador con `peft.PeftModel` sobre `openai/whisper-small` y evaluar sobre la partición test de `billingsmoore/nict-tib1` (1.547 enunciados) para verificar CER/SER/BoTok-SWER publicados.
- Punto de partida para fine-tuning: usar el adaptador como inicialización y continuar el ajuste con más datos o mayor rango LoRA, siguiendo la ablación del artículo.
- Benchmark comparativo de métricas segmentadas: integrar el modelo en pipelines que evalúan BoTok-SWER o BERT-SWER frente a CER/SER estándar, tal como describe el artículo de IEEE Access.
- Prototipado de transcripción para hablantes de tibetano de Lhasa: pruebas de concepto de ASR sobre grabaciones limpias con un solo hablante, aceptando el riesgo de degradación fuera de dominio.
- Evaluación de dialectos: comparar su rendimiento contra checkpoints hermanos (Amdo, Kham, Lhasa, Shigatse) dentro de la colección Tibetan ASR, con reentrenamiento o fine-tuning adicional si procede.
- Experimento académico de adaptación de rango: usar el checkpoint como condición r=8 / fracción 50 % en estudios sobre trade-off entre parámetros entrenables y calidad de ASR en idiomas de bajos recursos.
- Integración en un pipeline de investigación con Hugging Face `transformers` + `peft` para obtener transcripciones con métricas de confianza (probabilidades del decoder) sin desplegar en producción.

## Benchmarks y rendimiento

Evaluación declarada por el autor sobre la partición test de NICT-Tib1 (1.547 enunciados, media micro, decodificación greedy, máximo 444 tokens nuevos). Valores sin verificación externa (`verified: false` en el model-index).

| Metrica | Valor |
|---|---|
| CER | 0.1228 |
| SER | 0.1926 |
| BoTok-SWER (Segmented WER) | 0.2375 |
| BERT-SWER | 0.3818 |
| PER (Phonological Error Rate) | 0.1083 |

Estos valores sirven como referencia para comparar con otras configuraciones del estudio (ajuste completo, otros rangos LoRA, otras fracciones de datos) y con el resultado "Standard" de Whisper Small del artículo base. No se han publicado comparaciones con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en fp16 para Whisper Small (244 M parámetros); el adaptador LoRA r=8 añade solo unos pocos MB. En int8 estimado por debajo de 0,7 GB; en cuantización 4 bits, por debajo de 0,5 GB (estimaciones, no verificadas por el autor).
- GPU recomendadas: cualquier GPU consumer modesta es suficiente; cabe en RTX 3060/4060, RTX 2060, T4, incluso en CPU con latencia mayor. Se descarta la necesidad de A100/H100.
- Compatibilidad en GPU consumer: sí, en prácticamente cualquier GPU con soporte de fp16 o int8.
- Opciones de despliegue: `transformers` + `peft` (carga directa del adaptador); para servir en producción conviene fusionar el adaptador con el base y exportar a `ctranslate2` (faster-whisper), `llama.cpp`/`whisper.cpp` o servicios estilo TGI/whisper-server una vez fusionado. Ollama no soporta de forma nativa checkpoints Whisper PEFT sin fusión previa.
- Latencia y throughput: no disponible en la información proporcionada (depende del tamaño del audio y del hardware; windows de hasta 30 s por chunk).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ASR tibetano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tibetan-asr-nict-tib1-whisper-small-lora-r8-frac50` | Base 244 M + LoRA r=8 | 30 s audio | CER 0.1228 / SER 0.1926 en NICT-Tib1 test | Apache 2.0 | Hugging Face, PEFT adapter |
| `openai/whisper-small` (base sin ajuste) | 244 M | 30 s audio | Evaluado en el mismo test como "Standard" en el artículo base; valor exacto no disponible en este resumen | MIT | Hugging Face |
| `openai/whisper-large-v3` | 1.550 M | 30 s audio | Entrenamiento tibetano limitado; valor publicado no disponible | MIT | Hugging Face |
| Otras variantes de la colección Tibetan ASR (Amdo, Kham, Lhasa, Shigatse) | Base 244 M + LoRA | 30 s audio | Consultar fichas individuales de la colección | Apache 2.0 | Hugging Face |

No hay en la información proporcionada comparaciones numéricas de este checkpoint con Whisper Small sin ajuste ni con Whisper Large v3 en el mismo test.

## Limitaciones y advertencias

- Checkpoint de investigación, no de producción: fue entrenado para un estudio de evaluación y benchmarking; su uso en sistemas reales requiere validación propia.
- Evaluado sobre un único conjunto de test (NICT-Tib1, 1.547 enunciados); se esperan más errores con otros hablantes, otros dialectos (Amdo, Kham, Shigatse) y otras condiciones de grabación.
- Entrenado solo con el 50 % de los datos de entrenamiento disponibles; una fracción mayor o un LoRA de mayor rango pueden mejorar la calidad.
- Muestra sesgo hacia el dialecto de Lhasa y el estilo del corpus NICT-Tib1 (dominio de lectura/grabación de laboratorio).
- Riesgo de alucinación típico de Whisper en segmentos con ruido, silencio o audio fuera del dominio tibetano de Lhasa.
- Idioma restringido a `bo` de Lhasa; no se documenta multilingüismo ni traducción.
- El repo contiene solo el adaptador PEFT: hay que cargar `openai/whisper-small` y el `WhisperProcessor` con `language="bo"` y `task="transcribe"` por separado; no funcionará como modelo completo en su estado.
- Licencia del adaptador Apache 2.0 heredada del modelo base, pero los datos de entrenamiento (NICT-Tib1) tienen licencia CC BY 4.0: cualquier uso derivado debe respetar atribución de los datos.
- GUIÓN completo de benchmarking disponible en los artículos citados; los resultados del model-index figuran como `verified: false`.
- No se documentan cuantizaciones específicas del autor ni benchmarks de latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac50
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/billingsmoore/nict-tib1
- Dataset original NICT-Tib1 (OpenSLR SLR158): https://www.openslr.org/158/
- Colección Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv: https://arxiv.org/abs/2610.27002
- Artículo IEEE Access (DOI): https://doi.org/10.1109/ACCESS.2026.3709206
- Artículo O-COCOSDA 2022 (DOI): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
