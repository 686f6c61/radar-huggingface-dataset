# debdut/ufakzeka-kulak-gguf-q6

## Resumen

ufakzeka-kulak (GGUF Q6) es una conversión al formato GGUF del modelo de reconocimiento automático de voz (ASR) `ufakai/ufakzeka-kulak`, publicada por el usuario debdut. Se trata de un modelo FastConformer con decodificación TDT (Token-and-Duration Transducer) orientado a la transcripción de audio en turco (`tr`), empaquetado específicamente para su uso con `transcribe-cpp`, un runtime de inferencia en C++ para modelos de transcripción.

Con 31.307.142 parámetros y un tamaño en disco de 31,7 MB en cuantización Q6, el modelo está diseñado para inferencia muy ligera y rápida: la model card reporta un RTFx de 45,5 (más de 45 veces más rápido que tiempo real) y un tiempo de carga de 0,04 s. Su relevancia radica en que permite transcripción de voz en turco en entornos con recursos muy limitados, sin necesidad de GPU, integrándose en pipelines locales mediante `transcribe-cpp`.

La información pública disponible es escasa: el repositorio tiene 0 descargas y 0 likes, no se especifica licencia ni pipeline en los metadatos del Hub, y la model card se limita a datos de formato, benchmark y uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (transducer) |
| Parametros totales | 31.307.142 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K / Q8_0 (GGUF) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer con decodificador TDT (Token-and-Duration Transducer), un esquema de reconocimiento de voz que predice conjuntamente tokens y su duración, lo que permite decodificación no autorregresiva más rápida que un transducer clásico y más precisa que CTC en muchos casos. Los metadatos del Hub indican 31.307.142 parámetros totales, coherentes con un modelo ASR compacto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de ajuste (RLHF, DPO u otras) ni innovaciones adicionales más allá de la propia arquitectura FastConformer-TDT. La model card únicamente documenta el formato de exportación (GGUF Q6_K/Q8_0), el runtime objetivo (`transcribe-cpp`) y las métricas de rendimiento.

## Capacidades

- Reconocimiento automático de voz (transcripción de audio a texto) en turco.
- Decodificación TDT, que combina predicción de tokens y duraciones para transcripción eficiente.
- Inferencia en CPU mediante `transcribe-cpp`, con tiempos de carga muy bajos (0,04 s reportados).
- Rendimiento en tiempo real muy alto: RTFx de 45,5 según la model card.
- No se documentan capacidades de traducción, diarización, puntuación, marcas de tiempo ni tool calling.
- Soporte multilingüe limitado al turco (`tr`) según la model card.

## Casos de uso

- Transcripción de reuniones y notas de voz en turco: el modelo puede procesar audio grabado y convertirlo a texto en CPU, con un RTFx de 45,5 que permite transcribir horas de audio en minutos.
- Subtitulado y accesibilidad: integrado en un pipeline local con `transcribe-cpp`, permite generar subtítulos en turco para vídeos sin depender de servicios en la nube.
- Procesamiento de audio en dispositivos con recursos limitados: con 31,7 MB en disco y carga en 0,04 s, es adecuado para Raspberry Pi, portátiles antiguos o contenedores pequeños.
- Atención al cliente con voz: como componente ASR en un sistema de IVR o call center en turco, transcribiendo las llamadas para su posterior análisis o enrutamiento.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de grabaciones en turco para indexar y buscar por texto.
- Pipelines de investigación en ASR: al ser un modelo compacto y reproducible en GGUF, sirve como baseline ligero para experimentos de reconocimiento de voz en turco.
- Integración en aplicaciones de escritorio offline: transcripción local sin conexión a internet, útil en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Datos reportados en la model card del autor:

| Metrica | Valor |
|---|---|
| Tamano en disco | 31,7 MB |
| Memoria pico | no disponible |
| Tiempo de carga | 0,04 s |
| RTFx | 45,5 |
| WER global | 8,76 % |
| CER global | 2,54 % |
| WER/CER por idioma (`tr`) | 8,76 % WER / 2,54 % CER |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo pesa 31,7 MB en disco y está pensado para ejecución en CPU con `transcribe-cpp`.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. No se documentan requisitos de GPU.
- Cabe en cualquier equipo consumer, incluidos dispositivos embebidos y Raspberry Pi, dado su tamaño reducido.
- Opciones de despliegue: `transcribe-cpp` (runtime documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR GGUF de este tipo.
- Latencia y throughput: RTFx de 45,5 y tiempo de carga de 0,04 s según la model card. No se reporta memoria pico.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoría (modelos ASR compactos para turco o FastConformer-TDT en GGUF). No disponible.

## Limitaciones y advertencias

- Licencia no especificada en los metadatos del Hub ni en la model card: no se puede confirmar el uso comercial sin consultar el repositorio upstream (`ufakai/ufakzeka-kulak`).
- Soporte limitado al turco: no hay evidencia de capacidades multilingües.
- WER de 8,76 % en turco: puede ser insuficiente para aplicaciones que requieran transcripción de alta precisión sin revisión humana.
- Riesgo de errores en audio con ruido, acentos marcados o vocabulario técnico no visto en entrenamiento; no se documentan condiciones de evaluación.
- No se documentan características como puntuación, marcas de tiempo, diarización ni normalización de texto.
- Repositorio con 0 descargas y 0 likes: ecosistema y soporte comunitario muy limitados; conviene validar el modelo en el caso de uso concreto antes de llevarlo a producción.
- La model card no detalla sesgos conocidos ni limitaciones de contexto; la información disponible es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/ufakzeka-kulak-gguf-q6
- Modelo upstream: `ufakai/ufakzeka-kulak` (referenciado en la model card; no se proporciona URL directa en la información disponible)
