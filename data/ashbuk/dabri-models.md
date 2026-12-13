# AshBuk/dabri-models

## Resumen

Dabri models es un repositorio de conversión de modelos de reconocimiento automático del habla (ASR) publicado por AshBuk para su integración en Dabri, una aplicación de escritorio de transcripción offline para Linux. El artefacto principal es Parakeet Ultra, un modelo derivado de moondream/parakeet-ultra (a su vez un post-entrenamiento de nvidia/parakeet-tdt-0.6b-v3) convertido al formato ggml de la librería libparakeet incluida en whisper.cpp v1.9.5. El resultado son ficheros binarios ejecutables con `parakeet-cli` en CPU, sin dependencia de GPUs ni de frameworks de deep learning pesados.

El modelo mantiene la arquitectura TDT (Token-and-Duration Transducer) y el tokenizador del original de NVIDIA, con aproximadamente 0,6 mil millones de parámetros, y cubre 25 idiomas europeos con detección automática de idioma. La relevancia actual reside en que ofrece un ASR de calidad cercana al estado del arte (1,80 % WER en LibriSpeech test-clean) en un binario de 416 MB cuantizado a Q4_K, lo que lo hace viable en equipos de escritorio modestos y en entornos sin conectividad.

El repositorio incluye dos cuantizaciones listas para usar (Q4_K y Q8_0), el script de conversión en NumPy y las sumas SHA-256 de cada fichero, lo que facilita la verificación de integridad en despliegues de producción. La licencia es CC-BY-4.0, heredada del modelo original de Moondream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), transformer encoder-decoder con predictor de duraciones |
| Parametros totales | ~0,6 mil millones (heredados de nvidia/parakeet-tdt-0.6b-v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento en la implementación ggml) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q4_K |
| Idiomas soportados | 25 idiomas europeos: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ggml binario (compatible con whisper.cpp libparakeet); pesos originales en safetensors HF |
| Tamano del repo | 1,1 GB |
| Tarea | automatic-speech-recognition |
| Deteccion de idioma | si, integrada |

## Arquitectura y entrenamiento

Parakeet Ultra es un modelo TDT, una variante de los transducers RNN que predice conjuntamente tokens y duraciones, lo que permite decodificación no autoregresiva por tramas y un alineamiento temporal explícito. La arquitectura y el tokenizador son idénticos a nvidia/parakeet-tdt-0.6b-v3; Moondream aplicó un post-entrenamiento adicional sobre esa base, y AshBuk únicamente ha realizado la conversión de formato y la cuantización, sin reentrenar pesos.

La conversión se realiza con `convert-parakeet-ultra.py`, que solo requiere NumPy. El script toma como plantilla `ggml-parakeet-tdt-0.6b-v3-f16.bin` de ggml-org/parakeet-GGUF y conserva la cabecera, el banco de filtros mel, la ventana, las duraciones TDT y el vocabulario, sustituyendo cada tensor por el tensor homónimo del modelo Ultra. El mapeo de nombres HF a NeMo proviene de transcribe.cpp (MIT). Una innovación destacable es la omisión de la cabeza de detección de actividad de voz (VAD) de Ultra, que no tiene contrapartida en libparakeet; como consecuencia, los audios de más de 30 segundos no se segmentan por actividad de voz como en el runtime original de Moondream. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset de post-entrenamiento.

## Capacidades

- Transcripción de voz a texto en 25 idiomas europeos con detección automática de idioma.
- Decodificación TDT con alineamiento temporal, útil para subtitulado y marcas de tiempo.
- Ejecución en CPU mediante `parakeet-cli` de whisper.cpp, sin GPU.
- Procesamiento offline completo, sin llamadas a servicios externos.
- Integración con la aplicación Dabri mediante `dabri model set parakeet-ultra-q4_k`.
- Cuantizaciones Q4_K y Q8_0 verificables por SHA-256.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de visión, audio generativo ni modo thinking.

## Casos de uso

