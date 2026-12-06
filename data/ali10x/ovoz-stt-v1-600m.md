# ali10x/ovoz-stt-v1-600m

## Resumen

Ovoz STT v1 (600M) es un modelo de reconocimiento automatico del habla (ASR) especializado en uzbeko, desarrollado por OvozAI (ali10x). Se trata de un fine-tune del modelo GigaAM Multilingual 600M de ai-sage, un sistema CTC basado en transformers originalmente entrenado por el equipo GigaChat. El modelo resuelve el problema de la transcripcion precisa de uzbeko espontaneo, un idioma con escasa representacion en los sistemas ASR multilingues genericos, y lo hace escribiendo en alfabeto latino con mayusculas y puntuacion.

La relevancia del modelo radica en su mejora sustancial sobre el modelo base en dominios dificiles: reduce la tasa de error de palabras (WER) del 46,9% al 29,3% en podcasts de YouTube y del 14,4% al 10,3% en el benchmark de referencia de uzbeko espontaneo. Ademas, funciona sin GPU, lo que lo hace accesible para despliegues en infraestructura modesta.

El modelo tiene aproximadamente 600 millones de parametros, un peso de 2,3 GB en fp32 y esta disenado para procesar fragmentos de audio de hasta unos 25-30 segundos. Se distribuye bajo licencia Apache-2.0, con el codigo del modelo base bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer CTC (GigaAM), codigo personalizado (`modeling_gigaam.py`) |
| Parametros totales | ~600M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de hasta ~25-30 s por fragmento) |
| Tipos de cuantizacion | fp32 (pesos publicados); cuantizacion dinamica de 8 bits en PyTorch documentada |
| Idiomas soportados | uzbeko (uz) |
| Licencia | Apache-2.0 (modelo); MIT (modelo base y codigo GigaAM) |
| Formato de pesos | safetensors/PyTorch (via `transformers`, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GigaAM Multilingual de ai-sage, un sistema de reconocimiento del habla con cabecera CTC (Connectionist Temporal Classification) implementado sobre transformers. El fine-tune se realizo sobre aproximadamente 1.600 horas de audio en uzbeko. El proceso de entrenamiento consistio en promediar al 50/50 los pesos resultantes del fine-tune con los pesos originales del modelo base, y posteriormente reentrenar la capa de salida. Esta tecnica de interpolacion de pesos busca preservar el conocimiento acustico general del modelo base mientras se adapta al dominio del uzbeko.

El modelo esta pensado para inferencia sobre fragmentos de audio cortos: la memoria de atencion crece con el cuadrado de la longitud, y el entrenamiento se realizo con clips de hasta 30 segundos, por lo que se recomienda cortar grabaciones largas en pausas. No se detalla en la informacion disponible la composicion exacta del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no aplicables tipicamente a ASR CTC, pero no confirmado).

## Capacidades

- Transcripcion de voz a texto en uzbeko con alfabeto latino, mayusculas y puntuacion.
- Reconocimiento de habla espontanea (podcasts, noticias, conversacion informal).
- Inferencia sin GPU: funciona en CPU con 8 nucleos.
- Procesamiento por lotes (batches) con alto throughput.
- Metodo de conveniencia `transcribe()` que devuelve el texto transcrito.
- No se documentan capacidades de traduccion, diarizacion de hablantes ni timestamps a nivel de palabra.

## Casos de uso

- Transcripcion de podcasts y contenido audiovisual: el modelo reduce el WER al 29,3% en podcasts de YouTube, lo que lo hace adecuado para generar subtitulos y transcripciones de contenido largo dividido en fragmentos de hasta 25 segundos.
- Subtitulado de noticias y medios: con un WER del 11,5% en noticias de YouTube, es util para pipelines de subtitulado automatico en medios uzbekos.
- Asistentes de voz y bots de atencion al cliente: su capacidad de ejecucion en CPU y su latencia de 0,34 s para mensajes de 5 segundos permiten integrarlo en servicios conversacionales en tiempo casi real sin infraestructura GPU.
- Transcripcion de reuniones y notas de voz: procesa mensajes cortos de forma eficiente y puede desplegarse en servidores modestos para transcribir grabaciones de reuniones divididas en segmentos.
- Indexacion y busqueda de contenido hablado: al transcribir audio a texto con puntuacion y mayusculas, facilita la creacion de indices de busqueda sobre archivos de audio y video.
- Procesamiento por lotes a gran escala: con 497x tiempo real en una NVIDIA L4 y 18x en CPU de 8 nucleos, es viable para transcribir grandes volumenes de audio en pipelines de datos.
- Aplicaciones en navegador o dispositivos limitados: la variante de 220M (enlazada en la model card) permite ejecucion en navegador; el modelo de 600M puede usarse en entornos con 3-4 GB de memoria.

