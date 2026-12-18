# debdut/bn-regional-asr-300m-gguf-fp16

## Resumen

bn-regional-asr-300m-gguf-fp16 es una conversión a formato GGUF en precisión F16 del modelo cykyy/bn-regional-asr-300m, un sistema de reconocimiento automático del habla (ASR) especializado en bengalí con soporte para 12 dialectos regionales. Lo publica el usuario debdut en Hugging Face y está pensado para su uso con el runtime transcribe.cpp, una alternativa ligera a los motores de inferencia ASR habituales.

El modelo emplea la arquitectura omniasr_ctc, con 24 capas, dimensión de modelo de 1024 y un vocabulario de 10288 tokens, lo que da un total de aproximadamente 326 millones de parámetros. Su tamaño reducido (678,1 MB en disco en F16) y su tiempo de carga de 0,32 s lo hacen adecuado para despliegues en dispositivos con recursos limitados o para transcripción en tiempo real.

Su relevancia radica en cubrir un nicho poco atendido: ASR en bengalí con variabilidad dialectal, en un formato (GGUF) directamente consumible por herramientas de inferencia locales. No obstante, las métricas publicadas por el autor muestran un WER del 39,47 % en el conjunto de evaluación, lo que indica que la precisión es limitada y debe validarse antes de usos en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | omniasr_ctc (24 capas, d_model=1024) |
| Parámetros totales | 325.982.768 (~326 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16 (GGUF) |
| Idiomas soportados | Bengalí (bn), escritura bengalí, 12 dialectos regionales |
| Licencia | no disponible |
| Formato de pesos | GGUF (F16) |
| Vocabulario | 10288 tokens |
| Tamaño en disco | 678,1 MB |
| Runtime objetivo | transcribe.cpp |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura omniasr_ctc, un diseño de tipo CTC (Connectionist Temporal Classification) orientado a transcripción de voz a texto. Cuenta con 24 capas y una dimensión de modelo de 1024, con un vocabulario de 10288 tokens que cubre caracteres y unidades del bengalí. Al ser un modelo CTC, no emplea decodificación autorregresiva, lo que simplifica la inferencia y reduce la latencia.

Esta ficha corresponde a una conversión a GGUF F16 del modelo original cykyy/bn-regional-asr-300m, realizada por debdut para el runtime transcribe.cpp. No se dispone de información sobre el corpus de entrenamiento, el número de horas de audio utilizadas, la composición del dataset ni si se aplicaron técnicas de ajuste fino o regularización específicas para los 12 dialectos regionales. Tampoco hay datos sobre innovaciones técnicas adicionales más allá de la propia arquitectura CTC y el formato de empaquetado GGUF.

## Capacidades

- Reconocimiento automático del habla en bengalí (bn) con escritura bengalí.
- Soporte para 12 dialectos regionales del bengalí, según indica la model card.
- Transcripción de audio a texto mediante arquitectura CTC, sin decodificación autorregresiva.
- Inferencia optimizada para el runtime transcribe.cpp con pesos en formato GGUF F16.
- Carga rápida (0,32 s) y tamaño reducido (678,1 MB), apto para entornos con poca memoria.
- No se documentan capacidades de traducción, diarización de hablantes, puntuación automática ni detección de idioma.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).

## Casos de uso

