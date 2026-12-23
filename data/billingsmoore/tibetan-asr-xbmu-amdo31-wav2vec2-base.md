# billingsmoore/tibetan-asr-xbmu-amdo31-wav2vec2-base

## Resumen

`billingsmoore/tibetan-asr-xbmu-amdo31-wav2vec2-base` es un checkpoint de reconocimiento automático del habla (ASR) para tibetano amdo (བོད་སྐད), obtenido mediante fine-tuning de `facebook/wav2vec2-base` sobre el corpus XBMU-AMDO31. Lo publica el investigador Jacob Moore (usuario `billingsmoore`) como parte de un estudio de evaluación comparativa de ASR tibetano entre dialectos y regímenes de adaptación.

El modelo resuelve la transcripción de voz a texto en un idioma de bajos recursos, un escenario donde los modelos multilingües genéricos rinden mal por falta de datos y de normalización ortográfica. La relevancia actual está en que acompaña a métricas más allá del error a nivel de carácter, como el error a nivel de sílaba (SER) y el BoTok-SWER, que reflejan mejor la estructura del tibetano escrito.

Es un checkpoint de investigación, no un modelo de producción: se entrenó con un presupuesto fijo y se publica con sus pesos finales, sin selección de checkpoint, para permitir la reproducción del estudio. Cuenta con 94.419.390 parámetros y un tamaño de repositorio de 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec 2.0 Base (transformer encoder sobre características convolucionales de audio) |
| Parametros totales | 94.419.390 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente del muestreo y de la arquitectura base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de transformers/ONNX si se aplica externamente) |
| Idiomas soportados | tibetano (código `bo`), variante amdo |
| Licencia | Apache 2.0 (heredada de `facebook/wav2vec2-base`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-base`, un encoder transformer preentrenado de forma auto-supervisada sobre audio sin transcripción, y se ajusta de forma supervisada para la tarea de ASR. El fine-tuning se realizó en dominio sobre XBMU-AMDO31 (tibetano amdo), corpus distribuido en OpenSLR SLR133 y en el Hub como `syzym/xbmu_amdo31`, con licencia CC BY-SA 4.0.

El entrenamiento siguió un presupuesto fijo y se publicaron los pesos finales sin selección de checkpoint, lo que es coherente con su propósito de reproducibilidad experimental. No se detallan en la información disponible el número de tokens de audio, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a ASR). La innovación destacable no está en la arquitectura, sino en el marco de evaluación: métricas a nivel de sílaba y segmentadas (SER, BoTok-SWER, BERT-SWER, PER) que complementan el CER tradicional para un idioma con escritura silábica.

## Capacidades

- Transcripción de voz a texto en tibetano amdo (speech-to-text).
- Salida en escritura tibetana, evaluada con métricas a nivel de carácter, sílaba y fonema.
- Funciona como pipeline de `transformers` (`automatic-speech-recognition`).
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente acústico-secuencial.
- No tiene capacidades multimodales (no vision, no audio generation, no texto generativo libre).
- Capacidad multilingüe limitada al tibetano; no se declaran otros idiomas.

## Casos de uso

- Transcripción de grabaciones de campo en tibetano amdo: el modelo convierte audio de hablantes nativos en texto tibetano, útil para digitalizar material lingüístico y corpus documentales con un CER de 0,1047 en su conjunto de test.
- Investigación lingüística y dialectología: permite comparar variantes dialectales (amdo frente a kham, lhasa o shigatse) usando las métricas publicadas (SER, BoTok-SWER) como referencia reproducible.
- Reproducción de experimentos académicos: al publicarse con pesos finales y sin selección de checkpoint, sirve como punto de partida verificable para estudios de adaptación de dominio y ablaciones de LoRA.
- Punto de partida para fine-tuning adicional: al estar bajo Apache 2.0 y sobre una base ampliamente soportada, se puede reentrenar con datos propios de un hablante o dominio concreto.
- Subtitulado o indexación de archivos de audio en tibetano: para archivos históricos o emisiones, siempre que se acepte la tasa de error esperada y se revise la salida.
- Integración en pipelines de evaluación ASR: como baseline para medir mejoras de otros modelos tibetanos con las mismas métricas segmentadas.
- Prototipado de aplicaciones de accesibilidad o dictado en tibetano: en entornos controlados y con validación humana, dado su carácter de checkpoint de investigación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, evaluados en el split de test de XBMU-AMDO31 (2041 enunciados, partición speaker-disjoint, micro-promediado). Ninguno está verificado (`verified: false`).

| Metrica | Valor |
|---|---|
| CER | 0,1047 |
| SER | 0,2281 |
| BoTok-SWER (Segmented WER) | 0,3523 |
| BERT-SWER | 0,4177 |
| PER (Phonological Error Rate) | 0,0898 |

No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla; el autor remite al preprint arXiv:2610.27002 para el análisis entre dialectos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB de pesos más activaciones; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para audio corto. En GPU, cualquier modelo desde una GTX 1660 o RTX 3060 en adelante es suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales (RTX 20/30/40, incluso integradas con suficiente memoria).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de inferencia del Hub, exportación a ONNX y despliegue en servidores con `optimum`. No se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI, que no están orientados a wav2vec2.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `billingsmoore/tibetan-asr-xbmu-amdo31-wav2vec2-base` | 94,4 M | no disponible | CER 0,1047 / SER 0,2281 en XBMU-AMDO31 test | Apache 2.0 | Hugging Face |
| `facebook/wav2vec2-base` (base sin fine-tuning) | 94,4 M | no disponible | no disponible para tibetano | Apache 2.0 | Hugging Face |
| Otros checkpoints de la colección Tibetan ASR del mismo autor (amdo, kham, lhasa, shigatse) | 94,4 M (misma base) | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (colección `billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2`) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa queda limitada a los resultados del propio checkpoint.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un modelo de producción; el autor lo advierte explícitamente.
- Entrenado y evaluado en dominio sobre XBMU-AMDO31: se esperan más errores con otros hablantes, dialectos (kham, lhasa, shigatse) o condiciones de grabación distintas.
- El CER de 0,1047 y el SER de 0,2281 corresponden al conjunto de test del propio corpus; no son extrapolables a audio real arbitrario.
- Riesgo de alucinación en ASR: el modelo puede producir transcripciones plausibles pero incorrectas en segmentos ruidosos o con vocabulario fuera de dominio.
- Sesgos derivados de la composición del corpus (hablantes, género, edad y condiciones de grabación de XBMU-AMDO31), no documentados en la información disponible.
- Licencia Apache 2.0 en los pesos, pero el corpus de entrenamiento XBMU-AMDO31 está bajo CC BY-SA 4.0; conviene revisar las obligaciones de atribución y compartición si se redistribuye el modelo o se usa comercialmente.
- No hay selección de checkpoint: los pesos publicados son los finales de un presupuesto de entrenamiento fijo, no necesariamente los óptimos.
- No se documentan requisitos de normalización de texto tibetano ni de formato de audio (frecuencia de muestreo) en la información disponible; habrá que consultar la documentación de `wav2vec2` y el preprint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-xbmu-amdo31-wav2vec2-base
- Colección Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Dataset XBMU-AMDO31 en el Hub: https://huggingface.co/datasets/syzym/xbmu_amdo31
- Repositorio del dataset: https://github.com/sendream/xbmu_amdo31
- OpenSLR SLR133: https://www.openslr.org/133/
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- Artículo IEEE Access (doi 10.1109/ACCESS.2026.3709206): https://doi.org/10.1109/ACCESS.2026.3709206
- Modelo base: https://huggingface.co/facebook/wav2vec2-base
