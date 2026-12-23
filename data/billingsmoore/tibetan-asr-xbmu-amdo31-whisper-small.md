# billingsmoore/tibetan-asr-xbmu-amdo31-whisper-small

## Resumen

`tibetan-asr-xbmu-amdo31-whisper-small` es un checkpoint de reconocimiento automático del habla (ASR) para tibetano amdo (བོད་སྐད), obtenido mediante ajuste fino de `openai/whisper-small` sobre el corpus XBMU-AMDO31. Lo publica el investigador Jacob Moore (usuario `billingsmoore`) como parte de un estudio de evaluación comparativa sobre ASR tibetano entre dialectos, publicado en el preprint arXiv:2610.27002 y en un artículo de IEEE Access.

El modelo emplea la arquitectura Whisper Small, un transformer encoder-decoder con unos 241,7 millones de parámetros, y no introduce cambios arquitectónicos: es un ajuste fino in-domain sobre un único corpus. Su relevancia radica en que el tibetano es un idioma de bajos recursos con muy pocos modelos ASR públicos, y este checkpoint se publica junto con métricas reproducibles (CER, SER, BoTok-SWER, BERT-SWER y PER) para permitir la verificación de los resultados del estudio.

El propio autor advierte de que se trata de un checkpoint de investigación, no de un modelo de producción: fue entrenado para un estudio de benchmarking y debe evaluarse en datos propios antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper Small, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tibetano (bo), dialecto amdo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | openai/whisper-small |
| Tamano del repositorio | 1,9 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `openai/whisper-small`, un transformer encoder-decoder diseñado para transcripción de voz. No se han introducido modificaciones arquitectónicas ni componentes adicionales; el feature extractor y el tokenizer son los del modelo base y no se incluyen en el checkpoint, por lo que deben cargarse desde `openai/whisper-small`.

El entrenamiento se realizó in-domain sobre XBMU-AMDO31 (tibetano amdo), corpus distribuido en OpenSLR SLR133 y en el repositorio `syzym/xbmu_amdo31`, con licencia CC BY-SA 4.0. El autor indica que se entrenó con un presupuesto fijo y se publicaron los pesos finales sin selección de checkpoint. No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (en un modelo ASR no serían el mecanismo habitual). La evaluación se realizó sobre el conjunto de test held-out de XBMU-AMDO31 (2041 enunciados, partición speaker-disjoint), con decodificación greedy y un máximo de 444 tokens nuevos.

## Capacidades

- Transcripción de voz a texto en tibetano amdo (dialecto específico del corpus de entrenamiento).
- Reconocimiento automático del habla en un idioma de bajos recursos, con métricas publicadas a nivel de carácter, sílaba y fonema.
- Evaluación reproducible mediante métricas segmentadas (BoTok-SWER, BERT-SWER) además de CER y SER.
- No dispone de soporte documentado de tool calling, function calling ni modos de agente.
- No dispone de capacidades de visión, audio generativo ni razonamiento multi-paso.
- Capacidad multilingüe limitada al tibetano amdo; no hay evidencia de generalización a otros dialectos tibetanos (kham, lhasa, shigatse) en este checkpoint.

## Casos de uso

- Investigación y reproducción de benchmarks: el checkpoint permite verificar los resultados del estudio arXiv:2610.27002 sobre XBMU-AMDO31, cargando el processor desde `openai/whisper-small` y los pesos desde este repositorio.
- Punto de partida para ajuste fino adicional: sirve como inicialización para experimentos de adaptación a otros dialectos tibetanos o dominios, dado que ya está adaptado al dominio amdo.
- Transcripción de corpus lingüísticos tibetanos: útil en proyectos de documentación y anotación de grabaciones en amdo, siempre que se valide antes el rendimiento en los datos concretos.
- Evaluación de métricas ASR alternativas: permite comparar CER, SER, BoTok-SWER, BERT-SWER y PER sobre un mismo modelo y corpus, como caso de estudio metodológico.
- Línea base en estudios comparativos de ASR de bajos recursos: referencia para medir la mejora de modelos posteriores o de técnicas de adaptación (LoRA, ajuste completo) en tibetano.
- Prototipado de sistemas de transcripción para comunidades tibetanas hablantes de amdo: solo en entornos controlados y tras evaluar el error en hablantes y condiciones de grabación propios.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el test held-out de XBMU-AMDO31 (2041 enunciados, partición speaker-disjoint, micro-promediados, decodificación greedy con máximo 444 tokens nuevos):

| Metrica | Valor |
|---|---|
| CER | 0,0846 |
| SER | 0,1532 |
| BoTok-SWER | 0,2330 |
| BERT-SWER | 0,3045 |
| PER (Phonological Error Rate) | 0,0627 |

No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 1 GB para los pesos (241,7 M de parámetros); en fp16 aproximadamente 0,5 GB, más el overhead de activaciones y del feature extractor.
- Cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090; también es viable en CPU para volúmenes moderados.
- Despliegue posible con transformers (librería declarada), y en principio con frameworks compatibles con Whisper como faster-whisper o whisper.cpp si se convierte el checkpoint; no se documentan en la información disponible opciones como vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-asr-xbmu-amdo31-whisper-small | 241,7 M | no disponible | CER 0,0846 / SER 0,1532 en XBMU-AMDO31 | Apache 2.0 | Hugging Face (24 descargas) |
| openai/whisper-small (base) | 241,7 M | no disponible | no disponible para tibetano en la informacion | Apache 2.0 | Hugging Face |
| Otros checkpoints de la coleccion Tibetan ASR de billingsmoore | no disponible | no disponible | no disponible | no disponible | Hugging Face (coleccion enlazada) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación, no de producción: el autor lo declara explícitamente y recomienda evaluarlo en datos propios antes de usarlo.
- Entrenado solo en tibetano amdo; se esperan más errores en otros dialectos (kham, lhasa, shigatse), hablantes distintos y condiciones de grabación diferentes.
- No se realizó selección de checkpoint (presupuesto fijo de entrenamiento y pesos finales), lo que puede no corresponder al mejor punto de la curva de entrenamiento.
- El repositorio no incluye processor (feature extractor ni tokenizer); hay que cargarlos desde `openai/whisper-small` con `language="bo"` y `task="transcribe"`.
- Los resultados están declarados por el autor y no están verificados (`verified: false` en el model-index).
- Licencia Apache 2.0 heredada del modelo base, pero los datos de entrenamiento (XBMU-AMDO31) tienen licencia CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir igual en usos derivados.
- Riesgo de alucinación en segmentos de audio ruidosos o fuera de dominio, inherente a los modelos Whisper.
- No hay información sobre sesgos específicos ni sobre comportamiento en audio con múltiples hablantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-xbmu-amdo31-whisper-small
- Coleccion Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset XBMU-AMDO31 en Hugging Face: https://huggingface.co/datasets/syzym/xbmu_amdo31
- Repositorio del dataset: https://github.com/sendream/xbmu_amdo31
- OpenSLR SLR133: https://openslr.org/133/
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- Articulo IEEE Access (doi): 10.1109/ACCESS.2026.3709206