- Transcripción de audio en bengalí para aplicaciones de accesibilidad: el modelo convierte grabaciones de voz en texto bengalí con un runtime ligero (transcribe.cpp), adecuado para generar subtítulos o dictado en dispositivos con recursos limitados.
- Procesamiento de llamadas de atención al cliente en bengalí: al soportar 12 dialectos regionales, puede emplearse para transcribir conversaciones telefónicas y alimentar sistemas de análisis de calidad o búsqueda de texto en grabaciones.
- Archivado y búsqueda de contenido audiovisual: la transcripción a texto permite indexar grabaciones en bengalí (radio, podcast, vídeo) para búsqueda por palabras clave, aprovechando el tamaño reducido del modelo para procesar lotes en CPU.
- Integración en pipelines de subtitulado local: con 678,1 MB en F16 y carga en 0,32 s, puede desplegarse en servidores modestos o incluso en equipos de escritorio para generar subtítulos de forma offline.
- Investigación lingüística sobre variación dialectal: el soporte declarado de 12 dialectos lo hace útil para estudios comparativos de reconocimiento en distintas variedades del bengalí, siempre que se valide su precisión por dialecto.
- Prototipado de asistentes de voz en bengalí: como componente ASR en una cadena de voz a texto más razonamiento, permite construir demos locales sin depender de APIs en la nube, aunque con la cautela del WER elevado.
- Evaluación de motores ASR alternativos: sirve como referencia para comparar transcribe.cpp frente a otros runtimes (whisper.cpp, vLLM con modelos Whisper) en tareas de bengalí.

## Benchmarks y rendimiento

El autor publica métricas sobre `eval_data/manifest.json` para `bn` con 8 clips y 101,94 s de audio, ejecutadas con `/tmp/bench_gguf`:

| Métrica | Valor |
|---|---|
| Tamaño en disco | 678,1 MB |
| Tiempo de carga | 0,32 s |
| RTFx | 2,61x |
| WER global (bn) | 39,47 % |
| CER global (bn) | 10,68 % |

| Idioma | WER % | CER % |
|---|---:|---:|
| bn | 39,47 | 10,68 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con Whisper u otros modelos ASR) en la información disponible. El conjunto de evaluación es muy pequeño (8 clips), por lo que estas cifras deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1 GB en F16 (pesos de 678,1 MB más buffers de activación y audio), según el runtime transcribe.cpp.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no se requiere hardware de gama alta. Funciona en CPU sin problemas por su tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.), e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: transcribe.cpp (runtime objetivo declarado). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, ya que el modelo es ASR CTC y no un LLM.
- Latencia y throughput estimados: RTFx de 2,61x según el autor, es decir, procesa audio unas 2,6 veces más rápido que tiempo real en el entorno de benchmark; el tiempo de carga es de 0,32 s.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa de la categoría (ASR multilingüe o específico de idioma), podrían considerarse modelos como Whisper (OpenAI) o variantes de MMS (Meta), pero no hay métricas de este modelo frente a ellos en la información disponible.

| Modelo | Parámetros | Contexto | WER (bn) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bn-regional-asr-300m-gguf-fp16 | ~326 M | no disponible | 39,47 % (8 clips) | no disponible | GGUF, HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Precisión limitada: el WER del 39,47 % en bengalí es alto para la mayoría de aplicaciones de producción; el CER del 10,68 % es más moderado, pero el conjunto de evaluación es muy pequeño (8 clips, 101,94 s).
- Evaluación insuficiente: no hay benchmarks con conjuntos estándar ni desglose por dialecto, por lo que el rendimiento en los 12 dialectos declarados no está verificado.
- Licencia no disponible: no se indica la licencia del modelo ni la del original cykyy/bn-regional-asr-300m, lo que impide confirmar si el uso comercial está permitido; debe consultarse con el autor antes de usarlo en producción.
- Idiomas: solo bengalí con escritura bengalí; no se documenta soporte para otros idiomas ni para mezcla de idiomas.
- Riesgo de alucinación y errores de transcripción: como todo modelo ASR, puede producir transcripciones incorrectas o inventar texto en audio ruidoso o con acentos no representados en el entrenamiento.
- Dependencia de runtime: está empaquetado específicamente para transcribe.cpp; no se garantiza compatibilidad con otros motores GGUF.
- Metadatos incompletos: la ficha del Hub no incluye pipeline, licencia ni idiomas en los metadatos, y el repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- Sin información de entrenamiento: se desconocen los datos de entrenamiento, el número de horas de audio y la composición del dataset, lo que dificulta evaluar sesgos y cobertura dialectal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/bn-regional-asr-300m-gguf-fp16
- Modelo original: https://huggingface.co/cykyy/bn-regional-asr-300m
