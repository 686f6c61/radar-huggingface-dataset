# cagataydev/qwen3-asr-0.6b-mlx-4bit

## Resumen

Qwen3-ASR-0.6B es un modelo de reconocimiento automático del habla (ASR) desarrollado por Qwen (Alibaba) y publicado bajo licencia Apache 2.0. La variante aquí descrita, `cagataydev/qwen3-asr-0.6b-mlx-4bit`, es una conversión del modelo original al formato MLX de Apple y su cuantización a 4 bits, realizada por el usuario cagataydev. El objetivo es permitir la inferencia de un sistema de transcripción de audio en hardware Apple Silicon, incluidos dispositivos iOS, con un peso de solo 708 MB.

El modelo base tiene 0,6 mil millones de parámetros y está pensado para tareas de speech-to-text en entornos con recursos limitados, como aplicaciones móviles o portátiles. Esta versión cuantizada reduce el tamaño del repositorio a 0,7 GB, lo que la hace viable para su despliegue en dispositivos con memoria unificada modesta. La relevancia actual radica en la posibilidad de ejecutar ASR de forma local y privada en el ecosistema Apple, sin depender de servicios en la nube.

La información disponible sobre arquitectura interna, datos de entrenamiento y cobertura de idiomas del modelo base es limitada en la model card proporcionada; los datos de precisión publicados se limitan a turco e inglés sobre el conjunto FLEURS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR-0.6B) |
| Parámetros totales | 0,6 mil millones (según nombre del modelo base) |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (esta versión); existe variante de 8 bits del mismo autor |
| Idiomas soportados | no disponibles oficialmente; evaluado en turco e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Qwen3-ASR-0.6B en la documentación proporcionada. Por el nombre y la familia a la que pertenece, se trata de un modelo de la serie Qwen3 orientado a reconocimiento de voz, pero no se especifica si emplea un encoder de audio acoplado a un decoder de texto, ni los detalles de su mecanismo de atención o su tokenizador. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La aportación de esta variante concreta es la conversión a MLX y la cuantización a 4 bits, realizada con la librería mlx-audio 0.6.10. El autor reporta que la cuantización a 4 bits degrada la precisión de forma notable en turco (de 13,5% a 19,8% de tasa de error a nivel de palabra) mientras que en inglés el impacto es menor (de 4,0% a 4,9%). La variante de 8 bits mantiene una precisión prácticamente idéntica al modelo original en ambos idiomas.

## Capacidades

- Transcripción de voz a texto (speech-to-text) a partir de ficheros de audio.
- Detección automática del idioma del audio, según la metodología de evaluación descrita.
- Generación de texto transcrito con puntuación y mayúsculas (aunque la evaluación las ignora).
- Ejecución local en Apple Silicon mediante MLX y mlx-audio.
- Despliegue en dispositivos iOS, según las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes, visión, audio generation ni modo de razonamiento explícito.

## Casos de uso

- Transcripción local en aplicaciones iOS: el modelo, con 708 MB en 4 bits, puede integrarse en una app nativa para convertir notas de voz en texto sin enviar audio a servidores externos, preservando la privacidad del usuario.
- Subtitulado de reuniones en portátiles Apple Silicon: usando mlx-audio, se puede procesar audio grabado y generar transcripciones en local con latencia baja gracias al reducido tamaño del modelo.
- Dictado por voz en herramientas de escritorio: integración en editores de texto o entornos de desarrollo para convertir voz en texto en tiempo real en macOS.
- Procesamiento por lotes de archivos de audio: transcripción de colecciones de grabaciones (entrevistas, podcasts) en un Mac con memoria unificada, sin necesidad de GPU dedicada.
- Prototipado de asistentes de voz: base para pipelines de voice assistant donde la etapa ASR se ejecuta en el dispositivo y el resto del procesamiento se delega a otros componentes.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir el impacto de 4 bits frente a 8 bits en tareas ASR sobre hardware Apple, usando los datos de error publicados como referencia.

## Benchmarks y rendimiento

El autor publica tasas de error a nivel de palabra (WER, aunque expresadas como porcentaje de palabras erróneas) sobre los primeros 100 clips de los conjuntos de test FLEURS en turco e inglés, con audio limpio de frases leídas, idioma detectado por el modelo, ignorando mayúsculas y puntuación.

| Versión | Turco | Inglés |
|---|---|---|
| Original sin cuantizar | 13,5% | 4,0% |
| 8 bits | 13,7% | 4,2% |
| 4 bits (esta versión) | 19,8% | 4,9% |

El propio autor advierte que, con 100 clips, las diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 0,7 GB en 4 bits; la inferencia requiere memoria adicional para activaciones y buffers de audio, no cuantificada en la documentación.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con memoria unificada; el modelo está diseñado para MLX, no para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y en dispositivos iOS compatibles, dado el reducido tamaño del modelo.
- Opciones de despliegue: MLX y mlx-audio (versión 0.6.10 usada en la evaluación); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas evaluados | Licencia | Formato |
|---|---|---|---|---|---|
| cagataydev/qwen3-asr-0.6b-mlx-4bit | 0,6 B | no disponible | turco, inglés | Apache 2.0 | MLX safetensors 4 bits |
| cagataydev/qwen3-asr-0.6b-mlx-8bit | 0,6 B | no disponible | turco, inglés | Apache 2.0 | MLX safetensors 8 bits |
| Qwen/Qwen3-ASR-0.6B (original) | 0,6 B | no disponible | turco, inglés | Apache 2.0 | safetensors sin cuantizar |

No se dispone de información sobre otros modelos ASR comparables (Whisper, etc.) en la documentación proporcionada, por lo que no se incluyen datos de rendimiento cruzado.

## Limitaciones y advertencias

- La cuantización a 4 bits degrada notablemente la precisión en turco (19,8% frente a 13,5% del original), por lo que no es recomendable para producción en ese idioma si se requiere alta exactitud.
- Los datos de precisión se basan en solo 100 clips por idioma de FLEURS, con audio limpio de frases leídas; el rendimiento en audio real (ruido, acentos, conversación espontánea) no está documentado.
- Solo se han evaluado turco e inglés; el soporte real para otros idiomas es desconocido.
- No se documentan sesgos conocidos, pero al ser un modelo derivado de Qwen3-ASR, podría heredar los del modelo base, no especificados.
- Riesgo de alucinación en transcripciones: no cuantificado en la documentación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base Qwen/Qwen3-ASR-0.6B.
- Dependencia del ecosistema Apple: el formato MLX limita su uso a hardware Apple Silicon; no es desplegable en GPUs NVIDIA sin conversión adicional.
- El repositorio no tiene descargas ni likes, y fue creado en diciembre de 2026, por lo que su madurez y mantenimiento no están contrastados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cagataydev/qwen3-asr-0.6b-mlx-4bit
- Variante de 8 bits: https://huggingface.co/cagataydev/qwen3-asr-0.6b-mlx-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
