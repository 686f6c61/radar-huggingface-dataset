# debdut/koyal-hi-120m-gguf-mixed_3_4

## Resumen

`koyal-hi-120m-gguf-mixed_3_4` es una conversión y cuantización en formato GGUF del modelo `adalat-ai/koyal-hi-120m-1.0`, un modelo de reconocimiento automático del habla (ASR) en hindi escrito en devanagari. Lo publica el usuario de Hugging Face `debdut` y está pensado para su uso con `transcribe-cpp` y runtimes GGUF que soporten la arquitectura `parakeet`.

El modelo original emplea una arquitectura híbrida Conformer con cabezales TDT y CTC (17 capas, `d_model=512`, 80 filtros mel, stride x4 y duraciones de 0 a 4), con aproximadamente 119,8 millones de parámetros. La versión cuantizada ocupa 87,6 MB en disco, lo que lo hace adecuado para inferencia en CPU o en dispositivos con recursos limitados.

Su relevancia radica en ofrecer una alternativa ligera y de código abierto para transcripción offline de audio de 16 kHz mono en hindi, preservando puntuación y numerales (ortografía rica) mediante decodificación greedy TDT. No obstante, la ficha pública carece de información sobre licencia, idiomas adicionales, benchmarks y detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, stride x4, duraciones 0-4) |
| Parametros totales | 119.807.110 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | GGUF `mixed_3_4` (mezcla de cuantizaciones de 3 y 4 bits según el nombre del fichero) |
| Idiomas soportados | Hindi (devanagari) |
| Licencia | No disponible |
| Formato de pesos | GGUF (`koyal-hi-120m-mixed_3_4.gguf`, 87,6 MB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer híbrida con dos cabezales de decodificación: TDT (Token-and-Duration Transducer) y CTC. El Conformer combina bloques de auto-atención con convoluciones, lo que resulta habitual en ASR por su capacidad para modelar dependencias locales y globales en la secuencia de audio. La configuración indicada incluye 17 capas, dimensión de modelo 512, extracción de 80 características mel, un factor de reducción temporal (stride) de 4 y un rango de duraciones de 0 a 4 tokens por paso en el cabezal TDT.

La decodificación TDT greedy permite transcribir sin necesidad de un modelo de lenguaje externo, y el modelo preserva puntuación y numerales en la salida (ortografía rica). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones adicionales más allá de la combinación TDT-CTC.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en hindi (devanagari).
- Entrada de audio de 16 kHz mono.
- Decodificación greedy TDT con salida que preserva puntuación y numerales.
- Cabezal CTC adicional como alternativa de decodificación.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio generativo).
- Capacidades multilingües: limitadas al hindi según la model card; no se indican otros idiomas.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y llamadas en hindi: el modelo procesa audio de 16 kHz mono de forma offline y devuelve texto con puntuación, útil para generar actas o resúmenes posteriores en entornos sin conexión.
- Subtitulado de vídeo en hindi: al preservar puntuación y numerales, facilita la generación de subtítulos legibles para contenido educativo o informativo.
- Atención al cliente en hindi: integrado en un pipeline de ASR para transcribir llamadas y alimentar un sistema de análisis de sentimiento o búsqueda en transcripciones.
- Archivado y búsqueda de audio histórico: transcripción masiva de grabaciones en hindi para indexarlas y permitir búsquedas por texto.
- Aplicaciones en dispositivos con recursos limitados: con 87,6 MB en GGUF y ~120 M de parámetros, puede ejecutarse en CPU o en hardware embebido mediante `transcribe-cpp`.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en contextos de habla hindi.
- Investigación en ASR de bajos recursos: base ligera para fine-tuning o evaluación de técnicas de cuantización en hindi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en la cuantización `mixed_3_4` (fichero de 87,6 MB más overhead de runtime); en FP32 el modelo original rondaría los 480 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090. Funciona en GPUs consumer antiguas y en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna o antigua.
- Opciones de despliegue: `transcribe-cpp` y runtimes GGUF que soporten la arquitectura `parakeet` (según la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| koyal-hi-120m-gguf-mixed_3_4 | ~120 M | Audio 16 kHz mono, ventana no especificada | Hindi | No disponible | GGUF |
| adalat-ai/koyal-hi-120m-1.0 (original) | ~120 M | Audio 16 kHz mono | Hindi | No disponible | Pesos originales (no especificado) |
| Whisper small (referencia) | ~244 M | Ventanas de 30 s | Multilingüe | MIT | Safetensors, GGUF, etc. |
| Whisper tiny (referencia) | ~39 M | Ventanas de 30 s | Multilingüe | MIT | Safetensors, GGUF, etc. |

Nota: los datos de Whisper se incluyen como referencia general de la categoría; no se dispone de comparativas publicadas específicas entre este modelo y alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin verificar los términos del modelo original `adalat-ai/koyal-hi-120m-1.0`.
- Solo soporta hindi en devanagari; no se documentan otros idiomas ni variantes dialectales.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede producir palabras inexistentes en audio ruidoso o con acentos no representados en entrenamiento.
- No se han publicado benchmarks, por lo que el rendimiento real frente a Whisper u otros ASR no está verificado.
- La cuantización `mixed_3_4` puede degradar la precisión respecto al modelo original; no se documenta la pérdida de WER.
- Requiere un runtime compatible con la arquitectura `parakeet` en GGUF (`transcribe-cpp`); el soporte en otras herramientas GGUF no está garantizado.
- Sin información sobre sesgos, composición del dataset ni condiciones de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no verificables.

## Enlaces

- Hugging Face (versión GGUF): https://huggingface.co/debdut/koyal-hi-120m-gguf-mixed_3_4
- Modelo original: https://huggingface.co/adalat-ai/koyal-hi-120m-1.0
- Runtime mencionado: `transcribe-cpp` (sin URL proporcionada en la información disponible)