- Transcripción offline en escritorio Linux: la aplicación Dabri descarga el binario Q4_K de 416 MB y transcribe audio local sin conexión, adecuado para entornos con requisitos de privacidad.
- Subtitulado automático de vídeo en 25 idiomas europeos: el alineamiento temporal del decoder TDT permite generar marcas de tiempo por segmento para herramientas de subtitulado.
- Actas de reuniones multilingües: la detección automática de idioma permite procesar grabaciones donde los participantes alternan entre, por ejemplo, español, inglés y alemán sin configurar el idioma manualmente.
- Dictado por voz en editores de texto: la latencia baja en CPU y el tamaño reducido del modelo lo hacen apto para dictado en tiempo casi real en portátiles sin GPU.
- Indexación y búsqueda de archivos de audio: transcripción masiva de archivos en un servidor sin GPU para alimentar motores de búsqueda sobre el contenido hablado.
- Cumplimiento normativo y archivado: transcripción de llamadas o reuniones en infraestructura on-premise, sin enviar audio a terceros, con licencia CC-BY-4.0 que permite uso comercial con atribución.
- Prototipado de pipelines ASR: el script de conversión en NumPy y los binarios ggml permiten integrar el modelo en herramientas C/C++ ligeras sin dependencias de PyTorch.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en LibriSpeech test-clean (2620 utterances) con el normalizador `tests/librispeech-parakeet` de whisper.cpp y `parakeet-cli` en CPU:

| Modelo / cuantizacion | WER LibriSpeech test-clean |
|---|---|
| Parakeet Ultra F16 | 1,80 % |
| Parakeet Ultra Q4_K | 1,81 % |
| Parakeet Ultra Q8_0 | 1,45 % (sobre 776 utterances) |
| ggml-parakeet-tdt-0.6b-v3 Q8_0 | 1,95 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo es exclusivamente ASR.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo soportado; la inferencia se ejecuta en CPU. En GPU, una estimación orientativa sería de 1 a 2 GB según cuantización, pero no está documentada.
- GPU recomendadas: no disponibles; el modelo está diseñado para CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de memoria si se portara el runtime, aunque el soporte oficial es CPU.
- Opciones de despliegue: `parakeet-cli` de whisper.cpp v1.9.5, aplicación Dabri, integración en pipelines C/C++ mediante libparakeet.
- Almacenamiento: 416 MB (Q4_K) o 669 MB (Q8_0).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER LibriSpeech test-clean | Licencia | Formato |
|---|---|---|---|---|---|
| Dabri Parakeet Ultra Q4_K | ~0,6 B | 25 europeos | 1,81 % | CC-BY-4.0 | ggml |
| ggml-org parakeet-tdt-0.6b-v3 Q8_0 | ~0,6 B | 25 europeos | 1,95 % | CC-BY-4.0 | ggml |
| Whisper large-v3 | ~1,55 B | ~99 | no disponible en esta ficha | MIT | ggml, safetensors |
| Whisper small | ~244 M | ~99 | no disponible en esta ficha | MIT | ggml, safetensors |

La comparación con Whisper se ofrece por categoría (ASR multilingüe ejecutable en CPU con whisper.cpp), pero no se dispone de cifras de WER comparables en la información proporcionada para esos modelos.

## Limitaciones y advertencias

- La cabeza de detección de actividad de voz de Ultra se ha omitido en la conversión; los audios de más de 30 segundos no se segmentan por VAD como en el runtime original de Moondream.
- Solo cubre 25 idiomas europeos; no soporta asiático, árabe ni lenguas no europeas.
- Es un modelo exclusivamente ASR: no genera texto libre, no razona y no soporta tool calling.
- Riesgo de alucinación en audio con ruido, música o habla solapada; no se han publicado evaluaciones en dominios ruidosos.
- Sesgos lingüísticos y acústicos heredados del modelo base de NVIDIA y del post-entrenamiento de Moondream; no documentados en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial pero exige atribución a Moondream; el script de conversión es MIT.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es mínima.
- No se documentan métricas de latencia ni de throughput, lo que dificulta planificar despliegues en producción.
- La fecha de creación del repositorio (2026-11-19) debe verificarse antes de citarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AshBuk/dabri-models
- Modelo base en Hugging Face: https://huggingface.co/moondream/parakeet-ultra
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversión ggml de referencia: https://huggingface.co/ggml-org/parakeet-GGUF
- Aplicación Dabri: https://github.com/AshBuk/dabri
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- transcribe.cpp (mapeo de nombres): https://github.com/handy-computer/transcribe.cpp
