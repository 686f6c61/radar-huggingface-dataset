# loom-ai-org/zipformer-small-loom

## Resumen

Zipformer-small-loom es una exportación al formato GGUF del modelo de reconocimiento automático del habla (ASR) `pkufool/zipformer-small`, desarrollado originalmente por Xiaomi dentro del ecosistema Next-gen Kaldi y descrito en el paper arXiv:2310.11230. El modelo emplea una arquitectura de encoder transformer multi-rate con un transductor sin estado (stateless transducer) y está entrenado para transcribir audio en chino y en inglés. La exportación la mantiene el proyecto loom-ai-org y se distribuye lista para ejecutarse con el motor loom.cpp a través de la librería `loom-py-rt`.

El interés de esta ficha es práctico: se trata de un modelo compacto de 34,8 millones de parámetros que cabe holgadamente en CPU y en GPUs integradas, con archivos de 140 MB (F32) y 58 MB (Q8_0), lo que lo hace adecuado para transcripción local en entornos con recursos limitados. La exportación a GGUF autocontenido incluye el grafo, el tokenizador y el script de ejecución, de modo que no depende de frameworks de inferencia externos.

La versión publicada corresponde al checkpoint no streaming: procesa el clip completo en una sola pasada. Para streaming real existe una variante separada (`zipformer-small-streaming-loom`) que decodifica en fragmentos de 640 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multi-rate con transductor sin estado (Zipformer small, Next-gen Kaldi) |
| Parametros totales | 34.833.827 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa el clip completo en una pasada; el coste crece más rápido que la duración del audio) |
| Tipos de cuantizacion | F32 y Q8_0 (cuantización de pesos de convolución y proyección) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (autocontenido: grafo, tokenizador y driver embebidos) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer de Xiaomi descrita en arXiv:2310.11230: un encoder transformer multi-rate que opera a varias resoluciones temporales y una cabeza de transductor sin estado para la decodificación. El checkpoint original incluye también una cabeza CTC que, según el autor, es menos precisa (5,12 % de WER en LibriSpeech test-clean frente a 3,78 % del transductor); esa cabeza no se incluye en los archivos exportados. La entrada es audio mono a 16 kHz y la salida es texto sin marcas de tiempo (un único segmento que cubre todo el clip).

