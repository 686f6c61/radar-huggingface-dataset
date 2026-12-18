# debdut/musci-asr-2.4b-bf16

## Resumen

Musci-ASR-2.4B (MLX bf16) es una conversión a Apple MLX en precisión bfloat16 del modelo de reconocimiento automático del habla Musci-research/Musci-ASR-2.4B, publicada por el usuario debdut. El modelo original está orientado a transcripción de audio en inglés y esta versión mantiene las características del modelo base: frontend log-mel de 128 bins estilo Whisper a 16 kHz, atención de ventana en el encoder de audio y plantilla de prompt tipo chat.

Con 2.418.833.792 parámetros en pesos completos y un repositorio de 4,8 GB, el modelo está pensado para ejecutarse en hardware Apple Silicon mediante MLX, sin cuantizar (16 bits por peso). Es relevante porque permite ejecutar un ASR de 2.4B en Mac de forma local, con un rendimiento medido de 14,8x RTFx y un WER del 8,33% en un conjunto de evaluación interno de 8 muestras en inglés. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de audio con frontend log-mel de 128 bins (estilo Whisper) y atención de ventana en el encoder (n_window=50, n_window_infer=800) |
| Parametros totales | 2.418.833.792 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio procesada por ventanas con n_window_infer=800) |
| Tipos de cuantizacion | No cuantizado; bfloat16 (16,00 bits de media) |
| Idiomas soportados | Inglés (en, escritura latina) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, bfloat16) |

## Arquitectura y entrenamiento

El modelo es una conversión MLX del modelo base Musci-research/Musci-ASR-2.4B, orientado a reconocimiento automático del habla. La arquitectura combina un frontend de extracción de características log-mel de 128 bins a 16 kHz (almacenado en feature_extractor.safetensors) con un encoder de audio que emplea atención por ventanas (n_window=50, n_window_infer=800), lo que permite procesar audio largo de forma segmentada. La inferencia utiliza una plantilla de prompt basada en chat (chat_template_default.py) y admite marcadores temporales de audio opcionales de 2 segundos (--time-markers) y un límite de tokens (--max-tokens).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. La conversión a MLX conserva las características del modelo original y añade la ejecución nativa en Apple Silicon con precisión bfloat16.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés a partir de audio a 16 kHz.
- Transcripción con marcadores temporales opcionales de 2 segundos (--time-markers).
- Control del número máximo de tokens generados (--max-tokens).
- Procesamiento de audio por ventanas mediante atención de ventana en el encoder.
- Ejecución local en Apple Silicon mediante la librería MLX.
- Interfaz de línea de comandos (infer_mlx.py) y API de Python (transcribe).
- No se documenta soporte de tool calling, agentes, visión, audio de entrada distinto de ASR ni modo de razonamiento.

## Casos de uso

- Transcripción local en Mac: ejecutar el modelo con MLX para transcribir grabaciones de audio en inglés sin enviar datos a la nube, aprovechando el rendimiento medido de 14,8x RTFx y una carga de 0,42 s.
- Subtitulado con marcas temporales: usar --time-markers para generar transcripciones con marcas de 2 segundos, útiles para sincronizar subtítulos en vídeo o para revisar reuniones.
- Procesamiento por lotes de archivos de audio: integrar la función transcribe en scripts de Python para transcribir carpetas completas de audio a 16 kHz en un flujo local.
- Investigación y evaluación de ASR: emplear el modelo como referencia en experimentos comparativos de reconocimiento del habla en inglés, dado su WER medido del 8,33% y CER del 3,06% en el conjunto interno.
- Prototipado de asistentes de voz en local: usar la salida de texto del ASR como entrada a un pipeline posterior de procesamiento de lenguaje natural en aplicaciones de escritorio para macOS.
- Archivado y búsqueda de contenido hablado: transcribir entrevistas o notas de voz en inglés para indexarlas y hacerlas buscables, con control de longitud mediante --max-tokens.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen del conjunto de evaluación interno del autor (eval_data/manifest.json, inglés, 8 muestras):

| Metrica | Valor |
|---|---:|
| Formato / precision | MLX bfloat16 (16,00 bits de media) |
| Tamano en disco | 4837,8 MB |
| Memoria Metal pico | 5071,6 MB |
| Tiempo de carga | 0,42 s |
| RTFx global | 14,8x |
| WER % / CER % global | 8,33% / 3,06% |
| WER % / CER % en inglés | 8,3% / 3,1% |

No se han publicado resultados de benchmarks estándar (como LibriSpeech, Common Voice o MMLU) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 5 GB (memoria Metal pico medida de 5071,6 MB) para el modelo bf16 sin cuantizar.
- Hardware objetivo: Apple Silicon (MLX); el tamaño en disco es de 4837,8 MB.
- GPU recomendadas: no disponible para GPU NVIDIA/AMD; el modelo está empaquetado para MLX en Apple Silicon.
- Cabe en equipos Apple Silicon con al menos 8 GB de memoria unificada, aunque se recomienda 16 GB para margen operativo.
- Opciones de despliegue: MLX (librería mlx), con CLI infer_mlx.py y API de Python transcribe; descarga mediante hf download con HF_ENDPOINT.
- Latencia y throughput: RTFx medido de 14,8x y tiempo de carga de 0,42 s en el entorno de evaluación del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| debdut/musci-asr-2.4b-bf16 | 2.418.833.792 | No disponible | WER 8,33% (8 muestras, en) | Apache 2.0 | Hugging Face (MLX) |
| Musci-research/Musci-ASR-2.4B | 2.418.833.792 (mismo modelo base) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de ASR de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (en, escritura latina); no se documentan otros idiomas.
- La evaluación se basa en únicamente 8 muestras, por lo que el WER del 8,33% no es estadísticamente representativo.
- El modelo está empaquetado para MLX y Apple Silicon; no se documenta compatibilidad con CUDA, vLLM, llama.cpp u otros motores.
- No se dispone de información sobre sesgos, riesgo de alucinación en transcripciones o comportamiento con audio ruidoso.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base Musci-research/Musci-ASR-2.4B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es limitada.
- Requiere audio de entrada a 16 kHz; no se documenta remuestreo automático.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/musci-asr-2.4b-bf16
- Modelo base: https://huggingface.co/Musci-research/Musci-ASR-2.4B
