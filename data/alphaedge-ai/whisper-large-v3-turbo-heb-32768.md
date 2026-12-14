# alphaedge-ai/whisper-large-v3-turbo-heb-32768

## Resumen

`whisper-large-v3-turbo-heb-32768` es una versión "trimmed" (podada) del modelo de reconocimiento automático del habla `openai/whisper-large-v3-turbo`, publicada por `alphaedge-ai` y optimizada específicamente para hebreo. El proceso de trimming reduce el vocabulario del tokenizador de 51.865 a 32.768 tokens, eliminando los tokens poco relevantes para el idioma objetivo, lo que se traduce en un modelo un 3,02% más pequeño en número de parámetros (784.432.640 frente a 808.878.080) y una huella de memoria notablemente menor.

La arquitectura subyacente es la de Whisper large-v3-turbo, un modelo encoder-decoder de tipo transformer para speech-to-text, con una ventana de audio de 30 segundos por segmento. El modelo está pensado para despliegues en producción de transcripción en hebreo donde el ahorro de memoria y el rendimiento en inferencia son críticos, y se distribuye en formato safetensors compatible con la librería `transformers` y con `endpoints_compatible`.

Su relevancia radica en que demuestra una técnica de compresión práctica (reducción de vocabulario) que mantiene el comportamiento del modelo original en el idioma objetivo a cambio de perder cobertura multilingüe, un compromiso habitual en despliegues monolingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 784.432.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, según Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | he (hebreo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `openai/whisper-large-v3-turbo`, un modelo de reconocimiento automático del habla basado en la arquitectura encoder-decoder de Whisper descrita en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). La variante "turbo" de large-v3 reduce el número de capas del decoder respecto a large-v3, acelerando la inferencia a costa de una ligera pérdida de precisión.

Sobre esta base, `alphaedge-ai` aplica la técnica de trimming documentada por Loïck Bourdois y colaboradores: se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens del vocabulario más relevantes para el hebreo, y se recorta el vocabulario de 51.865 a 32.768 tokens, eliminando el 36,82% de las entradas. El resultado es una reducción del 3,02% en parámetros totales y una menor huella de memoria. No se indica que se haya realizado un reentrenamiento adicional ni ajuste fino tras el trimming; el modelo conserva los pesos del original en las dimensiones restantes.

## Capacidades

- Reconocimiento automático del habla (ASR) en hebreo, con transcripción de audio a texto.
- Traducción de audio a texto (task "translate" de Whisper), aunque el modelo está optimizado para transcripción en hebreo.
- Procesamiento de segmentos de audio de hasta 30 segundos por ventana, con la posibilidad de encadenar segmentos para audios más largos.
- Compatible con la pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No incluye soporte de tool calling, agentes ni razonamiento multi-paso, al ser un modelo específicamente de ASR.
- Capacidad multilingüe muy limitada: el vocabulario podado elimina tokens de otros idiomas, por lo que el rendimiento fuera del hebreo puede degradarse significativamente.

## Casos de uso

- Transcripción de reuniones y llamadas en hebreo: el modelo puede procesar audio en segmentos de 30 segundos y generar transcripciones con una huella de memoria menor que el Whisper large-v3-turbo original, adecuado para despliegues en servidores con VRAM limitada.
- Subtitulado automático de vídeo en hebreo: integrado en una pipeline de `transformers` con `librosa` para remuestreo a 16 kHz, permite generar subtítulos en tiempo casi real en entornos de producción.
- Atención al cliente por voz en hebreo: transcripción de grabaciones de llamadas para su posterior análisis, clasificación o almacenamiento, aprovechando el ahorro de memoria del modelo podado.
- Archivado y búsqueda de contenido audiovisual en hebreo: transcripción masiva de archivos de audio para indexación y búsqueda textual, donde el menor tamaño del modelo reduce el coste por hora de audio procesado.
- Investigación en ASR para hebreo: como punto de partida para experimentos de ajuste fino o evaluación de técnicas de compresión de vocabulario, con la ventaja de partir de un modelo ya adaptado al idioma.
- Despliegue en edge o entornos con recursos limitados: el menor número de parámetros y el formato safetensors facilitan la carga en GPUs consumer o en instancias con memoria restringida para tareas de transcripción en hebreo.
- Integración en pipelines de accesibilidad: generación de transcripciones en hebreo para contenido educativo o institucional, con la ventaja de una licencia Apache 2.0 permisiva para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo tiene 784.432.640 parámetros, lo que en precisión completa (fp32) supone aproximadamente 3,1 GB de pesos, y en fp16 aproximadamente 1,6 GB, a lo que hay que sumar el overhead de activaciones y el procesador de audio.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090, así como en A100, H100 y L4 para despliegues en producción.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 4 GB o más de VRAM en fp16, aunque no se confirma en la información disponible.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (`endpoints_compatible`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-heb-32768 | 784.432.640 | no disponible (30 s por segmento) | he | apache-2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | 808.878.080 | no disponible (30 s por segmento) | multilingüe | apache-2.0 | Hugging Face |
| openai/whisper-large-v3 | no disponible | no disponible (30 s por segmento) | multilingüe | apache-2.0 | Hugging Face |

El modelo podado ofrece un 3,02% menos de parámetros que `whisper-large-v3-turbo` y un vocabulario un 36,82% menor, a cambio de perder cobertura multilingüe. Frente a `whisper-large-v3`, la variante turbo es más rápida en inferencia pero con menor precisión; no se dispone de datos comparativos de benchmarks en la información proporcionada.

## Limitaciones y advertencias

- El modelo está optimizado únicamente para hebreo; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens del vocabulario.
- Al ser una versión podada, puede presentar una ligera pérdida de precisión respecto al modelo original, aunque el autor indica que debería comportarse de forma similar en el idioma objetivo.
- No se han publicado benchmarks que respalden el rendimiento en hebreo; la evaluación cualitativa queda pendiente.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de audio con silencio, ruido o habla no clara.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución.
- No se indica soporte para cuantización (GGUF, etc.), lo que limita las opciones de despliegue en entornos sin `transformers`.
- La ventana de audio de 30 segundos por segmento requiere segmentación previa para audios largos.
- El modelo tiene muy pocas descargas (56) y 0 likes, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-heb-32768
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Whisper: https://arxiv.org/abs/2212.04356