La exportación la genera `loom-exporter` y produce un GGUF autocontenido con las topologías de grafo, el tokenizador y el driver de ejecución. El archivo F32 conserva los parámetros sin modificar y reproduce token a token la búsqueda greedy de referencia del modelo original en los 73 clips de prueba, con una salida del encoder equivalente hasta ~3e-5. Los archivos cuantizados empaquetan los pesos de convolución y proyección. No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (transcripción) en chino e inglés con un único modelo.
- Decodificación por transductor sin estado con búsqueda greedy.
- Procesamiento por lotes del clip completo en una pasada (no streaming en este checkpoint).
- Integración con detección de voz (Silero VAD) para segmentar audio largo en pausas mediante el flujo de streaming de la API de loom-py.
- Inferencia en CPU (x86 y Apple silicon), Vulkan y Metal; CUDA no probado.
- Sin soporte de selección de idioma: el argumento `language=` se ignora.
- Sin marcas de tiempo por segmento: la salida `segments` es un único intervalo que cubre todo el clip.
- No dispone de tool calling, capacidades de agente, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo procesa clips de hasta decenas de segundos en CPU de portátil (16 s en ~2,2 s con 4 hilos), lo que permite transcribir grabaciones cortas sin enviar audio a la nube.
- Subtitulado de vídeos cortos en chino e inglés: con archivos de 58 MB en Q8_0 y una penalización de WER mínima (7,30–7,39 % frente a 7,22 % en F32), se puede desplegar en portátiles y equipos de gama baja para generar texto base que luego se postprocesa.
- Preprocesado de corpus de voz para investigación: la fidelidad del F32 respecto a la referencia (idéntico token a token en los 73 clips de prueba) lo hace útil para generar transcripciones de referencia en pipelines de evaluación ASR.
- Dictado y comandos de voz en aplicaciones de escritorio: al ejecutarse en CPU y en GPUs integradas (Vulkan en Radeon Vega 3 a 3,8x en F32 y 6,4x en Q8_0 en tiempo real), encaja en asistentes locales sin GPU dedicada.
- Transcripción de audio largo por segmentación con VAD: dividiendo el audio en pausas con `silero-vad-loom` se evitan los costes cuadráticos observados (60 s tardan 9,8 s y 1,8 GB; 120 s, 25 s y 3,4 GB).
- Filtrado y moderación de contenido hablado: la transcripción local permite clasificar audio sin depender de servicios externos, con la salvedad de normalizar mayúsculas y puntuación antes de comparar.
- Prototipado de sistemas bilingües zh/en: un solo modelo cubre ambos idiomas, lo que simplifica el despliegue en productos con usuarios de las dos comunidades lingüísticas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| WER F32 (73 clips de prueba) | 7,22 % |
| WER Q8_0 (CPU/Vulkan/Metal) | 7,30 % a 7,39 % |
| Transcripciones idénticas a F32 (Q8_0) | 63 a 65 de 73 |
| Latencia, 16 s de audio, CPU 4 hilos | ~2,2 s |
| Latencia, 60 s de audio, CPU 4 hilos | ~9,8 s, 1,8 GB |
| Latencia, 120 s de audio, CPU 4 hilos | ~25 s, 3,4 GB |
| Velocidad en M1 Pro | 27x tiempo real (CPU F32), 13x (Metal F32) |
| Velocidad en Radeon Vega 3 | 3,8x (F32), 6,4x (Q8_0); 7x en CPU del mismo equipo |
| WER CTC en LibriSpeech test-clean (referencia upstream, cabeza no incluida) | 5,12 % frente a 3,78 % del transductor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, por tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM: no requiere GPU; en CPU el consumo de memoria crece con la duración del audio (1,8 GB para 60 s y 3,4 GB para 120 s con 4 hilos).
- GPU recomendadas: no hay recomendación específica; el autor probó Metal en M1 Pro (más lento que la CPU: 13x frente a 27x en tiempo real) y Vulkan en una iGPU Radeon Vega 3. CUDA no se ha probado.
- Cabe en cualquier GPU de consumo e incluso en GPUs integradas; el cuello de botella es la CPU y la memoria del sistema, no la VRAM.
- Despliegue: `loom-py-rt` (PyPI) sobre el motor loom.cpp; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: ver la tabla de benchmarks; en CPU de portátil con 4 hilos, aproximadamente 7x tiempo real en clips cortos y degradación superlineal en clips largos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zipformer-small-loom (esta ficha) | 34,8 M | zh, en | GGUF | apache-2.0 | No streaming; WER 7,22 % en sus 73 clips |
| zipformer-small-streaming-loom | no disponible | zh, en | GGUF | apache-2.0 | Variante streaming en fragmentos de 640 ms |
| pkufool/zipformer-small (modelo base) | 34,8 M | zh, en | no disponible | apache-2.0 | Incluye cabeza CTC además del transductor |

No se dispone de datos de benchmarks comparables con otros modelos ASR en la información proporcionada, por lo que la comparación se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- No es streaming: procesa el clip completo en una pasada; para tiempo real hay que usar la variante streaming.
- El coste crece más rápido que la duración del audio; se recomienda segmentar con VAD los audios largos.
- En M1 Pro, Metal es más lento que la CPU (13x frente a 27x en tiempo real); CUDA no está validado.
- El idioma no es seleccionable: el argumento `language=` se ignora, y el modelo decodifica en el idioma que aprendió de los datos.
- Mayúsculas y puntuación dependen de los datos de entrenamiento: el inglés sale mayoritariamente en mayúsculas y sin puntuar, a veces con puntuación y capitalización mixtas; hay que normalizar antes de comparar.
- Sin marcas de tiempo: `segments` es un único intervalo que cubre todo el clip.
- Solo se incluye la cabeza de transductor; la cabeza CTC, más precisa según upstream, no está en los archivos.
- La cuantización Q8_0 apenas aporta velocidad en CPU x86 y reduce como máximo un 7 % la memoria de CPU, porque la memoria de trabajo de la atención no cambia.
- Riesgo de alucinación y errores en audio con ruido, acentos o dominios alejados del entrenamiento: no se documentan sesgos específicos en la información disponible.
- Licencia apache-2.0, que permite uso comercial; se hereda del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/zipformer-small-loom
- Modelo base: https://huggingface.co/pkufool/zipformer-small
- Paper de Zipformer: https://arxiv.org/abs/2310.11230
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Repositorio loom-py: https://github.com/loom-ai-org/loom-py
- Variante streaming: https://huggingface.co/loom-ai-org/zipformer-small-streaming-loom
- VAD Silero para loom: https://huggingface.co/loom-ai-org/silero-vad-loom