## Benchmarks y rendimiento

Tasa de error de palabras (WER, %), texto normalizado (minusculas, sin puntuacion):

| Modelo | Benchmark uzbeko | Podcasts YouTube | Noticias YouTube | IT YouTube | FLEURS | Common Voice | USC |
|---|---|---|---|---|---|---|---|
| GigaAM 600M original | 14,4 | 46,9 | 16,5 | 28,3 | 12,1 | 6,8 | 8,9 |
| Ovoz STT v1 600M | 10,3 | 29,3 | 11,5 | 19,6 | 12,4 | 7,1 | 10,1 |

El benchmark de referencia es el Uzbek Spontaneous Speech ASR Benchmark (311 clips, 2 horas). El modelo mejora sustancialmente en dominios espontaneos y de YouTube, pero empeora ligeramente en FLEURS, Common Voice y USC respecto al modelo base.

Rendimiento de velocidad:

| Entorno | Mensaje de 5 s | Mensaje de 30 s | En lotes |
|---|---|---|---|
| NVIDIA L4 | 0,04 s | 0,05 s | 497x tiempo real, 4 GB de GPU |
| CPU, 8 nucleos | 0,34 s | 1,5 s | 18x tiempo real |
| CPU, 8 nucleos, 8 bits (dinamico PyTorch) | no disponible | 1,1 s | 27x tiempo real |

## Requisitos de hardware

- VRAM estimada: 4 GB de memoria GPU en NVIDIA L4 para inferencia por lotes.
- Memoria en CPU: 3-4 GB por proceso (pesos de 2,3 GB en fp32).
- GPU recomendadas: NVIDIA L4 (documentada); cualquier GPU con al menos 4 GB de VRAM deberia ser suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, RTX 3050 en adelante); tambien funciona en CPU sin GPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; requiere `torch`, `torchaudio`, `hydra-core`, `omegaconf`, `sentencepiece`, `soundfile` y ffmpeg. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 0,04 s por mensaje de 5 s en L4; 0,34 s en CPU de 8 nucleos; 497x tiempo real en L4 por lotes; 18x en CPU (27x con cuantizacion de 8 bits).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER benchmark uzbeko | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ovoz STT v1 600M | ~600M | uzbeko | 10,3 | Apache-2.0 | Hugging Face |
| GigaAM Multilingual 600M | ~600M | multilingue | 14,4 | MIT | Hugging Face |
| Ovoz STT v1 220M | ~220M | uzbeko | no disponible | no disponible | Hugging Face (navegador) |

No se dispone de datos de benchmarks de otros sistemas ASR comparables para uzbeko en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta uzbeko; no es un modelo multilingue.
- Entrenado con clips de hasta 30 segundos: el audio mas largo debe cortarse en pausas, ya que la memoria de atencion crece con el cuadrado de la longitud.
- Empeora ligeramente respecto al modelo base en FLEURS (12,4 vs 12,1), Common Voice (7,1 vs 6,8) y USC (10,1 vs 8,9), por lo que en esos dominios el modelo base puede ser preferible.
- Riesgo de alucinacion y errores en audio con ruido, acentos no representados o vocabulario especializado; no se documentan evaluaciones de sesgo.
- Requiere `trust_remote_code=True` y codigo personalizado (`modeling_gigaam.py`), lo que implica revisar el codigo antes de usarlo en produccion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el codigo GigaAM estan bajo MIT (© 2024 GigaChat Team), cuyos terminos deben respetarse.
- No se documentan capacidades de diarizacion, timestamps por palabra ni deteccion de idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ali10x/ovoz-stt-v1-600m
- Modelo base GigaAM Multilingual: https://huggingface.co/ai-sage/GigaAM-Multilingual
- Modelo menor (220M): https://huggingface.co/ali10x/ovoz-stt-v1-220m
- Demo: https://ovozai.uz/en/stt-v1
- Blog sobre como se hizo: https://ovozai.uz/en/blog/ovoz-stt-v1
- Modelo TTS en uzbeko: https://huggingface.co/ali10x/ovoz-tts-v1
- OvozAI: https://ovozai.uz/en
- Dataset de benchmark: https://huggingface.co/datasets/rustam1221/uzbek-asr-benchmark-spontaneous
