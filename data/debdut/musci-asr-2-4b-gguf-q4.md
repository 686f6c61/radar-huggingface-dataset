# debdut/musci-asr-2.4b-gguf-q4

## Resumen

Musci-ASR-2.4B (GGUF q4) es una conversión cuantizada a 4 bits del modelo de reconocimiento automático del habla Musci-research/Musci-ASR-2.4B, publicada por el usuario debdut en Hugging Face. El modelo original cuenta con 2.418.859.920 parámetros y está orientado a la transcripción de audio en inglés, empleando una arquitectura propia identificada como "musci" con un frontend de tipo Whisper (banco de filtros mel de 128 bins) y un tokenizador basado en el vocabulario de Qwen3 GPT-2.

La relevancia de esta ficha radica en que ofrece una versión GGUF Q4_0 de apenas 1371,61 MB, pensada para ejecución local en hardware modesto. El autor reporta métricas de referencia obtenidas con una conversión equivalente en MLX q4: WER del 7,69 % y CER del 3,38 % en inglés, con un RTFx de 20,9x y un pico de memoria Metal de 1806,2 MB. No obstante, la herramienta de benchmark GGUF del autor todavía no soporta la arquitectura "musci", por lo que no hay verificación de rendimiento directa sobre el fichero GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | musci (transformer con frontend mel tipo Whisper; detalles internos no disponibles) |
| Parametros totales | 2.418.859.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (4 bits, GGUF); el repositorio contiene 395 tensores Q4_0, 442 F32 y 3 F16 |
| Idiomas soportados | ingles (en, escritura latina) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero musci-asr-2.4b-q4.gguf, 1371,61 MB, 840 tensores) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base más allá de la designación "musci" y de los componentes preservados en la conversión: un frontend con banco de filtros mel de 128 bins (heredado del esquema Whisper), ventana y tokenizador de tipo Qwen3 GPT-2, y parámetros de ventana `n_window=50` y `n_window_infer=800`. También se conserva la capacidad de marcas de tiempo (`stt.capability.timestamps`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión a GGUF Q4_0 mantiene los metadatos y el frontend del modelo original, de modo que la inferencia debe respetar el preprocesado mel de 128 bins. El autor advierte que su herramienta `/tmp/bench_gguf` todavía no soporta la arquitectura "musci", lo que implica que la verificación se limitó a la lectura correcta del fichero con `GGUFReader` (`general.architecture = "musci"`).

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés con salida de texto y marcas de tiempo.
- Transcripción de audio con preprocesado mel de 128 bins compatible con el esquema Whisper.
- Soporte de ventanas de inferencia configurables (`n_window_infer=800`) para audio de mayor duración.
- Capacidad de marcas de tiempo (`stt.capability.timestamps`) preservada en los metadatos.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Transcripción de reuniones y entrevistas en inglés: el modelo procesa audio con ventanas de inferencia de 800 y devuelve marcas de tiempo, lo que facilita la generación de actas alineadas temporalmente.
- Subtitulado automático de vídeo: las marcas de tiempo permiten segmentar la salida y sincronizarla con la pista de vídeo en pipelines de postproducción.
- Dictado por voz en aplicaciones de escritorio: el tamaño reducido del GGUF Q4 (1371,61 MB) permite ejecución local en portátiles sin GPU dedicada.
- Indexación y búsqueda de archivos de audio: transcripción masiva de grabaciones para construir índices de texto consultables, aprovechando el RTFx reportado de 20,9x en MLX.
- Atención al cliente con grabaciones: transcripción de llamadas para análisis de calidad y extracción de información, siempre que el audio esté en inglés.
- Prototipado de asistentes de voz en entornos con recursos limitados: integración en aplicaciones embebidas o de borde donde no es viable un modelo ASR de mayor tamaño.
- Evaluación comparativa de cuantizaciones: uso del fichero Q4_0 como referencia para medir la degradación de WER/CER frente al modelo base en fp16.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de una conversión equivalente en MLX q4 sobre el manifiesto `eval_data/manifest.json` en inglés:

| Metrica | Valor (MLX q4) |
|---|---|
| WER global | 7,69 % |
| CER global | 3,38 % |
| WER (en) | 7,7 % |
| CER (en) | 3,4 % |
| RTFx | 20,9x |
| Carga del modelo | 0,25 s |
| Pico de memoria Metal | 1806,2 MB |

No hay resultados de benchmarks medidos directamente sobre el fichero GGUF Q4_0, ya que la herramienta de benchmark del autor no soporta la arquitectura "musci". Tampoco se han publicado comparativas con otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB para los pesos Q4_0; con overhead de contexto y frontend mel, se recomienda reservar entre 2 y 2,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor reporta un pico de 1806,2 MB en Metal (Apple Silicon) para la versión MLX equivalente.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 4060, RTX 4090 y en Apple Silicon con memoria unificada.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y Ollama en teoría, pero la arquitectura "musci" no está soportada por las herramientas estándar según la propia model card; se requiere un runtime que implemente dicha arquitectura.
- Latencia y throughput: RTFx de 20,9x reportado en MLX q4 (es decir, unas 20,9 veces más rápido que tiempo real); no hay datos de throughput para GGUF.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo emplea un frontend mel de 128 bins similar al de Whisper, pero no se han encontrado métricas de otros modelos ASR para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Musci-ASR-2.4B (GGUF q4) | 2,42 B | no disponible | WER 7,69 % (MLX q4, en) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La arquitectura "musci" no está soportada por las herramientas estándar de GGUF (llama.cpp, Ollama) según la model card, lo que limita el despliegue directo.
- Las métricas de rendimiento proceden de una conversión MLX q4 equivalente, no del fichero GGUF Q4_0; la degradación real de esta cuantización no está verificada.
- Riesgo de alucinación en audio con ruido, acentos no nativos o solapamiento de hablantes, como es habitual en modelos ASR; no hay datos específicos publicados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base Musci-research/Musci-ASR-2.4B.
- No se documentan sesgos conocidos ni limitaciones de contexto específicas.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/debdut/musci-asr-2.4b-gguf-q4
- Modelo base: https://huggingface.co/Musci-research/Musci-ASR-2.4B
