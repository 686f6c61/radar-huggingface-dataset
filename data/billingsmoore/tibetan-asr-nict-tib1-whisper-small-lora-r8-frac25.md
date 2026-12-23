# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac25

## Resumen

Adaptador LoRA de rango 8 sobre `openai/whisper-small` para reconocimiento automático del habla (ASR) en tibetano de Lhasa (བོད་སྐད), desarrollado por billingsmoore como parte de un estudio de evaluación y benchmarking sobre ASR tibetano. El modelo transcribe audio en tibetano a texto y se publica para permitir la reproducción y verificación de los resultados del estudio, no como un modelo listo para producción.

Se entrenó sobre una submuestra del 25 % del corpus NICT-Tib1 (tibetano de Lhasa), con un presupuesto de épocas fijo de 4,24 independientemente de la fracción de datos, y se libera con los pesos finales sin selección de checkpoint. En el conjunto de test de 1.547 enunciados de NICT-Tib1 obtiene un CER de 0,1456 y un SER de 0,2398, métricas que lo sitúan como referencia reproducible para investigaciones posteriores en un idioma de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible en la informacion proporcionada (modelo base: whisper-small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tibetano (código `bo`), variante de Lhasa |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT LoRA, no modelo fusionado) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder diseñado para ASR, y añade un adaptador LoRA de rango 8 y alpha 16 sobre los pesos del modelo base, gestionado mediante la librería PEFT. El adaptador se entrenó sobre el 25 % de los datos de entrenamiento de NICT-Tib1 (tibetano de Lhasa), con una tasa de aprendizaje de 1e-3 seleccionada sobre dos hablantes de entrenamiento retenidos, y un presupuesto de 4,24 épocas fijo independientemente de la fracción de datos utilizada.

El entrenamiento forma parte de una ablación de rango LoRA frente a tamaño de datos que compara adaptación ligera con ajuste completo; el modelo se publica con los pesos finales, sin selección de checkpoint. La evaluación se realizó con decodificación greedy y un máximo de 444 tokens nuevos. El procesador (extractor de características y tokenizador) no se modifica y debe cargarse desde el modelo base.

## Capacidades

- Transcripción de voz a texto en tibetano de Lhasa (dialecto de U-Tsang).
- Reconocimiento de habla de bajos recursos, entrenado específicamente sobre NICT-Tib1.
- Inferencia con adaptador LoRA sobre el modelo base Whisper Small mediante PEFT y Transformers.
- Evaluación con múltiples métricas: CER, SER, BoTok-SWER, BERT-SWER y PER.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR puro).
- No dispone de modo de razonamiento, visión ni audio más allá de la transcripción estándar de Whisper.

## Casos de uso

- Investigación y reproducción de benchmarks: sirve como checkpoint de referencia para verificar los resultados del estudio arXiv:2610.27002 y de la publicación en IEEE Access, cargando el adaptador sobre `openai/whisper-small` con PEFT.
- Punto de partida para fine-tuning adicional en tibetano: al ser un adaptador LoRA ligero, se puede continuar el entrenamiento con datos propios de otros hablantes o dialectos sin tocar los pesos base.
- Transcripción exploratoria de grabaciones en tibetano de Lhasa: útil para prototipos de subtitulado o indexación de audio en un contexto de investigación, siempre con validación manual por el CER de 0,1456.
- Evaluación de métricas más allá del carácter: permite comparar CER, SER y SWER (segmentado) en corpus tibetanos y estudiar la idoneidad de cada métrica.
- Estudio de ablaciones de LoRA: el checkpoint documenta una configuración concreta (rango 8, 25 % de datos) que sirve para comparar frente a otras configuraciones del mismo grid experimental.
- Integración en pipelines de ASR de código abierto: se puede desplegar con Transformers y PEFT en un servidor de inferencia para pruebas de concepto, aunque no está pensado para producción.
- Análisis lingüístico de errores: las métricas PER (0,1250) y BERT-SWER (0,4476) facilitan estudios fonológicos y de segmentación sobre las transcripciones generadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test NICT-Tib1 (1.547 enunciados, micro-promediados, decodificación greedy con máximo de 444 tokens nuevos):

| Metrica | Valor |
|---|---|
| CER | 0,1456 |
| SER | 0,2398 |
| BoTok-SWER (Segmented WER) | 0,3041 |
| BERT-SWER | 0,4476 |
| PER (Phonological Error Rate) | 0,1250 |

Los valores no están verificados de forma independiente (`verified: false` en el model-index). No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de Whisper Small con adaptador LoRA, el requisito es el del modelo base más el adaptador, muy inferior al de modelos de miles de millones de parámetros.
- GPU recomendadas: no disponible; cualquier GPU con memoria suficiente para Whisper Small (por ejemplo, GPUs de consumo tipo RTX 3060 o superiores) debería ser suficiente en fp16, aunque no se han publicado mediciones concretas.
- Cabe en GPU de consumo: previsiblemente sí, al heredar el tamaño de Whisper Small, pero no hay datos confirmados en la información disponible.
- Opciones de despliegue: Transformers + PEFT (carga del adaptador sobre `openai/whisper-small`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-asr-nict-tib1-whisper-small-lora-r8-frac25 | Adaptador LoRA sobre Whisper Small | No disponible (ventanas de 30 s) | CER 0,1456; SER 0,2398 en NICT-Tib1 test | Apache 2.0 | Hugging Face (PEFT) |
| openai/whisper-small (base) | Whisper Small | No disponible (ventanas de 30 s) | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Otros checkpoints de la colección Tibetan ASR de billingsmoore | Varios (adaptadores LoRA sobre Whisper) | No disponible | No disponible en la informacion proporcionada | Apache 2.0 (heredada) | Hugging Face (colección Tibetan ASR) |

No se dispone de datos numéricos de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a características estructurales.

## Limitaciones y advertencias

- Checkpoint de investigación, no modelo de producción: fue entrenado para un estudio de evaluación y benchmarking, y se publica para reproducir resultados.
- Rendimiento limitado a un único dialecto y corpus: entrenado y evaluado en tibetano de Lhasa (NICT-Tib1); se esperan más errores con otros hablantes, dialectos (Amdo, Kham, Shigatse) o condiciones de grabación.
- Métricas no verificadas de forma independiente (`verified: false` en el model-index).
- Riesgo de alucinación y errores de transcripción: con CER de 0,1456 y SER de 0,2398, aproximadamente uno de cada siete caracteres y uno de cada cuatro sílabas pueden ser erróneos en el conjunto de test.
- Requiere cargar el modelo base y el procesador por separado: el repositorio solo contiene el adaptador LoRA, no un modelo fusionado ni el tokenizador.
- Licencia Apache 2.0 heredada de `openai/whisper-small`; el dataset NICT-Tib1 se distribuye bajo CC BY 4.0, por lo que su uso debe respetar la atribución correspondiente.
- Sin selección de checkpoint: se liberan los pesos finales del entrenamiento, lo que puede no corresponder al mejor punto de la curva de entrenamiento.
- No dispone de soporte para tool calling, agentes ni otras capacidades fuera de la transcripción de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac25
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset NICT-Tib1 (repackaging): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Dataset original OpenSLR SLR158: https://www.openslr.org/158/
- Colección Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- Artículo IEEE Access (doi): https://doi.org/10.1109/ACCESS.2026.3709206
- Artículo NICT-Tib1 (doi): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
