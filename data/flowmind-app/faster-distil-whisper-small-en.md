# flowmind-app/faster-distil-whisper-small.en

## Resumen

faster-distil-whisper-small.en es una conversión al formato CTranslate2 del modelo distil-whisper/distil-small.en, una versión destilada del modelo Whisper small de OpenAI especializada en reconocimiento automático del habla (ASR) en inglés. La conversión la realiza el proyecto Systran, autor de faster-whisper, y este repositorio concreto es una copia alojada por flowmind-app para que su aplicación no dependa de repositorios de terceros. Los ficheros son idénticos a los del repositorio original en la revisión `ef77d90526ccd62cde3808ee70626a01e5cf83e4` y la licencia es la del origen (MIT).

El modelo resuelve la transcripción de audio a texto en inglés con un coste computacional reducido frente a Whisper small original, gracias a la destilación de conocimiento. Al estar en formato CTranslate2, está pensado para ejecutarse con la librería faster-whisper, que ofrece inferencia más rápida y con menor uso de memoria que la implementación original de Whisper en PyTorch, y permite ajustar el tipo de cómputo (FP16, INT8, etc.) en el momento de la carga.

Es relevante para desarrolladores que necesitan integrar ASR en inglés en aplicaciones con requisitos de latencia ajustados o en hardware modesto, ya que el modelo destilado mantiene una calidad cercana al original con un coste menor. El repositorio ocupa aproximadamente 0,3 GB y los pesos se guardan en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), destilado, convertido a CTranslate2 |
| Parametros totales | no disponible (modelo destilado de Whisper small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | pesos en FP16; el tipo de computo se puede cambiar al cargar con `compute_type` en CTranslate2 (p. ej. INT8, INT8_FLOAT16, FLOAT32) |
| Idiomas soportados | ingles (sufijo `.en`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo binario de CTranslate2, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es distil-whisper/distil-small.en, una versión destilada de Whisper small de OpenAI. Whisper es un transformer encoder-decoder entrenado para transcripción y traducción de voz; la variante destilada reduce el número de capas del decoder y se entrena con destilación de conocimiento a partir del modelo profesor, lo que disminuye el coste de inferencia manteniendo buena parte de la precisión en inglés. La variante `.en` está especializada exclusivamente en inglés, lo que elimina la tarea de detección de idioma y suele mejorar la calidad en ese idioma frente a la variante multilingüe.

La conversión a CTranslate2 se realizó con `ct2-transformers-converter` usando cuantización `float16` y copiando `tokenizer.json` y `preprocessor_config.json`. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; estos detalles corresponden a la model card del modelo original, que no se incluye aquí.

## Capacidades

- Transcripción de audio a texto en inglés (speech-to-text).
- Procesamiento de audio en ventanas de 30 segundos propias de la arquitectura Whisper.
- Salida con marcas temporales por segmento (start/end) y texto asociado.
- Detección de actividad de voz y segmentación mediante la API de faster-whisper.
- Ajuste del tipo de cómputo (FP16, INT8, etc.) en tiempo de carga para adaptar precisión y velocidad.
- No soporta traducción a otros idiomas ni transcripción multilingüe (variante `.en`).
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Subtitulado automático de vídeo en inglés: faster-whisper devuelve segmentos con marcas temporales que se pueden volcar directamente a formatos SRT o VTT, lo que simplifica la generación de subtítulos en pipelines de edición.
- Transcripción de reuniones y notas de voz: el modelo destilado reduce el coste por minuto de audio, lo que lo hace adecuado para procesar grandes volúmenes de grabaciones en inglés en servidores con recursos limitados.
- Búsqueda y indexación de contenido audiovisual: transcribir el audio a texto permite indexar y buscar dentro de podcasts, clases o archivos de vídeo mediante motores de búsqueda de texto completo.
- Asistentes de voz y dictado en aplicaciones: la baja latencia de faster-whisper con cuantización INT8 permite integrar dictado en tiempo casi real en aplicaciones de escritorio o móviles.
- Análisis de llamadas de atención al cliente: transcripción por lotes de grabaciones en inglés para su posterior análisis de sentimiento, extracción de temas o control de calidad.
- Investigación en lingüística y análisis de corpus orales: transcripción reproducible de corpus de audio en inglés con marcas temporales para alinear texto y audio.
- Prototipado rápido en local: al caber en hardware de consumo, permite experimentar con ASR sin depender de APIs externas ni de conexión a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 0,3 GB y los pesos están en FP16, por lo que la huella de memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problema.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer actuales, e incluso puede ejecutarse en CPU con cuantización INT8.
- Opciones de despliegue: faster-whisper (recomendado, es el destino natural de este formato), CTranslate2 directamente, y cualquier proyecto basado en CTranslate2. No es compatible con llama.cpp, Ollama ni TGI, que no consumen el formato CTranslate2.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware, del `compute_type` y de la duración del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| faster-distil-whisper-small.en (este) | no disponible (destilado de Whisper small) | ventana de 30 s | inglés | MIT | CTranslate2 |
| distil-whisper/distil-small.en | no disponible (destilado de Whisper small) | ventana de 30 s | inglés | MIT | safetensors (transformers) |
| openai/whisper-small | 244 M aprox. | ventana de 30 s | multilingüe | MIT | safetensors (transformers) |
| Systran/faster-whisper-small | 244 M aprox. | ventana de 30 s | multilingüe | MIT | CTranslate2 |

La comparación de rendimiento entre estos modelos no está disponible en la información proporcionada. La diferencia principal entre este modelo y distil-whisper/distil-small.en es el formato (CTranslate2 frente a transformers), y frente a whisper-small y faster-whisper-small, la especialización en inglés y la destilación.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en inglés; no transcribe ni traduce otros idiomas.
- Al ser una versión destilada, puede presentar una precisión algo inferior a Whisper small original en condiciones de audio difíciles (ruido, acentos marcados, audio muy corto).
- Riesgo de alucinación en pasajes de silencio, música o audio ininteligible, comportamiento conocido en la familia Whisper.
- No dispone de detección de idioma, por lo que no debe usarse con audio en otros idiomas esperando una salida correcta.
- La licencia MIT permite uso comercial, pero se recomienda conservar la atribución al modelo original y a Systran según los términos de la licencia.
- Este repositorio es una copia de conveniencia alojada por flowmind-app; para producción conviene fijar la revisión concreta y verificar la integridad de los ficheros frente al repositorio original.
- No incluye datos de benchmarks ni de rendimiento medido en la información disponible; conviene evaluar el modelo con el propio corpus antes de desplegarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flowmind-app/faster-distil-whisper-small.en
- Repositorio original: https://huggingface.co/Systran/faster-distil-whisper-small.en
- Modelo original destilado: https://huggingface.co/distil-whisper/distil-small.en
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/systran/faster-whisper
